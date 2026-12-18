# mfurkanakinci/ARIF-Decision-1

## Resumen

ARIF Decision 1 es un modelo de clasificación de texto y respuesta a preguntas de opción múltiple para turco, desarrollado por mfurkanakinci como proyecto independiente y publicado bajo la licencia Bilge Community 1.0. Se construye mediante ajuste fino de BILGEM-AI/Bilge-embedding-1B, un codificador bidireccional de 16 capas con unos 1.269 millones de parámetros. Su particularidad es que responde varias preguntas sobre un mismo pasaje turco en un único forward pass: para cada pregunta puntúa las opciones disponibles y devuelve la opción seleccionada junto con la probabilidad de cada alternativa.

El modelo no genera texto libre ni explicaciones: es un cabezal de decisión que solo puede elegir entre las opciones que recibe. Admite tres tipos de pregunta en una misma petición: opción múltiple (`choice`, mínimo dos opciones), binaria (`noul`, con orden fijo Hayır/Evet) y ordinal (`score`, de 2 a 16 niveles ordenados). Esta combinación lo hace útil para extracción estructurada de señales sobre reseñas o documentos, como identificar un aspecto, marcar si hay un problema y valorar satisfacción en una escala.

Técnicamente incorpora un módulo denominado CORTEX v47 que lee los embeddings de entrada y la capa 11, ejecuta 12 pasos internos una vez por petición y suma el resultado en las posiciones de respuesta tras la capa 16, antes de la normalización final. Todos los pesos residen en un único archivo safetensors, sin adaptadores separados, y existe un motor en Rust (ARIF Decision Engine) para ejecución local en CPU sin Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto bidireccional de 16 capas basado en Bilge-embedding-1B, con cabezal de decisión y módulo CORTEX v47 |
| Parametros totales | 1.269.201.045 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no declara ventana máxima; los ejemplos de latencia usan entradas de 66 a 337 tokens) |
| Tipos de cuantizacion | INT8 y FP32 documentados en la evaluación de latencia con OpenVINO; no se listan otras cuantizaciones |
| Idiomas soportados | Turco (tr) |
| Licencia | Bilge Community 1.0 (license: other) |
| Formato de pesos | safetensors (archivo único, 6,4 GB de tamaño de repositorio) |

## Arquitectura y entrenamiento

ARIF Decision 1 parte de Bilge-embedding-1B, un codificador bidireccional de 16 capas, y le añade un cabezal de decisión. El codificador procesa conjuntamente el pasaje, las preguntas y las opciones. Para preguntas de opción múltiple, el cabezal puntúa cada opción en su propio marcador de fin; para preguntas binarias y ordinales, puntúa todas las opciones en un único marcador de fin de pregunta. El módulo CORTEX v47 lee los embeddings de entrada y la capa 11, calcula 12 pasos internos una vez por petición y añade el resultado en las posiciones de respuesta después de la capa 16, antes de la normalización final.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se describen innovaciones de decodificación especulativa ni atención lineal. El único detalle técnico adicional es que todos los pesos están almacenados en un único archivo safetensors y que no se necesita ningún adaptador separado.

## Capacidades

- Clasificación de texto y respuesta a preguntas de opción múltiple sobre pasajes en turco en un solo forward pass.
- Preguntas de opción múltiple (`choice`) con al menos dos opciones, cada una con descripción corta opcional.
- Preguntas binarias (`noul`) con orden fijo: Hayır (No) seguido de Evet (Yes).
- Preguntas ordinales (`score`) con 2 a 16 niveles ordenados.
- Combinación de los tres tipos de pregunta en una misma petición sobre un mismo pasaje.
- Devolución de la opción seleccionada, su índice basado en cero y las probabilidades de todas las opciones en el orden de entrada.
- No genera texto libre ni explicaciones; solo selecciona entre las opciones recibidas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al turco según los metadatos del modelo.

## Casos de uso

