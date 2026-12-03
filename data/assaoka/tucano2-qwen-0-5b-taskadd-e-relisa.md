# Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA

## Resumen

Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA es un modelo de lenguaje pequeno (SLM) de aproximadamente 490 millones de parametros, derivado de la familia Qwen3 y especializado en analisis de sentimiento y clasificacion de emociones en portugues de Brasil. Lo desarrolla el autor independiente Assaoka como parte del trabajo presentado en ENIAC 2026, titulado "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging".

El modelo no se entrena desde cero: es el tercer paso de un pipeline iterativo de "adicion de tareas" que combina checkpoints previos mediante la tecnica TIES merging con pesos uniformes (0,50 cada uno) y posterior ajuste supervisado (SFT) sobre el corpus ReLi-SA. Sus modelos padre son Tucano2-qwen-0.5B-GoEmotions y Tucano2-qwen-0.5B-TaskAdd-Brighter, ambos construidos sobre una base Qwen3 de 0,5B.

Su relevancia radica en demostrar que es posible agregar capacidades multi-tarea a un SLM mediante fusion de modelos en lugar de reentrenamiento conjunto, obteniendo resultados competitivos en varias tareas de sentimiento en portugues con un coste computacional minimo. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 en su variante de 0,5B parametros, un transformer decoder-only. Sobre esa base se aplica un pipeline iterativo de adicion de tareas: primero se parte de un checkpoint ajustado en GoEmotions PT-BR (28 emociones), despues se fusiona con TIES con el checkpoint de BRIGHTER (6 emociones multi-etiqueta) y finalmente se realiza una fusion TIES uniforme de ambos checkpoints precedentes seguida de SFT sobre ReLi-SA (resenas de libros).

Los datos de entrenamiento incluyen el 50% del split de entrenamiento aleatorio de GoEmotions PT-BR, el corpus BRIGHTER en portugues de Brasil y ReLi-SA. La innovacion principal es metodologica: el uso de TIES merging con pesos iguales para combinar especializaciones sin olvido catastrofico, evaluado con decodificacion guiada mediante vLLM y Pydantic para forzar salidas estructuradas. No se especifica el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion de emociones multi-etiqueta en portugues (28 categorias en GoEmotions, 6 en BRIGHTER).
- Analisis de sentimiento en resenas de libros (ReLi-SA) y en dominios financieros.
- Generacion de texto conversacional con salidas estructuradas mediante decodificacion guiada.
- Clasificacion de sentimiento en textos financieros (FinBERT-PT-BR, Financial Phrasebank).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues de Brasil.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Moderacion de comunidades en portugues: clasificar comentarios de usuarios en 28 categorias emocionales para priorizar revision humana, aprovechando el ajuste sobre GoEmotions PT-BR.
- Analisis de resenas de productos o libros: extraer polaridad y emociones de resenas literarias con el ajuste especifico en ReLi-SA, que alcanza 78,22% de exactitud.
- Monitorizacion de sentimiento financiero: procesar noticias y comunicados en portugues para detectar tono negativo o positivo, aunque con precision limitada (31,37% Macro F1 en FinBERT-PT-BR).
- Etiquetado automatico de datasets: preanotar grandes volumenes de texto portugues con emociones para revision posterior, dado el bajo coste de inferencia de un modelo de 0,5B.
- Analisis de redes sociales: detectar emociones en publicaciones y comentarios en tiempo real gracias al reducido tamano del modelo.
- Investigacion en fusion de modelos: servir como checkpoint de referencia para estudiar tecnicas de merging (TIES) y olvido catastrofico en SLMs.
- Clasificacion de encuestas de satisfaccion: procesar respuestas abiertas en portugues para segmentar por emocion y sentimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (Macro F1, decodificacion guiada con vLLM + Pydantic):

| Dataset / tarea | Metrica | Modelo | Baseline zero-shot | Joint SFT |
|---|---|---|---|---|
| ReLi-SA | Macro F1 | 66,81% | 30,66% | 59,51% |
| ReLi-SA | Micro F1 | 78,22% | 37,07% | 74,51% |
| ReLi-SA | Exactitud | 78,22% | 37,07% | 74,51% |
| BRIGHTER (ptbr) | Macro F1 | 40,94% | 33,47% | 40,83% |
| BRIGHTER (ptbr) | Micro F1 | 57,43% | 38,07% | 59,14% |
| BRIGHTER (ptbr) | Exactitud | 41,73% | 24,66% | 49,60% |
| FinBERT-PT-BR | Macro F1 | 31,37% | 54,77% | 85,91% |
| FinBERT-PT-BR | Exactitud | 38,61% | 66,34% | 86,14% |
| Financial Phrasebank PT-BR | Macro F1 | 31,17% | 38,14% | 82,18% |
| Financial Phrasebank PT-BR | Exactitud | 60,37% | 39,32% | 83,69% |
| GoEmotions PT-BR | Macro F1 | 21,70% | 7,59% | 29,99% |
| GoEmotions PT-BR | Exactitud | 34,95% | 6,08% | no disponible |

El modelo supera al baseline zero-shot en todas las tareas y mejora al baseline Joint en ReLi-SA, pero queda por debajo del Joint en las tareas financieras y en GoEmotions.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB en FP16 (490M parametros), menos de 0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien CPU para inferencia con llama.cpp.
- Cabe holgadamente en GPU consumer y en hardware de gama baja.
- Opciones de despliegue: transformers, vLLM (usado por el autor con decodificacion guiada), text-generation-inference, llama.cpp y Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada, aunque por su tamano se espera alta velocidad en GPU consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA | 490M | no disponible | 66,81% | Apache 2.0 | Hugging Face |
| Tucano2-qwen-0.5B-Instruct (baseline) | 490M | no disponible | 30,66% | no disponible | Hugging Face |
| Joint multi-task SFT (referencia del paper) | 490M | no disponible | 59,51% | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento financiero bajo: Macro F1 de 31,37% y 31,17% en los corpus financieros, muy por debajo del baseline Joint (85,91% y 82,18%).
- Olvido catastrofico parcial: el pipeline de merging degrada tareas previas como GoEmotions (21,70% frente a 29,99% del Joint).
- Solo portugues de Brasil; no soporta otros idiomas de forma fiable.
- Riesgo de alucinacion inherente a los modelos generativos, aunque el uso con decodificacion guiada lo mitiga.
- No se documentan sesgos especificos; al entrenarse con resenas y redes sociales puede heredar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias.
- Retencion publica garantizada solo durante al menos un ano tras la finalizacion de la tesis (diciembre de 2026).
- No se especifica la longitud de contexto soportada, lo que limita su uso en documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-E-ReLiSA
- Modelo padre GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Modelo padre BRIGHTER: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Paper ENIAC 2026: https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Repositorio ReLi: https://github.com/ruanchaves/reli
