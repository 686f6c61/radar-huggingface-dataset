# foudryx/Qwen4-35B-A3B-Pulse-16GB

## Resumen

Qwen4-35B-A3B-Pulse-16GB es un checkpoint cuantizado y empaquetado del modelo multimodal MoE Qwen/Qwen4-35B-A3B, distribuido por el usuario foudryx bajo el identificador `foudryx/Qwen4-35B-A3B-Pulse-16GB`. Su proposito es ejecutar un modelo de 35.000 millones de parametros con arquitectura MoE (unos 3.000 millones activos por token, segun la nomenclatura A3B) integramente en una unica GPU de consumo con 16 GB de VRAM, sin descarga de capas a CPU (no CPU layer offloading) y sin requerir pesos base de 70 GB. El repositorio se declara autocontenido, con 27,68 GB (25,78 GiB) de pesos y artefactos.

El checkpoint va acompanado de un runtime propio, `pulse-runtime` (version v2.44.0), que gestiona la cuantizacion, la tabla de embeddings externa, las sesiones KV persistentes en formato `.l24kv` y la decodificacion especulativa nativa (MTP / SAM+MTP con K=3). Segun la model card, las cifras se midieron en una unica NVIDIA RTX 4060 Ti de 16 GB, con un backbone empaquetado de 14,254 GiB, picos de VRAM de 15,04-15,09 GiB y un throughput de decodificacion de 63-105 tok/s.

