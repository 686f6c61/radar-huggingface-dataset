# Hdatf/hdatf-Decision-4B-ko-v1

## Resumen

hdatf-Decision-4B-ko-v1 es un modelo de decisión de 4B parámetros desarrollado por LabChin, el equipo de investigación de HDATF (Hyundai ATF), y publicado el 4 de diciembre de 2026. No es un modelo generativo al uso: en lugar de producir texto libre, recibe una situación (texto e imágenes, hasta cuatro por petición) junto con un conjunto de opciones y devuelve una distribución de probabilidad sobre ellas. Está afinado mediante LoRA sobre Adjudex-4B v7, que a su vez se construye sobre Qwen3.5-4B.

Su relevancia reside en la especialización: cubre tres tipos de pregunta (elección múltiple con hasta 255 opciones, sí/no y puntuación en escalas de 2 a 10 niveles) y está optimizado para el idioma coreano, un nicho con pocos modelos dedicados. Con 4.539.265.536 parámetros y pesos BF16 de aproximadamente 9,1 GB, ocupa un segmento de tamaño contenido que permite desplegarlo en GPUs de gama alta para consumidores.

El modelo se posiciona como componente de evaluación y enrutamiento (llm-as-a-judge, clasificación zero-shot) más que como asistente conversacional. Su licencia Apache 2.0 y la conservación del NOTICE del modelo base facilitan su integración en producción, aunque el autor advierte de que no se han publicado mediciones de latencia, memoria de inferencia ni versiones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5-4B (modelo base Adjudex-4B v7), con adaptador LoRA para coreano |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en la configuración; el servidor incluido acepta hasta 8.192 tokens por pregunta y rechaza entradas mayores sin truncar |
| Tipos de cuantizacion | no disponible; solo se publican pesos BF16 (no hay GGUF, 4-bit ni 8-bit) |
| Idiomas soportados | coreano (ko) e inglés (en) |
| Licencia | Apache 2.0 (con NOTICE del modelo base) |
| Formato de pesos | safetensors (BF16, ~9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Adjudex-4B v7, un modelo construido sobre Qwen3.5-4B, y añade un ajuste LoRA con datos de decisión en coreano. Mantiene intacto el codificador de imágenes del modelo base: según la model card, los hashes de los 297 tensores del codificador coinciden con los del original. La entrada admite texto e imágenes en formato PNG, JPEG o WEBP como data URLs, con límites de 8 MB y 16 millones de píxeles por imagen; el servidor reescala cada imagen a un recuento total de píxeles entre 256×256 y 2048×2048.

El entrenamiento en coreano utilizó secuencias de hasta 3.072 tokens y se apoyó en conjuntos de datos como skt/kobest_v1, KorQuAD/squad_kor_v1, klue/klue, miracl/miracl y e9t/nsmc. La innovación principal no está en la arquitectura sino en la interfaz de salida: el modelo no genera texto, sino una probabilidad por opción, lo que lo convierte en un clasificador de decisiones calibrado. La model card no detalla el volumen total de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Decisión sobre opciones múltiples: hasta 255 alternativas por consulta, con una probabilidad asignada a cada una.
- Preguntas de sí/no (tipo "noul") con salida probabilística.
- Puntuación en escalas de 2 a 10 niveles (tipo "score").
- Entrada multimodal: texto más hasta cuatro imágenes por petición.
- Clasificación zero-shot mediante la pipeline declarada.
- Evaluación como juez (llm-as-a-judge) y enrutamiento de decisiones.
- Capacidades multilingües limitadas a coreano e inglés.
- No genera texto libre: su salida es exclusivamente una distribución de probabilidad sobre las opciones.

## Casos de uso

- Moderación y clasificación de contenido en coreano: el modelo puede recibir un texto y un conjunto de etiquetas de política y devolver la probabilidad de cada una, lo que permite fijar umbrales de revisión humana de forma explícita.
- Enrutamiento de consultas en atención al cliente: dada una pregunta y una lista de departamentos o intenciones, devuelve la distribución de probabilidad sobre cada categoría, integrable en un sistema de triaje previo a un modelo generativo.
- Evaluación automática de respuestas (llm-as-a-judge): con la escala de 2 a 10 niveles, puede puntuar la calidad de salidas de otros modelos en pipelines de evaluación continua.
- Verificación de imágenes con pregunta binaria: al aceptar hasta cuatro imágenes, sirve para tareas de sí/no sobre capturas, documentos escaneados o fotografías, siempre que la decisión se formule como elección entre opciones.
- Análisis de encuestas y datos etiquetados: la salida probabilística y las métricas de calibración publicadas (ECE 0,0304 en Typed Decisions) lo hacen adecuado para agregar decisiones con incertidumbre cuantificada.
- Filtrado previo en sistemas RAG: clasificar si un fragmento recuperado responde a la consulta (sí/no) antes de pasarlo a un generador, reduciendo coste y alucinaciones en la etapa final.
- Investigación en decisión multimodal en coreano: su condición de modelo especializado y de licencia abierta permite reproducir y comparar experimentos sobre los índices Korean Jev Decision Index y Decision Index.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Notas |
|---|---|---|---|
| Korean Jev Decision Index v0.2 | score (score.py oficial) | 72,02 | 82.452 preguntas; verificado: no |
| Decision Index 0.3 (suite pública) | score (kit oficial) | 67,63 | 140.178 preguntas; 30 rechazadas por superar 8.192 tokens y contadas como error; verificado: no |
| Typed Decisions (test, 400 casos / 2.000 decisiones) | exactitud | 0,6905 | Puesto 33 de 50 modelos en la tabla zero-shot |
| Typed Decisions | KL | 0,1993 | Menor es mejor |
| Typed Decisions | Brier | 0,1053 | Menor es mejor |
| Typed Decisions | ECE | 0,0304 | Menor es mejor |

El autor señala que en Decision Index 0.3 el modelo queda 0,38 puntos por debajo de su modelo base Adjudex-4B v7 (68,01), y que supera a diez modelos de decisión públicos coreanos comparados con las mismas preguntas, el mismo código de corrección y la misma GPU. No hay resultados publicados de benchmarks de visión.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida por el autor; los pesos BF16 ocupan 9.078.531.072 bytes (~9,1 GB), por lo que se necesita al menos esa cifra más el espacio de activaciones y del codificador de imágenes.
- GPU recomendadas: el autor solo documenta el entorno de evaluación, una partición MIG 1g.45gb de una NVIDIA B200 en BF16. Las especificaciones mínimas no se han medido.
- GPU de consumo: no confirmado; por tamaño de pesos, una GPU con 16 GB o más podría alojar los pesos BF16, pero no hay validación publicada.
- Opciones de despliegue: el repositorio incluye un servidor HTTP propio (source/src/autojev). No se ha publicado integración con vLLM, llama.cpp, Ollama o TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdatf-Decision-4B-ko-v1 | 4,54B | 262.144 (servidor: 8.192) | Decisión probabilística multimodal, coreano | Apache 2.0 | Pesos safetensors en HF |
| Adjudex-4B v7 (modelo base) | ~4B | no disponible | Decisión, multilingüe | no disponible | HF (newsbang/adjudex-4b-v7) |
| Qwen3.5-4B (raíz) | ~4B | no disponible | Generación multimodal | no disponible | HF |
| Modelos de decisión públicos coreanos (10 comparados) | no disponible | no disponible | Decisión | no disponible | no disponible |

La comparación cuantitativa disponible se limita al índice coreano: el modelo supera a los diez modelos públicos coreanos de decisión evaluados con el mismo protocolo, y queda 0,38 puntos por debajo de Adjudex-4B v7 en el índice global.

## Limitaciones y advertencias

- No genera texto libre; cualquier caso de uso que requiera respuestas redactadas necesita un modelo generativo adicional.
- El contexto efectivo del servidor incluido es de 8.192 tokens, muy por debajo del límite de configuración de 262.144; las entradas más largas se rechazan y, en la evaluación global, se contabilizaron como errores.
- El rendimiento en visión no está medido: no hay puntuación en Vision Decision Index ni en pruebas de imagen equivalentes.
- Solo se publican pesos BF16; no hay cuantizaciones, por lo que el ahorro de memoria vía 4-bit u 8-bit no está validado y podría degradar la calibración.
- Los resultados de benchmarks están marcados como no verificados (verified: false) y proceden del propio autor.
- El soporte de idiomas se limita a coreano e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración: las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Sesgos: la model card no documenta análisis de sesgo; al entrenarse con corpus coreanos (KLUE, KorQuAD, NSMC, MIRACL), puede heredar sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE del modelo base; conviene revisar las condiciones de Adjudex-4B v7 y Qwen3.5-4B.
- No hay inferencia alojada en Hugging Face: el despliegue exige descargar los pesos y ejecutar el servidor propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hdatf/hdatf-Decision-4B-ko-v1
- Modelo base: https://huggingface.co/newsbang/adjudex-4b-v7
- Resultados del Decision Index: https://huggingface.co/datasets/Hdatf/decision-index-results/tree/main/runs/hdatf-decision-4b-ko-v1
- Korean Jev Decision Index: https://huggingface.co/datasets/bzantium/korean-jev-decision-index
- Decision Index 0.3 (leaderboard): https://huggingface.co/datasets/multimodalart/decision-index-leaderboard
- Dataset skt/kobest_v1: https://huggingface.co/datasets/skt/kobest_v1
- Dataset KorQuAD/squad_kor_v1: https://huggingface.co/datasets/KorQuAD/squad_kor_v1
- Dataset klue/klue: https://huggingface.co/datasets/klue/klue
- Dataset miracl/miracl: https://huggingface.co/datasets/miracl/miracl
- Dataset e9t/nsmc: https://huggingface.co/datasets/e9t/nsmc
