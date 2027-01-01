# charlesv11/dross-judge

## Resumen

Dross judge es un clasificador de texto en inglés diseñado para detectar "slop" en publicaciones de X (Twitter): engagement farming, hype vacío, spam y consejos copiados y pegados. Lo desarrolla charlesv11 y no es un modelo único, sino un conjunto (ensemble) de dos adaptadores LoRA sobre modelos grandes: uno sobre `google/gemma-4-31B` (que lee el texto del post junto con su contexto: cita, número de imágenes y posts anteriores del autor) y otro sobre `Qwen/Qwen3.8-27B` (que lee solo el texto). Ambos devuelven logits que se estandarizan y promedian para dar una puntuación única por post, donde valores más altos indican mayor probabilidad de slop.

El modelo está pensado como segunda opinión ("second look") para Dross, una extensión de navegador para X que usa un modelo pequeño en el dispositivo. Los adaptadores se ejecutan en un servidor propio, no en el navegador, y el autor advierte explícitamente de que no es un detector de IA: juzga cómo se lee un post, no quién o qué lo escribió.

Su relevancia radica en el enfoque: un ensemble multi-modelo con contexto de conversación (posts previos del autor, cita, imágenes) para reducir falsos positivos en la moderación de spam en redes sociales. La licencia Apache 2.0 y la disponibilidad pública de los adaptadores facilitan su integración, aunque los modelos base (Gemma y Qwen) no se incluyen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble de dos adaptadores LoRA (rango 32) con cabezas de puntuación sobre modelos transformer de gran escala: `google/gemma-4-31B` y `Qwen/Qwen3.8-27B` |
| Parámetros totales | No disponible (los adaptadores suman un tamaño de repo de 1,7 GB; los modelos base no se incluyen) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los adaptadores se cargan sobre los modelos base; el autor no documenta cuantizaciones específicas) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 (adaptadores y cabezas); ficheros Python bajo MIT (© 2026 Conifer) |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

Dross judge combina dos modelos base de gran tamaño mediante adaptadores LoRA de rango 32 entrenados con tasa de aprendizaje 0,0001. El adaptador sobre Gemma-4-31B lee el post junto con su contexto: texto, texto de la publicación citada, número de imágenes (de 1 a 4) y hasta cinco posts anteriores del mismo autor (ordenados del más reciente al más antiguo). El adaptador sobre Qwen3.8-27B lee únicamente el texto del post. Cada modelo produce una logit que se estandariza con los centros y escalas indicados por el autor —`(-0.6875, 1.8736)` para Gemma y `(-0.8438, 1.9926)` para Qwen— y la puntuación final es la media de ambos valores estandarizados:

`((gemma + 0.6875) / 1.8736 + (qwen + 0.8438) / 1.9926) / 2`

El entrenamiento utilizó posesiones en inglés puntuadas de 0 a 3 por dos modelos "AI readers" (Opus y Neon) siguiendo una guía escrita. Cada adaptador aprendió la media de las dos puntuaciones en tres pasadas. Qwen se entrenó con unos 19.000 posts; Gemma con los mismos 19.000 y unos 6.000 adicionales juzgados con su contexto. El texto de entrenamiento de Gemma incluía además el nombre de la cuenta y a quién respondía el post, aunque en evaluación no se usan esos datos. Para Gemma se variaron emojis y maquetación, de forma que apenas afectan a sus puntuaciones. Los posts provienen de colecciones públicas de Hugging Face, algunas sin licencia declarada, y no se publican ni los posts ni los veredictos.

## Capacidades

- Clasificación de texto en inglés para detectar spam, engagement bait y "slop" en publicaciones de X.
- Puntuación continua (logit estandarizado) por post, con umbrales calibrados para marcar (marcar a partir de -0.12) o retirar (a partir de 0.34).
- Uso de contexto enriquecido en el adaptador de Gemma: publicación citada, número de imágenes (1-4) y hasta cinco posts anteriores del autor.
- Procesamiento de posts largos: el autor recomienda pasar el texto completo, no solo el fragmento visible que muestra X (~280 caracteres antes de "Show more").
- Soporte de inferencia en servidor propio con PyTorch, Transformers, PEFT y flash-linear-attention.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni razonamiento multilingüe más allá de la clasificación en inglés.

## Casos de uso

