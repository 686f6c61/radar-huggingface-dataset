# BrnCorp/wwt-parakeet-v2-en-npu-mediatek

## Resumen

wwt-parakeet-v2-en-npu-mediatek es un paquete de reconocimiento automatico del habla (ASR) en ingles, empaquetado por BrnCorp.ie para su aplicacion Android "What was that?", orientada a transcripcion offline de llamadas y reuniones. El modelo no es un entrenamiento nuevo: es una conversion del modelo base nvidia/parakeet-tdt-0.6b-v2 (arquitectura FastConformer-TDT de NVIDIA, aproximadamente 0.6 mil millones de parametros) a formato LiteRT para ejecucion en la NPU de MediaTek, con compilacion en el propio telefono en el primer uso.

El paquete se distribuye como un ZIP de 1,28 GB que la aplicacion descarga y verifica mediante sha256. Su relevancia radica en que demuestra la viabilidad de ejecutar un modelo ASR de calidad competitiva completamente en local sobre hardware movil, sin enviar audio a la nube, con un rendimiento medido de 26-30 veces tiempo real y un WER del 6,8 % en FLEURS ingles (20 clips) en condiciones limpias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (heredada de nvidia/parakeet-tdt-0.6b-v2) |
| Parametros totales | ~0,6 mil millones (0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 e int8 (almacenamiento de pesos) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | LiteRT (paquete .zip con artefactos compilados; base en sherpa-onnx) |

## Arquitectura y entrenamiento

El modelo deriva directamente de nvidia/parakeet-tdt-0.6b-v2, un modelo ASR basado en FastConformer con decodificacion TDT (Token-and-Duration Transducer). La conversion realizada por BrnCorp.ie no implica reentrenamiento: los pesos son los del modelo base, almacenados en fp16 o int8, y reempaquetados para inferencia on-device mediante LiteRT y sherpa-onnx. La compilacion para la NPU de MediaTek se realiza en el dispositivo durante el primer uso.

El modelo base fue entrenado por NVIDIA sobre datos en ingles; la model card advierte que la salida puede aparecer en minusculas y sin puntuacion en aquellos casos en que el modelo base fue entrenado con texto normalizado. No se proporcionan detalles sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles en esta ficha.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Transcripcion offline en el dispositivo, sin conexion a red ni envio de datos a servidores.
- Ejecucion acelerada en NPU de MediaTek (Dimensity 9300, 9400 y 9500) mediante LiteRT.
- Rendimiento medido de 26-30 veces tiempo real en hardware compatible.
- Salida en texto normalizado (posiblemente en minusculas y sin puntuacion).
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling, agentes ni procesamiento multimodal mas alla del audio.

## Casos de uso

- Transcripcion de llamadas telefonicas offline: la aplicacion "What was that?" usa el modelo para convertir grabaciones de llamadas en texto sin salir del dispositivo, lo que es adecuado por la privacidad del contenido y por el rendimiento de 26-30x tiempo real.
- Actas de reuniones en el movil: el modelo permite transcribir reuniones grabadas con el telefono en ingles directamente en el dispositivo, eliminando la dependencia de servicios en la nube y los costes asociados.
- Notas de voz personales: transcripcion de grabaciones de voz para convertirlas en texto buscable, aprovechando la ejecucion local y la ausencia de cuota de uso.
- Accesibilidad para personas con dificultades auditivas: subtitulado diferido de audio grabado en ingles en el propio telefono, sin necesidad de conectividad.
- Integracion en aplicaciones Android de terceros: el paquete LiteRT puede integrarse en apps que necesiten ASR embebido en dispositivos MediaTek de gama alta con 12 GB de RAM o mas.
- Procesamiento por lotes en movilidad: transcripcion de archivos de audio almacenados en el dispositivo (entrevistas, clases, podcasts) en entornos sin cobertura.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| FLEURS en (20 clips) | 6,8 % WER | Audio limpio |
| FLEURS en (20 clips) | 7,3 % WER | Banda telefonica |
| Velocidad | 26-30x tiempo real | NPU MediaTek Dimensity 9300/9400/9500 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo base tiene ~0,6B parametros; en fp16 ocupa aproximadamente 1,2 GB y en int8 unos 0,6 GB. El paquete ZIP distribuido pesa 1,28 GB.
- Hardware objetivo: NPU de MediaTek en SoC Dimensity 9300, 9400 y 9500, con 12 GB de RAM o mas en el dispositivo.
- No esta disenado para GPU de escritorio ni para consumer GPU convencionales; el formato LiteRT y la compilacion para NPU de MediaTek son especificos de Android.
- Despliegue: mediante LiteRT y sherpa-onnx en Android; la compilacion para la NPU se realiza en el telefono en el primer uso.
- Latencia y throughput: 26-30 veces tiempo real segun la medicion del autor en FLEURS en.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| wwt-parakeet-v2-en-npu-mediatek | ~0,6B | en | LiteRT (NPU MediaTek) | CC-BY-4.0 | Conversion del base para Android |
| nvidia/parakeet-tdt-0.6b-v2 | ~0,6B | en | safetensors (NeMo) | CC-BY-4.0 | Modelo base original de NVIDIA |
| Whisper large-v3 (OpenAI) | ~1,55B | Multilingue | safetensors, GGUF | MIT | Mayor tamano y cobertura multilingue |

La comparativa con otros modelos ASR on-device para NPU de MediaTek no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- La salida puede aparecer en minusculas y sin puntuacion, lo que puede requerir postprocesado en produccion.
- Restringido a hardware MediaTek Dimensity 9300/9400/9500 con 12 GB de RAM o mas; no funciona en otros dispositivos.
- La compilacion para la NPU ocurre en el primer uso, lo que introduce una latencia inicial y requiere espacio de almacenamiento adicional.
- Al ser una conversion sin reentrenamiento, hereda los sesgos y errores del modelo base nvidia/parakeet-tdt-0.6b-v2.
- Riesgo de alucinacion en audio con ruido, acentos no representados en el entrenamiento o solapamiento de voces; no se documentan metricas en esas condiciones.
- La licencia CC-BY-4.0 exige atribucion a los autores del modelo base (NVIDIA) y al conversor (BrnCorp.ie) en usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion o mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/BrnCorp/wwt-parakeet-v2-en-npu-mediatek
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Aplicacion "What was that?" de BrnCorp.ie: no disponible (no se proporciona URL en la informacion).
