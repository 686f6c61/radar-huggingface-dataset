# edededdy/DeepKedi-376M-A149M-Base

## Resumen

DeepKedi-376M-A149M-Base es un modelo de lenguaje de tipo mixture-of-experts (MoE) entrenado desde cero por el autor independiente edededdy, dentro de su serie de investigación DeepKedi. Reproduce la arquitectura de DeepSeek-V3 a escala reducida: atención multi-cabeza latente (MLA) combinada con DeepSeekMoE, con dos capas densas iniciales (L00-L01) y 16 capas MoE. El modelo totaliza 375,68 millones de parámetros, con 149,19 millones activos por token (124,02 millones activos sin contar embeddings), y se sitúa deliberadamente por debajo del umbral de 400 millones.

Se trata de la versión base completada tras un proceso de annealing de 25.000 millones de tokens únicos de datos abiertos: 21.000 millones en la fase 1 con el esquema WSD (warmup-stable-decay) en meseta constante y 4.000 millones en la fase 2 de cooldown lineal con datos curados, sin épocas repetidas y a 3,33 veces la razón de Chinchilla. El entrenamiento se llevó a cabo en RunPod (L40S y RTX 4090) con un coste total de aproximadamente 113 dólares, lo que lo convierte en un caso de estudio de bajo presupuesto.

Su relevancia radica en dos factores: por un lado, demuestra que una arquitectura de inspiración DeepSeek con MLA y MoE puede entrenarse desde cero a escala SLM con presupuesto de consumidor y sin expertos muertos (0 de 160); por otro, publica resultados comparativos frente a Pythia, SmolLM2 y Llama-2 en benchmarks estándar, con 18,90 % de Pass@1 en HumanEval y 80,50 % en SciQ. Es un modelo base, no un modelo de chat: para conversación, razonamiento con etiquetas think y tool calling existe una versión Instruct separada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Multi-Head Latent Attention (MLA) y DeepSeekMoE; 2 capas densas iniciales (L00-L01) y 16 capas MoE |
| Parametros totales | 375,68 M (375.681.312 pesos completos segun metadatos del Hub) |
| Parametros activos | 149,19 M por token (124,02 M activos sin embeddings) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el repo base en safetensors; la variante Instruct-GGUF ofrece F32/F16/Q8_0/Q5_0/Q4_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,5 GB); carga con `transformers` mediante `trust_remote_code=True` y codigo personalizado |

## Arquitectura y entrenamiento

El modelo implementa una arquitectura de inspiracion DeepSeek-V3 adaptada a escala de parametros reducida: atención multi-cabeza latente (MLA) para comprimir las claves y valores en un espacio latente, y bloques DeepSeekMoE con enrutamiento disperso. Las dos primeras capas (L00 y L01) son densas y sustituyen al MoE para estabilizar el entrenamiento temprano; a partir de ahí, 16 capas MoE reparten 160 expertos en total, con una distribución de carga equilibrada: 0 expertos muertos sobre 160, una carga mediana de 1,233 veces y un peor caso de 1,740 veces en la capa más desequilibrada.

El entrenamiento se realizó desde cero sobre 25.000 millones de tokens únicos de fuentes abiertas, sin repetición de épocas y en 3,33 veces la razón de Chinchilla. Las fuentes declaradas son FineWeb-Edu, Wikipedia, SmolLM-corpus, Cosmopedia, CodeParrot-clean, OpenCodeInstruct, CodeFeedback-Filtered-Instruction, FineMath, SmolTalk y Tulu-3-SFT-mixture. El proceso se dividió en dos fases: 21.000 millones de tokens en un plateau WSD constante (fase 1, publicado como fork Preview) y 4.000 millones en un cooldown lineal con datos curados (fase 2), que incluye un mid-training ligero con formato ChatML. El entrenamiento se ejecutó en RunPod Secure Cloud con GPU L40S y RTX 4090, con un coste aproximado de 113 dólares. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con capacidad de completar contexto de código y prosa técnica.
- Generación de código Python: completado de funciones con docstring, evaluado con HumanEval a 18,90 % Pass@1 en modo greedy 0-shot base.
- Razonamiento matemático y aritmética básica, con 46,40 % en ArithMark-3.0.
- Conocimiento científico y de sentido común, evaluado en SciQ, ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Capacidad multilingüe limitada al inglés: la model card declara únicamente `language: en`.
- Formato ChatML ligero incorporado durante la fase 2 de mid-training, aunque el modelo base no está ajustado para diálogo.
- Tool calling y razonamiento con etiquetas think: no disponibles en el modelo base; se ofrecen en la versión Instruct.
- Compatibilidad nativa con `AutoModelForCausalLM` de `transformers` (con `trust_remote_code=True`), verificada con una diferencia máxima absoluta de logits de 0,0 frente a la implementación nativa `deepkedi`.

