# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw

## Resumen

Qwen3.8-27B-Heretic-FITQ2-2.5bpw es una cuantizacion experimental en 2,5 bits por parametro del checkpoint Umranz/Qwen3.8-27B-heretic, publicada por abliter8-ai el 24 de diciembre de 2026. El modelo base pertenece a la familia Qwen3.8 de Alibaba, con 27B de parametros nominales y capacidad multimodal (texto y vision), segun se desprende de la referencia a los pesos de lenguaje y vision en la model card.

La ficha tecnica emplea el formato FITQ2 y el layout de shards de ExLlamaV3, orientado a inferencia en GPUs con memoria limitada. El repositorio ocupa 10,9 GB y los shards de pesos suman 10,094 GiB, equivalentes a 3,1211 bits por parametro fuente incluyendo tensores auxiliares. Se trata de un artefacto de investigacion con descargas y likes nulos en el momento de la consulta, pensado para entornos CUDA con ExLlamaV3 y GPTQModel compilados desde fuentes fijadas.

Su interes actual reside en explorar cuantizaciones sub-3 bits sobre modelos de 27B con decodificacion especulativa (MTP) y sin censura (variante heretic), aunque la propia model card advierte de que las metricas publicadas miden deriva de texto y no recuperacion de benchmarks, comportamiento de rechazo ni precision en vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8), con pesos de lenguaje y vision y capas MTP para decodificacion especulativa |
| Parametros totales | 27B nominales (5.414.553.600 parametros reportados en metadatos del Hub para los pesos empaquetados) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ2 a 2,5 bpw (3,1211 bits por parametro fuente en los shards), tabla de embeddings en 8 bits por fila |
| Idiomas soportados | No disponibles en la ficha; la evaluacion de deriva cubre ingles, chino y frances |
| Licencia | No disponible |
| Formato de pesos | safetensors en layout de shards de ExLlamaV3 (exl3), decodificador FITQ2 |

## Arquitectura y entrenamiento

El checkpoint deriva de Umranz/Qwen3.8-27B-heretic en BF16, que a su vez procede del lanzamiento oficial Qwen/Qwen3.8-27B. La conversion combina los pesos de lenguaje y vision del checkpoint Heretic, el tokenizer original de Qwen y 15 tensores MTP ausentes tomados del lanzamiento oficial. La tabla de embeddings se almacena con cuantizacion de 8 bits por fila. No se detalla en la informacion disponible el proceso de entrenamiento original, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La cuantizacion aplica una adaptacion de la asignacion por tensor de ISTA-DASLab, con 256 filas de calibracion de 2.048 tokens extraidas de un corpus mixto incluido en el repositorio. Las matrices empaquetadas requieren el decodificador de tensores FITQ2 de ExLlamaV3; la ruta de referencia expande los pesos durante la inferencia, por lo que el tamano en disco no predice la memoria en tiempo de ejecucion en esa ruta. La model card recomienda usar el parche incluido con ExLlamaV3 en el commit `4a6d9e2255f475bad2dee41a3e07c7e6783f3733` y con tpurtell/GPTQModel en el commit `6370734015e59803378b6cbbda566aac8a7694af`.

## Capacidades

- Generacion de texto en ingles, chino y frances segun la evaluacion publicada; el resto de idiomas no esta documentado en la informacion disponible.
- Procesamiento multimodal texto y vision, dado que la model card menciona explicitamente pesos de lenguaje y vision.
- Decodificacion especulativa mediante tensores MTP (multi-token prediction) restaurados del lanzamiento oficial de Qwen.
- La variante heretic implica un ajuste orientado a reducir rechazos, aunque la model card aclara que no se han medido comportamientos de rechazo en esta cuantizacion.
- Soporte de tool calling y agentes no documentado en la informacion disponible.
- Modo de razonamiento extendido no documentado en la informacion disponible.

## Casos de uso

