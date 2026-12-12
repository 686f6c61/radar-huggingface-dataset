# hexoxygen/qwen4-maple-128exp-hmx

## Resumen

`hexoxygen/qwen4-maple-128exp-hmx` es un repositorio de artefactos derivados de Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. El autor, hexoxygen, no publica el modelo original, sino un conjunto de herramientas de calibracion y versiones cuantizadas/sliceadas orientadas a ejecutar el modelo en hardware movil con NPU Hexagon (Qualcomm) mediante la herramienta MAPLE de poda de expertos. El repositorio incluye un corpus de calibracion de aproximadamente 1 MB (28万 tokens) para calcular matrices de importancia (imatrix), una version del modelo podada de 256 a 128 expertos y varias cuantizaciones GGUF de muy baja precision (Q2_0, Q2_K).

El interes tecnico del repositorio reside en la documentacion del proceso de ingenieria: conversion bit a bit de TQ2_0 a Q2_0 para NPU Hexagon, construccion de un corpus de calibracion con seis dominios ponderados (traduccion, logica, generacion de codigo, codigo crudo, tool calling y general), correccion del formato de tool calling XML del tokenizador de Qwen4 y analisis de viabilidad de una version abliterated. No es un modelo listo para produccion, sino un banco de trabajo reproducible para investigadores que quieran replicar el pipeline de cuantizacion extrema y poda de expertos.

La relevancia actual es doble: por un lado, demuestra que es posible ejecutar un MoE de 35B en un dispositivo movil con NPU Hexagon a precision de 2 bits; por otro, documenta con rigor los compromisos de fidelidad de las distintas rutas de cuantizacion (Q2_0 sin perdida frente a Q2_K con perdida) y las limitaciones de transplantar adaptadores LoRA de abliteration sobre pesos ya cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion hibrida (capas full-attention y capas SSM), segun se deduce de los tensores `ssm_out` y `attn_output` |
| Parametros totales | 20.214.030.336 (20,2 mil millones, segun safetensors del repo) |
| Parametros activos | aproximadamente 3 mil millones (el nombre A3B del modelo base asi lo indica; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0 (6.360.665.632 B), Q2_K (7.428.636.192 B), IQ2_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q8_0 (referenciados en el analisis de tensores) |
| Idiomas soportados | no disponible (el corpus de calibracion incluye en-zh_cn, pero no se declara el soporte del modelo) |
| Licencia | no disponible |
| Formato de pesos | GGUF (shards de 2 ficheros), safetensors (repo original), LoRA F16 |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, segun la nomenclatura `35B-A3B`. La presencia de tensores `ssm_out` y `attn_output` en las capas L8-L33 indica una arquitectura hibrida que combina capas de atencion completa con capas de estado espacial (SSM), similar a las familias Qwen3-Next o Mamba-hibridas. El repositorio no documenta el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO); toda la informacion disponible se refiere al proceso de calibracion y cuantizacion posterior.

La innovacion principal documentada es el pipeline MAPLE de poda de expertos: se parte de 256 expertos y se reduce a 128 mediante indices de mapa recalculados (`maple_slice_qwen4.py`, `maple_profile_qwen4.py`), con verificacion de tamano y reanudacion idempotente. El corpus de calibracion `corpus_v2.txt` (1 MB, 28万 tokens) se construye con seis cubos ponderados: traduccion en-zh (31,5%), logica ReClor (13,8%), generacion de codigo MBPP+HumanEval+self-oss-instruct+Magicoder (26,0%), codigo crudo de GitHub (10,0%), tool calling XML (12,7%) y general (6,0%). Se documentan correcciones criticas del formato de chat: tool calls en XML con `<tool_call>`, `<function=NAME>` y `<parameter=K>`, el rol `tool` como `<|im_start|>tool`, la sustitucion de la etiqueta `thought` por la etiqueta `think` y la preservacion del orden de claves en `tojson` para que la verificacion coincida con el template de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag `conversational` del repositorio.
- Razonamiento logico (el corpus de calibracion incluye ReClor al 13,8% para preservar esta capacidad).
- Generacion de codigo en multiples lenguajes (Magicoder rota 9 lenguajes; MBPP, HumanEval y self-oss-instruct en el corpus).
- Tool calling / function calling con formato XML especifico de Qwen4 (`<tool_call>`, `<function=NAME>`, `<parameter=K>`).
- Traduccion en-zh_cn (OpenSubtitles en el corpus de calibracion al 31,5%).
- Capacidad de razonamiento con etiquetas think (el template sustituye la etiqueta `thought` de MAPLE por la etiqueta `think` nativa de Qwen4).
- Ejecucion en NPU Hexagon (Qualcomm) a traves de la cuantizacion Q2_0, con 10/10 y 6/6 en pruebas multi-turno segun el autor.

## Casos de uso