## Casos de uso

- Completado de código en local: el modelo puede rellenar funciones Python a partir de una firma y un docstring; con 149 M parámetros activos cabe en GPU de consumo con muestra greedy y no requiere servicio externo.
- Investigación sobre arquitecturas MoE y MLA a bajo coste: sirve como banco de pruebas reproducible para estudiar enrutamiento de expertos, balanceo de carga (1,233× mediano, 1,740× peor caso) y esquemas WSD con presupuesto de 113 dólares.
- Generación de texto técnico en inglés: para documentación, resúmenes y explicaciones breves de conceptos científicos, con muestreo (`temperature=0.7, top_p=0.9, repetition_penalty=1.15`).
- Evaluación de pipelines de cuantizacion SLM: el par base safetensors más la variante Instruct-GGUF (F32/F16/Q8_0/Q5_0/Q4_0) permite medir el impacto de la cuantización sobre benchmarks de código y conocimiento.
- Educación y demostraciones interactivas: la demo DeepKedi Cyber Deck en Hugging Face Spaces permite probar el modelo en navegador para talleres sobre MoE y attention latente.
- Base para fine-tuning: al tener licencia Apache 2.0 y pesos safetensors de 1,5 GB, puede ajustarse a dominios concretos (análisis de código, QA científica) partiendo de una base preentrenada en 25.000 M de tokens.
- Experimentos de destilación y comparación: sus métricas publicadas frente a Pythia, SmolLM2 y Llama-2 lo convierten en una referencia útil para validar nuevas técnicas de entrenamiento sobre arquitecturas MoE de escala pequeña.

## Benchmarks y rendimiento

