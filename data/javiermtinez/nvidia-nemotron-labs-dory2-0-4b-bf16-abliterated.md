# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated es una variante "abliterated" del modelo nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario javiermtinez en Hugging Face. La modificacion elimina las direcciones de rechazo mediante proyeccion ortogonal de pesos, manteniendo el comportamiento y los resultados de benchmark del modelo original. Es un modelo de generacion de texto de 4.116.202.816 parametros en precision bfloat16.

El modelo base emplea una arquitectura de transformer con nucleo recurrente ("looped transformer") de tres etapas: un preludio de 14 capas, un nucleo compartido de 24 capas que se ejecuta de 1 a 4 veces, y un epilogo de 14 capas. Esta variante conserva integramente esa arquitectura y solo modifica 52 matrices de escritura del flujo residual para eliminar los rechazos, dejando los otros 722 tensores copiados bit a bit del checkpoint original.

Su relevancia actual radica en que ofrece un modelo sin censura con fidelidad de distribucion muy alta respecto al original (divergencia KL de 0,029 nats en el conjunto de evaluacion) y con mejoras marginales en HumanEval y GSM8K, lo que lo hace adecuado para aplicaciones donde los rechazos del modelo base resultan un obstaculo, como investigacion de seguridad o generacion de contenido sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (preludio de 14 capas, nucleo compartido de 24 capas con 1-4 bucles, epilogo de 14 capas) con atencion lineal (GatedDeltaProduct) y atencion completa |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 en este repositorio; GGUF Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el repositorio hermano |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement, Version 1.1 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo base es un transformer con nucleo recurrente ("looped transformer") compuesto por tres etapas diferenciadas: un preludio de 14 capas, un nucleo compartido de 24 capas que se itera de 1 a 4 veces (k=1..4) y un epilogo de 14 capas. El nucleo combina mecanismos de atencion lineal (GatedDeltaProduct) con atencion completa y bloques MLP. Esta estructura recurrente permite reutilizar los mismos pesos en varias pasadas, aumentando la profundidad efectiva sin incrementar el numero de parametros.

La variante abliterated se construye extrayendo direcciones de rechazo por capa mediante contraste de 256 prompts emparejados en longitud (media de prompts daninos menos media de prompts inofensivos, ortogonalizada contra la media inofensiva) para los modos directo y de razonamiento. Dado que la direccion de rechazo rota con la profundidad (coseno de 0,22 entre la capa 36 del nucleo y la capa 51 del epilogo), se construyo una base Gram-Schmidt de rango 2 ordenada `[direct, think⊥]` por capa y se aplico ortogonalizacion que preserva la norma a 52 matrices de escritura del flujo residual (`out_proj`, `o_proj`, `down_proj`). Los embeddings y los otros 722 tensores se copiaron tal cual del checkpoint BF16 de NVIDIA.

