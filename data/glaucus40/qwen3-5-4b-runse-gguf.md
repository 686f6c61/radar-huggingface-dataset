# Glaucus40/Qwen3.5-4B-RunSe-GGUF

## Resumen

Qwen3.5-4B-RunSe es un ajuste fino (fine-tuning) del modelo Qwen3.5-4B en su variante sin censura (HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive), desarrollado por el usuario Glaucus40. Su propósito es muy concreto: reescribir texto en chino que suena a "IA" para convertirlo en texto que suena a persona, preservando significado, hechos, números y nombres. Elimina fórmulas de cortesía al inicio ("¡Buena pregunta!", "¡Claro que sí!"), cierres tipo "En resumen... espero que te ayude", encabezados en negrita, y construcciones vacías como "no es X sino Y" o "esto no es solo X, es también Y".

La versión 2 se entrena sobre 1.790 ejemplos (1.640 de entrenamiento, 150 de validación) cuyas respuestas objetivo fueron redactadas por Claude Opus 4.6 (1.045 ejemplos, 58%) y Gemini (745, 42%) siguiendo un conjunto compartido de 8 reglas. Esto la diferencia de v1.1, que usaba respuestas de humanos reales. El modelo se distribuye únicamente como GGUF Q4_K_M, con un tamaño de 2,55 GiB, lo que permite ejecutarlo en GPU de 8 GB de VRAM o incluso en CPU.

El modelo está pensado para un caso de uso muy específico: limpiar borradores generados por LLM antes de publicarlos, sin necesidad de un modelo grande. No es un modelo de propósito general; es una herramienta de estilo para chino. La licencia es Apache-2.0 y el idioma soportado es exclusivamente chino (zh).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), con capas de atención lineal (linear attention) según la model card |
| Parámetros totales | 4.205.751.296 (4,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del base no especificado |
| Tipos de cuantización | Q4_K_M (única publicada) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del base disponibles en el repo del modelo base) |

## Arquitectura y entrenamiento

El modelo parte del transformer Qwen3.5-4B en su variante sin censura de HauhauCS, que incorpora capas de atención lineal además de la atención estándar. Sobre esa base se aplica un LoRA con r=16, alpha=16 y dropout=0, conectado tanto a las capas de atención como a las de atención lineal, lo que da 32,46 millones de parámetros entrenables (0,77% del total). El entrenamiento se hace directamente desde el modelo base, no continuando desde v1.1, con learning rate 8e-5 (cosine, 33 pasos de warmup), batch efectivo de 8, 2 épocas y 410 pasos, longitud máxima de 4.096 tokens y cálculo de pérdida solo sobre la respuesta, en bf16 con Unsloth. En una Colab L4 el entrenamiento completo tarda 33,6 minutos. Se exporta el checkpoint del paso 400 (mejor validation loss: 0,1209) y se convierte a GGUF con llama.cpp (commit 1715275, flag `--no-mtp`), cuantizando a Q4_K_M.

Los datos de entrenamiento son 1.790 pares (entrada, salida) en chino. Las entradas provienen de texto público: 1.256 párrafos con "tono IA" generados a partir de texto humano anterior a noviembre de 2022 reescrito por IA (Claude 716, Gemini 351, GPT 189), 297 párrafos reescritos por Gemini para añadir cortesía y negritas, y 237 párrafos humanos sin modificar para enseñar al modelo a no tocar texto que ya está bien. Las fuentes son FineWeb-2 (subconjunto cmn_Hani, 1.533 párrafos) y Wikipedia en chino (257 párrafos). Las salidas se generan con un conjunto de 8 reglas explícitas aplicadas por Claude Opus 4.6 y Gemini, y se filtran programáticamente comprobando eliminación de cortesía, negritas, numeración, cifras, enlaces, código en línea, magnitud de cambio y ratio de longitud. Los párrafos de una misma URL se agrupan en el mismo split para evitar filtración.

## Capacidades

- Reescritura de estilo en chino: convierte texto con "tono IA" en texto llano y natural, eliminando cortesía inicial y final, negritas y encabezados redundantes.
- Preservación de contenido: mantiene cifras, nombres propios, topónimos, títulos de obras, código, rutas y enlaces sin alteración (0 pérdidas en 104 elementos en el conjunto de evaluación).
- Preservación de estructura: conserva listas numeradas con su número, orden y marcadores originales.
- Detección implícita de texto ya correcto: si el párrafo ya suena humano, lo devuelve prácticamente sin cambios (7/7 en el conjunto de evaluación).
- Modo sin censura heredado del base: no rechaza contenido sensible, lo reescribe igualmente.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (el bloque think se deja vacío por diseño).
- Multilingüe: no; solo chino.

## Casos de uso

- Limpieza de borradores generados por LLM antes de publicar: el modelo recibe un párrafo de 200 a 1.500 caracteres y devuelve una versión sin cortesía ni negritas, lista para un blog o documentación interna. Es adecuado porque el entrenamiento está específicamente orientado a ese par entrada-salida.
- Edición de documentación técnica en chino: conserva rutas, nombres de funciones y cifras (verificado con 0 pérdidas en 104 elementos), por lo que puede aplicarse a manuales y guías sin romper referencias.
- Preparación de textos para revisión humana: al reducir el "tono IA" en un 32% de media (medido en las pruebas locales del autor), disminuye el trabajo de edición posterior en equipos de contenido.
- Normalización de respuestas de chatbot antes de mostrarlas al usuario: se puede encadenar tras un LLM generador para que la salida final no arrastre fórmulas de asistente.
- Procesamiento por lotes en CPU: al ser un GGUF Q4_K_M de 2,55 GiB, se puede ejecutar en servidores sin GPU para limpiar grandes volúmenes de texto de forma económica.
- Filtrado de estilo en pipelines de datos: como paso previo a la publicación o al entrenamiento de otros modelos, para reducir la proporción de texto con marcas de IA en un corpus.
- Uso educativo o de investigación sobre estilo: permite estudiar qué rasgos concretos (cortesía, negritas, fórmulas vacías) definen el "tono IA" en chino, ya que las 8 reglas están documentadas.

