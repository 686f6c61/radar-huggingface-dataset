# ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4

## Resumen

Dory-2.0-4B-SphereMap-v3-LUT4 es un checkpoint cuantizado del modelo NVIDIA Nemotron-Labs Dory 2.0 4B en BF16, publicado por el usuario ahrazzle en Hugging Face. Su objetivo es empaquetar el modelo para inferencia local de generacion de texto en una GPU de 8 GiB mediante una cuantizacion mixta: pesos de mezclador en LUT4 (indice de 4 bits que selecciona uno de 16 valores) y seis proyecciones down protegidas en W8 simetrico.

La arquitectura subyacente, Dory2ForCausalLM, almacena 52 capas y ejecuta 124 capas efectivas: Dory recorre las mismas 24 capas cuatro veces entre 14 capas de entrada y 14 de salida. Las dimensiones ocultas y de MLP son de 3.072 y 12.288 respectivamente. La cuantizacion permite reducir el checkpoint a 2,74 GiB frente a los 7,67 GiB de la version BF16, con una caida de calidad medida en perplejidad sobre WikiText-2 de 16,0958 frente a 15,5919 de BF16.

Es relevante ahora porque demuestra una via practica de despliegue de un modelo de cerca de 4.116 millones de parametros logicos en hardware de consumo, con metrologia detallada de divergencia KL, acuerdo top-1 y deriva de estados entre los cuatro bucles internos. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y requiere codigo personalizado en CUDA y Triton para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2ForCausalLM (52 capas almacenadas, 124 capas efectivas; 4 bucles sobre 24 capas entre 14 capas de entrada y 14 de salida) |
| Parametros totales | 4.116.202.816 parametros logicos en 774 tensores; 2.718.891.344 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | LUT4 gaussiano (4,25 bits por peso con escalas), W8 simetrico (8,25 bits por peso), BF16 retenido (166.348.096 parametros en 541 tensores); empaquetado global de 8 bits |
| Idiomas soportados | ingles (en) |
| Licencia | openmdw-1.1 (campo license: other) |
| Formato de pesos | safetensors con codigo personalizado (custom-cuda), 2.947.072.704 bytes (2,74468 GiB) |

Datos adicionales de almacenamiento: 225 proyecciones de mezclador en LUT4, 6 proyecciones de mezclador en W8 (capas 10, 43, 51, 1, 38 y 45), embedding y cabeza de vocabulario en W8, SHA-256 del checkpoint `fdebde35d5d4942e4af790c4214005f9f4501c494e5aea45311981dba134c098`, revision del modelo fuente `d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be`, payload de tensores de 2.946.955.936 bytes.

## Arquitectura y entrenamiento

Dory2ForCausalLM es un transformer con un patron de repeticion de capas poco habitual: 14 capas de entrada y 14 de salida rodean un bloque de 24 capas que se recorre cuatro veces. En cada bucle se modifica el acondicionamiento del estado, de modo que la funcion efectiva es la de 124 capas. Las anchuras son 3.072 (oculto) y 12.288 (MLP). El bloque compartido incluye proyecciones Householder (77 matrices en total en la metrologia del autor). Las proyecciones down aplican una funcion de parte positiva al cuadrado sobre las activaciones, lo que puede concentrar la entrada en pocas coordenadas: en la capa 10 la mayor activacion de validacion alcanzo 2438 veces la raiz de la media cuadratica (RMS).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO para el modelo base. Si se documenta el proceso de cuantizacion: LUT4 gaussiano sobre 225 proyecciones de mezclador, W8 simetrico para embedding, cabeza de vocabulario y seis proyecciones down seleccionadas por ranking de KL sobre 512 objetivos de validacion (ninguna de las seis mejores pertenece al bloque compartido). La seleccion de que proyecciones proteger con W8 se hizo a partir de la concentracion de activaciones y del error de proyeccion, y anade 108 MiB sobre LUT4 gaussiano puro. El modelo emplea hadamard y kernels en Triton/CUDA, y se referencia una variante IH-4 como linea base Tier 2.

## Capacidades

