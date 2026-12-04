# MaojieXu/WebPromptFilter-EdgeCoder-Multilingual-61M

## Resumen

WebPromptFilter-EdgeCoder-Multilingual-61M es un modelo de clasificación de tokens (token classification) especializado en la detección de inyecciones de prompt (prompt injection) en fragmentos de Markdown extraídos de páginas web. Lo desarrolla MaojieXu como un fine-tune del modelo base knowledgator/EdgeCoder-Multilingual-61M, un DeBERTa-v2 de aproximadamente 61 millones de parámetros, y se distribuye bajo licencia Apache 2.0. El modelo resuelve un problema concreto y creciente: la detección de instrucciones maliciosas incrustadas en contenido web que puede acabar en el contexto de un agente o de un sistema RAG.

El enfoque es deliberadamente ligero: en lugar de un LLM generativo, emplea un encoder DeBERTa-v2 con atención FlashDeBERTa para clasificar cada fragmento de línea como inyección o no. El input combina una tarea y fragmentos Markdown precedidos por tokens de máscara, y las puntuaciones de clasificación se leen en las posiciones de máscara, lo que permite mapear cada predicción de vuelta a la línea de origen. Esto lo hace adecuado para despliegue en el borde (edge) o en pipelines de preprocesado con requisitos de latencia y coste bajos.

El entrenamiento se realizó sobre la partición de entrenamiento del dataset BrowseSafe++ (perplexity-ai/browsesafe-plus-plus), con una división agrupada 90:10 de 29.500 pares y una época de entrenamiento. El checkpoint sin cuantizar reporta una precisión a nivel de línea del 97,21 %, recall del 95,99 % y F1 del 96,59 % a umbral 0,5 sobre las porciones supervisadas del test interno. La relevancia actual radica en que la inyección de prompt es una de las principales amenazas de seguridad en sistemas con agentes que navegan o consumen web, y este modelo ofrece un filtro barato y desplegable localmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder transformer) con FlashDeBERTa |
| Parametros totales | 60.964.098 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors sin cuantizar) |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de knowledgator/EdgeCoder-Multilingual-61M, que a su vez se basa en la arquitectura DeBERTa-v2 con la implementación FlashDeBERTa. Se trata de un encoder de 61 millones de parámetros orientado a clasificación de tokens, no a generación de texto. La tarea es la clasificación de fragmentos de línea (line-fragment prompt-injection classification): el input contiene una tarea y fragmentos Markdown precedidos por tokens de máscara, y el modelo emite puntuaciones en las posiciones de máscara que se mapean de vuelta a las líneas de origen.

El entrenamiento usó la partición de entrenamiento del dataset BrowseSafe++ (perplexity-ai/browsesafe-plus-plus), con una división agrupada 90:10 de 29.500 pares y un subconjunto de validación con grupos retenidos. Se entrenó durante una época, 5.204 pasos, microbatch de 3, cuatro pasos de acumulación de gradiente y AdamW con learning rate 2e-5. Las etiquetas se proyectan automáticamente. El test interno deriva de la partición de entrenamiento original, no del conjunto de test de evaluación upstream, y se excluyeron 56 páginas de test no resueltas. La model card advierte que algunas páginas de ataque no pudieron localizarse.

## Capacidades

- Clasificación de tokens a nivel de fragmento de línea para detectar inyecciones de prompt en contenido Markdown.
- Lectura de puntuaciones de clasificación en posiciones de máscara y mapeo de predicciones a líneas de origen.
- Procesamiento de pares tarea + fragmentos Markdown en una sola pasada.
- Capacidad multilingüe heredada del modelo base EdgeCoder-Multilingual (no detallada en la model card).
- Diseñado para despliegue ligero (edge) por su tamaño de 61 M de parámetros.
- No soporta tool calling, agentes ni generación de texto: es un clasificador, no un LLM generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Filtrado de contenido web en pipelines RAG: antes de inyectar páginas web en el contexto de un LLM, el modelo clasifica cada línea y descarta o marca las que contienen instrucciones inyectadas, reduciendo el riesgo de secuestro del prompt.
- Seguridad en agentes navegadores: un agente que lee páginas web puede pasar el contenido por este filtro para detectar inyecciones antes de ejecutar acciones, gracias a su bajo coste computacional y despliegue local.
- Preprocesado en sistemas de scraping: clasificar el Markdown extraído de páginas para separar contenido legítimo de instrucciones maliciosas antes de almacenarlo o indexarlo.
- Moderación de contenido generado por usuarios: detectar intentos de inyección en comentarios, issues o documentación Markdown enviada por terceros.
- Despliegue en el borde o en entornos con recursos limitados: sus 61 M de parámetros permiten ejecutarlo en CPU o GPU de consumo, integrándolo como paso previo a modelos mayores.
- Evaluación de seguridad de datasets: usar el clasificador para auditar corpus web y medir la prevalencia de inyecciones en una fuente concreta.
- Filtro en pasarelas de API: interceptar y marcar peticiones que contengan contenido web antes de reenviarlas a un LLM de mayor tamaño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision (nivel de linea, umbral 0,5) | 97,2058 % |
| Recall (nivel de linea, umbral 0,5) | 95,9864 % |
| F1 (nivel de linea, umbral 0,5) | 96,5922 % |

Resultados sobre las porciones supervisadas del test interno, excluyendo 56 páginas de test no resueltas. No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 61 M de parámetros (el repo ocupa 0,1 GB); en fp16 aproximadamente 0,12 GB.
- GPU recomendadas: cualquier GPU moderna; cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no necesita GPU dedicada.
- Cabe en GPU de consumo y también en CPU para inferencia en el borde.
- Opciones de despliegue: transformers (PyTorch) con FlashDeBERTa, ONNX Runtime, o exportación a otros runtimes de inferencia; no se documentan integraciones con vLLM, llama.cpp u Ollama (son para modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WebPromptFilter-EdgeCoder-Multilingual-61M | 60,96 M | no disponible | Clasificacion de inyeccion de prompt | Apache 2.0 | Hugging Face |
| knowledgator/EdgeCoder-Multilingual-61M (base) | 61 M | no disponible | Modelo base encoder multilingue | Apache 2.0 | Hugging Face |
| Modelos generativos tipo Llama/Guard | miles de millones | variable | Moderacion/seguridad generativa | variable | Hugging Face |

No se dispone de comparaciones directas de rendimiento con clasificadores alternativos de inyección de prompt en la información proporcionada.

## Limitaciones y advertencias

- El test interno deriva de la partición de entrenamiento original, no del conjunto de test de evaluación upstream, por lo que los resultados no garantizan generalización a todo el contenido web.
- Algunas páginas de ataque no pudieron localizarse durante el etiquetado, lo que puede introducir falsos negativos.
- Los resultados no establecen rendimiento sobre contenido web no etiquetado ni sobre instrucciones no supervisadas.
- Es un clasificador de tokens, no un LLM: no genera respuestas ni razona; su uso está acotado al filtrado.
- La model card no detalla sesgos conocidos ni cobertura lingüística concreta; el rendimiento multilingüe es incierto.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de entrenamiento (BrowseSafe++, partición de entrenamiento CC BY 4.0) impone atribución.
- El modelo tiene muy pocas descargas y likes (11 y 1), lo que sugiere poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/MaojieXu/WebPromptFilter-EdgeCoder-Multilingual-61M
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-Multilingual-61M
- Dataset BrowseSafe++: https://huggingface.co/datasets/perplexity-ai/browsesafe-plus-plus
- Contrato de input y evaluacion: https://github.com/MaojieXu/WebPLGuard/blob/main/research/README.md
