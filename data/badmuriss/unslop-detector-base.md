# badmuriss/unslop-detector-base

## Resumen

unslop-detector-base es un clasificador de texto disenado para detectar texto generado por IA en portugues brasileno, con soporte secundario para ingles. Lo desarrolla el autor independiente badmuriss como parte de unslop, una habilidad de escritura para agentes de IA, y se construye mediante fine-tuning de Fakespot's RoBERTa AI-text-detection-v1 sobre aproximadamente 45.000 textos en portugues e ingles. Con 124,6 millones de parametros, es un modelo compacto de tipo encoder (RoBERTa base) que devuelve una probabilidad de estilo IA frente a humano.

El modelo resuelve un problema concreto: la mayoria de detectores de texto IA estan entrenados predominantemente en ingles y rinden mal en portugues. unslop-detector-base se evalua especificamente en conjuntos portugueses (IberAuTexTification, Samambas, DetectRL-X) y mejora de forma sustancial al modelo de partida en esos dominios. Su salida es una probabilidad de estilo, no una prueba de autoria, y el autor insiste en que no debe usarse como un si o un no binario.

Es relevante ahora porque incluye una copia ONNX con cuantizacion int8 (126 MB) que se ejecuta en el navegador con transformers.js y en CPU con onnxruntime, lo que permite desplegar deteccion de texto IA en entornos sin GPU. Ademas, el autor publico un protocolo de evaluacion previo al entrenamiento con conjuntos de test fijados de antemano, una practica poco habitual en este nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa base (transformer encoder) |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (aprox. 300 palabras en portugues) |
| Tipos de cuantizacion | int8 dinamica (MatMul y Gather, per channel) en la copia ONNX; pesos completos en safetensors |
| Idiomas soportados | portugues (brasileno, con presencia de portugues europeo en datos humanos) e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8) |

## Arquitectura y entrenamiento

La arquitectura es un encoder RoBERTa base con cabeza de clasificacion binaria (etiquetas ai y human), derivada de fakespot-ai/roberta-base-ai-text-detection-v1. El modelo lee 512 tokens y produce dos puntuaciones; la probabilidad P(AI) es la que se usa para ranking y umbralizado.

El entrenamiento uso el dataset unslop-detector-data: textos humanos y de IA en portugues del split train de DetectRL-X (generados por DeepSeek-V3, Gemini 2.5 Flash, GPT-4o y Qwen-Max, con siete variantes que incluyen pulido, parafraseo y retrotraduccion), una porcion en ingles del mismo conjunto, entradas de blog brasilenas de C4 (2019) como texto humano adicional y unos 330 textos escritos por Claude Code y Codex CLI. Cada texto es un recorte aleatorio de 40 a 400 palabras. El objetivo de entrenamiento fue suavizado: 0,5 x etiqueta real + 0,5 x la media de P(AI) de tres detectores populares del Hub (desklib v1.01, Fakespot RoBERTa y tropa-mini), lo que mantiene al modelo cerca del criterio de esos detectores mientras aprende portugues. Hiperparametros: learning rate 2e-5, batch 16, 2 epocas, 512 tokens, 6% warmup, weight decay 0,01, bf16, semilla 2026, checkpoint con menor perdida de validacion en el paso 4.000. El entrenamiento completo tardo unos 11 minutos en una RTX 4070 SUPER. La copia ONNX aplica cuantizacion int8 dinamica y desplaza P(AI) una media de 0,018 respecto al modelo completo, manteniendo el 99% de los textos del mismo lado del umbral 0,5.

## Capacidades

- Clasificacion binaria de texto como generado por IA o escrito por humano, con probabilidad asociada.
- Deteccion especifica en portugues brasileno, con rendimiento evaluado en varios conjuntos independientes.
- Soporte de ingles como idioma secundario, mantenido en el mix de entrenamiento.
- Puntuacion por fragmentos: admite dividir textos largos en trozos de hasta 300 palabras y promediar ponderando por numero de palabras.
- Puntuacion por parrafos de 40 palabras o mas (implementado en unslop_detect.py y en el Space).
- Ejecucion en navegador y Node con transformers.js (dtype q8) y en CPU con onnxruntime, sin necesidad de GPU.
- Integracion con la libreria transformers mediante pipeline de text-classification.
- No soporta tool calling, agentes, vision ni audio: es un clasificador puro.

## Casos de uso

- Moderacion de contenido en foros y comunidades en portugues: puntuar publicaciones y priorizar para revision humana aquellas con P(AI) alta, usando el score como ranking y no como decision automatica.
- Control de calidad editorial: detectar parrafos que suenan generados por IA en articulos enviados por colaboradores, aprovechando la puntuacion por parrafo de 40 palabras o mas.
- Filtrado de datasets de entrenamiento: descartar o marcar textos sinteticos en corpus portugueses antes de usarlos para entrenar otros modelos, con la ventaja de que la inferencia en CPU es barata.
- Deteccion en el navegador: integrar el modelo ONNX int8 (126 MB) en una extension o web para avisar al usuario mientras escribe o pega texto, sin enviar datos a un servidor.
- Analisis de estilo en herramientas para escritores: senalar los fragmentos con mayor probabilidad de estilo IA para que el autor los reescriba, dentro del flujo de la habilidad unslop.
- Investigacion sobre deteccion en portugues: usar el modelo como linea base reproducible, dado que el protocolo de evaluacion y los conjuntos de test estan publicados.
- Monitorizacion de resenas o comentarios: clasificar lotes de resenas de producto o comentarios en portugues para detectar campanas de texto generado, combinando el score con otras senales.

