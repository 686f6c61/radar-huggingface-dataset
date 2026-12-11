# Muesli-HQ/cohere-transcribe-2.0-nano-metal-q8q4

## Resumen

Cohere Transcribe 2.0 Nano (Metal 4 q8/q4) es un bundle de pesos pre-exportados del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicado por el usuario Muesli-HQ. No se trata de un modelo entrenado desde cero, sino de una conversion del modelo base de Cohere a un formato nativo para inferencia en Apple Silicon mediante Metal 4, con el codificador cuantizado a 8 bits y el decodificador a 4 bits.

El paquete incluye las cabeceras de alineacion CTC de 10 ms y de limites de palabra, lo que permite obtener marcas temporales a nivel de palabra ademas de la transcripcion. El formato es compatible con el runtime `BradleyFarquharson/cohere-metal` y consta de los ficheros `weights.bin`, `index.json`, `vocab.json` y `alignment.json`.

Su relevancia es practica: permite ejecutar un modelo ASR en hardware de consumo Apple (Mac con chip M-series) sin depender de CUDA ni de infraestructura en la nube, con un peso de repositorio de aproximadamente 0,5 GB. La licencia del bundle es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | encoder-decoder para ASR con cabeceras CTC de 10 ms y de alineacion de limites de palabra (arquitectura interna del modelo base no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | encoder q8, decoder q4 (formato Metal 4 propietario del runtime) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` + `index.json` + `vocab.json` + `alignment.json` (bundle Metal, compatible con cohere-metal) |

## Arquitectura y entrenamiento

El bundle no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `CohereLabs/cohere-transcribe-2.0-nano`. Lo que si se documenta es la estructura de exportacion: un codificador cuantizado a 8 bits y un decodificador cuantizado a 4 bits, empaquetados para el runtime Metal 4 de macOS 26 o superior. Ademas de la salida de transcripcion, el bundle incorpora cabeceras CTC con resolucion de 10 ms y una cabecera de alineacion de limites de palabra.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si el modelo base uso RLHF, DPO u otras tecnicas de ajuste. La innovacion tecnica destacable de este artefacto es la propia exportacion: cuantizacion mixta por modulo (q8 en encoder, q4 en decoder) y empaquetado en un formato binario optimizado para Apple Silicon, lo que reduce el peso a unos 0,5 GB y habilita inferencia nativa en Swift.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto).
- Alineacion temporal a nivel de palabra mediante cabecera de limites de palabra.
- Marcas temporales de 10 ms mediante cabecera CTC.
- Inferencia nativa en Apple Silicon a traves de Metal 4 (macOS 26+).
- Compatibilidad con el runtime `cohere-metal` (Swift).
- Soporte de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no aplica (modelo ASR).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio de entrada mas alla de ASR, modo thinking: no disponible.

## Casos de uso

- Transcripcion local en Mac: ejecutar el bundle con `cohere-metal` en un Mac con chip M-series para transcribir reuniones o notas de voz sin enviar audio a servicios externos, aprovechando la cuantizacion q8/q4 para reducir requisitos de memoria.
- Generacion de subtitulos con marcas temporales: usar las cabeceras CTC de 10 ms y de limites de palabra para producir subtitulos sincronizados a nivel de palabra en herramientas de edicion de video que corran en macOS.
- Prototipado de aplicaciones Swift: integrar el bundle directamente en una app nativa de macOS 26+ mediante el runtime `cohere-metal`, evitando dependencias de Python o CUDA.
- Indexacion de archivos de audio personales: transcribir grandes volumenes de grabaciones en local para despues buscar por texto, con marcas temporales que permitan saltar al fragmento exacto.
- Investigacion en ASR en hardware de consumo: usar el bundle como referencia cuantizada para comparar calidad frente al modelo base en precision completa, midiendo el impacto de q8/q4 en la tasa de error de palabra.
- Dictado offline en entornos sin conectividad: desplegar el modelo en portatiles Apple para dictado en campo, donde no hay acceso a la nube ni a GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el bundle ocupa aproximadamente 0,5 GB en disco y requiere memoria unificada del chip Apple para cargar los pesos en Metal.
- GPU recomendadas: chips Apple Silicon (M-series) con soporte de Metal 4; el modelo esta disenado para macOS 26 o superior.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no esta pensado para GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime `BradleyFarquharson/cohere-metal` (Swift/Metal); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparacion cuantitativa con alternativas ASR como Whisper o Parakeet.

## Limitaciones y advertencias

- Dependencia de plataforma: solo funciona en Apple Silicon con macOS 26 o superior y Metal 4; no es portable a otros sistemas.
- Dependencia de runtime: requiere el proyecto `cohere-metal`; no hay soporte documentado para frameworks estandar como transformers, vLLM o llama.cpp.
- Cuantizacion agresiva: el decodificador en q4 puede degradar la calidad de transcripcion frente al modelo base en precision completa; no se aportan mediciones de esa degradacion.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Sesgos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: no documentado para este bundle; en ASR, el riesgo tipico es la insercion de texto no presente en el audio, especialmente con cuantizacion baja.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar la licencia del modelo base `CohereLabs/cohere-transcribe-2.0-nano` por si impone condiciones adicionales.
- Repositorio sin adopcion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.

## Enlaces

- [Hugging Face: Muesli-HQ/cohere-transcribe-2.0-nano-metal-q8q4](https://huggingface.co/Muesli-HQ/cohere-transcribe-2.0-nano-metal-q8q4)
- [Modelo base: CohereLabs/cohere-transcribe-2.0-nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano)
- [Runtime: BradleyFarquharson/cohere-metal](https://github.com/BradleyFarquharson/cohere-metal)
