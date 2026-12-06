# loom-ai-org/moss-audio-tokenizer-v2-loom

## Resumen

MOSS-Audio-Tokenizer-v2-loom es la mitad de decodificacion del tokenizer de audio estereo a 48 kHz desarrollado por OpenMOSS, exportada al formato GGUF propio del motor loom.cpp por el equipo de loom-ai-org. No es un modelo de lenguaje ni un generador de audio autonomo: es un codec, es decir, un componente que transforma secuencias de tokens discretos (codigos de codebook) en forma de onda de audio. La exportacion conserva los pesos originales sin modificar (1.078.503.780 parametros) y los empaqueta en un unico fichero autodescriptivo que incluye las topologias de grafo, el tokenizer (si procede) y el script de controlador.

El modelo resuelve un problema concreto en pipelines de sintesis de voz y generacion musical: convertir la salida de un modelo autorregresivo que emite codigos de audio en senal reproducible, con fidelidad verificada (1,2e-06 de RMS relativo frente a la decodificacion upstream en 30 segundos de habla). Su relevancia actual radica en que elimina la dependencia de frameworks de inferencia pesados para esta etapa y permite decodificacion en streaming con estado persistente entre llamadas, algo que los codecs convencionales de decodificacion por trozos no ofrecen de forma exacta.

La arquitectura subyacente es una pila de seis transformers causales que remuestrean desde 12,5 Hz hasta 400 Hz, con atencion ventaneada y sin ninguna convolucion, lo que la convierte en la primera hoja de su familia sin capas convolucionales. El contexto maximo es de 4096 tramas, equivalentes a 5,5 minutos de audio, que coincide con el presupuesto de generacion del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pila de 6 transformers causales con atencion ventaneada, sin convoluciones; decodificador de codec |
| Parametros totales | 1.078.503.780 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tramas (5,5 minutos de audio a 12,5 tramas/s) |
| Tipos de cuantizacion | no disponible (el repo distribuye GGUF; no se detallan variantes de cuantizacion) |
| Idiomas soportados | no disponible (es un codec: no tiene vocabulario ni idioma) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero `moss-audio-tokenizer-v2.gguf`, exportado con loom-exporter) |

## Arquitectura y entrenamiento

El decodificador se compone de seis etapas transformer causales que escalan la tasa de tramas desde 12,5 Hz hasta 400 Hz, con atencion ventaneada en cada etapa. La suma de ventanas alcanza 92 capas de profundidad temporal, lo que permite que cada trama generada dependa de un historial extenso de codigos anteriores. La atencion se calcula por bloques, de modo que el coste de memoria crece de forma lineal con la duracion del clip en lugar de cuadraticamente. Cada una de las seis etapas mantiene su propia cache KV en anillo entre llamadas sucesivas, lo que habilita la decodificacion en streaming exacta (ADR-103 de loom.cpp).

Las tramas de codigos son frame-major: todos los codigos de una trama (hasta 32 codebooks) se agrupan antes de pasar a la siguiente. Una trama produce 3840 muestras por canal a 48 kHz. El modelo admite filas de menos de 32 codebooks, en cuyo caso las posiciones restantes se rellenan con el identificador declarado como ausente en el propio fichero; asi se decodifican, por ejemplo, los 12 codebooks del modelo moss-tts-local-transformer-v1.5-loom. No se dispone de informacion sobre el volumen ni la composicion del dataset de entrenamiento original, ni sobre si se aplicaron etapas de RLHF o DPO (no aplicables a un codec).

## Capacidades

- Decodificacion de codigos de audio a forma de onda estereo entrelazada a 48 kHz.
- Decodificacion completa de un clip en una sola llamada mediante `codes2speech.infer`, con memoria lineal respecto a la duracion.
- Decodificacion en streaming mediante `codes2speech.stream()`, con cache KV en anillo por etapa; la concatenacion de los fragmentos equivale exactamente a una decodificacion completa.
- Aceptacion de filas frame-major de hasta 32 codebooks, con relleno automatico del codigo ausente cuando la fila es mas estrecha.
- Autodescripcion de geometria: el fichero GGUF declara `codec.n_codebooks`, `codec.codebook_size`, `codec.frame_rate`, `codec.absent_code` y la frecuencia de muestreo del contrato.
- Salida en formato de audio con canales, muestras entrelazadas, duracion y guardado directo a WAV de dos canales.
- No soporta tool calling, agentes, vision, audio de entrada ni generacion de texto: su contrato es exclusivamente codes-in/audio-out.

## Casos de uso