- Extracción estructurada de reseñas de producto: en una sola petición se puede preguntar qué característica se discute (opción múltiple), si el reseñador reporta un problema (binaria) y su nivel de satisfacción en una escala predefinida (ordinal). El modelo devuelve las tres respuestas con sus probabilidades.
- Moderación y triaje de contenido en turco: clasificar comentarios o tickets en categorías predefinidas y marcar indicadores binarios (por ejemplo, si hay queja o solicitud de reembolso) sin generar texto, lo que reduce el riesgo de respuestas inventadas.
- Enrutamiento de tickets de soporte: usar preguntas de opción múltiple para asignar un ticket a un departamento y preguntas ordinales para estimar urgencia en una escala de 2 a 16 niveles, todo en un único paso de inferencia.
- Anotación asistida de corpus turcos: el modelo puntúa opciones predefinidas por el anotador y devuelve probabilidades por opción, útiles para priorizar revisión humana o para medir acuerdo.
- Evaluación de encuestas y cuestionarios: convertir respuestas abiertas o pasajes en respuestas ordinales y binarias consistentes, aprovechando que el orden de las opciones binarias es fijo (Hayır/Evet).
- Despliegue en entornos sin GPU: el motor en Rust (ARIF Decision Engine) permite ejecutar el modelo localmente en CPU sin Python; con OpenVINO INT8 sobre un Intel Xeon a 2,20 GHz y seis hilos, la latencia mediana es de 380,4 ms y el percentil 95 de 700,1 ms para peticiones de 66 a 337 tokens.
- Filtrado previo en pipelines de búsqueda o RAG en turco: dado un pasaje recuperado, comprobar con preguntas binarias y de opción múltiple si es relevante o si contiene la información buscada antes de pasar a un modelo generativo.

## Benchmarks y rendimiento

La model card publica precisión (accuracy) sobre el conjunto de test completo de tres benchmarks en turco:

| Modelo | TurkReason (5.107) | ARC-TR Challenge (1.171) | HakemBench (4.275) |
|---|---:|---:|---:|
| ARIF Decision 1 | 60,94 % | 41,50 % | 52,56 % |
| Jev 1.13 | 87,86 % | 93,68 % | 86,11 % |
| Microsoft Decision 1.1 | 90,07 % | 93,77 % | 85,38 % |
| Karpo Decision 0,8B | 62,01 % | 41,67 % | 60,70 % |
| Karpo Decision 2B | 71,71 % | 63,11 % | 65,82 % |
| Karpo Decision 4B | 81,79 % | 84,63 % | 78,43 % |
| UfakZeka Karar | 29,94 % | 21,69 % | 71,25 % |
| BTX24 Bilge 1B | 44,63 % | 30,32 % | 46,01 % |
| Qwen3.5-4B | 66,71 % | 74,89 % | 76,58 % |
| Bilge 9B Base FP8 | 66,85 % | 65,76 % | 50,85 % |

ARIF Decision 1 acertó 3.112, 486 y 2.247 preguntas respectivamente. En HakemBench, las preguntas sobre un mismo pasaje se agruparon en 2.346 peticiones y las puntuaciones ordinales debían coincidir exactamente. Los resultados de Jev, UfakZeka Karar y Qwen se calcularon a partir de predicciones publicadas; para BTX24, las respuestas binarias y ordinales se presentaron como opciones etiquetadas. La model card advierte de que algunos resultados se vieron durante el desarrollo.

