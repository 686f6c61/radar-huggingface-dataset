# karamanlimtal/turkay-v0.2-merged

## Resumen
Turkay v0.2 merged es un modelo de lenguaje derivado de Qwen/Qwen2.5-1.5B-Instruct mediante un ajuste fino con LoRA cuantizado (QLoRA) y posterior fusion de los adaptadores en los pesos base. Lo distribuye el usuario karamanlimtal bajo el identificador `karamanlimtal/turkay-v0.2-merged`, y la model card atribuye el ajuste QLoRA a Kıvanç Öcal dentro de la entidad Karamanlı-MTAL. El objetivo declarado por los metadatos de idioma es cubrir turco (tr) e ingles (en).

El modelo conserva la arquitectura Qwen2 de 1.543.714.304 parametros en su version de 1,5 mil millones y esta pensado para tareas de generacion de texto e instrucciones en turco e ingles con requisitos de hardware modestos. Su relevancia es limitada por el momento: cuenta con 27 descargas y 1 like en el Hub, y la documentacion publicada es practicamente inexistente.

No se dispone de informacion sobre la licencia de uso, los datos de entrenamiento empleados en el ajuste o resultados de evaluacion. Cualquier evaluacion de produccion tendria que apoyarse en pruebas propias y en las especificaciones heredadas del modelo base Qwen2.5-1.5B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (heredada del modelo base) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct maneja contextos largos con RoPE; verificar en la card del base) |
| Tipos de cuantizacion | no disponible; el repo distribuye pesos en safetensors (3,1 GB en el repositorio) |
| Idiomas soportados | tr, en |
| Licencia | no disponible (no se especifica en la informacion proporcionada) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion causal, normalizacion RMSNorm, atencion por grupos (GQA) y embeddings posicionales rotatorios (RoPE), tal como se hereda del base modelo Qwen2.5-1.5B-Instruct. El proceso de ajuste indicado en la model card es un QLoRA (LoRA con cuantizacion de los pesos base durante el entrenamiento), realizado por Kıvanç Öcal bajo la entidad Karamanlı-MTAL, seguido de una fusion de los adaptadores con los pesos del modelo base que da lugar a esta variante "-merged".

No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset en turco e ingles, el regimen de hiperparametros, ni si se aplicaron tecnicas de alineacion adicionales como RLHF o DPO despues del ajuste. Tampoco se documenta ninguna innovacion tecnica propia (decodificacion especulativa, atencion lineal, etc.) mas alla del procedimiento estandar de QLoRA y fusion.

## Capacidades
- Generacion de texto y seguimiento de instrucciones, heredadas del Qwen2.5-1.5B-Instruct ajustado.
- Razonamiento basico y tareas de matematicas y codigo a escala de 1,5 mil millones de parametros (capacidades del base, no evaluadas en esta variante).
- Soporte multilingue declarado para turco (tr) e ingles (en).
- No se documenta soporte de tool calling, function calling ni modo agente especifico para esta variante.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de vision o audio.
- No hay informacion sobre capacidades especiales adicionales en la model card.

## Casos de uso
- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco e ingles con requisitos de hardware muy bajos, adecuado para despliegue en entornos con GPU de consumo o CPU.
- Generacion de texto en turco para productos editoriales: redaccion de descripciones, resumenes y borradores en turco, aprovechando el ajuste especifico sobre ese idioma.
- Clasificacion y etiquetado de textos bilingues: procesamiento de contenido en turco e ingles en pipelines de moderacion o analisis de opiniones con modelos de 1,5B que caben en una unica GPU.
- Chatbot de soporte interno en pymes: despliegue en local con llama.cpp o Ollama para equipos con recursos limitados que necesiten asistencia en turco sin depender de la nube.
- Prototipado rapido de aplicaciones generativas: base ligera para experimentar con prompts y cadenas de razonamiento antes de escalar a modelos mayores.
- Traduccion asistida turco-ingles en entornos de bajo presupuesto: uso como borrador inicial que luego se revisa por un traductor humano, dado el tamano reducido y los dos idiomas declarados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones en turco en la model card ni en los metadatos del Hub.

## Requisitos de hardware
- VRAM estimada para inferencia: en precision completa (fp16/bf16) aproximadamente 3,1 GB de pesos mas el overhead de activaciones, dependiendo de la longitud de contexto; en cuantizacion de 8 bits alrededor de 1,6-2 GB; en cuantizacion de 4 bits alrededor de 1-1,3 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM para fp16 (por ejemplo, RTX 3050, RTX 3060, RTX 4060) y GPUs de datacenter como A10, L4 o A100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: si; con cuantizacion 4 bits puede ejecutarse incluso en equipos con 4 GB de VRAM y en algunas configuraciones de CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (convirtiendo a GGUF), Ollama, vLLM (si la arquitectura Qwen2 es compatible con la version instalada), Transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles; al tratarse de un modelo de 1,5B los costes de inferencia son bajos, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turkay v0.2 merged | 1,54B | no disponible | tr, en | no disponible | Hub: karamanlimtal/turkay-v0.2-merged |
| Qwen2.5-1.5B-Instruct | 1,54B | no disponible en esta ficha (ver card oficial) | multi (incluye tr, en) | Qwen (ver terminos del base) | Hub: Qwen/Qwen2.5-1.5B-Instruct |
| Gemma 2 2B IT | ~2,6B | 8192 (card oficial) | multi (incluye tr, en) | Gemma Terms of Use | Hub: google/gemma-2-2b-it |
| Llama 3.2 1B Instruct | ~1,2B | 128k (card oficial) | multi (incluye tr, en) | Llama 3.2 Community License | Hub: meta-llama/Llama-3.2-1B-Instruct |

La comparativa se limita a datos de los modelos alternativos publicados en sus cards oficiales; para Turkay no hay licencia ni contexto documentados, por lo que su idoneidad frente a estas alternativas no puede establecerse con datos publicos.

## Limitaciones y advertencias
- Sesgos conocidos: no hay informacion publicada; al ser un ajuste de Qwen2.5-1.5B-Instruct es probable que herede sesgos del base, pero no se ha documentado ninguno especificamente.
- Riesgo de alucinacion: inherente a un modelo de 1,5B ajustado con QLoRA, especialmente en tareas factuales y de razonamiento complejo; no se han publicado evaluaciones que lo cuantifiquen.
- Limitaciones de contexto e idioma: solo se declaran tr e inglés; la longitud de contexto no esta documentada en esta ficha y debe consultarse en el modelo base.
- Licencia: no disponible. No se puede asumir uso comercial sin verificar los terminos del modelo base Qwen/Qwen2.5-1.5B-Instruct y contactar con el autor.
- Datos de entrenamiento opacos: no se conocen el dataset ni el volumen de tokens usados en el QLoRA, lo que dificulta evaluar el riesgo de contaminacion o sobreajuste.
- Advertencia de produccion: la documentacion es minima (solo la autoria del ajuste), por lo que conviene validar el comportamiento en tareas reales antes de un despliegue.
- No se han publicado evaluaciones independientes ni comparativas de rendimiento en turco.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/karamanlimtal/turkay-v0.2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
