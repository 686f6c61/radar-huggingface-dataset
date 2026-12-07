# gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 es una cuantizacion mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario gastonmorixe. El paquete combina pesos de 4 bits (grupo 32) para los expertos enrutados y de 8 bits (grupo 64) para atencion, router, experto compartido, embeddings y lm_head, con los tensores en coma flotante convertidos de BF16 a FP16 para aprovechar el hardware de los Apple Silicon M1 y M2. Ademas conserva la torre de vision de 333 tensores, una tabla de n-gramas de 20B parametros que se transmite desde el SSD y una cabeza MTP nativa de una capa.

El modelo esta pensado para decodificacion especulativa mediante multi-token prediction (MTP) sobre el runtime MTPLX, un fork comunitario de MTPLX orientado a macOS y Apple Silicon. Su proposito es acelerar la inferencia en Macs sin GPUs dedicadas, empleando un modelo borrador ligero que propone varios tokens por paso y un modelo verificador que los valida en paralelo. La relevancia actual reside en que demuestra que la decodificacion especulativa es viable en hardware de consumo Apple, con incrementos medidos de entre 1,16x y 1,85x en velocidad de decodificacion segun la profundidad MTP y la configuracion.

El paquete se distribuye bajo licencia Apache 2.0, tiene un tamano de repositorio de 37,4 GB y, segun los safetensors, 7.472.230.803 parametros totales. Es un modelo multimodal image-text-to-text con arquitectura MoE, aunque el autor lo marca explicitamente como preview y advierte de problemas abiertos de calidad numerica y de igualdad de salida frente a la decodificacion autoregresiva plana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP de 1 capa |
| Parametros totales | 7.472.230.803 (segun safetensors; el nombre del modelo indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere 3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4 bits grupo 32 (expertos enrutados, tabla de n-gramas) y 8 bits grupo 64 (atencion, router, experto compartido, embed, lm_head); tensores flotantes en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (mtp.safetensors, ngram-table.safetensors, model-vision.safetensors, entre otros) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE). Esta publicacion no reentrena el modelo: aplica una cuantizacion mixta sobre los pesos originales y anade una cabeza MTP nativa de una capa (0,58 GB) que actua como modelo borrador para decodificacion especulativa. Los expertos enrutados se cuantizan a 4 bits con grupo 32, mientras que las capas mas sensibles (atencion, router, experto compartido, embeddings y lm_head) se mantienen a 8 bits con grupo 64. Los tensores en coma flotante se convierten de BF16 a FP16 para adaptarse a los Macs M1 y M2. La torre de vision conserva sus 333 tensores y la tabla de n-gramas de 20B parametros se transmite desde el SSD en lugar de residir en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que la model card solo describe el proceso de cuantizacion y el runtime. La innovacion tecnica destacable es el uso de MTP con profundidades configurables (1, 2 y 3) y una politica adaptativa de coste, junto con rutas rapidas del servidor como la cabeza borrador FR-Spec y capture-commit. El autor documenta que la salida codiciosa con MTP no es identica token a token a la de `--no-mtp`, debido a diferencias de redondeo en float16 que se originan en las matmuls densas de hiper-conexion de la capa 0.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Razonamiento con modo thinking: el autor verifico que una peticion razono 679 tokens y luego respondio y se detuvo sola con un limite de 4.096 tokens.
- Generacion de codigo: las pruebas de velocidad y calidad se realizaron con prompts de programacion.
- Vision: la torre de vision esta conectada; una imagen PNG roja solida de 64x64 se describio como "Red".
- Tool calling / function calling: se emitio una llamada `get_weather` y se uso el resultado con rol `tool` en la respuesta.
- Decodificacion especulativa con MTP a profundidades 1, 2 y 3, y politica adaptativa.
- Capacidades multilingues: no disponibles.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede generar codigo en un Mac M1 Ultra a 80,3 tok/s con MTP profundidad 2, lo que lo hace util para autocompletado y generacion de funciones en el editor sin depender de la nube.
- Prototipado de agentes con tool calling: la verificacion de `get_weather` demuestra que puede emitir llamadas a funciones y consumir sus resultados, adecuado para asistentes que consultan APIs externas.
- Razonamiento con modo thinking para tareas de programacion: con un limite de 2.000 tokens o mas, el modelo razona antes de responder, util para depuracion y explicacion de errores.
- Descripcion de imagenes en local: la torre de vision permite tareas image-text-to-text en hardware Apple, aunque la calidad de imagen no esta verificada.
- Evaluacion de decodificacion especulativa: sirve como banco de pruebas para investigadores que estudian MTP, aceptacion por posicion y politicas adaptativas en Apple Silicon.
- Despliegue en estaciones de trabajo macOS sin GPU dedicada: con 22,9 GiB de pesos residentes y la tabla de n-gramas transmitida desde SSD, cabe en Macs con 64 GB de memoria unificada.
- Experimentacion con cuantizacion mixta: util para estudiar el impacto de 4 bits frente a 8 bits en calidad y velocidad sobre un MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad y de calidad numerica:

