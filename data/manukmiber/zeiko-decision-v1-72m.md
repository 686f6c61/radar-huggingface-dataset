# Manukmiber/Zeiko-Decision-V1-72M

## Resumen

Zeiko-Decision-V1-72M es un modelo de clasificacion zero-shot entrenado desde cero por Manukmiber. No genera texto: recibe un texto, una pregunta y una lista de opciones, y devuelve una probabilidad para cada opcion. Con 71.574.529 parametros (aproximadamente 71,6 M) y soporte para 64 idiomas, esta disenado para tareas de decision y enrutamiento mas que para generacion.

El modelo admite tres formatos de pregunta: elegir entre varias opciones, responder si o no, y asignar una puntuacion en una escala. Las opciones son texto plano, por lo que se pueden definir etiquetas propias sin reentrenar. Los pesos ocupan 143 MB en fp16 y la version cuantizada mas pequena, 36 MB, lo que permite ejecucion en CPU (el autor declara unas 860 preguntas en ingles por minuto en una CPU de 4 hilos).

Es relevante por su enfoque de eficiencia: un modelo pequeno, multilingue y entrenado integramente desde valores aleatorios (tokenizer incluido), orientado a clasificacion de intenciones, temas y control de agentes. El propio autor advierte que rinde mal en sentido comun, etica y discurso de odio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de clasificacion, entrenado desde cero; detalles no publicados) |
| Parametros totales | 71.574.529 (aproximadamente 71,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens compartidos entre texto, pregunta y opciones; si se excede, se descarta el final |
| Tipos de cuantizacion | fp16 (143 MB) y una version cuantizada minima de 36 MB; no se detallan los esquemas exactos |
| Idiomas soportados | 64: en, id, ms, jv, af, am, ar, az, bn, cy, da, de, el, es, fa, fi, fr, he, hi, hu, hy, is, it, ja, ka, km, kn, ko, lv, ml, mn, my, nb, nl, pl, pt, ro, ru, sl, sq, sv, sw, ta, te, th, tl, tr, ur, vi, zh, ca, sk, hr, lt, lo, uk, cs, bg, kk, mr, gu, pa, ne, si |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se entrena desde cero, incluyendo el tokenizer y todos los pesos, partiendo de valores aleatorios. La model card no detalla la arquitectura interna (numero de capas, dimensiones, tipo de atencion) ni el volumen de tokens de entrenamiento; solo indica que los conjuntos de entrenamiento y el origen de sus ejemplos estan listados en el archivo DATASETS.md del repositorio.

El pipeline declarado es zero-shot-classification. El modelo produce probabilidades por opcion, no texto generado. La innovacion principal es el diseno de bajo coste: 71,6 M de parametros, pesos de 143 MB en fp16 y una variante cuantizada de 36 MB, con inferencia en CPU. La model card menciona metodos `choose`, `yes_no`, `score` y `batch` en el script `zeiko_decision.py`.

## Capacidades

- Clasificacion zero-shot: asignar probabilidades a una lista de opciones en texto plano, sin entrenamiento adicional.
- Preguntas de si/no: devuelve la probabilidad de "si".
- Puntuacion en escala: asigna probabilidades a niveles ordenados de menor a mayor.
- Procesamiento por lotes mediante `m.batch([...])`.
- Multilingue: 64 idiomas declarados.
- Buen rendimiento declarado en enrutamiento de intenciones y temas, control de agentes y busqueda de la traduccion de una frase.
- No genera texto; no es un modelo conversacional ni de razonamiento generativo.
- No se declara soporte de tool calling, agentes generativos, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de intenciones en asistentes: clasificar la peticion del usuario entre etiquetas como "facturacion", "envio" o "acceso" con `choose`; el modelo declara 92,5 % de accuracy en CLINC OOS y 62 % en Banking77 con etiquetas nunca vistas.
- Clasificacion de temas en 64 idiomas: usar `choose` con etiquetas de tema para enrutar contenido en SIB200 (47,8 % de accuracy declarado) y MASSIVE (69,4 %).
- Moderacion de contenido: usar `yes_no` para decidir si un texto es seguro o toxico; el autor declara 75,2 % en Aegis y 76,7 % en Civil Comments, aunque advierte bajo rendimiento en discurso de odio.
- Deteccion de emociones: `choose` con etiquetas emocionales sobre GoEmotions (69,7 % de accuracy declarado).
- Control de agentes: decidir la siguiente accion o herramienta con opciones en texto plano, aprovechando el bajo coste en CPU para bucles de decision frecuentes.
- Analisis de satisfaccion del cliente: `score` con niveles "not at all", "somewhat", "very" para puntuar resenas o mensajes de soporte.
- Seleccion de traduccion: `choose` entre frases candidatas para identificar la traduccion correcta (69,3 % en MASSIVE).
- Filtrado de inferencia textual: `yes_no` o `choose` sobre pares de premisa e hipotesis (69,0 % en WANLI).

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados; el resultado de S1MB no se ha enviado al leaderboard):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| S1MB average (137 tests) | S1MB score | 23,95 |
| Topic, 64 languages (Davlan/sib200) | accuracy | 47,8 |
| Assistant topic, 51 languages (AmazonScience/massive) | accuracy | 69,4 |
| Bank intent, labels never trained (PolyAI/banking77) | accuracy | 62,0 |
| Intent (clinc/clinc_oos) | accuracy | 92,5 |
| Find the translation of a sentence (AmazonScience/massive) | accuracy | 69,3 |
| Emotion (google-research-datasets/go_emotions) | accuracy | 69,7 |
| Safe or unsafe (nvidia/Aegis-AI-Content-Safety-Dataset-2.0) | accuracy | 75,2 |
| Toxic or not (google/civil_comments) | accuracy | 76,7 |
| Inference (alisawuffles/WANLI) | accuracy | 69,0 |
| Helpfulness score (nvidia/HelpSteer2) | accuracy | 42,0 |
| Common sense (tau/commonsense_qa) | accuracy | 26,2 |

