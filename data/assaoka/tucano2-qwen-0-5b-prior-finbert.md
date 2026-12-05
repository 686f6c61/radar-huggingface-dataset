# Assaoka/Tucano2-qwen-0.5B-Prior-FinBERT

## Resumen

Tucano2-qwen-0.5B-Prior-FinBERT es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, desarrollado por Assaoka, especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil (PT-BR). Se construye sobre la familia Tucano2-qwen-0.5B, derivada de la arquitectura Qwen3, y se distribuye bajo licencia Apache 2.0 con pesos en formato safetensors para la libreria transformers.

El modelo forma parte del trabajo de investigacion "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. Su propuesta metodologica consiste en utilizar el model merging como prior de inicializacion fuera de dominio (out-of-domain): cuatro especialistas independientes (ReLiSA, Brighter, Phrasebank y GoEmotions) se fusionan mediante TIES-Merging y el modelo resultante se somete a un ajuste supervisado (SFT) sobre el dataset financiero FinBERT-PT-BR.

Es relevante porque demuestra que la fusion de especialistas heterogeneos puede servir como punto de partida eficiente para tareas de clasificacion en un idioma con recursos limitados como el portugues, reduciendo la necesidad de entrenamiento desde cero. El modelo esta pensado para inferencia con decodificacion guiada (guided decoding) mediante vLLM y Pydantic, lo que restringe la salida a etiquetas validas de sentimiento o emocion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado para clasificacion mediante generacion guiada |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica safetensors en precision completa) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3 en su variante de 0.5B parametros, un transformer decoder-only. Sobre esa base se entrenaron cuatro especialistas independientes, cada uno ajustado en un dataset distinto: ReLi-SA (resenas de libros), BRIGHTER ptbr (6 emociones multi-etiqueta), Financial Phrasebank PT-BR (sentimiento financiero) y GoEmotions PT-BR (28 emociones, con un 50 por ciento de split de entrenamiento aleatorio). Estos cuatro especialistas se fusionaron mediante TIES-Merging con los hiperparametros weight = 0.25 y density = 0.50, generando un prior de inicializacion fuera de dominio.

Posteriormente, ese modelo fusionado se sometio a un ajuste supervisado (SFT) sobre el dataset Sentiments-FinBERT-PT-BR, de noticias financieras. La innovacion principal es el uso del merging como inicializacion previa al SFT en lugar de partir del modelo instruct base, lo que permite retener conocimiento de tareas heterogeneas antes de especializar en el dominio financiero. La evaluacion se realizo con decodificacion guiada mediante vLLM y Pydantic, forzando al modelo a emitir unicamente etiquetas validas. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en portugues de Brasil, con foco en tareas de clasificacion.
- Analisis de sentimiento (positivo, negativo, neutro) sobre texto general y financiero.
- Clasificacion de emociones multi-etiqueta (6 categorias en BRIGHTER, 28 en GoEmotions PT-BR).
- Clasificacion de sentimiento en resenas de libros (ReLi-SA).
- Salida estructurada mediante decodificacion guiada con vLLM y Pydantic, restringida a etiquetas validas.
- Formato conversacional (tag conversational en el repositorio).
- No se ha documentado soporte de tool calling ni de function calling.
- No se ha documentado soporte de agentes ni de razonamiento multi-paso.
- No se ha documentado capacidad multimodal (vision o audio).
- No se ha documentado modo thinking ni etiquetas think.

## Casos de uso

- Monitorizacion de sentimiento en noticias financieras: el modelo se ajusto especificamente sobre FinBERT-PT-BR y Financial Phrasebank PT-BR, por lo que puede clasificar titulares y textos de mercado en portugues para alimentar paneles de riesgo o alertas tempranas.
- Analisis de resenas de productos o libros: entrenado sobre ReLi-SA, permite etiquetar opiniones de usuarios en plataformas de comercio o catalogos editoriales con sentimiento positivo, negativo o neutro.
- Moderacion de comunidades y redes sociales: la especializacion en GoEmotions PT-BR (28 emociones) permite detectar toxicidad, frustracion o entusiasmo en comentarios y priorizar revision humana.
- Analisis de encuestas de satisfaccion (NPS, CSAT): clasificacion automatica de respuestas abiertas en portugues para agregar sentimiento y emociones a gran escala sin coste de anotacion manual.
- Enriquecimiento de datasets de investigacion: al ser un SLM de 0.5B con licencia Apache 2.0, puede desplegarse en lotes para preetiquetar grandes corpus en portugues antes de una revision humana.
- Clasificacion de emociones en atencion al cliente: integrado en un pipeline con decodificacion guiada, permite derivar tickets a colas especializadas segun la emocion detectada (enfado, frustracion, satisfaccion).
- Experimentacion academica en model merging: sirve como referencia reproducible para estudiar el efecto de TIES-Merging como prior de inicializacion en tareas de PLN de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el model-index, evaluados con decodificacion guiada via vLLM y Pydantic:

| Dataset / tarea | Metrica | Valor |
|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 40,23 |
| BRIGHTER ptbr (emociones) | Macro F1 | 39,47 |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 79,72 |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 66,10 |
| GoEmotions PT-BR (emociones) | Macro F1 | 21,48 |

La model card incluye ademas una tabla comparativa completa frente al baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y a un baseline Joint multi-task SFT. Para ReLi-SA, el modelo obtiene 40,23 de Macro F1 frente a 30,66 del baseline y 59,51 del Joint; en Micro F1, 56,30 frente a 37,07 y 74,51 respectivamente. La tabla completa con el resto de tareas y metricas (Micro F1, Accuracy, Hamming Loss) no esta disponible integramente en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 1 GB para los pesos (490,8 millones de parametros), mas overhead de activaciones y cache KV.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en GPUs de datacenter (A100, H100) con uso marginal de memoria.
- Tambien puede ejecutarse en CPU para inferencia por lotes, dado el reducido tamano del modelo.
- Opciones de despliegue documentadas: transformers y vLLM (la evaluacion oficial uso vLLM con decodificacion guiada y Pydantic). No se ha documentado soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-Prior-FinBERT | 490,8 M | no disponible | Merging TIES + SFT financiero | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct | 0,5 B (aprox.) | no disponible | Instruct zero-shot | no disponible | Hugging Face |
| Baseline Joint multi-task SFT | 0,5 B (aprox.) | no disponible | SFT multi-tarea conjunto | no disponible | Referencia interna del paper |

El baseline Joint multi-task SFT supera al modelo en ReLi-SA (59,51 frente a 40,23 de Macro F1), lo que sugiere que la estrategia de merging como prior no mejora a un entrenamiento conjunto en esa tarea. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en portugues de Brasil; su rendimiento en otras variantes del portugues o en otros idiomas no esta documentado.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El rendimiento en GoEmotions PT-BR es bajo (21,48 de Macro F1), lo que limita su uso fiable en clasificacion fina de 28 emociones.
- En ReLi-SA queda por debajo del baseline Joint multi-task SFT, por lo que la estrategia de merging no es superior en todas las tareas.
- Requiere decodificacion guiada para garantizar etiquetas validas; sin ella, la salida generativa puede no ajustarse al esquema esperado.
- Riesgo de alusiones y sesgos derivado de los datasets de entrenamiento (resenas, noticias financieras y redes sociales), no cuantificado en la informacion disponible.
- No se ha documentado soporte de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para flujos agenticos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda validar el comportamiento en el dominio concreto antes de desplegar en produccion.
- El autor mantiene el alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), sin garantia de disponibilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Prior-FinBERT
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face del proyecto: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
