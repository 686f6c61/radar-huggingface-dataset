# IteraCompute/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una cuantizacion de precision mixta del modelo open source MiniCPM5-15B-A2.5B de OpenBMB, publicada por IteraCompute. El modelo original es un transformer de tipo mezcla de expertos (MoE) con 15.000 millones de parametros totales y 2.500 millones activos por token, disenado para razonamiento de nivel olimpiada (se cita medalla de oro en IMO 2026 y CMO 2026), generacion de codigo y tool calling con contexto largo de hasta 512K tokens. La version NVFP4 comprime los pesos de los expertos a FP4 (formato E2M1 con escalas por bloque en FP8-E4M3), reduciendo el checkpoint de 27,95 GiB en BF16 a 9,69 GiB, lo que permite servirlo en una unica GPU Blackwell de 16 GB o 24 GB.

La propuesta de valor es clara: el modelo base en BF16 no cabe en una GPU de 24 GB, mientras que esta cuantizacion deja espacio para la cache KV necesaria en contextos muy largos. IteraCompute preserva en BF16 nativo todas las capas criticas para la fidelidad: las 28 capas de atencion con gated attention, los 27 expertos compartidos, los routers MoE (incluido el sesgo de correccion de scores en FP32), los embeddings, el `lm_head` y las RMSNorm. Solo las matrices FFN de los expertos estan cuantizadas (12.963 matrices en total).

El resultado es un checkpoint orientado a despliegue en produccion sobre vLLM, con licencia Apache 2.0 heredada del modelo base y un conjunto de scripts de cuantizacion abiertos y verificables. Es relevante ahora porque permite ejecutar un modelo de razonamiento de gama alta en hardware de consumo de la generacion Blackwell sin renunciar a la ventana de 512K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con gated attention (28 capas, 27 capas MoE) |
| Parametros totales | 15B (segun model card) |
| Parametros activos | 2.5B (segun model card) |
| Longitud de contexto | 512K tokens (gated attention) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque) sobre compressed-tensors; existe variante MXFP4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), consumo via vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 15B parametros totales y 2,5B activos. Consta de 28 capas con atencion "gated" (campo `use_gated_attention=true`), de las cuales 27 son capas MoE con 160 expertos enrutados cada una y un experto compartido por capa. La capa 0 es un MLP denso. Los routers MoE incorporan un sesgo de correccion de scores en FP32 y estan entrenados con prefetch. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovacion tecnica de esta ficha es la cuantizacion. IteraCompute aplica NVFP4 exclusivamente a las 12.963 matrices FFN de los expertos (proyecciones gate, up y down de cada experto enrutado), manteniendo en BF16 nativo todo lo sensible a la precision: las proyecciones q/k/v/o de las 28 capas de atencion, los expertos compartidos, los routers, los embeddings, el `lm_head` y las RMSNorm (2,54 GiB de tensores protegidos en total). El SQNR medio de los expertos es de 20,447 dB. El checkpoint se construyo desde el commit `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6` del repositorio original, con sumas SHA256 publicadas y scripts abiertos.

## Capacidades

- Generacion de texto y razonamiento complejo, con enfasis en problemas de nivel olimpiada (IMO/CMO).
- Generacion de codigo, con compatibilidad declarada con Codex, Claude Code y DeepSeek Harness.
- Tool calling y function calling para integracion en pipelines de agentes.
- Razonamiento multi-paso y cadenas largas de pensamiento.
- Contexto largo de 512K tokens para recuperacion de informacion y tareas de documento completo.
- Capacidades multilingues limitadas a ingles y chino.
- No se declaran capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de competicion y explicar el razonamiento paso a paso gracias a su entrenamiento orientado a IMO/CMO y a la preservacion en BF16 de la atencion, que sostiene cadenas de razonamiento largas.
- Agente de codigo autonomo: integrado en herramientas tipo Claude Code o Codex, puede planificar cambios multi-archivo, invocar herramientas y ejecutar ciclos de correccion, con tool calling nativo y 512K de contexto para repositorios completos.
- Analisis de documentacion extensa: con 512K tokens de ventana, permite cargar manuales tecnicos o expedientes completos y hacer preguntas sobre ellos sin fragmentacion.
- Servicio de atencion al cliente multilingue (ingles/chino): conversaciones multi-turno con contexto largo en una unica GPU de 16 GB, lo que reduce el coste de infraestructura.
- Despliegue en estaciones de trabajo con RTX 5090 o RTX 5080: el checkpoint de 9,69 GiB deja 14-22 GiB libres en GPUs de 24-32 GB para cache KV y contextos muy largos, habilitando asistentes locales de razonamiento.
- Generacion de codigo en CI/CD: el modelo puede revisar diffs, sugerir parches y validar cambios mediante tool calling dentro de un pipeline automatizado.
- Prototipado de investigacion en hardware de consumo: al caber en 16 GB, permite experimentar con un MoE de 15B sin acceso a A100/H100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint BF16 (base) | 27,95 GiB (30,01 GB) |
| Tamano del checkpoint NVFP4 | 9,69 GiB (10,40 GB) |
| Reduccion de VRAM vs BF16 | 65,3% |
| SQNR medio de expertos | 20,447 dB |
| SQNR medio de expertos (variante MXFP4) | 18,985 dB |
| Matrices FFN cuantizadas | 12.963 |
| Tensores protegidos en BF16/FP32 | 2,54 GiB |

## Requisitos de hardware

- VRAM para pesos: 9,69 GiB en NVFP4 (frente a 27,95 GiB en BF16).
- GPU de 16 GB (RTX 5080, RTX 5070 Ti): deja aproximadamente 6 GiB para cache KV, suficiente para contextos moderados.
- GPU de 24-32 GB (RTX 5090): deja 14-22 GiB para cache KV, lo que permite explotar la ventana de 512K tokens.
- El modelo base en BF16 requiere una GPU de 48 GB y no cabe en 16/24 GB.
- Hardware soportado: exclusivamente NVIDIA Blackwell para NVFP4 (RTX 50xx, B200, etc.). La variante MXFP4 es la opcion para RTX 30/40, Hopper con Marlin y ROCm.
- Despliegue: vLLM es la libreria declarada. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/MiniCPM5-15B-A2.5B-NVFP4 | 15B total / 2,5B activos | 512K | NVFP4 W4A16, 9,69 GiB | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B total / 2,5B activos | 512K | BF16, 27,95 GiB | Apache 2.0 | Hugging Face |
| IteraCompute/MiniCPM5-15B-A2.5B-MXFP4 | 15B total / 2,5B activos | 512K | MXFP4, 9,29 GiB | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas con modelos de otras familias.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano.
- La cuantizacion FP4 puede degradar ligeramente la calidad frente al BF16 en tareas sensibles, aunque se preservan en BF16 las capas de atencion, expertos compartidos y routers.
- Requiere hardware NVIDIA Blackwell para la variante NVFP4; en GPUs anteriores hay que usar la variante MXFP4.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- No se han publicado evaluaciones de sesgo en la informacion disponible.
- El contexto de 512K exige reservar VRAM para cache KV; en GPUs de 16 GB el contexto efectivo sera mucho menor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base y de los datos de entrenamiento originales.
- El recuento de parametros de Hugging Face figura como no verificado; los tamanos indicados provienen de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante MXFP4: https://huggingface.co/IteraCompute/MiniCPM5-15B-A2.5B-MXFP4
- Repositorio de scripts de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