| Medicion | Resultado |
|---|---|
| Velocidad AR (`--no-mtp`), M1 Ultra 64 GB, perfil sustained | 43,5 tok/s |
| Velocidad MTP profundidad 2 | 80,3 y 71,3 tok/s (79,8 y 82,1 con context copy) |
| Velocidad MTP profundidad 3 | 75,3 y 64,8 tok/s (76,1 y 74,8 con context copy) |
| Sweep MTP, AR | 39,03 tok/s (1,00x) |
| Sweep MTP, profundidad 1 | 45,30 tok/s (1,16x) |
| Sweep MTP, profundidad 2 | 49,61 tok/s (1,27x) |
| Sweep MTP, profundidad 3 | 42,34 tok/s (1,08x) |
| Servidor, profundidad 2 | 66,05 tok/s, aceptacion [0,85, 0,44] |
| Servidor, politica adaptativa | 61,44 tok/s, aceptacion [0,84, 0,48, 0,13] |
| Servidor, profundidad 3 | 57,50 tok/s, aceptacion [0,79, 0,40, 0,10] |
| forge verify, AR | 42,66 tok/s |
| forge verify, profundidad 3 | 61,86 tok/s, aceptacion [0,865, 0,478, 0,116] |
| Puerta de calidad FP16 frente a BF16 | Concordancia argmax 93,75 % (umbral 90 %, pasa); solapamiento top-20 86,56 % (umbral 90 %, falla); diferencia media de logits 0,243, maxima 4,93 |
| KL frente a referencia float32 (24 prompts) | 0,0058 (FP16) frente a 0,0104 (BF16) |

## Requisitos de hardware

- Memoria: 22,9 GiB de pesos residentes; descarga total de 37,44 GB (34,87 GiB); la tabla de n-gramas de 12,80 GB se transmite desde el SSD.
- Hardware medido: Apple M1 Ultra con 64 GB de memoria unificada.
- Etiquetas del modelo: M1, M2, Apple Silicon, macOS.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que depende del runtime MTPLX para Apple Silicon.
- Cabe en consumer GPU: no aplica; esta orientado a Macs con memoria unificada.
- Despliegue: runtime MTPLX, concretamente el fork comunitario gastonmorixe/MTPLX en la etiqueta `qwen4-moe-preview-3` (mtplx 2.13.3.1); la version de PyPI 2.13.3 no puede cargarlo.
- Latencia y throughput: 43,5 tok/s en AR y hasta 80,3 tok/s con MTP profundidad 2 en M1 Ultra, perfil sustained.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16 | 7.472.230.803 (segun safetensors) | no disponible | Apache 2.0 | Hugging Face, runtime MTPLX fork | Preview con problemas abiertos de calidad |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | Hugging Face | Modelo original sin cuantizar |
| MTPLX (runtime) | no aplica | no aplica | no disponible | GitHub y PyPI | Runtime de decodificacion especulativa |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Paquete en preview: el autor advierte de que se lean los problemas abiertos antes de usarlo.
- La puerta de calidad FP16 frente al padre BF16 fallo en solapamiento top-20 (86,56 % frente al umbral del 90 %).
- La salida codiciosa con MTP no es identica token a token a `--no-mtp`; se recomienda `--no-mtp` si se requiere igualdad con la decodificacion plana.
- El perfil `turbo` no se ha medido en este paquete; todas las cifras de velocidad son del perfil `sustained`.
- El modo thinking necesita limites de 2.000 tokens o mas para tareas cortas de codigo; con 256 tokens cada peticion fue solo razonamiento y no dio respuesta.
- La verificacion de vision solo comprobo que la torre esta conectada, no la calidad de imagen.
- Requiere un fork comunitario del runtime; la version de PyPI no es compatible.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado preview y los fallos de calidad desaconsejan produccion sin validacion previa.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/gastonmorixe/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del runtime: https://github.com/gastonmorixe/MTPLX
- MTPLX original: https://github.com/youssofal/mtplx
- Guia de serving: https://github.com/gastonmorixe/MTPLX/blob/feat/qwen4-moe/docs/qwen4-35b-a3b-serving.md