- Generacion de texto autoregresiva y conversacional en ingles.
- Decodificacion de un solo token con kernels personalizados CUDA y Triton; se menciona una variante "Fused IH-4" que solo cambia la decodificacion de un token.
- Cuantizacion LUT4 con indices de 4 bits y escalas, mas W8 simetrico en proyecciones seleccionadas y en embedding/cabeza.
- Soporte de codigo personalizado (custom_code) para cargar y ejecutar el checkpoint.
- Multi-bucle interno con reacondicionamiento de estado entre bucles (124 capas efectivas).
- Tool calling, agentes, vision, audio, modo de razonamiento explicito y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de texto local en GPU de 8 GiB: el checkpoint ocupa 2,74 GiB, por lo que deja margen para cache KV y contexto en tarjetas como RTX 3060 Ti, 3070, 4060 Ti de 8 GiB o superiores, con el runtime CUDA/Triton del autor.
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio incluye receipts de NVML, sumas por ventana y divergencia KL frente a BF16, lo que permite reproducir y auditar el metodo LUT4 + W8 protegido en tareas de investigacion sobre compresion de pesos.
- Despliegue de chat en ingles en infraestructura de un solo nodo con GPU de consumo: al ser un modelo conversacional de 4B logicos con cuantizacion de 8 bits, encaja en servicios de asistencia textual interna con presupuesto de VRAM limitado.
- Prototipado de pipelines de generacion con codigo personalizado: util para equipos que quieran integrar un modelo Dory2 en un stack propio de inferencia (Triton/CUDA) sin depender de un servidor de gran escala.
- Banco de pruebas de deriva de estado en arquitecturas con bucles repetidos: las metricas de error relativo por bucle (0,0275 / 0,0379 / 0,0290 / 0,0831) y ratios de actualizacion permiten estudiar estabilidad numerica en arquitecturas recurrentes por profundidad.
- Comparacion de fidelidad de cuantizacion en produccion: el KL de 0,05542 nats por token y el acuerdo top-1 del 88,3189 % frente a BF16 sirven para decidir si la perdida de calidad es aceptable en tareas de resumen, respuesta a preguntas o clasificacion generativa en ingles.
- Investigacion sobre proyecciones down con activaciones concentradas: el caso de la capa 10 (2438x RMS) es un ejemplo documentado de por que ciertas proyecciones requieren mayor precision (W8) frente a LUT4.

## Benchmarks y rendimiento

Evaluacion sobre WikiText-2 raw v1 test (301.616 objetivos en 590 ventanas disjuntas de hasta 512 tokens, todos los bucles ejecutados):

| Modelo | GiB | PPL | ΔPPL vs BF16 | KL desde BF16 (nats) | Top-1 (%) |
|---|---:|---:|---:|---:|---:|
| BF16 | 7,66703 | 15,591947 | +0,000000 | 0,0000000 | 100,0000 |
| Tier 2 IH-4 | 2,63923 | 16,295641 | +0,703694 | 0,0835526 | 85,9862 |
| Fused IH-4 (shared) | 2,63923 | 16,295641 | +0,703694 | 0,0835526 | 85,9862 |
| Gaussian LUT4 | 2,63921 | 16,186223 | +0,594276 | 0,0635641 | 87,4188 |
| LUT4 + W8 Protected | 2,74468 | 16,095822 | +0,503875 | 0,0554190 | 88,3189 |

Intervalo de confianza del 95 % pareado para el modelo seleccionado menos IH-4: [-0,2534, -0,1459] puntos de perplejidad y [-0,02917, -0,02713] nats de KL. La comparacion se hizo sobre el mismo split de test para ambos candidatos.

Error relativo de estado por bucle (norma del error post-gate dividida por la norma BF16):

| Modelo | Bucles 1 a 4 | Ratios de actualizacion |
|---|---|---|
| BF16 | 0,0000 / 0,0000 / 0,0000 / 0,0000 | 2,0703 / 2,3015 |
| Tier 2 IH-4 | 0,0381 / 0,0464 / 0,0411 / 0,1125 | 2,0769 / 2,2238 |
| Gaussian LUT4 | 0,0278 / 0,0390 / 0,0303 / 0,0854 | 2,0631 / 2,2748 |
| LUT4 + W8 Protected | 0,0275 / 0,0379 / 0,0290 / 0,0831 | 2,0681 / 2,2803 |

Relacion senal-ruido de cuantizacion (dB; media / minimo / percentil 10):