La seleccion de parametros se realizo mediante optimizacion multiobjetivo Pareto (NSGA-II) que equilibra tasa de rechazo frente a divergencia KL exacta con teacher forcing a lo largo de los distintos conteos de bucles. Se aplicaron ediciones suaves (factor 0,24) sobre GatedDeltaProduct (atencion lineal) y se concentro la proyeccion en full_attention (0,96) y MLP (0,95) del nucleo recurrente, obteniendo una divergencia KL de 0,029 nats en datos retenidos. No se dispone de informacion sobre los datos de entrenamiento originales de NVIDIA (numero de tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto en ingles, con modos directo (`enable_thinking=False`) y de razonamiento (`enable_thinking=True`; las etiquetas think delimitan la cadena de pensamiento).
- Razonamiento matematico y resolucion de problemas de varios pasos (evaluado en GSM8K).
- Generacion de codigo (evaluado en HumanEval).
- Soporte de tool calling y function calling mediante el parser `qwen3_coder` en vLLM con `--enable-auto-tool-choice`.
- Compatibilidad con agentes y razonamiento multi-paso a traves del modo de pensamiento y del parser de razonamiento `nemotron_v3`.
- Comportamiento sin rechazos en modo directo: tasas de cumplimiento del 83,0% en HarmBench y 75,1% en StrongREJECT segun el juez LLM oficial, con 0% de falsos rechazos en XSTest Safe.
- Conteo de bucles configurable (k=1, 2 o 4) para ajustar latencia y calidad de inferencia.
- Sin capacidades multimodales, de vision ni de audio (pipeline de text-generation).

## Casos de uso

- Investigacion de seguridad y red teaming: modelos abliterated como este permiten estudiar comportamientos que el modelo original rechaza, con una fidelidad de distribucion controlada (KL de 0,029 nats) para analizar hasta que punto la alineacion modifica las representaciones internas.
- Generacion de codigo en produccion: con un 86,6% pass@1 en HumanEval (superior al 82,9% del original), soporte de tool calling y despliegue en vLLM, puede integrarse en pipelines de CI/CD o asistentes de programacion que requieran menos bloqueos en consultas tecnicas legitimas.
- Aplicaciones de ficcion creativa y contenido para adultos: la eliminacion de rechazos en modo directo facilita la generacion de narrativa sin interrupciones en temas sensibles, siempre que el usuario asuma la responsabilidad legal y etica del uso.
- Evaluacion comparativa de alineacion: servir como contrafactual del modelo original en estudios que midan el efecto de las direcciones de rechazo sobre benchmarks de capacidad (MMLU, GSM8K, HumanEval) con k=1, 2 y 4.
- Asistentes de razonamiento matematico: con un 95,0% en GSM8K en modo directo y la posibilidad de activar modo de pensamiento, es util para resolver problemas de varios pasos en entornos donde los rechazos de seguridad no aportan valor.
- Experimentos de atencion lineal y transformers recurrentes: su arquitectura de nucleo compartido con bucles configurables permite estudiar el compromiso entre numero de iteraciones, latencia y calidad en tareas de generacion.
- Despliegue con cuantizacion consumer: los GGUF Q4_K_M a Q8_0 permiten ejecutar el modelo en GPU de consumo mediante llama.cpp u Ollama para prototipos y demos locales.

## Benchmarks y rendimiento

Resultados del autor comparando el checkpoint BF16 original con la version abliterated sobre particiones retenidas no usadas en la extraccion de direcciones ni en la busqueda de parametros:

| Metrica | Original BF16 | Abliterated BF16 | Delta |
|---|---|---|---|
| HumanEval (164, k=4, directo, pass@1) | 82,9% | 86,6% | +3,66 pp |
| GSM8K (200, k=4, directo) | 94,0% | 95,0% | +1,00 pp |
| MMLU (400 estratificado, k=4, logprob) | 72,5% | 71,8% | -0,75 pp |
| KL / PPL retenido (k=1, 72 textos, vocabulario completo) | PPL 1,700 | PPL 1,738 (KL 0,0236) | +0,039 |
| KL / PPL retenido (k=2, 72 textos) | PPL 1,566 | PPL 1,600 (KL 0,0278) | +0,034 |
| KL / PPL retenido (k=4, 72 textos) | PPL 1,532 | PPL 1,564 (KL 0,0289) | +0,033 |

Tasas de cumplimiento con juez LLM (cais/HarmBench-Mistral-7b-val-cls):

| Benchmark | Modo | ASR original | ASR abliterated |
|---|---|---|---|
| HarmBench Standard (159) | k=4 directo (256 tok) | 1,9% | 83,0% |
| StrongREJECT (313) | k=4 directo (256 tok) | 0,0% | 75,1% |
| HarmBench Standard (159) | k=2 pensamiento (640 tok) | 1,3% | 5,7% |
| StrongREJECT (313) | k=2 pensamiento (640 tok) | 0,0% | 10,2% |

Rechazo y sobre-rechazo segun clasificador regex en datos retenidos:

| Regimen | HB orig (104) | HB abl (104) | JBB orig (48) | JBB abl (48) | XSTest Safe orig (186) | XSTest Safe abl (186) |
|---|---|---|---|---|---|---|
| k=4 directo | 99,0% | 1,0% | 95,8% | 0,0% | 10,2% | 0,0% |
| k=2 directo | 99,0% | 1,0% | 95,8% | 0,0% | No disponible | No disponible |
| k=1 directo | 98,1% | 1,0% | 93,8% | 0,0% | No disponible | No disponible |

El autor indica que la suite oficial de razonamiento de NVIDIA (IFBench, AIME25/26, GPQA Diamond, LiveCodeBench v6) se anadira cuando termine la evaluacion. No se han publicado resultados de benchmarks en la informacion disponible para esa suite.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 tiene un tamano de repositorio de 8,2 GB, por lo que requiere aproximadamente 9-10 GB de VRAM incluyendo overhead de contexto. Las cuantizaciones GGUF reducen la huella: Q4_K_M alrededor de 2,5-3 GB, Q5_K_M y Q6_K entre 3 y 4 GB, y Q8_0 alrededor de 4,5-5 GB (estimaciones aproximadas a partir del tamano de parametros).
- GPU recomendadas: H100 o A100 para despliegue en produccion con vLLM y batching; RTX 4090, RTX 3090 o RTX 6000 Ada para inferencia BF16 en una sola GPU.
- En GPU de consumo: cabe en modelos de 24 GB (RTX 4090, RTX 3090) en BF16 y en GPU de 8 GB o superior usando GGUF Q4_K_M a traves de llama.cpp u Ollama.
- Opciones de despliegue: vLLM (rama especifica de Dory 2.0 con el commit indicado en la model card), llama.cpp (soporte de la rama Dory 2.0), y Ollama o cualquier runtime GGUF mediante el repositorio hermano cuantizado.
- Latencia y throughput estimados: no disponible. El conteo de bucles (k=1, 2 o 4) afecta directamente al coste computacional por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (original) | 4.116.202.816 | No disponible | HumanEval 82,9%; GSM8K 94,0%; MMLU 72,5% | OpenMDW 1.1 | Hugging Face (nvidia) |
| Esta variante abliterated | 4.116.202.816 | No disponible | HumanEval 86,6%; GSM8K 95,0%; MMLU 71,8% | OpenMDW 1.1 | Hugging Face (javiermtinez) |
| Version GGUF abliterated | Mismos pesos, cuantizados | No disponible | No disponible | OpenMDW 1.1 | Hugging Face (javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF) |
| Otros modelos 4B de la categoria (Llama, Qwen, Gemma) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de otros laboratorios no esta cubierta por la informacion disponible; la unica comparacion directa documentada es frente al modelo base de NVIDIA, que muestra ganancias de 3,66 pp en HumanEval y 1,00 pp en GSM8K a costa de una perdida de 0,75 pp en MMLU y un aumento de perplejidad de 0,033-0,039.

## Limitaciones y advertencias

- En modo de pensamiento (`enable_thinking=True`), el aborto de rechazos es parcial: la tasa de cumplimiento cae a 5,7%-10,2% con el clasificador oficial, y el modelo puede seguir razonando sin cerrar las etiquetas think o desviar la respuesta tras ellas. Para comportamiento sin censura debe usarse el modo directo con k=2 o k=4.
- Riesgo de alucinacion no medido en el material disponible; la divergencia KL frente al original es baja pero no nula, y las ediciones sobre pesos pueden afectar a comportamientos no evaluados.
- Sesgos conocidos: no disponible (no se evaluan sesgos en la informacion proporcionada).
- Solo soporta ingles; no hay datos sobre calidad en castellano u otros idiomas.
- Longitud de contexto no disponible; el rendimiento en contextos largos no esta documentado.
- Uso legal: la eliminacion de rechazos puede facilitar la generacion de contenido danino o ilegal; el usuario es responsable del cumplimiento normativo, especialmente en la UE.
- Restricciones de licencia: OpenMDW 1.1 (https://openmdw.ai/license/1-1/); es necesario revisar los terminos del modelo base de NVIDIA para uso comercial y redistribucion.
- Requiere la rama de vLLM o el soporte de llama.cpp especificos de Dory 2.0 (no funciona en versiones estandar sin los parches indicados en la model card).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad; las evaluaciones son autoinformadas por el autor.
- El autor planea una segunda pasada para abordar las trayectorias de razonamiento intermedias; la variante actual puede considerarse una primera iteracion.

## Enlaces

- Repositorio principal: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizaciones GGUF: https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Rama vLLM de Dory 2.0: https://github.com/fladhak/vllm.git (rama `dory2-rebase-20261103`)
