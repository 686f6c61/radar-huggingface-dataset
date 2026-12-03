# Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter

## Resumen

Tucano2-qwen-0.5B-TaskAdd-Brighter es un modelo de lenguaje pequeno (SLM) de 490.799.104 parametros, derivado de la familia Qwen3 y ajustado para clasificacion de sentimiento y emociones en portugues de Brasil. Lo desarrolla Assaoka como parte del trabajo "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging", presentado en ENIAC 2026. No es un modelo de proposito general: es un checkpoint intermedio de un pipeline experimental de adicion secuencial de tareas (Task-Addition), pensado para estudiar como se comporta un SLM cuando se le anaden capacidades de clasificacion de forma incremental.

El modelo parte de `Assaoka/Tucano2-qwen-0.5B-GoEmotions` (ya ajustado sobre GoEmotions PT-BR) y se somete a un segundo ajuste supervisado sobre el corpus BRIGHTER (ptbr), de seis emociones multi-etiqueta. El resultado es un artefacto de investigacion que conserva parte del rendimiento en la tarea original y gana terreno en la nueva, a costa de una degradacion notable en dominios financieros. Su relevancia actual es metodologica: sirve como pieza de comparacion frente a alternativas de ajuste conjunto (Joint) y de fusion de modelos (model merging) dentro del mismo estudio.

Con 0,5 mil millones de parametros, licencia Apache 2.0 y pesos en safetensors, es un candidato realista para experimentacion en hardware de consumo, aunque su uso en produccion queda limitado por la especializacion estrecha y por los resultados irregulares que el propio autor reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), ajustado para clasificacion via decodificacion guiada |
| Parametros totales | 490.799.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni variantes cuantizadas) |
| Idiomas soportados | portugues (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3 en su variante de 0,5B, un transformer decoder-only. Sobre esa base, el pipeline aplica un ajuste supervisado (SFT) secuencial: primero se entrena sobre GoEmotions PT-BR (50% del split de entrenamiento aleatorio, 28 emociones) y despues se ajusta de nuevo sobre BRIGHTER (ptbr), con 6 emociones multi-etiqueta. Este checkpoint corresponde al paso 2 del pipeline Task-Addition, inicializado directamente desde el modelo GoEmotions.

La evaluacion se realiza con decodificacion guiada mediante vLLM y Pydantic, lo que fuerza al modelo a emitir etiquetas validas dentro del esquema de clasificacion. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO; el ajuste es SFT supervisado. La innovacion tecnica del trabajo no esta en el modelo en si, sino en la metodologia de comparacion entre ajuste secuencial (Task-Addition), ajuste conjunto (Joint) y fusion de modelos para tareas multiples de sentimiento en portugues.

## Capacidades

- Clasificacion de sentimiento en portugues de Brasil (positivo, negativo, neutro) sobre textos generales y financieros.
- Clasificacion de emociones multi-etiqueta: 28 emociones en GoEmotions PT-BR y 6 categorias en BRIGHTER.
- Generacion de texto condicionada por decodificacion guiada para producir etiquetas estructuradas y validables.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues (PT-BR); no se declaran otros idiomas.
- Capacidades especiales: no se documentan modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comunidades en portugues: clasificar comentarios de foros y redes en categorias emocionales (GoEmotions) para priorizar revision humana, aprovechando el ajuste especifico sobre ese corpus.
- Analisis de sentimiento en resenas de producto: etiquetar opiniones de clientes en PT-BR con salida estructurada mediante decodificacion guiada, util para dashboards de satisfaccion.
- Monitorizacion de reputacion de marca: procesar menciones en redes sociales y agruparlas por emocion (BRIGHTER) para detectar picos de frustracion o entusiasmo.
- Investigacion academica en PLN: servir como checkpoint de referencia en estudios de ajuste secuencial frente a ajuste conjunto y fusion de modelos, replicando la comparativa del paper ENIAC 2026.
- Prototipado rapido en hardware de consumo: al tener 0,5B de parametros, permite iterar localmente en una GPU de gama media antes de escalar a un modelo mayor.
- Clasificacion de sentimiento financiero en portugues: con las cautelas del caso, ya que el modelo obtiene su peor resultado en FINBERT-PT-BR (32,42% Macro F1) y no deberia usarse como unico sistema en ese dominio.
- Etiquetado asistido de datasets: pre-anotar emociones en corpus PT-BR para acelerar la revision manual, siempre con validacion humana posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor (Macro F1, salvo donde se indica), evaluados con decodificacion guiada via vLLM + Pydantic. La columna "Baseline" es el modelo zero-shot `Polygl0t/Tucano2-qwen-0.5B-Instruct` y "Joint" es el ajuste multi-tarea conjunto.

| Dataset / tarea | Metrica | Este modelo | Baseline | Joint |
|---|---|---|---|---|
| RELI-SA (sentimiento) | Macro F1 | 42,97% | 30,66% | 59,51% |
| RELI-SA | Micro F1 | 67,67% | 37,07% | 74,51% |
| BRIGHTER (emociones) | Macro F1 | 44,13% | 33,47% | 40,83% |
| BRIGHTER | Micro F1 | 62,02% | 38,07% | 59,14% |
| FINBERT-PT-BR (sentimiento) | Macro F1 | 32,42% | 54,77% | 85,91% |
| FINANCIAL-PHRASEBANK | Macro F1 | 53,81% | 38,14% | 82,18% |
| GO-EMOTIONS | Macro F1 | 20,94% | 7,59% | 29,99% |
| Media (5 tareas) | Macro F1 | 38,85% | 32,92% | 59,68% |
| Media (5 tareas) | Micro F1 | 52,36% | 38,22% | 69,07% |

Lectura rapida: el checkpoint mejora al baseline zero-shot en media de Macro F1 (38,85% frente a 32,92%), pero queda muy por debajo del ajuste conjunto (59,68%). El patron es claro: gana en BRIGHTER y Financial Phrasebank, pero pierde frente al baseline en FINBERT-PT-BR, lo que sugiere olvido catastrofico parcial del dominio financiero tras el ajuste secuencial.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en FP16 (0,49B parametros), en torno a 0,5 GB en cuantizacion de 8 bits y 0,25-0,3 GB en 4 bits, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este tamano y solo se justifican por throughput agregado.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1660 con cuantizacion).
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado en la evaluacion del autor con decodificacion guiada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen oficialmente.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 medio (5 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-TaskAdd-Brighter | 490,8 M | no disponible | 38,85% | Apache 2.0 | Hugging Face publico |
| Tucano2-qwen-0.5B-GoEmotions (padre) | ~490 M | no disponible | no disponible | Apache 2.0 | Hugging Face publico |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline) | ~490 M | no disponible | 32,92% | no disponible en esta ficha | Hugging Face publico |
| Variante Joint del estudio ENIAC 2026 | ~490 M | no disponible | 59,68% | no disponible en esta ficha | Referenciada en la coleccion del autor |

