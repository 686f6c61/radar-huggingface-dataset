# badmuriss/unslop-detector-large

## Resumen

unslop-detector-large es un clasificador binario de texto generado por IA, especializado en portugues de Brasil aunque tambien evaluado en ingles. Lo desarrolla el autor independiente badmuriss como parte de unslop, una herramienta de escritura para agentes de IA, y parte del detector desklib/ai-text-detector-v1.01, uno de los mas descargados del Hub en esta tarea, al que afina sobre unos 45.000 textos en portugues e ingles.

El modelo resuelve un problema concreto: los detectores genericos disponibles en el Hub rinden mal sobre portugues, especialmente frente a generadores recientes. Con 434 millones de parametros y arquitectura DeBERTa-v3-large, el autor reporta mejoras sustanciales de ROC-AUC en conjuntos de prueba en portugues (de 0,774 a 0,960 en Samambas, de 0,785 a 0,826 en IberAuTexTification) manteniendo el rendimiento en ingles (0,938 a 0,959 en COLING 2025 Task 1).

Es relevante ahora porque cubre un hueco idiomatico poco atendido y porque el autor publica un protocolo de evaluacion previo al entrenamiento con conjuntos de prueba reservados. La salida es una probabilidad de estilo, no una prueba de autoria, y el propio autor advierte que no debe usarse como un si o un no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (transformer encoder), mean pooling sobre tokens y una capa lineal de salida |
| Parametros totales | 434.013.185 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (aproximadamente 300 palabras en portugues) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,7 GB) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del detector original de desklib: un encoder DeBERTa-v3-large del que se descarta la cabeza de modelado enmascarado y se sustituye por mean pooling sobre los tokens (ponderado por la mascara de atencion) seguido de una capa lineal que produce un unico logit. La probabilidad final es la sigmoide de ese logit. La clase `DesklibAIDetectionModel` no forma parte de `transformers`, por lo que hay que definirla antes de cargar los pesos.

El entrenamiento usa el dataset unslop-detector-data: textos humanos y de IA en portugues del split `train` de DetectRL-X (generados con DeepSeek-V3, Gemini 2.5 Flash, GPT-4o y Qwen-Max, en siete variantes que incluyen pulido, parafrasis y traduccion inversa), una porcion en ingles del mismo conjunto, entradas de blog brasilenas de C4 (2019) como texto humano adicional y unos 330 textos escritos por Claude Code y Codex CLI. Cada muestra es un recorte aleatorio de entre 40 y 400 palabras. El objetivo de entrenamiento es una mezcla: 0,5 x etiqueta real + 0,5 x media de las probabilidades de tres detectores populares del Hub (desklib v1.01, Fakespot RoBERTa y tropa-mini), lo que introduce destilacion parcial de sus sesgos.

Hiperparametros: learning rate 1e-5, batch 16 (8 x 2 de acumulacion), una epoca, 512 tokens, 6 % de warmup, weight decay 0,01, bf16, gradient checkpointing, semilla 2026, AdamW de 8 bits y matriz de embeddings congelada. El entrenamiento cupo en una GPU de 12 GB compartida con el escritorio y tardo unos 80 minutos en una RTX 4070 SUPER. Se eligio el checkpoint de menor perdida de validacion (paso 1.500 de 2.829). En validacion (2.270 textos de las mismas fuentes que el entrenamiento) alcanzo AUC 0,9985 con un 2,2 % de textos humanos por encima de 0,5, frente a 0,820 y 11,8 % del modelo de partida.

## Capacidades

- Clasificacion binaria de texto: devuelve una probabilidad P(AI) de que un fragmento haya sido generado por IA.
- Deteccion sobre portugues de Brasil, con evaluacion separada en ingles.
- Robustez frente a distintos generadores: en Samambas el AUC por generador va de 0,930 (dolphin-2.9-portuguese) a 0,993 (ChatGPT).
- Deteccion de variantes de reescritura: el entrenamiento incluye pulido, parafrasis y traduccion inversa.
- Puntuacion por fragmentos: textos largos se dividen en trozos de hasta 300 palabras y se promedian ponderando por numero de palabras.
- Integracion en scripts: el repositorio unslop incluye `scripts/unslop_detect.py` para ejecutarlo junto al modelo base.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un clasificador.

## Casos de uso

- Moderacion de contenido en plataformas en portugues: puntuar articulos o comentarios y usar la probabilidad para priorizar revision humana, no para decidir automaticamente, dado que el umbral deriva entre dominios.
- Control de calidad editorial: detectar parrafos que suenan a IA en textos enviados a publicacion y senalar los fragmentos con mayor puntuacion para reescritura.
- Investigacion academica sobre deteccion de texto generado: el protocolo publico y los conjuntos de prueba reservados permiten reproducir la evaluacion y comparar con otros detectores.
- Filtrado de datasets de entrenamiento: descartar o marcar muestras sospechosas de generacion sintetica en corpus en portugues antes de usarlos para entrenar otros modelos.
- Analisis forense de estilo como senal auxiliar: combinar la puntuacion con metadatos y revision humana en investigaciones de autoria, nunca como prueba unica.
- Integracion en herramientas de escritura asistida: el proyecto unslop lo usa para que un agente revise y "desinfle" su propio texto antes de entregarlo.
- Clasificacion por lotes en CPU o GPU modesta: al ser un encoder de 434 millones de parametros, puede procesar lotes en una GPU de consumo o en CPU con paciencia.