| Modelo | 231 matrices | 23 down | 77 Householder compartidas |
|---|---|---|---|
| Tier 2 IH-4 | 22,358 / 21,919 / 22,337 | 22,318 / 22,253 / 22,264 | 22,364 / 22,324 / 22,346 |
| Gaussian LUT4 | 20,872 / 20,847 / 20,858 | 20,862 / 20,858 / 20,859 | 20,872 / 20,847 / 20,862 |
| LUT4 + W8 Protected | 21,480 / 20,847 / 20,859 | 26,964 / 20,859 / 20,860 | 20,872 / 20,847 / 20,862 |

La curtosis de Pearson media en proyecciones down baja de 3,390 a 3,064 con H64 y a 3,060 con signos. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,74468 GiB en disco; con cache KV y overhead de runtime cabe en una GPU de 8 GiB, segun la propia model card.
- GPU recomendadas: no se especifican modelos concretos; el autor disena para 8 GiB y menciona una variante previa compatible con CUDA y Metal (Tier 2 baseline Dory-2.0-4B-SphereMap-v2-CUDA-Metal-IH4).
- Cabe en GPU de consumo: si, en tarjetas de 8 GiB o mas siempre que soporten el runtime CUDA/Triton requerido.
- Opciones de despliegue: carga mediante safetensors con codigo personalizado (custom-cuda) y kernels Triton; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no se han publicado medidas de latencia o tokens por segundo en la informacion disponible; el repositorio incluye muestras de potencia NVML en `nvml_decode.csv.gz` y un recibo de mediciones `eval_nvml_receipt.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory-2.0-4B-SphereMap-v3-LUT4 | 4.116.202.816 logicos (2,74 GiB empacado) | no disponible | 16,095822 | openmdw-1.1 | Hugging Face, 0 descargas |
| Dory-2.0-4B-SphereMap-v2-CUDA-Metal-IH4 (Tier 2) | no disponible | no disponible | 16,295641 | no disponible | Hugging Face |
| NVIDIA Nemotron-Labs Dory2.0-4B-BF16 | no disponible (BF16 de 7,66703 GiB) | no disponible | 15,591947 | no disponible | Hugging Face (modelo base) |

El checkpoint v3 LUT4 supera al Tier 2 IH-4 en perplejidad (16,0958 frente a 16,2956), KL respecto a BF16 (0,05542 frente a 0,08355 nats) y acuerdo top-1 (88,3189 % frente a 85,9862 %), con un coste de 105 MiB adicionales. No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Requiere codigo personalizado (`custom-cuda` con Triton y CUDA); no es un checkpoint estandar compatible con runtimes genericos.
- La cuantizacion introduce una perdida medible: +0,503875 puntos de perplejidad y un acuerdo top-1 del 88,3 % frente a BF16, con divergencia KL de 0,05542 nats por token; en tareas sensibles a la precision esto puede degradar la calidad.
- El cuarto bucle concentra la mayor deriva de estado (error relativo 0,0831 frente a 0,0275 en el primer bucle), lo que sugiere menor fidelidad en las ultimas capas efectivas.
- Las proyecciones down con activaciones concentradas (hasta 2438x RMS en la capa 10) son un punto fragil; solo seis de ellas se protegen en W8.
- Riesgo de alucinacion y sesgos: no cuantificados en la informacion disponible; el modelo no incluye documentacion de alineacion ni evaluaciones de seguridad.
- Licencia openmdw-1.1 (campo `license: other` en el Hub): hay que revisar los terminos en https://openmdw.ai/license/1-1/ antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia de traccion ni soporte de la comunidad.
- No se documentan limitaciones de longitud de contexto porque el dato de contexto no esta disponible.
- En la model card se mencionan etiquetas think en la variante NVIDIA? No consta: la model card proporcionada no las incluye; en cualquier caso, la inferencia esta condicionada al runtime personalizado.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4
- Modelo base NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Linea base Tier 2: https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v2-CUDA-Metal-IH4
- Resultados (FINDINGS.md): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/FINDINGS.md
- Manifiesto de pesos (quant_manifest.json): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/quant_manifest.json
- Mediciones NVML (eval_nvml_receipt.json): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/eval_nvml_receipt.json
- Sumas por ventana (eval_windows.json): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/eval_windows.json
- Muestras de potencia (nvml_decode.csv.gz): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/nvml_decode.csv.gz
- Licencia (LICENSE): https://huggingface.co/ahrazzle/Dory-2.0-4B-SphereMap-v3-LUT4/blob/main/LICENSE
- Texto de la licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
