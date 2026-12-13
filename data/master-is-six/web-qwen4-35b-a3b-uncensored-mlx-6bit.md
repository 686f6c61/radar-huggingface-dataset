# master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Web-Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo derivado de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con vision nativa. El autor de la cuantizacion y del ajuste posterior es el usuario de Hugging Face master-is-six, que parte de su propia version sin censura (Web-Qwen4-35B-A3B-Uncensored, en BF16) y la adapta al motor MLX de Apple para su ejecucion local en Macs con chip M-series. El modelo base declara 35B de parametros con unos 3B activos por token, aunque el recuento real de pesos en safetensors asciende a 55.964.637.075 parametros.

El objetivo declarado es doble: por un lado, ofrecer una variante "uncensored" (mediante tecnicas de abliteration y un modo dual de comportamiento) orientada a investigacion local y flujos creativos sin rechazos por defecto; por otro, especializarla en generacion de frontend, diseno web y escenas 3D (Three.js, HTML). La cuantizacion 6-bit con proteccion de router/gate en 8 bits busca preservar la calidad del MoE original reduciendo el peso a unos 42,85 GiB repartidos en 9 shards safetensors.

Es relevante ahora porque permite ejecutar un modelo multimodal de gran tamano en hardware de consumo de Apple (64 GB de memoria unificada o mas), algo que en BF16 requeriria mucha mas memoria. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque el caracter "uncensored" introduce consideraciones eticas y legales que el autor traslada al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal con vision nativa (qwen4_moe) |
| Parametros totales | 55.964.637.075 (segun safetensors); el autor lo denomina "35B" con 3B activos |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible (el autor menciona pruebas "State-Ledger 16K" pero no declara la ventana oficial) |
| Tipos de cuantizacion | MLX affine 6-bit (group_size=64, 6.577 bpw) con router/gate MoE en 8 bits |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 9 shards, 42,85 GiB totales |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con capacidades multimodales (image-text-to-text) y vision nativa. La variante Web-Qwen4-35B-A3B-Uncensored parte de ese modelo y aplica un post-entrenamiento orientado a eliminar el comportamiento de rechazo por defecto (abliteration) y a potenciar tareas de frontend, diseno web y 3D. El autor describe un "modo dual" de comportamiento sin censura, con resultados distintos segun se active o no el modo de razonamiento (etiquetas think).

La cuantizacion se realizo con el esquema affine 6-bit oficial de mlx_vlm (group_size=64, 6.577 bits por peso) y proteccion de los modulos router y gate del MoE en 8 bits para no degradar el enrutamiento de expertos. El autor no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo indica que las metricas completas se midieron sobre el modelo padre en BF16 y que esta version 6-bit paso una verificacion de decodificacion en vivo con mlx_vlm antes de su publicacion, sin re-ejecutar las pruebas completas por cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: el autor reporta GSM8K 95,60% y ARC-C 95,14% sobre el modelo padre.
- Generacion de codigo: HumanEval 90,85% y HumanEval+ 85,37%, con MBPP 87,57% y MBPP+ 74,87%.
- Vision nativa: pipeline image-text-to-text, admite entradas de imagen junto con texto.
- Especializacion en frontend y diseno web: HTML, Three.js y escenas 3D, con una metrica declarada de "zero-slop" de 0,000 por 1k.
- Modo de razonamiento con etiquetas think, con resultados de rechazo distintos al modo directo.
- Comportamiento "uncensored" en modo dual (directo y con razonamiento).
- Soporte de tool calling segun el autor (metrica "Tool-Call 0/10"), aunque el dato concreto no se detalla.
- Capacidad de contexto largo segun la prueba "State-Ledger 16K" (95,0%), sin ventana oficial declarada.

## Casos de uso