- Evaluacion de cuantizaciones sub-3 bits: el checkpoint sirve como referencia para medir deriva de perplejidad y KL frente al maestro en BF16 (5,37467 frente a 5,54807 de PPL en la tabla publicada), util en investigacion sobre compresion de modelos.
- Despliegue en GPU de 24 GB: con 10,9 GB de repo en disco y decodificacion FITQ2, permite ejecutar un modelo de 27B en tarjetas consumer como la RTX 4090, algo inviable en BF16.
- Transcripcion y analisis de imagenes con memoria reducida: al conservar los pesos de vision del checkpoint Heretic, puede emplearse para describir imagenes o extraer texto en entornos con VRAM limitada, aunque la precision en vision no se ha medido.
- Generacion creativa multilingue en ingles, chino y frances: los tres idiomas evaluados muestran una deriva de KL mediana de 0,0538 a 0,0555, aceptable para tareas de generacion abierta donde no se exige fidelidad estricta.
- Servidor de inferencia con ExLlamaV3: se integra en pipelines de servicio mediante el parche y el decodificador FITQ2, permitiendo servir un 27B cuantizado con decodificacion especulativa MTP en servidores CUDA.
- Prototipado de asistentes sin filtros de rechazo: la variante heretic esta orientada a reducir negativas, adecuada para investigacion en seguridad y alineacion donde interesa comparar comportamientos con el modelo oficial.
- Baseline de investigacion en fusion de pesos: la combinacion de pesos Heretic, tokenizer original y tensores MTP del lanzamiento oficial sirve como ejemplo reproducible de reconstruccion hibrida de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de deriva de texto sobre 8.976 tokens forzados por profesor en ingles, chino y frances en 27 filas:

| Referencia | PPL referencia | PPL empaquetado | KL mediana | KL media |
|---|---:|---:|---:|---:|
| source | 5,37467 | 5,54807 | 0,053789 | 0,105682 |
| original | 5,36696 | 5,54807 | 0,055490 | 0,108935 |

La model card advierte explicitamente de que estas cifras describen deriva de texto y no miden recuperacion de benchmarks, comportamiento de rechazo, precision en vision ni velocidad de decodificacion especulativa.

## Requisitos de hardware

- VRAM estimada: los shards suman 10,094 GiB en disco; en la ruta de referencia con expansion de pesos durante la inferencia la demanda de VRAM es mayor y no se cuantifica en la model card.
- GPU recomendadas: no se especifican; se requiere un entorno CUDA con dependencias de ExLlamaV3 y GPTQModel compiladas desde fuentes fijadas.
- GPU consumer: cabe en principio en tarjetas de 24 GB (RTX 4090, RTX 3090) gracias al empaquetado a 3,1211 bits por parametro, pero la expansion en la ruta de referencia puede exceder esa memoria.
- Opciones de despliegue: ExLlamaV3 con el parche `patch_exllamav3_fitq2.py` y el decodificador FITQ2; la ejecucion de GPTQModel requiere el directorio fuente fijado en `GPTQ_DIR`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; la model card indica que la decodificacion especulativa MTP no se ha medido en esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B oficial (Qwen) | 27B | BF16 safetensors | No disponible | No disponible | Hugging Face oficial |
| Umranz/Qwen3.8-27B-heretic | 27B | BF16 safetensors | No disponible | No disponible | Hugging Face |
| abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw | 27B nominales | FITQ2 / exl3 | No disponible | No disponible | Hugging Face (0 descargas) |

Las tres variantes comparten arquitectura y base de entrenamiento; la diferencia principal es el formato y nivel de compresion. No se dispone de datos de rendimiento comparativos con otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion experimental: la model card indica que el checkpoint requiere el decodificador FITQ2 y expansiones de pesos, y que el tamano en disco no predice la memoria de ejecucion.
- Precision en vision no medida: solo se evaluo deriva de texto en ingles, chino y frances; la precision multimodal es desconocida.
- Benchmarks no publicados: no hay datos de MMLU, HumanEval ni GSM8K, por lo que el impacto real de la cuantizacion en tareas de codigo, matematica o razonamiento es incierto.
- Comportamiento de rechazo no verificado: pese a ser una variante heretic, no se han medido tasas de rechazo ni efectos de la cuantizacion sobre el comportamiento de alineacion.
- Licencia no especificada: no se indica la licencia del modelo ni del modelo base, por lo que el uso comercial requiere verificacion previa en el repositorio de Qwen.
- Riesgo de alucinacion: inherente a todo LLM de 27B, agravado por la cuantizacion a 3,12 bits por parametro fuente y por la ausencia de benchmarks que lo cuantifiquen.
- Requiere compilaciones fijadas: las instrucciones dependen de commits concretos de ExLlamaV3 y GPTQModel, lo que dificulta el mantenimiento en produccion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de estabilidad en entornos reales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-2.5bpw
- Modelo base Umranz/Qwen3.8-27B-heretic: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3ca6ab8ff1a6dcec4587f364e8f0e2f
- Lanzamiento original Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- GPTQModel (tpurtell): https://github.com/tpurtell/GPTQModel (segun referencia en la model card; commit 6370734015e59803378b6cbbda566aac8a7694af)
- ExLlamaV3: no se incluye enlace directo en la informacion disponible; la model card cita el commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733
