# Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.3

## Resumen

Tucano2-qwen-0.5B-DARE-Ties-0.3 es un modelo de lenguaje pequeno (SLM) en portugues de Brasil obtenido mediante fusion de modelos (model merging) con el algoritmo DARE-TIES a densidad 0.3. Lo desarrolla Assaoka como parte del trabajo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. El modelo parte de la familia Tucano2 (basada en Qwen3-0.5B) y combina cinco especialistas de dominio entrenados por separado para tareas de analisis de sentimiento y clasificacion de emociones.

El problema que aborda es la multiplicacion de modelos especializados: en lugar de desplegar cinco cabezas independientes para cinco tareas distintas, la fusion DARE-TIES combina sus pesos en un unico checkpoint de aproximadamente 490 millones de parametros que cubre simultaneamente sentimiento en resenas de libros, noticias financieras, frasebank financiero, clasificacion emocional multietiqueta y emociones en redes sociales. Es relevante porque demuestra que la fusion de SLMs puede sustituir al entrenamiento multi-tarea conjunto con un coste computacional mucho menor.

La arquitectura subyacente es la de Qwen3-0.5B (transformer decoder-only), adaptada al portugues y empaquetada en formato transformers/safetensors con licencia Apache 2.0. El modelo se distribuye como artefacto de investigacion reproducible, con retencion publica garantizada durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.5B), fusion DARE-TIES de 5 especialistas |
| Parametros totales | 490.799.104 (aproximadamente 0,49 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es el resultado de fusionar cinco checkpoints especializados derivados de Tucano2-qwen-0.5B: FinBERT (sentimiento financiero), ReLiSA (resenas de libros), Brighter (emociones multietiqueta), Phrasebank (frases financieras) y GoEmotions (emociones en redes sociales). La fusion se realiza con mergekit aplicando DARE-TIES con densidad 0.3 y pesos iguales de 0.20 para cada especialista. DARE poda los deltas de tarea de baja magnitud y TIES resuelve los conflictos de signo entre especialistas antes de promediar, lo que preserva las capacidades de cada dominio con menos interferencia que un promedio simple.

Los especialistas se entrenaron sobre los datasets ReLi-SA, BRIGHTER (ptbr), Sentiments-FinBERT-PT-BR, Financial Phrasebank PT-BR y GoEmotions PT-BR (con un 50 por ciento de split aleatorio de entrenamiento para este ultimo, 28 emociones). La evaluacion reportada se realizo con decodificacion guiada mediante vLLM y Pydantic, forzando la salida a las etiquetas validas de cada tarea. No se detalla en la informacion disponible el volumen de tokens de entrenamiento ni si hubo RLHF o DPO en los especialistas originales.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutro) sobre texto general, resenas y noticias financieras.
- Clasificacion de emociones multietiqueta (BRIGHTER, 6 categorias) y de emociones finas (GoEmotions PT-BR, 28 categorias).
- Generacion de texto conversacional en portugues de Brasil, heredada de la base instructiva Tucano2.
- Salida estructurada fiable cuando se combina con decodificacion guiada (vLLM + Pydantic) para restringir las etiquetas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Moderacion de comentarios en redes sociales: el modelo clasifica emociones finas (28 categorias de GoEmotions) en publicaciones en portugues, lo que permite priorizar contenido hostil o de riesgo con un modelo de menos de 0,5 B parametros desplegable en CPU.
- Analisis de sentimiento de resenas de productos o libros: entrenado sobre ReLi-SA, puede etiquetar opiniones de usuarios en plataformas de e-commerce o catalogos editoriales en PT-BR.
- Monitorizacion de sentimiento financiero: con especialistas en FinBERT-PT-BR y Financial Phrasebank, es adecuado para procesar titulares y notas de prensa economicas en portugues y agregar senal de mercado.
- Enrutamiento de tickets de soporte: la clasificacion emocional permite derivar automaticamente quejas con carga emocional alta a agentes humanos y el resto a respuestas automaticas.
- Investigacion academica en PLN portugues: sirve como baseline reproducible de fusion de modelos para comparar DARE-TIES frente a entrenamiento multi-tarea conjunto en tareas de sentimiento y emocion.
- Etiquetado asistido de corpus: al ser pequeno y con licencia Apache 2.0, puede ejecutarse en lote sobre grandes volumenes de texto para preanotar datasets que luego se revisan manualmente.
- Analisis de opinion en encuestas abiertas: clasificacion de respuestas de texto libre en estudios de mercado o investigacion social en portugues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre cinco tareas de clasificacion en portugues, comparados con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline de entrenamiento multi-tarea conjunto (Joint):

| Dataset / tarea | Metrica | Modelo | Baseline | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 24,37 | 30,66 | 59,51 |
| BRIGHTER ptbr (emociones) | Macro F1 | 37,14 | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR | Macro F1 | 14,47 | no disponible | no disponible |
| Financial Phrasebank PT-BR | Macro F1 | 28,07 | no disponible | no disponible |
| GoEmotions PT-BR (emociones) | Macro F1 | 20,92 | no disponible | no disponible |

La informacion proporcionada solo incluye valores completos para ReLi-SA en los tres sistemas; el resto de columnas comparativas aparece truncada en la model card. Los resultados son Macro F1 medidos con decodificacion guiada (vLLM + Pydantic). No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1 GB de pesos (0,49 B parametros); en 8 bits, alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB, mas el overhead de KV cache y runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior ejecuta el modelo con holgura. Para lotes grandes, una A100 o H100 no aporta ventaja significativa por el tamano reducido.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado por el autor para la evaluacion con decodificacion guiada) y text-generation-inference (tag endpoints_compatible). llama.cpp u Ollama: no confirmado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-DARE-Ties-0.3 | 0,49 B | no disponible | Fusion DARE-TIES de 5 especialistas PT-BR | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct | 0,49 B | no disponible | Base instructiva PT-BR zero-shot | no disponible | Hugging Face |
| Entrenamiento Joint multi-tarea (baseline del paper) | 0,49 B | no disponible | SFT conjunto sobre las 5 tareas | no disponible | no disponible como checkpoint publico |

Frente al baseline zero-shot, la fusion mejora el Macro F1 en ReLi-SA de 30,66 a 24,37 (empeora en ese caso concreto), mientras que el entrenamiento conjunto alcanza 59,51. La comparativa completa con el resto de tareas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en ReLi-SA (24,37 Macro F1) es inferior al baseline zero-shot (30,66) y muy inferior al entrenamiento conjunto (59,51), lo que sugiere que la fusion a densidad 0.3 no preserva bien todas las tareas.
- Los benchmarks son declarados por el autor y no estan verificados; ademas, la model card presenta la tabla comparativa truncada, lo que impide evaluar el comportamiento en cuatro de las cinco tareas frente a los baselines.
- El modelo esta especializado en portugues de Brasil; su uso en otras variantes del portugues o en otros idiomas no esta respaldado por la evaluacion.
- Al ser un modelo de 0,5 B parametros, la generacion libre de texto tiene capacidad limitada; su uso fiable pasa por la decodificacion guiada a etiquetas cerradas.
- Riesgo de alucinacion en generacion abierta y de sesgos heredados de los datasets de origen (resenas, noticias financieras y redes sociales), no auditados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero la retencion publica del checkpoint esta garantizada solo hasta al menos un ano despues de diciembre de 2026; conviene conservar una copia local.
- No hay informacion sobre longitud de contexto efectiva, lo que desaconseja su uso en documentos largos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-DARE-Ties-0.3
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face "United Experts": https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Especialista FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Especialista ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Especialista Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Especialista Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Especialista GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
