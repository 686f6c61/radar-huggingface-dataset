# IteraCompute/Olmo-3-32B-Think-MXFP4

## Resumen

Olmo-3-32B-Think-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo allenai/Olmo-3-32B-Think, desarrollada por IteraCompute. El modelo base es un transformer denso de 32.000 millones de parametros y 64 capas, orientado a razonamiento cientifico y matematico de cadena larga, con pesos completamente abiertos y licencia Apache-2.0. Esta version cuantizada reduce el checkpoint de 60,04 GiB en BF16 a 17,35 GiB (-71,1%), lo que permite desplegar el modelo en una unica GPU de 24 GB.

La relevancia de esta ficha radica en que combina dos propiedades poco frecuentes: por un lado, el modelo base pertenece a la familia Olmo de AI2, disenada para ser totalmente auditable y reproducible; por otro, la cuantizacion emplea el formato abierto OCP MXFP4 (group_size=32, escalas E8M0 seleccionadas por busqueda MSE de 3 candidatos por bloque), compatible con NVIDIA Blackwell, con Marlin en Hopper/Ampere y con AMD ROCm. Se cuantizan 448 proyecciones lineales, mientras que los modulos sensibles (embeddings, lm_head, QK-Norms y RMSNorms posteriores a capa) se mantienen en BF16 nativo.

El resultado es un artefacto de 18,6 GB en el repositorio, con una SQNR media de 18,962 dB (minima de 18,18 dB) y un error RMS de aproximadamente el 11,27%, pensado para servir con vLLM y para cargas de trabajo de generacion de texto y razonamiento en ingles, chino y multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Olmo3ForCausalLM), 64 capas, con QK-Norms y RMSNorms posteriores a capa |
| Parametros totales | 32B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0, busqueda MSE de 3 candidatos por bloque); BF16 nativo en modulos sensibles; existe build hermana NVFP4 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; 4 shards, 1.155 tensores; 18,6 GB en repo |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 32.000 millones de parametros y 64 capas, con atencion estandar y dos elementos estructurales destacados: normalizacion de queries y keys (QK-Norms) en todas las capas y RMSNorms posteriores a cada capa. El checkpoint cuantizado conserva intactos en BF16 estos modulos sensibles, asi como los embeddings no atados de 100K entradas y la cabeza lm_head, para preservar la precision de los logits en tareas de razonamiento cientifico y matematico. Las 448 proyecciones lineales restantes (q_proj, k_proj, v_proj, gate_proj, up_proj y down_proj) se cuantizan a 4 bits con escalas E8M0 compartidas por bloques de 32 elementos.