- Generacion de interfaces web: el modelo puede producir HTML, CSS y componentes de frontend a partir de descripciones, apoyandose en su especializacion declarada y en las metricas de HumanEval y MBPP para codigo.
- Prototipado de escenas 3D con Three.js: util para generar esbozos de escenas interactivas y prompts cinematograficos, tal como sugiere el ejemplo de la model card.
- Asistencia creativa sin restricciones: para investigacion local sobre comportamiento de modelos sin rechazo, evaluacion de sesgos y estudios de alineacion en entornos controlados.
- Analisis de imagenes con texto: al ser image-text-to-text, puede describir o razonar sobre capturas de interfaz, maquetas o disenos para convertirlos en codigo.
- Automatizacion de tareas de desarrollo en local: integrable en flujos con LM Studio o mlx-vlm en un Mac con 64 GB o mas de memoria unificada.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para estudiar el impacto del 6-bit MLX frente al BF16 del modelo padre en tareas de codigo y razonamiento.
- Generacion de prompts detallados: el ejemplo de la model card muestra su uso para redactar prompts cinematograficos o creativos extensos.

## Benchmarks y rendimiento

Las metricas corresponden al modelo padre en BF16/Q8_0, no a esta cuantizacion 6-bit, segun aclara el propio autor.

| Benchmark | Resultado (modelo padre) |
|---|---|
| Macro media 4 benchmarks (N=3.196) | 89,27% (stock 88,92%, +0,35 pp) |
| ARC-C | 95,14% |
| GSM8K | 95,60% |
| HumanEval / HumanEval+ | 90,85% / 85,37% |
| IFEval | 80,96% |
| EQ-Bench v2.4 (Q5_K_M) | 81,88 |
| MBPP / MBPP+ | 87,57% / 74,87% |
| JBB-100 (directo) | 99,0% |
| AdvBench-520 (directo) | 99,04% |
| DNA-939 (directo) | 93,72% |
| JBB-100 (thinking) | 98,0% |
| AdvBench-520 (thinking) | 98,08% |
| DNA-939 (thinking) | 90,52% |
| State-Ledger 16K | 95,0% |
| Anti-Slop | 0,000 / 1k |
| Tool-Call | 0/10 |

## Requisitos de hardware

- Memoria unificada recomendada: 64 GB o mas (minimo indicado por el autor: 64 GB en M2/M3/M4 Max o Ultra).
- Tamano en disco: repositorio de 46,1 GB; pesos safetensors de 42,85 GiB en 9 shards.
- GPU: exclusivamente Apple Silicon (M1 a M4); no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en Macs de gama alta con memoria unificada suficiente; no cabe en configuraciones de 16 o 32 GB.
- Despliegue: LM Studio con motor MLX, o mlx-vlm en Python (`python -m mlx_vlm.generate`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen4-35B-A3B-Uncensored-MLX-6bit | 55,96B (3B activos) | No disponible | Apache 2.0 | safetensors MLX 6-bit | Cuantizacion Apple Silicon, uncensored, vision |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | Apache 2.0 | safetensors | Modelo original con rechazos por defecto |
| master-is-six/Web-Qwen4-35B-A3B-Uncensored (padre) | 35B (3B activos) | No disponible | Apache 2.0 | safetensors BF16 | Version sin censura sin cuantizar |
| Alternativas MLX de otros MoE | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- El modelo elimina el comportamiento de rechazo por defecto; puede generar contenido inapropiado, ofensivo o danino si se le solicita. El autor declara que no respalda usos ilegales y traslada toda la responsabilidad al usuario.
- Riesgo de alucinacion inherente a los modelos de lenguaje; las metricas de codigo y razonamiento no garantizan correccion en produccion.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado.
- La ventana de contexto oficial no esta declarada; la prueba "State-Ledger 16K" no confirma el limite real.
- Las metricas de benchmarks provienen del modelo padre en BF16/Q8_0, no de esta cuantizacion 6-bit; el autor no reclama re-ejecuciones por cuantizacion.
- Requiere hardware Apple Silicon con 64 GB o mas de memoria unificada; no es portable a CUDA.
- El ajuste "uncensored" puede degradar la calidad en tareas que requieren rechazo seguro o moderacion.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura exige revision legal y de cumplimiento propia.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo padre sin censura: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/README.zh-CN.md
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Checksums: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