Es relevante ahora porque propone un punto de equilibrio poco habitual en 2026: un modelo de 35B con capacidades multimodales (imagen y video) y contexto largo verificado de 150.016 tokens (hasta 1M en un checkpoint hermano de 14,50 GiB) ejecutandose en hardware de consumo, con sesiones neurales persistentes y serializadas en formato no-pickle con firmas post-cuanticas. La etiqueta `post-quantum` y los guardas de seguridad en runtime (anti-sycophancy, aislamiento Split-KV frente a inyeccion de prompt) son los elementos diferenciales frente a cuantizaciones GGUF convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (nomenclatura del modelo base) |
| Parametros activos | 3.000 millones por token (segun nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 150.016 tokens verificados en este checkpoint; hasta 1M medidos en el checkpoint hermano de 14,50 GiB |
| Tipos de cuantizacion | Cuantizacion propietaria del runtime `pulse-runtime` (no se detalla el esquema de cuantizacion); tablas PLE externas en formato `.pulse_hple` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Backbone empaquetado de 14,254 GiB para `pulse-runtime`; tablas PLE `.pulse_hple`; sesiones en `.l24kv` (PLSAFE01: safetensors + JSON + blob binario, sin pickle). Tamano total del repositorio: 27,68 GB (25,78 GiB) |
| Encoder de vision | 451,04 MiB, residente en RAM del sistema, carga transitoria en GPU (0,00 MiB persistentes) |
| Runtime y libreria | `pulse-runtime` v2.44.0 |
| Modo de decodificacion especulativa | MTP y SAM+MTP con K=3; opcion `--draft-mode t1` para ejecucion greedy T=1 estricta |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen/Qwen4-35B-A3B, una arquitectura Mixture-of-Experts multimodal con pipeline `image-text-to-text`. La model card no documenta la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron fases de RLHF, DPO o similares. Tampoco detalla el esquema exacto de cuantizacion empleado, mas alla de indicar que el backbone se empaqueta en 14,254 GiB y que la tabla de embeddings externa (PLE, `qwen4_ple_v2.pulse_hple`, 9,835 GiB) puede precargarse en RAM (`--ple-io ram`) o transmitirse directamente desde NVMe (`--ple-io direct`, con 0,00 MiB de crecimiento de RAM del sistema en 50.000 lecturas).

Las innovaciones tecnicas declaradas se concentran en el runtime: decodificacion especulativa nativa MTP/SAM+MTP con K=3, encoder de vision de 451,04 MiB que se carga de forma transitoria por peticion `/v1/vision` y libera la VRAM al terminar, KV cache neural paginada (formato `.l24kv`, 293 paginas en la prueba de 150.016 tokens, archivo de 725,58 MiB, 4,52 s de guardado y 5,80 s de recarga) y serializacion segura `PLSAFE01` sin pickle, con doble verificacion de firma post-cuantica en C nativo (133,79 us por verificacion, 0/250 falsos aceptados en 5 clases de ataque). Tambien incorpora guardas sin reentrenamiento: anti-sycophancy (0/12 a 12/12), grounding visual contrafactual (+4,79 de margen en logits), grounding de contexto (+8,34 de margen en logits) y aislamiento fisico Split-KV frente a inyeccion de prompt (0,0000 de deriva en logits en 8 ataques). No se especifica si la atencion es estandar o de algun tipo lineal; la model card no detalla el mecanismo de atencion del modelo base.

## Capacidades

- Generacion de texto conversacional multimodal (`image-text-to-text`).
- Razonamiento y matematicas: evaluado en GSM8K y MMLU-Pro con resultados detallados en la seccion de benchmarks.
- Generacion de codigo: evaluado en HumanEval con tasa de acierto de 31/32 en el tramo [0:32].
- Procesamiento de imagen: tareas de vision en vivo, con grounding visual contrafactual (+4,79 de margen en logits, 12/12 aciertos).
- Procesamiento de video: soporte de multiples fotogramas (prueba T=4 de movimiento en video, resultado OK).
- Contexto largo neural: sesiones KV paginadas persistentes en `.l24kv` de hasta 150.016 tokens verificados en este checkpoint y hasta 1M en el hermano de 14,50 GiB.
- Decodificacion especulativa nativa con MTP / SAM+MTP K=3 para acelerar la generacion.
- Guardas de seguridad en runtime: anti-sycophancy, grounding de contexto y aislamiento Split-KV frente a inyeccion de prompt.
- Sesiones firmadas con criptografia post-cuantica y restringidas a `--session-dir` sobre HTTP.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente multimodal en estacion local de desarrollo: con 16 GB de VRAM y un encoder de vision de 451,04 MiB que no deja VRAM persistente, el modelo puede analizar capturas de pantalla o imagenes de documentacion y responder en la misma sesion sin competir por memoria con el backbone.
- Analisis de video de corta duracion en entorno local: el soporte de multiples fotogramas (evaluado con T=4) permite resumir clips o detectar movimiento en flujos de trabajo donde no se puede enviar video a la nube.
- Procesamiento de documentos extensos con sesiones persistentes: las sesiones `.l24kv` de hasta 150.016 tokens verificados (con 725,58 MiB de archivo KV y 4,52 s de guardado) permiten reanudar el analisis de un corpus largo sin re-prefijar los tokens en cada consulta, algo adecuado para revision de contratos, expedientes o bases de codigo.
- Generacion de codigo asistida en cliente: el rendimiento de 104,95 tok/s con decodificacion especulativa en HumanEval [0:32] y 31/32 de acierto lo hace viable para autocompletado y generacion de funciones en un portatil o torre con RTX 4060 Ti de 16 GB.
- Resolucion de problemas matematicos y razonamiento de opcion multiple: GSM8K [816:832] con 15/16 y MMLU-Pro con 39/50 (86,67% parseado) permiten usarlo como motor de evaluacion academica o de razonamiento estructurado en local.
- Servicio de inferencia con requisitos de seguridad: la serializacion no-pickle `PLSAFE01`, la firma post-cuantica (133,79 us por verificacion) y el aislamiento Split-KV frente a inyeccion de prompt encajan en despliegues donde las sesiones atraviesan fronteras de confianza o deben auditarse.
- Evaluacion comparativa de cuantizaciones en investigacion: el checkpoint publica curvas de perplejidad (WikiText-2 y WT103) y negativos de control (como la inversion de PLE con perplejidad 312,27), lo que lo convierte en una referencia reproducible para estudiar el impacto de la cuantizacion de un MoE de 35B en 16 GB.

## Benchmarks y rendimiento

Todos los datos proceden de la model card y se midieron en una unica NVIDIA GeForce RTX 4060 Ti de 16 GB, sin descarga de capas a CPU y sin NaN. Salvo donde se indique, corresponden al checkpoint publicado de 14,254 GiB.

| Categoria | Benchmark y tamano de muestra | Resultado medido | Throughput / huella | Control o verificacion |
|---|---|---|---|---|
| Ajuste de VRAM | Backbone empaquetado / listo / pico | 14,254 / 14,89 / 15,04-15,09 GiB | 15,29 GiB de reserva maxima (rolling + vision) | 0 NaN, liberacion limpia de GPU |
| Perplejidad (16x512 / 8x512) | WikiText-2 (N=8.176 tok) / WT103 (N=4.088 tok) | 10,1816 / 8,6872 | 486,5 / 488,0 tok/s | Misma porcion que la comparativa de la variante 12GB |
| Perplejidad (porcion de release) | WikiText-2 (N=4.096 tok, 2x2048) / WT103 (N=4.096 tok) | 7,6559 / 8,6018 | 0 NaN | Negativo con PLE invertida (WT2): 312,27 |
| Codigo | HumanEval [0:32] (N=32) | 31/32 Base (96,88%) / 30/32 HE+ (93,75%) | 104,95 tok/s | Canonico 100%, stub vacio 0% |
| Matematicas | GSM8K [0:32] (N=32) | 28/32 (87,50%) | 65,03 tok/s | Coincidencia exacta estricta |
| Matematicas | GSM8K [816:832] (N=16) | 15/16 (93,75%) | - | Negativo con politica corrupta: 1/16 |
| Razonamiento | MMLU-Pro [0:50] (N=50) | 39/50 (78,00% bruto, 86,67% parseado sobre N=45) | 62,91 tok/s | Opcion multiple estricta de 10 opciones |
| Vision y video | Imagen en vivo (N=3) + contrafactual (N=12) + video (T=4) | 3/3 positivos (0 falso positivo), 12/12 contrafactual (+4,79 de margen), video OK | 0,00 MiB de VRAM persistente (451 MiB en RAM) | Contrafactual ciego: 0/12 |
| VRAM, guardas y contexto | Ver detalle en la model card | Detalle truncado en la informacion disponible | - | - |

No se proporcionan resultados de MMLU clasico, datos de idiomas ni comparativas con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- GPU: NVIDIA CUDA de 16 GB (sm_75 a sm_120). Los valores se midieron en una RTX 4060 Ti de 16 GB. No se admite oficialmente AMD ROCm ni Apple Silicon en la version v2.44.0.
- VRAM: 14,254 GiB de backbone empaquetado, 14,89 GiB en estado preparado y picos de 15,04-15,09 GiB en codigo y en la auditoria de 150K tokens; 15,29 GiB de reserva maxima con vision en vivo y HMLM rodante de 11.264 tokens.
- RAM del sistema: 24-32 GB en modo `--ple-io ram`, que precarga la tabla PLE de 9,835 GiB y sostiene 63-105 tok/s incluso desde disco duro; 16 GB en modo `--ple-io direct`, con transmision directa desde SSD NVMe y 0,00 MiB de crecimiento de RAM en 50.000 lecturas.
- Disco: 27,68 GB (25,78 GiB). En modo `--ple-io direct` se recomienda SSD NVMe y se desaconseja disco duro mecanico.
- GPUs de 12 GB: usar el checkpoint hermano `Qwen4-35B-A3B-Pulse-12GB`.
- GPUs de 24 GB o mas: usar `Qwen4-35B-A3B-Pulse-24GB-Pro`.
- Despliegue: el unico runtime documentado es `pulse-runtime` (libreria `pulse-runtime` en Hugging Face). La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 63-105 tok/s de decodificacion con decodificacion especulativa; 104,95 tok/s en HumanEval [0:32], 65,03 tok/s en GSM8K y 62,91 tok/s en MMLU-Pro; 486,5-488,0 tok/s en las mediciones de perplejidad. Guardado y recarga de sesiones `.l24kv` de 150.016 tokens en 4,52 s y 5,80 s respectivamente.
- Consumer GPU: si cabe en GPUs de 16 GB como la RTX 4060 Ti; la model card no confirma otros modelos concretos de 16 GB (4060 Ti es el unico auditado).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| foudryx/Qwen4-35B-A3B-Pulse-16GB | 35B / 3B (nomenclatura A3B) | 150K verificado en este checkpoint; hasta 1M en hermano | HumanEval 31/32, GSM8K 28/32, MMLU-Pro 39/50; 63-105 tok/s en RTX 4060 Ti 16 GB | Apache-2.0 | 27,68 GB, runtime `pulse-runtime` |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B / 3B | no disponible | no disponible | especificada como Apache-2.0 por herencia del derivado (no verificada en la model card) | pesos completos; tamano no indicado |
| Qwen4-35B-A3B-Pulse-12GB (hermano) | 35B / 3B | no disponible | no disponible (comparativa de perplejidad mencionada con el tramo 12GB) | no disponible | no disponible |
| Qwen4-35B-A3B-Pulse-24GB-Pro (hermano) | 35B / 3B | no disponible | no disponible | no disponible | no disponible |

La model card solo referencia los dos checkpoints hermanos de la misma familia y el modelo base; no se aportan datos de modelos comparables de otros desarrolladores (por ejemplo, de la categoria MoE de 30-40B con 3B activos) en la informacion disponible.

## Limitaciones y advertencias

- La model card advierte de que los kernels BF16 en modo batch `T=4` frente a `T=1` pueden romper de forma distinta empates cercanos en los dos logits mas altos; para ejecucion greedy estricta de un solo token hay que usar `--draft-mode t1`. Esto implica posible no determinismo en modo con decodificacion especulativa.
- Sin soporte para AMD ROCm ni Apple Silicon en la version v2.44.0; solo NVIDIA CUDA sm_75-sm_120.
- El modo `--ple-io direct` exige SSD NVMe y no se recomienda en disco duro mecanico; en `--ple-io ram` se necesita precargar 9,835 GiB en RAM y disponer de 24-32 GB del sistema.
- Las sesiones `.l24kv` estan restringidas a `--session-dir` sobre HTTP; cualquier despliegue debe respetar esa restriccion para no exponer ficheros fuera del directorio configurado.
- El documento de la model card esta truncado en la seccion de benchmarks (el detalle de la fila de contexto largo y guardas no esta completo), por lo que no se pueden verificar disponibles todas las cifras anunciadas en la introduccion.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del checkpoint. La metrica MMLU-Pro parseada se calcula sobre N=45 de N=50, lo que indica que 5 respuestas no cumplieron el formato estricto de opcion multiple.
- La licencia apache-2.0 corresponde al derivado publicado; las obligaciones reales dependen tambien de la licencia de Qwen/Qwen4-35B-A3B, que no se ha verificado en esta ficha.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo de razonamiento con etiquetas think, por lo que no deben asumirse en produccion.
- El numero de descargas y likes del repositorio es 0 en la fecha de consulta, y la creada y actualizacion son del mismo dia (2026-12-27); no hay evidencia de validacion por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/foudryx/Qwen4-35B-A3B-Pulse-16GB
- Modelo base: Qwen/Qwen4-35B-A3B (referenciado en metadatos; enlace no proporcionado en la informacion disponible)
- Repositorios, papers, blogs o demos adicionales: no disponible en la informacion proporcionada.
