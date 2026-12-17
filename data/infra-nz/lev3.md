# infra-nz/lev3

## Resumen

`infra-nz/lev3` es un repositorio de exportaciones ONNX verificadas de los checkpoints Parakeet-TDT de NVIDIA, orientadas a reconocimiento automatico del habla (ASR) en ingles. El autor, `infra-nz`, no entrena modelos propios: empaqueta conversiones a ONNX de los modelos oficiales de NVIDIA bajo licencia CC-BY-4.0, con verificacion de integridad cliente-side mediante tamanos en bytes fijados y hashes SHA-256. El repositorio ocupa aproximadamente 1,0 GB e incluye cuatro variantes: dos del checkpoint de 110M (INT8 para CPU y FP16 para CUDA), una variante INT4 MatMulNBits del mismo 110M, y una variante INT4 MatMulNBits del checkpoint de 0,6B (parakeet-tdt-0.6b-v2).

La relevancia de este paquete es practica: facilita el despliegue de ASR de NVIDIA en entornos donde no se quiere depender de la descarga directa desde los repositorios originales, ofreciendo formatos ya optimizados para CPU (INT8), GPU CUDA (FP16) y cuantizacion agresiva de 4 bits (INT4 MatMulNBits). Parakeet-TDT emplea una arquitectura TDT (Token-and-Duration Transducer), una variante de transducer que predice conjuntamente tokens y duraciones, lo que reduce el coste computacional frente a transducers clasicos y CTC en tareas de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet-TDT (Token-and-Duration Transducer) |
| Parametros totales | 110M (variantes 110m) y 0,6B (variante 0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CPU), FP16 (CUDA), FP16 + INT4 MatMulNBits |
| Idiomas soportados | no disponible (los checkpoints originales de NVIDIA Parakeet-TDT estan orientados a ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo subyacente es Parakeet-TDT de NVIDIA, un sistema de reconocimiento automatico del habla basado en arquitectura TDT (Token-and-Duration Transducer). En lugar de un decoder CTC o un transducer RNN-T clasico, TDT predice simultaneamente el token emitido y su duracion, lo que permite saltar multiples frames de audio en una sola prediccion y reduce el numero de pasos de decodificacion. Los checkpoints originales fueron entrenados por NVIDIA y publicados bajo CC-BY-4.0; este repositorio no aporta informacion sobre el corpus de entrenamiento, el numero de tokens de audio procesados ni si hubo etapas de ajuste fino o RLHF.

Las exportaciones incluidas aplican distintas estrategias de optimizacion: la variante INT8 para CPU reduce el peso en memoria y acelera la inferencia en procesadores sin GPU; la variante FP16 CUDA esta pensada para ejecucion en GPU con precision media; las variantes INT4 MatMulNBits combinan pesos FP16 con multiplicaciones de matrices cuantizadas a 4 bits, reduciendo aun mas el footprint para entornos con memoria limitada. El autor indica que cada fichero se verifica contra tamanos en bytes y hashes SHA-256 fijados, lo que permite comprobar la integridad de la descarga en el cliente.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles, segun los checkpoints originales de NVIDIA Parakeet-TDT.
- Decodificacion TDT con prediccion conjunta de token y duracion, adecuada para audio de distinta longitud.
- Ejecucion en CPU mediante la exportacion INT8 y en GPU CUDA mediante la exportacion FP16.
- Ejecucion con cuantizacion INT4 MatMulNBits para entornos con restricciones de memoria.
- Verificacion de integridad de ficheros mediante SHA-256 y tamanos en bytes fijados.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas: el checkpoint de 0,6B en ONNX FP16 puede ejecutarse en GPU para transcribir audio de forma local, sin enviar datos a servicios en la nube, aprovechando la decodificacion TDT para mantener latencia baja en audios largos.
- Subtitulado y transcripcion de contenido audiovisual: la variante 110M INT8 para CPU permite procesar ficheros de audio en servidores sin GPU, integrandose en pipelines de postproduccion para generar subtitulos en ingles.
- Asistentes de voz en aplicaciones de escritorio: la exportacion INT4 MatMulNBits del modelo de 0,6B reduce el consumo de memoria, lo que facilita empaquetar el modelo en aplicaciones de escritorio o portatiles con GPU de gama media.
- Procesamiento por lotes en entornos sin GPU: la variante 110M INT8 esta pensada para inferencia en CPU, adecuada para trabajos batch de transcripcion de archivos de audio en servidores convencionales.
- Integracion en pipelines ONNX Runtime: al distribuirse como ONNX, el modelo puede cargarse directamente en ONNX Runtime (CPU, CUDA o con soporte de MatMulNBits) sin convertir pesos desde PyTorch.
- Despliegue reproducible con verificacion de integridad: los hashes SHA-256 y tamanos fijados permiten a un equipo de infraestructura validar que los ficheros descargados coinciden con los esperados antes de desplegarlos en produccion.
- Prototipado de funcionalidades de voz en aplicaciones web o moviles: el modelo de 110M en INT8 es lo bastante pequeno para servir como base de pruebas de transcripcion en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano de checkpoint, el modelo de 110M en FP16 ocuparia del orden de 220 MB en pesos, y el de 0,6B en FP16 del orden de 1,2 GB; las variantes INT8 e INT4 reducen aun mas el footprint, pero el autor no publica cifras exactas.
- GPU recomendadas: no disponible. La variante FP16 CUDA esta pensada para ejecucion en GPU NVIDIA; la variante INT4 MatMulNBits tambien esta orientada a aceleracion con GPU, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible de forma explicita; por tamano de pesos, el checkpoint de 110M y el de 0,6B en cuantizacion INT4 son compatibles con GPUs consumer de gama media, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA y MatMulNBits para las variantes INT4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| infra-nz/lev3 (exportaciones Parakeet-TDT) | 110M y 0,6B | no disponible | no disponible | CC-BY-4.0 | ONNX en Hugging Face |
| nvidia/parakeet-tdt_ctc-110m | 110M | no disponible | no disponible | CC-BY-4.0 | Checkpoint original de NVIDIA |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6B | no disponible | no disponible | CC-BY-4.0 | Checkpoint original de NVIDIA |

Las alternativas directas son los checkpoints originales de NVIDIA, de los que este repositorio es una exportacion derivada. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros sistemas ASR como Whisper o modelos CTC.

## Limitaciones y advertencias

- El repositorio no entrena modelos propios: cualquier limitacion del checkpoint original de NVIDIA se hereda en las exportaciones ONNX.
- No se documentan los idiomas soportados en la ficha; los checkpoints Parakeet-TDT de NVIDIA estan orientados a ingles, por lo que no debe asumirse soporte multilingue.
- La licencia CC-BY-4.0 exige atribucion a NVIDIA Corporation como autor original de los modelos; el uso comercial esta permitido siempre que se cumpla la atribucion.
- No se publican datos de benchmarks ni de latencia, por lo que no es posible validar el rendimiento real de las exportaciones frente a los checkpoints originales.
- Las variantes INT4 MatMulNBits pueden introducir perdida de precision en la transcripcion frente a FP16; no se documenta el impacto medido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso ni de incidencias conocidas.
- La verificacion de integridad se realiza en el cliente; el usuario debe implementar la comprobacion de hashes y tamanos para beneficiarse de esa garantia.
- No se especifican requisitos de hardware concretos ni el formato de entrada de audio esperado por las exportaciones ONNX.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/infra-nz/lev3
- Checkpoint original parakeet-tdt_ctc-110m: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Checkpoint original parakeet-tdt-0.6b-v2: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