La cuantizacion se ejecuta mediante streaming reproducible desde el commit fijado `f2edda15216e738ef2bb73771e11890e152b2112` del modelo base, con validacion estructural previa (`scripts/validate_artifact.py`), sumas SHA256 exactas y un fichero `quantization-run.json` que documenta la ejecucion. Los global scales de NVFP4 se co-fusionan de forma identica entre q_proj/k_proj/v_proj y entre gate_proj/up_proj para evitar avisos de carga en vLLM. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento de cadena larga, con modo de pensamiento (etiquetas think) orientado a problemas cientificos y matematicos.
- Razonamiento matematico y cientifico de multiples pasos, con estabilidad reforzada por las QK-Norms y las RMSNorms en BF16 nativo.
- Capacidades multilingues limitadas a ingles, chino y otros idiomas del conjunto multilingue declarado.
- Generacion de codigo y tareas de instrucciones conversacionales (pipeline text-generation, conversational).
- Compatibilidad con vLLM para despliegue en produccion, incluyendo kernels Marlin y ROCm.
- Proteccion nativa en BF16 de embeddings y lm_head para mantener la fidelidad de los logits.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible; deben considerarse no disponibles.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos gracias a su modo de pensamiento y a las 64 capas con QK-Norms en BF16, lo que reduce la deriva numerica en cadenas largas de calculo.
- Investigacion cientifica reproducible: al derivar de un modelo totalmente abierto (Olmo de AI2) y publicarse con commit fijado, SHA256 y script de validacion, es adecuado para experimentos que requieren trazabilidad completa del artefacto.
- Despliegue en una sola GPU de 24 GB: la reduccion a 17,35 GiB permite servir el modelo en RTX 5090, RTX 4090 o L4, habilitando prototipos de razonamiento en estaciones de trabajo sin cluster.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en flujos de autocompletado o revision de codigo servido con vLLM, siempre que se validen las salidas con tests automatizados.
- Atencion al cliente multilingue en ingles y chino: el soporte declarado de en y zh permite conversaciones multi-turno en esos idiomas, aunque la longitud de contexto no esta documentada y debe verificarse antes de produccion.
- Evaluacion comparativa de cuantizaciones: al existir una build hermana NVFP4 (18,26 GiB, 20,45 dB SQNR) y la referencia BF16 (60,04 GiB), este checkpoint sirve para medir el impacto de MXFP4 frente a NVFP4 en tareas de razonamiento.
- Servicio en hardware AMD ROCm: la compatibilidad declarada con ROCm permite desplegar el modelo en aceleradores AMD, algo poco habitual en cuantizaciones de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son metricas de fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR media (lineal) | 18,962 dB |
| SQNR minima | 18,18 dB |
| RMSE aproximado | 11,27% |
| Tamano del checkpoint | 17,35 GiB (18,63 GB) |
| Reduccion frente a BF16 | -71,1% (referencia 60,04 GiB) |
| Proyecciones cuantizadas | 448 (15,44 GiB) |
| Modulos preservados en BF16/FP32 | 1,92 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 17,35 GiB, por lo que con overhead de KV cache y activaciones cabe en una GPU de 24 GB; para contextos largos se recomienda 32 GB o mas.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) con kernels nativos MXFP4; Hopper y Ampere mediante Marlin; AMD con ROCm.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y RTX 4090 (24 GB), asi como en L4 (24 GB) segun la tabla del autor.
- Opciones de despliegue: vLLM es la libreria declarada; el formato compressed-tensors es compatible con el flujo de carga de vLLM. No se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Referencia de comparacion: la version BF16 requiere 1x 80 GB (A100/H100) o 2x 40-48 GB; la build NVFP4 ocupa 18,26 GiB y se recomienda para RTX 5090/4090/L4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | SQNR / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| allenai/Olmo-3-32B-Think (BF16) | 32B | no disponible | 60,04 GiB | referencia | Apache-2.0 | Hugging Face |
| IteraCompute/Olmo-3-32B-Think-NVFP4 | 32B | no disponible | 18,26 GiB | 20,453 dB SQNR | Apache-2.0 | Hugging Face |
| IteraCompute/Olmo-3-32B-Think-MXFP4 (este) | 32B | no disponible | 17,35 GiB | 18,962 dB SQNR | Apache-2.0 | Hugging Face |

La diferencia clave entre las dos builds cuantizadas es el compromiso entre fidelidad y versatilidad: NVFP4 usa group_size=16 con escalas FP8-E4M3 y ofrece mayor SQNR, pero esta orientada a Blackwell; MXFP4 usa group_size=32 con escalas E8M0 y ahorra VRAM adicional a cambio de una SQNR algo menor, con soporte para Blackwell, Marlin y ROCm.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce un error RMS de aproximadamente el 11,27% en las proyecciones lineales, lo que puede degradar tareas de razonamiento muy sensible frente a la version BF16.
- No hay benchmarks publicados que cuantifiquen la perdida de calidad en MMLU, GSM8K, HumanEval u otras tareas; debe evaluarse en el caso de uso concreto antes de produccion.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse una ventana concreta sin verificar la model card del modelo base.
- El soporte multilingue declarado se limita a ingles, chino y el conjunto multilingue del modelo base; el rendimiento en castellano no esta documentado.
- El recuento de parametros del repositorio no esta verificado; el tamano de 32B proviene del nombre del modelo base.
- Riesgo de alucinacion propio de los modelos de razonamiento, agravado por la cuantizacion; se recomienda validacion externa en aplicaciones criticas.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de las dependencias de vLLM y compressed-tensors.
- No se documentan capacidades de tool calling, agentes ni vision; no deben asumirse en disenos de producto.
- La compatibilidad con hardware esta condicionada a los kernels disponibles: MXFP4 nativo en Blackwell, Marlin en Hopper/Ampere y ROCm en AMD; en GPUs sin soporte puede requerir fallback o no cargar.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/Olmo-3-32B-Think-MXFP4
- Modelo base: https://huggingface.co/allenai/Olmo-3-32B-Think
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Olmo-3-32B-Think-NVFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Imagen de portada: https://huggingface.co/IteraCompute/Olmo-3-32B-Think-MXFP4/resolve/main/assets/iteracompute-cover.png