- Sintesis de voz en produccion: integrado como etapa final de un TTS autorregresivo que emite codigos (por ejemplo, moss-tts-local-transformer-v1.5-loom con 12 codebooks), el decodificador convierte esos codigos en audio estereo a 48 kHz listo para servir al usuario.
- Generacion musical y efectos de sonido: un modelo generativo de codigos puede alimentar este decodificador para producir audio de alta fidelidad, aprovechando el techo de 5,5 minutos por clip.
- Streaming de voz de baja latencia: `codes2speech.stream()` permite empujar tramas a medida que el modelo autorregresivo las produce y devolver audio de inmediato, sin esperar al clip completo, manteniendo equivalencia exacta con la decodificacion completa.
- Reproduccion de audiolibros y podcasts: clips largos de hasta 5,5 minutos por llamada con memoria lineal, adecuados para narracion por segmentos sin degradacion acumulada.
- Archivado y transmision eficiente: los codigos discretos ocupan ordenes de magnitud menos que la forma de onda; el decodificador reconstruye el audio en el extremo receptor, util en sistemas de distribucion con ancho de banda limitado.
- Investigacion en codecs neuronales: al ser un GGUF autodescriptivo con controlador embebido, sirve como banco de pruebas reproducible para comparar decodificadores sin depender de stacks de PyTorch.
- Integracion en pipelines de CI/CD de audio: la API de loom-py permite verificar regresiones de calidad comparando la salida decodificada con referencias, con tolerancia verificada de 1,2e-06 de RMS relativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de fidelidad proporcionado es la verificacion frente a la decodificacion upstream: 1,2e-06 de RMS relativo en 30 segundos de habla. Como referencia de coste, en una CPU de 2 nucleos un clip de 30 segundos tarda aproximadamente dos minutos en decodificarse.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1.078 millones de parametros, el fichero GGUF del repo ocupa 12,9 GB, lo que sugiere pesos en precision alta (probablemente FP16 o similar) y un consumo de memoria en inferencia del orden de esa cifra mas el estado de las caches KV.
- GPU recomendadas: no disponibles en la informacion; por tamano, una GPU con 16 GB o mas (RTX 4090, A100, H100) deberia alojar el modelo en memoria.
- Cabe en GPU de consumo: probablemente si en tarjetas con 16 GB o mas de VRAM, aunque no se confirma en la documentacion.
- Opciones de despliegue: exclusivamente mediante loom-py (`loom-py-rt` en PyPI) sobre el motor loom.cpp; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de 2 nucleos, unos 2 minutos por cada 30 segundos de audio; no se proporcionan cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Audio-Tokenizer-v2-loom | 1.078 M | 4096 tramas (5,5 min) | Decodificacion de codec de audio 48 kHz estereo | apache-2.0 | GGUF via loom-py |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-v2 | no disponible | no disponible | Tokenizer de audio completo (encode y decode) | apache-2.0 | Pesos originales en Hugging Face |
| moss-tts-local-transformer-v1.5-loom | no disponible | no disponible | TTS que emite codigos (12 codebooks) | no disponible | GGUF via loom-py |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se distribuye la mitad de decodificacion: no incluye `encode` (audio a codigos), por lo que no puede usarse para clonacion de voz con MOSS-TTS a traves de estos dos repositorios.
- `infer` decodifica el clip en una unica llamada y no admite troceado con solapamiento: con 8 segundos de solapamiento, la decodificacion por trozos se aleja un 48% de la respuesta propia del modelo. Para streaming debe usarse `codes2speech.stream()`.
- Techo de 4096 tramas (5,5 minutos) por clip, heredado del presupuesto de generacion upstream.
- Las filas de codigos deben ser frame-major; una lista plana que no sea un numero entero de tramas se rechaza en lugar de reinterpretarse.
- Es un codec sin vocabulario ni idioma: no aplica evaluacion multilingue ni de sesgos linguisticos.
- No se documentan sesgos, tasas de alucinacion ni restricciones adicionales de la licencia apache-2.0 mas alla de las habituales.
- El rendimiento en CPU es bajo (2 minutos por 30 segundos de audio en 2 nucleos), lo que desaconseja su uso en produccion sin aceleracion por GPU.
- La libreria loom-py-rt requiere version 1.0.0 o superior con el extra `hub`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-ai-org/moss-audio-tokenizer-v2-loom
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-v2
- Motor loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
- API loom-py: https://github.com/loom-ai-org/loom-py
- Modelo TTS compatible (12 codebooks): https://huggingface.co/loom-ai-org/moss-tts-local-transformer-v1.5-loom