## Benchmarks y rendimiento

Resultados reportados por el autor (ROC-AUC, con el porcentaje de textos humanos marcados entre parentesis). El umbral se fijo en validacion para marcar el 5% de textos humanos: P(AI) >= 0,285 en portugues y 0,539 en ingles.

| Conjunto de test | unslop-detector-base | Fakespot RoBERTa (partida) |
|---|---|---|
| IberAuTexTification, portugues (modelos 2023, textos cortos) | 0,749 (21%) | 0,704 (17%) |
| Samambas, portugues (ChatGPT, DeepSeek, Gemini, dos modelos abiertos) | 0,925 (10%) | 0,714 (11%) |
| COLING 2025 Task 1, ingles | 0,957 (6%) | 0,966 (3%) |
| DetectRL-X test, portugues (misma fuente que entrenamiento) | 0,999 (2%) | 0,920 (1%) |

En validacion (2.270 textos, mismas fuentes que entrenamiento) alcanzo AUC 0,993 y un 4,2% de textos humanos por encima de 0,5, frente a 0,848 y 24,7% del modelo de partida. En Samambas, el AUC por generador va de 0,837 (dolphin-2.9-portuguese) a 0,974 (ChatGPT). Los tres primeros conjuntos no participaron en entrenamiento, eleccion de checkpoint ni umbrales, y la evaluacion se ejecuto una sola vez.

## Requisitos de hardware

- VRAM para inferencia en fp32: aproximadamente 0,5 GB; en bf16/fp16, unos 0,25 GB. Cabe holgadamente en cualquier GPU consumer.
- La copia ONNX int8 ocupa 126 MB y funciona en CPU con onnxruntime y en navegador con transformers.js.
- GPU recomendadas: ninguna en particular; una RTX 4070 SUPER basta para entrenar en 11 minutos, y para inferencia cualquier GPU con 1 GB o mas es suficiente.
- Cabe en GPU consumer (RTX 3060, RTX 4060, GTX 1660, etc.) y en CPU.
- Opciones de despliegue: transformers (pipeline), onnxruntime, transformers.js, text-embeddings-inference (segun tags), y el script unslop_detect.py del repositorio.
- Latencia y throughput: no se publican cifras; por el tamano (124M parametros, 512 tokens) se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unslop-detector-base | 124,6M | 512 tokens | Deteccion IA en portugues e ingles | Apache 2.0 | Hugging Face, ONNX |
| fakespot-ai/roberta-base-ai-text-detection-v1 | ~125M | 512 tokens | Deteccion IA, principalmente ingles | Apache 2.0 (heredada) | Hugging Face |
| desklib v1.01 | no disponible | no disponible | Deteccion IA, ingles | no disponible | Hugging Face |
| tropa-mini | no disponible | no disponible | Deteccion IA | no disponible | Hugging Face |

La comparativa directa con desklib v1.01 y tropa-mini no puede completarse porque la informacion disponible no incluye sus especificaciones tecnicas ni sus resultados en los mismos conjuntos. Frente a Fakespot RoBERTa, del que deriva, unslop-detector-base mejora en los conjuntos portugueses (Samambas 0,925 frente a 0,714; DetectRL-X 0,999 frente a 0,920) y queda ligeramente por debajo en el conjunto ingles de COLING 2025 (0,957 frente a 0,966).

## Limitaciones y advertencias

- El lado humano de los datos mezcla portugues brasileno y europeo, mientras que el lado IA es casi todo brasileno; las grafias europeas pueden empujar la puntuacion hacia humano.
- Por debajo de 40 palabras hay demasiada poca senal; esos scores deben tratarse como ruido.
- Mide estilo, no autoria: una persona con registro formal y plantillado puede puntuar alto, y texto IA editado a mano puede puntuar bajo.
- La mitad del objetivo de entrenamiento provino de otros tres detectores, por lo que sus puntos ciegos se heredan en parte.
- El entrenamiento cubre modelos de 2024 y 2025; texto de modelos mas recientes puede puntuar de forma distinta.
- El umbral no viaja bien: en texto portugues nuevo el modelo marca entre el 10% y el 21% de textos humanos en lugar del 5%. Debe usarse para ordenar textos y localizar parrafos, no como decision binaria.
- El score no es prueba de autoria y no debe ser motivo para acusar a alguien de usar IA.
- Licencia Apache 2.0, la del modelo base; el data card lista la licencia de cada fuente de entrenamiento, que conviene revisar para uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badmuriss/unslop-detector-base
- Modelo base: https://huggingface.co/fakespot-ai/roberta-base-ai-text-detection-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/badmuriss/unslop-detector-data
- Repositorio unslop: https://github.com/badmuriss/unslop
- Protocolo de evaluacion: https://github.com/badmuriss/unslop/blob/main/bench/PROTOCOL.md
- Space de demostracion: https://huggingface.co/spaces/badmuriss/unslop
- Seccion de comparativa de detectores en el README: https://github.com/badmuriss/unslop#can-a-detector-trained-here-read-portuguese-better