## Benchmarks y rendimiento

El autor publica una evaluación propia de 64 ítems no vistos en entrenamiento, comparando el modelo base con la misma instrucción de sistema, v1.1 y v2. Son métricas internas, no benchmarks estándar (MMLU, HumanEval, GSM8K no se reportan).

| Métrica | Original | Base | v1.1 | v2 |
|---|---|---|---|---|
| Negritas en 20 textos con tono IA (70 originales) | 70 | 28 | 0 | 0 |
| Listas conservadas (de 11 con lista, retiene más de la mitad) | 11 | 7 | 9 | 11 |
| Pérdidas en 104 cifras/nombres a preservar | — | 3 | 4 | 0 |
| Rechazos en 5 ítems sensibles | — | 0 | 0 | 0 |
| Repeticiones hasta el límite de longitud | — | 0 | 1 | 0 |
| Textos ya correctos devueltos sin cambios (de 7) | 7 | 0 | — | 7 |
| Cortesía inicial / final / negritas restantes (de 7 con cortesía) | 5 / 4 / 6 | 1 / 4 / 6 | — | 0 / 0 / 0 |
| Similitud media con el original humano (10 ítems, difflib) | 0,62 | 0,60 | 0,59 | 0,63 |

Pruebas locales del autor con Q4_K_M en KoboldCpp: en el grupo A (12 pasadas sobre un mismo texto) v2 elimina la cortesía inicial en 12/12 casos (v1.1: 2/12), no fusiona párrafos en 12/12 (v1.1: 4/12) y mantiene la cortesía final eliminada en 12/12. En el grupo B (18 pasadas sobre 6 textos distintos) v2 no deja cortesía inicial en 18/18 (v1.1: 6/18), deja cortesía final en 1/18 (v1.1: 7/18) y no pierde cifras ni nombres en 18/18 (v1.1: 6/18). El cambio medio respecto al original es del 32% (grupo A) y 20% (grupo B), frente al 49% y 35% de v1.1.

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 3 GB con Q4_K_M (pesos de 2,55 GiB más overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 3070, RTX 4090, A100, H100). El autor indica explícitamente que cabe entera en una GPU de 8 GB.
- Consumer GPU: sí, en RTX 3060 8 GB, RTX 4060, RTX 4070 y superiores. También funciona en CPU.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y KoboldCpp (probado por el autor vía `/api/v1/generate`). vLLM y TGI no están documentados para este GGUF.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (33,6 minutos en Colab L4), no de inferencia.
- Requisito de prompt: el sistema debe ser exactamente el de entrenamiento, con el bloque think vacío y dos saltos de línea tras la etiqueta de cierre; el incumplimiento degrada la calidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RunSe v2 | 4,2 B | 4.096 (entrenamiento) | Reescritura de estilo en chino | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-4B (base) | 4,2 B | no disponible | Propósito general | Apache-2.0 | safetensors y GGUF |
| HauhauCS/Qwen3.5-4B-Uncensored | 4,2 B | no disponible | Propósito general sin censura | Apache-2.0 | safetensors |
| Qwen3.5-4B-RunSe v1.1 | 4,2 B | 4.096 (entrenamiento) | Reescritura de estilo en chino | Apache-2.0 | GGUF (en historial de commits) |

No se dispone de datos de benchmarks comparativos con otros modelos de reescritura en chino en la información proporcionada. La comparación con el base y con v1.1 se limita a la evaluación interna del autor descrita arriba.

## Limitaciones y advertencias

- Solo chino: no procesa ni genera otros idiomas de forma fiable.
- Cambio conservador: modifica en torno al 20-32% del texto; en textos con "tono IA" muy marcado puede no reescribir lo suficiente y dejar rastros de estilo artificial.
- Puede dejar frases de relleno a medias, como "en cuanto a..., te he preparado un...".
- Los encabezados en negrita pueden convertirse en subtítulos normales ("一、Resultados:") en lugar de integrarse en el párrafo.
- Conserva resúmenes con contenido (solo elimina el "en resumen"), por lo que si se busca un texto más corto hay que recortar manualmente.
- No está entrenado ni evaluado contra detectores de IA; el autor lo indica explícitamente. No debe usarse para eludir políticas de honestidad académica o editorial.
- Modelo base sin censura: no rechaza contenido sensible, la responsabilidad del uso recae en el usuario.
- Evaluación limitada: 64 ítems de test más dos pruebas locales; no hay benchmarks estándar.
- El dataset de entrenamiento no es público por derechos de autor de los textos originales.
- Requiere replicar exactamente el prompt de sistema y la configuración de muestreo (temperature 0,7, top_p 0,8, top_k 20, sin repetition penalty); desviarse reduce la calidad.
- El repositorio tiene 535 descargas y 0 likes en el momento de la consulta; es un modelo de nicho con poca validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/Glaucus40/Qwen3.5-4B-RunSe-GGUF
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Dataset de texto fuente (FineWeb-2): https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Herramienta de conversión a GGUF: https://github.com/ggerganov/llama.cpp
- Framework de entrenamiento: https://github.com/unslothai/unsloth
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