El autor declara ademas el resultado de S1MB ejecutado con el evaluador oficial (137 tests, 26.269 decisiones, ninguna fallida), sin enviarlo al leaderboard.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; 143 MB en fp16 y 36 MB en la version cuantizada minima, por lo que cabe en memoria de CPU o en cualquier GPU consumer.
- GPU recomendadas: no disponible (el modelo esta pensado para CPU; cualquier GPU moderna puede ejecutarlo).
- Cabe en GPU consumer: si, con margen amplio, dado su tamano.
- Opciones de despliegue: el autor proporciona el script `zeiko_decision.py` con las clases `Decider` y metodos `choose`, `yes_no`, `score` y `batch`, usando `torch`, `tokenizers`, `numpy`, `safetensors` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 860 preguntas en ingles por minuto en una CPU de 4 hilos (dato declarado por el autor).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, los modelos de clasificacion zero-shot multilingues habituales (por ejemplo, variantes de XLM-R o mDeBERTa) suelen tener cientos de millones de parametros, pero no se dispone de sus metricas en esta ficha para comparar de forma rigurosa.

## Limitaciones y advertencias

- Rendimiento bajo declarado en sentido comun (26,2 % en CommonsenseQA), etica y discurso de odio: en dos pruebas S1MB de odio encontro 0 de 50 textos de odio.
- Riesgo de error en etiquetas genericas: la model card muestra que con etiquetas amplias puede elegir la clase equivocada (por ejemplo, "delivery" en lugar de "billing" ante un cargo duplicado); conviene usar etiquetas especificas y preguntas claras.
- Presupuesto de contexto de 4.096 tokens compartido entre texto, pregunta y opciones; si se excede, se descarta el final del texto.
- No genera texto: no es adecuado para tareas generativas, conversacion abierta ni razonamiento multi-paso generativo.
- Licencia CC-BY-SA-4.0: permite uso comercial con atribucion y compartir igual; las obras derivadas deben distribuirse bajo la misma licencia.
- Es la primera version del modelo y los resultados no estan verificados de forma independiente; el resultado de S1MB no se ha enviado al leaderboard.
- No se detallan sesgos especificos ni composicion del dataset de entrenamiento en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Manukmiber/Zeiko-Decision-V1-72M
- Evaluador S1MB: https://github.com/hotchpotch/S1MB
- Dataset S1MB: https://huggingface.co/datasets/hotchpotch/s1mb-dataset
- Dataset SIB200: https://huggingface.co/datasets/Davlan/sib200
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset CLINC OOS: https://huggingface.co/datasets/clinc/clinc_oos
- Dataset GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- Dataset Aegis: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset Civil Comments: https://huggingface.co/datasets/google/civil_comments
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset CommonsenseQA: https://huggingface.co/datasets/tau/commonsense_qa
