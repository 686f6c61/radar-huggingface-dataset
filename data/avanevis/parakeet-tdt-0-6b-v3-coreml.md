# avanevis/parakeet-tdt-0.6b-v3-coreml

## Resumen

Repositorio de réplica (mirror) del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B v3 de NVIDIA, convertido a Core ML por FluidInference y copiado por AvaNevis para garantizar la disponibilidad de la descarga inicial en su aplicación para iPhone e iPad. El modelo realiza transcripción de voz a texto multilingüe en 25 idiomas europeos y se ejecuta de forma local en dispositivos Apple mediante el framework Core ML.

Se trata de una copia sin modificaciones de los 20 archivos empleados por la app (codificador `int8-v2`, decodificador, preprocesador y decisor conjunto), verificables mediante hashes SHA-256 publicados en la model card. Los pesos derivan del modelo base `nvidia/parakeet-tdt-0.6b-v3`, de 0,6 mil millones de parámetros, con arquitectura TDT (Token-and-Duration Transducer) optimizada para streaming y alta eficiencia computacional.

Su relevancia radica en que demuestra un flujo de despliegue ASR de alta calidad plenamente on-device en iOS/iPadOS, sin depender de la nube, con licencia permisiva (CC BY 4.0) y con la trazabilidad de una réplica byte a byte de un repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) convertida a Core ML |
| Parametros totales | ~0,6 mil millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente del codificador) |
| Tipos de cuantizacion | int8-v2 (codificador); decodificador y decisor en precision nativa Core ML |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 (conversión: Apache 2.0 segun la model card de FluidInference) |
| Formato de pesos | Core ML (.mlmodelc con weight.bin), vocabulario en JSON |

## Arquitectura y entrenamiento

El modelo base NVIDIA Parakeet TDT 0.6B v3 emplea la arquitectura Token-and-Duration Transducer, una variante de los modelos Transducer (RNN-T) que predice simultáneamente el token emitido y su duración. Esta formulación reduce pasos de decodificación y mejora la eficiencia frente a Transducers clásicos, manteniendo el rendimiento en streaming. La conversión a Core ML divide el modelo en cuatro componentes ejecutables: `Preprocessor`, `Encoder_v2`, `Decoder` y `JointDecisionv3`, junto con el vocabulario `parakeet_vocab.json`.

El codificador se cuantiza a int8 (`int8-v2`) para reducir el tamaño (aproximadamente 594 MB) y acelerar la inferencia en Neural Engine. El decodificador (aproximadamente 23,6 MB) y el decisor conjunto (aproximadamente 12,6 MB) se mantienen en precisión superior. No se dispone de detalles del dataset de entrenamiento, número de tokens ni uso de RLHF/DPO en la información proporcionada; esa información reside en la model card del modelo base NVIDIA.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluyendo español, inglés, francés, alemán, italiano, portugués, polaco, ruso y ucraniano.
- Transcripción con marcas temporales por token gracias a la predicción de duración del TDT.
- Ejecución completamente local en Apple Silicon (Neural Engine / CPU), sin conexión a red.
- Integración directa con apps nativas iOS/iPadOS mediante Core ML.
- Salida alineada con vocabulario BPE/SPM (`parakeet_vocab.json`).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado en apps de productividad iOS/iPadOS: transcripción en tiempo real con el codificador ejecutándose en Neural Engine; el tamaño int8 (~0,6 GB) permite inferencia en dispositivos con 4 GB de RAM o superior.
- Subtitulado de reuniones o clases grabadas en local: procesamiento por lotes de audio en 25 idiomas sin enviar datos a la nube, útil en sectores regulados (sanidad, legal).
- Asistentes de voz offline en dispositivos Apple: el modelo TDT admite streaming con baja latencia de emisión de tokens, ideal para confirmación incremental de comandos.
- Transcripción de notas de voz en apps de gestión personal o CRM móvil: el soporte multilingüe permite un único binario para usuarios europeos.
- Accesibilidad: subtítulos automáticos para personas con discapacidad auditiva en contenidos grabados, ejecutado en el propio dispositivo.
- Investigación sobre ASR on-device: base reproducible para comparar Core ML frente a implementaciones ONNX/GGUF del mismo modelo.
- Integración en flujos de anonimización: al procesarse audio localmente, evita la exposición de grabaciones sensibles a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del repositorio de réplica no reporta WER ni métricas comparativas; dichos datos, si existen, corresponden al modelo base NVIDIA `parakeet-tdt-0.6b-v3`.

## Requisitos de hardware

- VRAM/RAM estimada: ~650 MB de pesos en disco y aproximadamente 1 GB de memoria activa durante inferencia en Core ML (int8 en encoder).
- Cabe en dispositivos Apple consumer con Neural Engine: iPhone (a partir de modelos recientes), iPad, Mac con chip M1 o posterior.
- No está pensado para ejecutarse en GPU NVIDIA/AMD; requiere Core ML (macOS/iOS). Para materializar el modelo en CUDA usar el original NVIDIA.
- Opciones de despliegue: Core ML en apps nativas; para servicios también puede usarse el modelo base NVIDIA con TensorRT o ONNX Runtime, aunque no en este repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avanevis/parakeet-tdt-0.6b-v3-coreml (este) | ~0,6 B | no disponible | no disponible | CC BY 4.0 (conversión Apache 2.0 segun model card) | Core ML, 25 idiomas |
| nvidia/parakeet-tdt-0.6b-v3 (base) | ~0,6 B | no disponible | no disponible | CC BY 4.0 | Repositorio NVIDIA, PyTorch |
| FluidInference/parakeet-tdt-0.6b-v3-coreml | ~0,6 B | no disponible | no disponible | CC BY 4.0 / Apache 2.0 segun model card | Core ML, upstream de esta réplica |
| Whisper large-v3 (referencia ASR) | 1,55 B | 30 s audio | no disponible | MIT/ permisiva | Múltiples frameworks; no comparable en tamaño |

## Limitaciones y advertencias

- Réplica sin modificación: no introduce mejoras ni correcciones; para nuevas versiones hay que consultar el repositorio upstream FluidInference.
- Solo contiene los 20 archivos del paquete `int8-v2`; no es el repositorio completo de Core ML.
- No apto para GPU NVIDIA/AMD ni despliegues en servidores Linux sin Core ML.
- El tamaño int8 introduce una ligera pérdida de precisión frente al modelo base en fp16/fp32; no se han publicado cifras de degradación (WER) en la información disponible.
- Riesgo de alucinación en segmentos de audio con ruido, música o silencios prolongados, inherente a modelos ASR; conviene añadir detección de VAD.
- Cobertura limitada a 25 idiomas europeos; sin soporte para árabe, asiáticos ni africanos en esta versión.
- Restricciones de licencia: CC BY 4.0 exige atribución a NVIDIA; la model card upstream tambien menciona Apache 2.0 para la conversión, lo que debe verificarse antes de uso comercial.
- Los autores originales (NVIDIA, FluidInference) no respaldan ni avalan esta réplica.
- No incluye benchmarks ni métricas de WER publicadas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/avanevis/parakeet-tdt-0.6b-v3-coreml
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión Core ML upstream (FluidInference): https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- Commit replicado: https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml/tree/7dd20fe6b1797d35f5e3307e8b1732d9a178edfe
- App AvaNevis: https://avanevis.com
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio FluidAudio (instrucciones de uso): no disponible como URL directa en la información proporcionada
