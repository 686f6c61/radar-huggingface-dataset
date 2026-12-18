# manabink/fastconformer-streaming-lao-onnx

## Resumen

`manabink/fastconformer-streaming-lao-onnx` es una exportación a ONNX de un modelo de reconocimiento automático del habla (ASR) para el idioma lao, basado en la arquitectura FastConformer con cabezal RNN-T. El modelo original fue desarrollado por el equipo de VILAIPHONE (Sulixay, Saypadith, Xaysana y Phonesavanh, CEIT) en colaboración con Laligence, y parte a su vez del modelo base de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi`. Manabink se ha encargado de convertir los grafos del encoder, decoder y joiner a ONNX (opset 17) y de preparar los metadatos necesarios para Sherpa-ONNX, sin reentrenar ni cuantizar el modelo.

El objetivo es facilitar la inferencia en dispositivo (on-device) para subtitulado en tiempo real en lao, con entrada de audio mono a 16 kHz y un contexto derecho de 480 ms por instantánea. Al estar empaquetado para Sherpa-ONNX, el modelo se puede integrar en aplicaciones de escritorio, móviles o embebidas sin depender de frameworks de servidor como NeMo o PyTorch en producción.

La relevancia actual radica en que el lao es un idioma de bajos recursos con escasa cobertura en sistemas ASR comerciales; disponer de un export ONNX ligero (0,5 GB en el repositorio) permite desplegar reconocimiento de voz local sin conexión y con baja latencia, aunque con las limitaciones propias de un modelo streaming y de un idioma con datos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con cabezal RNN-T (encoder, decoder y joiner) |
| Parametros totales | no disponible (el encoder ONNX ocupa 456.666.532 bytes en FP32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | streaming con 480 ms de contexto derecho por instantánea |
| Tipos de cuantizacion | no disponible (export en FP32; el autor indica que no se cuantizo) |
| Idiomas soportados | lao (lo) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 17): `encoder.onnx`, `decoder.onnx`, `joiner.onnx` y `tokens.txt` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura FastConformer, una variante del Conformer que reduce la complejidad computacional del mecanismo de atención mediante downsampling y que está optimizada para reconocimiento de voz. Sobre el encoder se añade un cabezal RNN-T (Recurrent Neural Network Transducer) compuesto por decoder y joiner, lo que permite decodificación streaming sin necesidad de alinear explícitamente las secuencias. El export incluye los tres grafos ONNX y la tabla de tokens necesaria para Sherpa-ONNX.

El modelo original parte del checkpoint de NVIDIA `stt_en_fastconformer_hybrid_large_streaming_multi`, adaptado al lao por el equipo de VILAIPHONE y Laligence. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. Manabink no reentrenó ni cuantizó el modelo: únicamente exportó los grafos a ONNX opset 17, escribió los metadatos de Sherpa-ONNX y extrajo la tabla de tokens del lao. La innovación técnica principal de esta ficha es precisamente el empaquetado para inferencia on-device con Sherpa-ONNX, que elimina la dependencia de NeMo en tiempo de ejecución.

## Capacidades

- Reconocimiento automático del habla en lao para audio mono a 16 kHz.
- Decodificación streaming con 480 ms de contexto derecho por instantánea, adecuada para subtitulado en tiempo real.
- Inferencia on-device mediante Sherpa-ONNX, sin necesidad de GPU ni de frameworks de servidor.
- Export en ONNX opset 17 con encoder, decoder, joiner y tabla de tokens incluidos.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión o audio más allá del ASR).
- Capacidad multilingüe limitada al lao; no se indica soporte de otros idiomas.

## Casos de uso

- Subtitulado en tiempo real en dispositivo: el modelo puede generar subtítulos en lao a partir de audio mono a 16 kHz con 480 ms de contexto derecho, lo que permite integrarlo en aplicaciones de transcripción en directo sin conexión a internet.
- Transcripción de reuniones y entrevistas en lao: al ejecutarse vía Sherpa-ONNX en local, se puede procesar audio grabado o en streaming en portátiles y dispositivos embebidos sin enviar datos a la nube.
- Accesibilidad para contenido audiovisual en lao: integrado en reproductores o aplicaciones de vídeo, permite mostrar subtítulos automáticos en lao para personas con discapacidad auditiva o para contenido no subtitulado.
- Asistentes de voz locales para lao: el modelo puede alimentar pipelines de comandos por voz en aplicaciones de escritorio o móviles que requieran privacidad y funcionamiento offline.
- Digitalización de archivos de audio en lao: transcripción por lotes de grabaciones históricas o institucionales para su indexación y búsqueda textual, aprovechando el formato ONNX para despliegue en servidores ligeros.
- Integración en dispositivos de borde (edge): al no requerir GPU y estar empaquetado para Sherpa-ONNX, es adecuado para kioscos, dispositivos IoT o sistemas embebidos que necesiten reconocimiento de voz en lao con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el encoder ONNX en FP32 ocupa aproximadamente 456 MB, por lo que se espera un uso de memoria en torno a 0,5-1 GB en CPU o GPU según el runtime.
- GPU recomendadas: no se especifican; al ser un export ONNX para Sherpa-ONNX, está pensado para ejecución en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque el diseño está orientado a CPU.
- Opciones de despliegue: Sherpa-ONNX (runtime principal), ONNX Runtime; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR).
- Latencia y throughput estimados: no disponibles; el contexto derecho de 480 ms condiciona la latencia mínima del modo streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `manabink/fastconformer-streaming-lao-onnx` | no disponible (encoder ~456 MB FP32) | streaming, 480 ms contexto derecho | no disponible | CC-BY-4.0 | Hugging Face (ONNX, Sherpa-ONNX) |
| `LuoYiSULIXAY/fastconformer-streaming-lao` (modelo base) | no disponible | streaming | no disponible | no disponible en la informacion | Hugging Face (checkpoint NeMo) |
| `nvidia/stt_en_fastconformer_hybrid_large_streaming_multi` | no disponible | streaming multi | no disponible en la informacion | no disponible en la informacion | Hugging Face (NeMo) |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El propio autor advierte de que pueden persistir errores en números largos y nombres propios.
- Al ser un modelo streaming con 480 ms de contexto derecho, la precisión puede ser inferior a la de modelos offline con contexto completo.
- El idioma soportado es únicamente el lao; no se ha documentado cobertura multilingüe.
- No se han publicado benchmarks, por lo que el rendimiento real en producción no está cuantificado.
- La licencia CC-BY-4.0 permite uso comercial siempre que se atribuya adecuadamente a los autores originales (VILAIPHONE, Laligence y NVIDIA) y a Manabink por el export.
- El export no fue reentrenado ni cuantizado; cualquier mejora de precisión requeriría trabajar sobre el modelo base en NeMo.
- Riesgo de alucinación en ASR: en audio ruidoso o con vocabulario fuera de dominio pueden aparecer transcripciones incorrectas, especialmente en entidades y cifras.
- No se documentan sesgos específicos, pero al tratarse de un idioma de bajos recursos, la cobertura de acentos y variantes dialectales del lao puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/manabink/fastconformer-streaming-lao-onnx
- Modelo base (lao): https://huggingface.co/LuoYiSULIXAY/fastconformer-streaming-lao/tree/588013019e5315d5fab95d6f1442ec0b57edd824
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
