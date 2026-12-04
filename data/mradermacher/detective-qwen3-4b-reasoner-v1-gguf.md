# mradermacher/Detective-Qwen3-4B-Reasoner-v1-GGUF

## Resumen

Detective-Qwen3-4B-Reasoner-v1 es un modelo de lenguaje de 4.022 millones de parametros (4B) derivado de la familia Qwen3, especializado en tareas de razonamiento detectivesco, verificacion de hechos (fact-checking) y question-answering sobre multiples documentos. El modelo original fue desarrollado por el usuario Navanjana y esta disponible en Hugging Face bajo licencia Apache 2.0. La version aqui descrita es una cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo parte de una base Qwen3-4B y ha sido ajustado mediante una combinacion de SFT (supervised fine-tuning), RFT (rejection fine-tuning) y fusion de adaptadores LoRA, segun indican las etiquetas de la model card. Esta orientado a tareas que requieren razonamiento multi-paso sobre evidencia textual, como la resolucion de preguntas complejas a partir de varios documentos o la deteccion de inconsistencias factuales.

Su relevancia actual radica en que ofrece capacidades de razonamiento especializado en un tamano compacto (4B parametros) y con cuantizaciones que van desde 1,8 GB (Q2_K) hasta 8,2 GB (f16), lo que lo hace desplegable en GPUs de consumo y en entornos con recursos limitados. No obstante, la informacion publica disponible es escasa: no se detallan volumenes de entrenamiento, composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-4B, un transformer decoder-only con atencion causal estandar. Sobre esa base, el autor del modelo original (Navanjana) aplico un pipeline de ajuste que, segun las etiquetas de la model card, combina SFT, RFT (rejection fine-tuning) y la fusion de adaptadores LoRA (lora-merged). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Las etiquetas del modelo (reasoning, detective, multi-document-qa, fact-checking, science, intelligence) sugieren un enfasis en tareas de razonamiento sobre evidencia documental y verificacion de afirmaciones. No obstante, no se documentan innovaciones tecnicas especificas como decodificacion especulativa, atencion lineal o modos de pensamiento explicitos mas alla de la herencia de la familia Qwen3. La cuantizacion GGUF fue generada por mradermacher con cuantizaciones estaticas (sin imatrix ponderada, segun indica el propio autor).

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a tareas de investigacion y deduccion.
- Question-answering sobre multiples documentos (multi-document QA).
- Verificacion de hechos (fact-checking) y deteccion de inconsistencias.
- Razonamiento cientifico basico, segun las etiquetas del modelo.
- Conversacion multi-turno (tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso avanzado: no documentado explicitamente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Verificacion de afirmaciones en redaccion periodistica: el modelo puede contrastar una afirmacion contra un conjunto de documentos de referencia y senalar contradicciones, aprovechando su ajuste en fact-checking.
- Analisis de expedientes y documentacion legal: dado un conjunto de documentos, el modelo puede responder preguntas que requieren cruzar informacion de varias fuentes, util en revision de contratos o sumarios.
- Asistencia en investigacion academica: sintesis de hallazgos a partir de multiples articulos, con enfasis en razonamiento cientifico y deteccion de inconsistencias entre fuentes.
- Moderacion de contenido factual en foros o plataformas: comprobacion automatica de afirmaciones vertidas por usuarios contra una base documental curada.
- Soporte a analistas de inteligencia o OSINT: correlacion de informacion dispersa en varios documentos para generar hipotesis y detectar lagunas.
- Educacion y tutoria: generacion de explicaciones razonadas paso a paso sobre problemas que requieren deduccion a partir de textos.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones Q4_K_M (2,6 GB) o Q5_K_M (3,0 GB), puede ejecutarse en GPUs de consumo para prototipos y pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con Q3_K_M; 2,6-3,0 GB con Q4_K_M; 3,0-3,5 GB con Q5_K_M; 4,4-5,0 GB con Q8_0; 8,2-9,0 GB con f16 (incluyendo overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en practicamente todas las GPUs modernas con 4 GB o mas (GTX 1650 4GB, RTX 3050, RTX 4060, etc.) usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Detective-Qwen3-4B-Reasoner-v1 (este) | 4,02B | no disponible | Apache 2.0 | GGUF / safetensors | Ajuste especializado en razonamiento detectivesco y fact-checking |
| Qwen3-4B (base) | 4,0B | no disponible | Apache 2.0 | safetensors / GGUF | Modelo generalista del que deriva; sin ajuste especializado |
| Modelos 4B de razonamiento comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparativa cuantitativa con alternativas no puede completarse con rigor porque no se han publicado benchmarks del modelo ni se dispone de especificaciones detalladas de candidatos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3, puede heredar sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: presente como en cualquier LLM de 4B; el ajuste en fact-checking no elimina la posibilidad de generar afirmaciones incorrectas, especialmente con evidencia ambigua.
- Limitacion de idioma: el modelo esta entrenado y evaluado unicamente en ingles; su rendimiento en castellano no esta garantizado.
- Longitud de contexto: no documentada; conviene verificar empiricamente antes de usarlo con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3 tiene sus propios terminos que deben respetarse.
- Cuantizaciones estaticas: el autor indica que no hay cuantizaciones ponderadas (imatrix) disponibles; las Q2_K y Q3_K_M pueden degradar notablemente la calidad.
- Ausencia de benchmarks: no hay evidencia publica de rendimiento que permita validar las capacidades declaradas en produccion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Detective-Qwen3-4B-Reasoner-v1-GGUF
- Modelo base: https://huggingface.co/Navanjana/Detective-Qwen3-4B-Reasoner-v1
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Detective-Qwen3-4B-Reasoner-v1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Discusion de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
