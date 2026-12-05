# Assaoka/Tucano2-qwen-0.5B-Prior-GoEmotions

## Resumen

Tucano2-qwen-0.5B-Prior-GoEmotions es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, desarrollado por Assaoka, especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Se construye a partir de la arquitectura Qwen3 y se distribuye bajo licencia Apache 2.0. No es un modelo generativo de proposito general, sino un modelo afinado para tareas de clasificacion de texto con etiquetas controladas.

El modelo forma parte del trabajo de investigacion "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. Su innovacion principal es metodologica: utiliza el model merging como prior de inicializacion fuera de dominio (out-of-domain). Cuatro especialistas entrenados en dominios distintos (finanzas, resenas de libros, emociones multietiqueta y frases financieras) se fusionan mediante TIES-Merging y el resultado se afina posteriormente (SFT) sobre GoEmotions PT-BR.

Es relevante porque demuestra que la fusion de modelos especializados puede servir como punto de partida eficiente para una tarea concreta, reduciendo el coste de entrenamiento desde cero y aprovechando conocimiento de dominios relacionados. El modelo esta pensado para entornos con recursos limitados, dado su tamano reducido y su naturaleza de clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) |
| Parametros totales | 490.799.104 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 en su variante de 0.5B parametros, un transformer decoder-only. Sobre esa base se construyeron cuatro especialistas independientes: FinBERT (dominio financiero), ReLiSA (resenas de libros), Brighter (emociones multietiqueta, 6 categorias) y Phrasebank (frases financieras). Estos cuatro modelos se fusionaron mediante TIES-Merging con `weight = 0.25` y `density = 0.50`, generando un prior de inicializacion fuera de dominio.

Posteriormente, el modelo fusionado se sometio a un ajuste supervisado (SFT) sobre GoEmotions PT-BR, usando el 50% del split de entrenamiento aleatorio y un esquema de 28 emociones. La evaluacion se realizo con decodificacion guiada (guided decoding) mediante vLLM y Pydantic, lo que fuerza al modelo a emitir etiquetas validas dentro del conjunto cerrado de clases. No se documenta el numero de tokens de entrenamiento ni la composicion exacta del dataset de SFT mas alla del split indicado.

## Capacidades

- Clasificacion de sentimiento en portugues (positivo, negativo, neutral) sobre textos de distintos dominios.
- Clasificacion de emociones multietiqueta con hasta 28 categorias en el esquema GoEmotions PT-BR.
- Clasificacion de emociones con 6 categorias en el esquema BRIGHTER.
- Generacion de texto condicionada a etiquetas validas mediante decodificacion guiada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a clasificacion, no a razonamiento complejo.
- Capacidades multilingues: limitadas al portugues; no se declaran otros idiomas.
- Capacidad especial: modo de clasificacion con etiquetas cerradas, no modo thinking ni vision ni audio.

## Casos de uso

- Moderacion de comunidades en portugues: el modelo puede clasificar comentarios en una de las 28 emociones de GoEmotions PT-BR para detectar toxicidad, frustracion o alegria en foros y redes, integrándose en un pipeline de vLLM con decodificacion guiada para garantizar etiquetas validas.
- Analisis de sentimiento de resenas de productos: entrenado parcialmente sobre datos de resenas (ReLi-SA) y afinado en emociones, puede etiquetar opiniones de clientes en comercio electronico y alimentar dashboards de satisfaccion.
- Monitorizacion de sentimiento financiero: gracias al prior de FinBERT y Phrasebank, puede clasificar noticias y comunicados financieros en portugues para senales de mercado, aunque con las cautelas de sus bajos resultados en ese dominio.
- Investigacion academica en PLN: sirve como linea base reproducible para estudiar model merging y comparar estrategias de inicializacion fuera de dominio en tareas de clasificacion.
- Clasificacion de encuestas abiertas: permite procesar respuestas de texto libre en portugues y agregar emociones dominantes por segmento, con bajo coste de inferencia por su tamano.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de las solicitudes entrantes para priorizar casos de frustracion o urgencia antes de la atencion humana.
- Prototipado rapido en entornos con GPU consumer: su tamano de 0.5B permite desplegarlo en una unica GPU de gama media para pruebas de concepto de analisis emocional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente). La metrica es Macro F1.

| Dataset / tarea | Metrica | Tucano2-qwen-0.5B-Prior-GoEmotions | Baseline zero-shot | Joint multi-task SFT |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 21.92% | 30.66% | 59.51% |
| BRIGHTER ptbr (emociones) | Macro F1 | 39.02% | no disponible | no disponible |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 14.47% | no disponible | no disponible |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 29.59% | no disponible | no disponible |
| GoEmotions PT-BR (emociones) | Macro F1 | 30.0% | no disponible | no disponible |

En ReLi-SA, el modelo queda por debajo tanto del baseline zero-shot como del baseline Joint multi-task SFT, lo que sugiere que el prior de merging fuera de dominio no mejora esa tarea concreta. No se dispone de resultados del baseline y del Joint para el resto de tareas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision FP16 para 0.5B parametros; en cuantizacion de 8 bits alrededor de 0.5-0.7 GB, y en 4 bits alrededor de 0.3-0.4 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), vLLM (usado por el autor para la evaluacion con decodificacion guiada), y endpoints compatibles. No se declara soporte explicito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-Prior-GoEmotions | 490.799.104 | no disponible | Clasificacion sentimiento/emociones PT-BR (merging + SFT) | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline del paper) | ~0.5B | no disponible | Instruccion general PT | no disponible | Hugging Face |
| Assaoka/Tucano2-qwen-0.5B-Brighter (especialista padre) | ~0.5B | no disponible | Emociones multietiqueta BRIGHTER | Apache 2.0 | Hugging Face |
| Assaoka/Tucano2-qwen-0.5B-FinBERT (especialista padre) | ~0.5B | no disponible | Sentimiento financiero PT-BR | Apache 2.0 | Hugging Face |

Los especialistas padre comparten arquitectura y tamano con este modelo, pero estan entrenados en un unico dominio. El baseline zero-shot del paper es el punto de comparacion natural en tareas fuera de dominio.

## Limitaciones y advertencias

- Rendimiento bajo en tareas fuera de dominio: en ReLi-SA el Macro F1 cae al 21.92%, por debajo del baseline zero-shot (30.66%), lo que indica que el prior de merging no generaliza bien a todos los dominios.
- Resultados no verificados: todas las metricas proceden del model-index del autor y estan marcadas como `verified: false`; no se han reproducido de forma independiente.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre resenas, noticias financieras y comentarios de GoEmotions, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: aunque es un clasificador, la generacion libre de etiquetas fuera del esquema puede producir salidas invalidas; se recomienda decodificacion guiada como en la evaluacion del autor.
- Limitacion de idioma: solo portugues (PT-BR); no se garantiza comportamiento en portugues europeo ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los modelos padre y de los datasets empleados.
- Caveat de produccion: el modelo esta disenado para clasificacion con etiquetas cerradas; no debe usarse como generador de texto general ni como asistente conversacional.
- Politica de retencion: el autor garantiza alojamiento publico durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026), lo que implica un riesgo de disponibilidad a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Prior-GoEmotions
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face del proyecto: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo padre FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo padre ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo padre Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo padre Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Dataset ReLi-SA (repositorio): https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset Financial Phrasebank PT-BR (Kaggle): https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