En latencia de CPU, con OpenVINO 2026.5.1 e INT8 sobre un Intel Xeon a 2,20 GHz con seis hilos, el modelo tardó 380,4 ms de mediana y 700,1 ms en el percentil 95 en 48 peticiones (66 a 337 tokens), medidas individualmente tras cuatro llamadas de calentamiento y excluyendo carga del modelo y tokenización. Las versiones INT8 y FP32 eligieron las mismas respuestas en las 48 peticiones. Con el motor en Rust en memoria, la mediana fue de 376,1 ms con seis hilos y 375,0 ms con doce, incluyendo parseo de entrada y tokenización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1.269 millones de parámetros, en FP32 serían unos 5,1 GB de pesos y en INT8 unos 1,3 GB, pero son estimaciones a partir del tamaño, no cifras publicadas.
- GPU recomendadas: no se documentan GPU específicas en la model card.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de pesos sería viable en tarjetas con 8 GB o más en INT8, pero no hay validación publicada.
- Opciones de despliegue: motor ARIF Decision Engine en Rust para ejecución local en CPU sin Python; OpenVINO 2026.5.1 con compilación INT8 y FP32; pesos en safetensors con código personalizado (`custom_code`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 380,4 ms y percentil 95 de 700,1 ms en CPU Xeon a 2,20 GHz con seis hilos (OpenVINO INT8); mediana de 376,1 ms con el motor Rust en memoria. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | TurkReason | ARC-TR Challenge | HakemBench | Licencia |
|---|---|---:|---:|---:|---:|---|
| ARIF Decision 1 | 1,27 B | Codificador bidireccional + cabezal de decisión | 60,94 % | 41,50 % | 52,56 % | Bilge Community 1.0 |
| Karpo Decision 0,8B | 0,8 B | Decisión (familia MachinePulseAI) | 62,01 % | 41,67 % | 60,70 % | No disponible |
| Karpo Decision 2B | 2 B | Decisión (familia MachinePulseAI) | 71,71 % | 63,11 % | 65,82 % | No disponible |
| BTX24 Bilge 1B | 1 B | Embedding 1B con cabezal MLP INT4 G32 | 44,63 % | 30,32 % | 46,01 % | No disponible |
| Bilge 9B Base FP8 | 9 B | Modelo base fusionado en FP8 | 66,85 % | 65,76 % | 50,85 % | No disponible |

Frente a Karpo Decision 0,8B, de tamaño comparable, ARIF Decision 1 queda ligeramente por debajo en TurkReason y HakemBench y prácticamente igual en ARC-TR Challenge. Frente a BTX24 Bilge 1B, también de 1 B y derivado de Bilge, ARIF obtiene resultados superiores en los tres benchmarks. Los modelos de mayor tamaño (Karpo 2B/4B, Jev 1.13, Microsoft Decision 1.1, Qwen3.5-4B) superan a ARIF en los tres conjuntos. La model card no ofrece datos de contexto ni de licencia de los modelos comparados.

## Limitaciones y advertencias

- El modelo solo puede seleccionar una opción que reciba; si la respuesta no está entre las opciones, no puede indicarlo salvo que se incluya una opción explícita como "No consta en el pasaje".
- Las probabilidades reflejan los puntajes relativos de las opciones disponibles; una probabilidad alta no garantiza una respuesta correcta.
- No genera texto libre ni explicaciones, por lo que no sirve para tareas generativas.
- Idioma limitado al turco según los metadatos; no se documenta rendimiento en otros idiomas.
- La licencia Bilge Community 1.0 es de tipo `other` y las condiciones de uso comercial deben consultarse en https://bilge.gov.tr/license; no se detallan restricciones concretas en la información disponible.
- La model card advierte de que algunos resultados de benchmarks se vieron durante el desarrollo, lo que puede introducir sesgo de selección.
- No se documentan sesgos conocidos, riesgo de alucinación (limitado por no generar texto) ni límites de longitud de contexto.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta y fue creado en diciembre de 2026, por lo que la validación comunitaria es inexistente.
- Requiere `custom_code` para cargarse, lo que implica ejecutar código del repositorio y revisar su procedencia antes de usarlo en producción.
- El tamaño del repositorio (6,4 GB) es notablemente mayor que el de los pesos en FP32 (unos 5,1 GB), lo que sugiere artefactos adicionales no detallados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mfurkanakinci/ARIF-Decision-1
- Modelo base Bilge-embedding-1B: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge Community 1.0: https://bilge.gov.tr/license
- Motor ARIF Decision Engine (Rust): https://github.com/mfurkanakinci/arif-decision-engine
- Implementación CORTEX v47: https://github.com/jacksonjp0311-gif/cortex-artificial-cognition
- Dataset TurkReason: https://huggingface.co/datasets/umutcaned/turkreason
- Dataset ARC-TR: https://huggingface.co/datasets/malhajar/arc-tr
- Dataset HakemBench: https://huggingface.co/datasets/ufakai/HakemBench
- Predicciones publicadas de UfakZeka Karar: https://github.com/ufakai/ufakzeka-karar
- Jev 1.13: https://docs.typesafe.ai/models
- Microsoft Decision 1.1: https://openrouter.ai/microsoft/microsoft-decision-1.1
- Karpo Decision 0,8B: https://huggingface.co/MachinePulseAI/karpo-decision-0.8B
- Karpo Decision 2B: https://huggingface.co/MachinePulseAI/karpo-decision-2B
- Karpo Decision 4B: https://huggingface.co/MachinePulseAI/karpo-decision-4B
- UfakZeka Karar: https://ufakzeka.com/en/ufakzeka-karar
- BTX24 Bilge 1B: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-Decision-MLP-INT4-G32
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Bilge 9B Base FP8: https://huggingface.co/DeepZeka/DeepZeka-Bilge-9B-Base-Fused-FP8