- Filtrado de spam en el feed de X: integrar el ensemble en un servidor propio para procesar posts en lote y asignar una puntuación de slop; con el umbral -0.12 se marca el 89 % del slop con solo el 2,1 % de posts finos marcados según las métricas del autor.
- Segunda opinión para una extensión de navegador: Dross usa un modelo pequeño en el dispositivo; únicamente el 20 % de los posts que despiertan dudas se envían a este ensemble, lo que eleva el slop retirado del 57 % al 75 % con menos falsos positivos.
- Clasificación y ordenación de contenido para moderadores humanos: ordenar posts por puntuación y permitir que una persona revise los casos, mostrando el motivo para poder deshacer la decisión, tal como recomienda el autor.
- Investigación sobre engagement farming: etiquetar corpus públicos de X en inglés para analizar prevalencia y evolución de spam y hype vacío.
- Detección de spam contextualizado por cuenta: el adaptador de Gemma permite incorporar hasta cinco posts previos del autor para distinguir spam sistemático de posts puntuales.
- Auditoría de calidad en plataformas o herramientas de terceros: usar las puntuaciones como indicador preliminar en pipelines de anotación, siempre con supervisión humana.

## Benchmarks y rendimiento

El autor reporta una evaluación única sobre 4.226 posts públicos en inglés de 2026 no vistos en entrenamiento (650 de ellos slop), ponderada a una mezcla ordinaria con un 4,3 % de slop. Se marcan a partir de -0.12 y se retiran a partir de 0.34.

| Configuración | Slop marcado | Slop retirado | Posts finos marcados | Posts finos retirados |
|---|---|---|---|---|
| Dross en el dispositivo | 83 % | 57 % | 6,4 % | 2,1 % |
| Con segunda opinión en 1 de cada 5 posts | 85 % | 75 % | 1,9 % | 0,8 % |
| Dross judge en todos los posts | 89 % (85-92) | 79 % (73-84) | 2,1 % | 0,8 % |

Umbrales y estimaciones del autor:

| Umbral | Posts finos por encima (estimación) | Slop por encima (estimación) |
|---|---|---|
| 0.34 | 1 % | 82 % |
| -0.12 | 3 % | 92 % |
| -0.36 | 5 % | 95 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Memoria gráfica estimada: unos 120 GB de VRAM para ejecutar ambos modelos en precisión estándar (el autor sugiere una H200 o dos tarjetas de 80 GB, usando `device=1` para el segundo modelo).
- GPU recomendadas: H200; dos GPU de 80 GB (A100, H100 o similares); el autor no documenta alternativas de menor VRAM.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) sin cuantización agresiva; no se ofrecen cuantizaciones documentadas.
- Opciones de despliegue: servidor propio con PyTorch, Transformers (versiones fijadas en la model card: torch==2.16.0, transformers==5.27.1, peft==0.22.0, flash-linear-attention==0.6.2) y `huggingface_hub` para descargar los pesos; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores de slop/engagement bait en X con ensemble de modelos grandes y LoRA), ni características de alternativas que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- El juicio proviene de dos modelos ("Opus" y "Neon") que enseñaron al clasificador y también formaron parte del conjunto de prueba; comparte su sesgo estilístico y ningún humano ha revisado los veredictos.
- Tendencia a degradarse con el tiempo: sus posts más recientes son de julio de 2026, por lo que pierde precisión en posts nuevos salvo que aprenda de ejemplos recientes.
- Solo está entrenado y evaluado con posts en inglés de X; en otros idiomas u otras plataformas su comportamiento se desconoce.
- No se ha medido si perjudica de forma desproporcionada a dialectos del inglés o a hablantes de inglés como segunda lengua.
- Los posts anteriores del autor sesgan la puntuación: con `earlier` el modelo juzga en parte la cuenta y no solo el post.
- El rendimiento con el fragmento visible de un post largo (los ~280 caracteres que muestra X antes de "Show more") no se ha medido; el autor recomienda pasar el texto completo.
- No debe usarse para sancionar cuentas, decidir qué pueden leer otras personas ni como evidencia sobre una persona; se recomienda su uso para ordenar, filtrar o etiquetar con supervisión humana.
- Requisitos de hardware muy elevados (~120 GB de VRAM) y adaptadores sin cuantizaciones documentadas, lo que limita su despliegue a entornos con GPU de gran memoria.
- Los posts de entrenamiento provienen de colecciones públicas de Hugging Face, algunas sin licencia declarada, por lo que el estatus legal de los datos de entrenamiento no está completamente documentado.
- No es un detector de IA: juzga el estilo del post, no su autoría.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/charlesv11/dross-judge
- Modelo base Gemma: https://huggingface.co/google/gemma-4-31B
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