- Despliegue en dispositivos moviles con NPU Hexagon: la cuantizacion Q2_0 (5,924 GiB) esta disenada para ejecutarse en la NPU Hexagon de Qualcomm, lo que permite llevar un MoE de 35B a un telefono o tableta con Termux y llama.cpp, sin GPU dedicada.
- Investigacion en cuantizacion extrema: el repositorio documenta paso a paso la conversion TQ2_0 a Q2_0 sin perdida (valor `y = (q-1)*d`, cuatro valores de codigo), con verificacion SHA256, lo que sirve como referencia reproducible para estudiar el impacto de la precision de 2 bits en modelos MoE.
- Poda de expertos en produccion: el pipeline MAPLE de 256 a 128 expertos reduce el Shard1 de 8,89 GiB a 5,05 GiB (911 a 881 tensores) en 75 segundos, util para equipos que necesiten reducir el peso de un MoE sin reentrenar.
- Calibracion de imatrix para cuantizacion: el fichero `imatrix_k128_code_tool.gguf` (200 MB, 581 chunks, PPL 11,3569) sirve como matriz de importancia para cuantizar modelos Qwen4 con sesgo hacia codigo y herramientas.
- Generacion de codigo asistida en local: con el corpus de calibracion orientado a codigo (26% de generacion mas 10% de codigo crudo), el modelo sliceado puede usarse para autocompletado y generacion de funciones en entornos sin conectividad, integrado via llama-server con API compatible con OpenAI.
- Analisis de viabilidad de abliteration: el repositorio incluye un estudio detallado de transplantar el LoRA de abliteration de SC117 sobre los pesos compactos de th0rgal, con calculo de SNR por tipo de tensor, util para investigadores que quieran evaluar la fidelidad de adaptadores sobre modelos cuantizados.
- Traduccion por lotes en-zh: el corpus de traduccion (31,5%) modela el formato `id<TAB>en -> id<TAB>zh` con limites de 85 caracteres en ingles y 24 caracteres en chino, adecuado para pipelines de traduccion de subtitulos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta resultados de pruebas funcionales internas: 10/10 y 6/6 multi-turno para la cuantizacion Q2_0 en NPU Hexagon, y una perplejidad de 11,3569 para el imatrix calculado sobre 581 chunks del corpus de codigo y herramientas. No se dispone de comparaciones con el modelo base sin podar.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB para Q2_0 (5,924 GiB) y 7 GB para Q2_K (6,917 GiB); el Shard1 sliceado a 128 expertos ocupa 5,05 GiB.
- GPU recomendadas: no hay datos especificos del autor; por tamano, una RTX 3060 de 12 GB o superior puede alojar las cuantizaciones Q2 en VRAM. Para el modelo completo en precision mayor se requeriria A100 40 GB o H100.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas para Q2_0 y Q2_K; el objetivo principal del repositorio es la NPU Hexagon de Qualcomm, no la GPU.
- Opciones de despliegue: llama.cpp (llama-server con backend compatible con OpenAI, script `serve_dshbox.sh` incluido), llama-imatrix para calibracion, llama-quantize para cuantizacion; no se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor reporta tiempos de descarga (8,89 GiB a 38 MB/s, unos 4 minutos) y de slicing (75 segundos), pero no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hexoxygen/qwen4-maple-128exp-hmx | 20,2B totales (3B activos aprox.) | no disponible | Q2_0, Q2_K, IQ2/IQ3/IQ4 | no disponible | Hugging Face, publico |
| th0rgal/Qwen4-35B-A3B-Hexagon-HMX-GGUF | 35B totales (3B activos) | no disponible | Full40-HMX-Compact (8,89 GiB Shard1) | no disponible | Hugging Face, publico |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales (3B activos) | no disponible | UD-Q2_K_XL, UD-IQ2_XS | no disponible | Hugging Face, publico |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card, ya que no se dispone de datos de benchmarks ni de especificaciones completas de alternativas de otros fabricantes.

## Limitaciones y advertencias

- El repositorio no es un modelo listo para produccion: es un banco de trabajo de calibracion, slicing y cuantizacion; el modelo sliceado a 128 expertos pierde capacidades respecto al original de 256 expertos.
- La cuantizacion Q2_0 es de 2 bits: aunque la conversion desde TQ2_0 es sin perdida, la precision efectiva es muy baja y la calidad del modelo se degrada de forma significativa en tareas complejas.
- La ruta Q2_K documentada es con perdida (solo 4,49% de valores identicos bit a bit, 31,6% de ceros destruidos); no debe usarse como referencia de fidelidad.
- El corpus de calibracion esta sesgado hacia traduccion en-zh (31,5%) y codigo (36%), lo que puede degradar el rendimiento en otros dominios si se usa para imatrix sin ajustar los pesos.
- El formato de tool calling es XML especifico de Qwen4; usar JSON o `<tool_response>` (como hace MAPLE tech_agent) rompe la calibracion porque ese token no existe en el tokenizador de Qwen4.
- La abliteration transplantada sobre pesos cuantizados solo funciona parcialmente: los tensores `ffn_down_exps` en IQ2_XXS/Q2_K tienen SNR de aproximadamente 0,5 y el delta de abliteration se pierde; solo `ssm_out`, `attn_output` y `ffn_down_shexp` conservan el efecto.
- No se declara licencia, por lo que el uso comercial queda sin autorizacion explicita; hay que consultar la licencia del modelo base Qwen4.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- El repositorio depende de ficheros externos (th0rgal, SC117, unsloth) cuyas licencias y disponibilidad pueden cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hexoxygen/qwen4-maple-128exp-hmx
- Modelo base Hexagon-HMX: https://huggingface.co/th0rgal/Qwen4-35B-A3B-Hexagon-HMX-GGUF
- Variante abliterated: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Descarga directa Q2_0: https://huggingface.co/hexoxygen/qwen4-maple-128exp-hmx/resolve/main/maple-preview-Q2_0.gguf
- Descarga directa Q2_K: https://huggingface.co/hexoxygen/qwen4-maple-128exp-hmx/resolve/main/maple-preview-NAIVE-Q2_K.gguf
- Descarga Shard1 sliceado: https://huggingface.co/hexoxygen/qwen4-maple-128exp-hmx/resolve/main/Qwen4-35B-A3B-MAPLE-128exp-HMX-00001-of-00002.gguf
- Descarga imatrix: https://huggingface.co/hexoxygen/qwen4-maple-128exp-hmx/resolve/main/imatrix_k128_code_tool.gguf