| Benchmark | DeepKedi-376M-A149M-Base | Comparativa citada |
|---|---|---|
| OpenAI HumanEval (0-shot Pass@1, greedy) | 18,90 % (31/164); 9/9 en sondas Python con tests unitarios | Pythia-1.4B (300B tokens): 4,3 %; Llama-2-7B (2T): 12,8 %; Llama-2-13B: 18,3 % |
| SciQ (`acc_norm`) | 80,50 % (84,50 % `acc` bruto) | +21,0 puntos frente a DeepKedi-216M-A98M-base |
| ARC-Easy (`acc_norm`) | 55,64 % (60,27 % `acc` bruto) | SmolLM2-360M: 53,0 %; Pythia-410M: 51,9 %; Pythia-1.4B: 54,0 % |
| ARC-Challenge (`acc_norm`) | 28,33 % | Pythia-1.4B: 26,0 %; SmolLM2-135M: 25,3 %; GPT-2 Medium: 25,0 %; Pythia-410M: 24,2 % |
| ArithMark-3.0 | 46,40 % (46,80 % `acc` bruto) | SmolLM2-135M (2T tokens): 39,2 % |
| HellaSwag (`acc_norm`) | 39,69 % | No disponible en la informacion proporcionada |
| PIQA | 66,05 % | No disponible en la informacion proporcionada |
| MMLU Cloze (57 asignaturas, 14.042 preguntas) | 30,05 % (+13,1 EE sobre el azar) | Otros: 32,96 %; Ciencias Sociales: 32,43 %; Biologia y Medicina: 31,85 %; STEM: 28,64 % |
| Open SLM Intelligence Index | 25,53 (24,78 en version de 3 componentes; 25,53 como proxy AM3) | No disponible en la informacion proporcionada |
| Salud de enrutamiento MoE | 0/160 expertos muertos; mediana 1,233×; peor capa 1,740× | No disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos totales de 375,68 M en bfloat16, el modelo ocupa aproximadamente 0,75 GB solo de pesos; con caché KV y overhead de ejecución, cabe holgadamente en menos de 4 GB de VRAM, aunque el dato exacto no se detalla en la model card.
- GPU recomendadas: el autor lo entrenó en L40S y RTX 4090; para inferencia cualquier RTX con 8 GB o más es más que suficiente.
- GPU de consumo: sí cabe, desde GTX/RTX de gama media en adelante; también puede ejecutarse en CPU con llama.cpp o equivalentes si se dispone de una conversión GGUF (disponible únicamente para la variante Instruct).
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` (requiere código personalizado del repo); para GGUF, llama.cpp y Ollama sobre la variante Instruct.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (Act/Tot) | Contexto | HumanEval | ARC-E | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| DeepKedi-376M-A149M-Base | 149,19 M / 375,68 M | No disponible | 18,90 % | 55,64 % | Apache 2.0 | MoE con MLA, 25B tokens, desde cero |
| SmolLM2-360M | No disponible | No disponible | No disponible | 53,0 % | No disponible | 4T tokens, denso (no MoE) |
| Pythia-410M | No disponible | No disponible | No disponible | 51,9 % | No disponible | 300B tokens, denso |
| Pythia-1.4B | No disponible | No disponible | 4,3 % | 54,0 % | No disponible | 300B tokens, denso, 4× parámetros totales |
| Llama-2-7B | No disponible | No disponible | 12,8 % | No disponible | No disponible | 2T tokens, denso, ~18× parámetros |

La comparativa se apoya en los datos citados en la propia model card; no se dispone de contexto ni parámetros detallados de los modelos de referencia. El punto más llamativo es que, con 25.000 M de tokens y 149 M activos, supera en HumanEval a Llama-2-13B (verificado en la comparativa de la card) y a SmolLM2-360M en ARC-Easy, a pesar de un presupuesto de entrenamiento mucho menor.

## Limitaciones y advertencias

- Enrutamiento de mezcla de expertos y MLA combinan atención latente y dispersión; la implementación requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio (riesgo de seguridad en producción si no se audita).
- Es un modelo base, no Instruct: no está entrenado con RLHF ni DPO y no ofrece, por diseño, tool calling ni razonamiento con etiquetas think; para esos casos hay que usar la versión Instruct.
- Idioma: solo inglés declarado. No hay garantías de calidad en castellano ni en otras lenguas, y el rendimiento degradará.
- Longitud de contexto no especificada en la documentación disponible: no es posible planificar casos de uso con ventanas largas sin medirla.
- Alucinación: es un modelo pequeño preentrenado con 25.000 M de tokens; la generación en prosa técnica debe verificarse. El autor recomienda greedy para código y muestreo con penalización de repetición para prosa.
- Sesgos: el modelo hereda sesgos de los corpora de entrenamiento (FineWeb-Edu, Wikipedia, Cosmopedia, entre otros); no se han publicado auditorías de sesgo.
- Rendimiento en benchmarks moderado: 30,05 % en MMLU y 39,69 % en HellaSwag están lejos de modelos medianos; el uso en producción debe limitarse a tareas concretas con verificación.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución de licencia; no obstante, la concordancia con la licencia de los datasets subyacentes no se detalla.
- No afiliado a DeepSeek: a pesar del nombre y la inspiración arquitectónica, el modelo es un trabajo independiente de edededdy.
- Conteo de descargas bajo (122) y sin likes: la comunidad es mínima, lo que limita el soporte y la validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Repositorio de la serie DeepKedi: https://github.com/EdmundMartin/DeepKedi
- Fork Preview (Stage 1, 21,00B WSD): https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Versión Instruct (safetensors): https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct
- Versión Instruct GGUF: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Instruct-GGUF
- Demo interactiva Cyber Deck: https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