Dentro de la misma familia y tamano, el checkpoint TaskAdd-Brighter se situa por encima del baseline zero-shot pero por debajo del ajuste conjunto, lo que confirma que la adicion secuencial de tareas no es la estrategia optima para este SLM en el conjunto de tareas evaluado.

## Limitaciones y advertencias

- Olvido catastrofico: el ajuste secuencial sobre BRIGHTER degrada el rendimiento en dominios previos; en FINBERT-PT-BR cae al 32,42% de Macro F1 frente al 54,77% del baseline zero-shot.
- Rendimiento global modesto: la media de Macro F1 (38,85%) queda lejos de lo que se esperaria en produccion para clasificacion de emociones fina; GoEmotions obtiene solo 20,94%.
- Especializacion estrecha: no es un modelo conversacional general pese al tag `conversational`; su uso previsto es clasificacion con decodificacion guiada.
- Idioma unico: solo portugues de Brasil; no hay soporte declarado para otras lenguas.
- Riesgo de alucinacion: al ser un modelo generativo forzado a emitir etiquetas, fuera del esquema guiado puede producir salidas no validas o inconsistentes.
- Sesgos: no se documentan analisis de sesgo; los datasets de origen (redes sociales y noticias financieras) pueden introducir sesgos de dominio y de registro.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (GoEmotions PT-BR y BRIGHTER) antes de un despliegue productivo.
- Estado experimental: es un checkpoint intermedio de una tesis; el autor mantiene el alojamiento publico al menos un ano tras la finalizacion (diciembre de 2026), sin garantia de soporte posterior.
- Sin datos de contexto maximo ni de cuantizaciones oficiales, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-TaskAdd-Brighter
- Modelo padre (GoEmotions): https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Baseline zero-shot: https://huggingface.co/Polygl0t/Tucano2-qwen-0.5B-Instruct
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Coleccion Hugging Face del estudio: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset RELI-SA: https://huggingface.co/datasets/ruanchaves/reli-sa
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset Financial Phrasebank PT-BR: https://huggingface.co/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