## Benchmarks y rendimiento

Resultados reportados por el autor (ROC-AUC, con el porcentaje de textos humanos marcados entre parentesis):

| Conjunto de prueba | unslop-detector-large | desklib v1.01 (partida) |
|---|---|---|
| IberAuTexTification, portugues (modelos de 2023, textos cortos) | 0,826 (25 %) | 0,785 (24 %) |
| Samambas, portugues (ChatGPT, DeepSeek, Gemini, dos modelos abiertos) | 0,960 (10 %) | 0,774 (21 %) |
| COLING 2025 Task 1, ingles | 0,959 (5 %) | 0,938 (4 %) |
| DetectRL-X test, portugues (misma fuente que el entrenamiento) | 1,000 (3 %) | 0,866 (3 %) |

El umbral se fijo en validacion como el valor que marca el 5 % de textos humanos: P(AI) >= 0,277 en portugues y 0,490 en ingles. Los tres primeros conjuntos no participaron en entrenamiento, eleccion de checkpoint ni umbrales, y la evaluacion se ejecuto una sola vez. En validacion interna: AUC 0,9985 y 2,2 % de textos humanos por encima de 0,5.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,9-1,0 GB para los pesos, mas memoria para activaciones y batch; con 2-4 GB es suficiente.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4070 SUPER (la usada para entrenar), RTX 4090, e incluso en CPU con latencia mayor.
- GPU de datacenter (A100, H100) solo justificables para procesar grandes volumenes en paralelo.
- Despliegue: `transformers` con la clase personalizada, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles de forma oficial; el autor indica que sirve para GPU o CPU con paciencia y que el entrenamiento completo cupo en 12 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unslop-detector-large | 434 M | 512 tokens | Detector pt/en afinado sobre desklib | MIT | Hugging Face |
| desklib/ai-text-detector-v1.01 | no disponible | 512 tokens (arquitectura DeBERTa) | Detector generico, base del anterior | no disponible en la informacion | Hugging Face |
| unslop-detector-base | no disponible | no disponible | Version pequena del mismo autor para navegador o portatil | no disponible en la informacion | Hugging Face |
| Fakespot RoBERTa | no disponible | no disponible | Detector usado como referencia en el objetivo de entrenamiento | no disponible en la informacion | Hugging Face |

En los conjuntos reportados, unslop-detector-large supera a desklib v1.01 en las cuatro pruebas, con la mayor diferencia en Samambas (0,960 frente a 0,774) y en DetectRL-X (1,000 frente a 0,866). La comparacion con Fakespot RoBERTa y tropa-mini no se detalla en la informacion disponible.

## Limitaciones y advertencias

- La puntuacion mide estilo, no autoria: un texto humano con registro formal y plantillado puede puntuar alto, y un texto de IA editado a mano puede puntuar bajo. No debe usarse para acusar a nadie de usar IA.
- El umbral no generaliza: en texto portugues nuevo el modelo marca entre el 10 % y el 25 % de textos humanos en lugar del 5 % fijado en validacion. Conviene usar la puntuacion para ordenar textos, no como decision binaria.
- Por debajo de 40 palabras hay demasiada poca senal; esas puntuaciones deben tratarse como ruido.
- Mezcla de variantes: el lado humano de los datos combina portugues brasileno y europeo, mientras que el lado de IA es casi todo brasileno; las grafias europeas pueden empujar la puntuacion hacia "humano".
- El objetivo de entrenamiento incluye al 50 % la media de tres detectores, de modo que sus puntos ciegos se heredan parcialmente.
- El entrenamiento cubre modelos de 2024 y 2025; textos de modelos mas recientes pueden puntuar de forma distinta.
- La clase de modelo no esta en `transformers`; hay que definirla manualmente, lo que complica el despliegue estandar.
- No hay datos publicados de sesgos por subgrupo, latencia ni throughput.
- Licencia MIT, compatible con uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/badmuriss/unslop-detector-large
- Dataset de entrenamiento: https://huggingface.co/datasets/badmuriss/unslop-detector-data
- Modelo base: https://huggingface.co/desklib/ai-text-detector-v1.01
- Modelo hermano pequeno: https://huggingface.co/badmuriss/unslop-detector-base
- Repositorio unslop: https://github.com/badmuriss/unslop
- Protocolo de evaluacion: https://github.com/badmuriss/unslop/blob/main/bench/PROTOCOL.md
- Comparativa completa de detectores: https://github.com/badmuriss/unslop#can-a-detector-trained-here-read-portuguese-better
