# brainfish/x-virality-model

## Resumen

X Virality Model es un modelo de clasificación tabular desarrollado por Brainfish que predice, antes de publicar, el rendimiento probable de un borrador de publicación en X (Twitter). No es un modelo de lenguaje: es un ensemble basado en LightGBM que combina características textuales hechas a mano, sentimiento y emoción, embeddings de texto reducidos por PCA, metadatos de la publicación y del perfil del autor, y un calendario de eventos públicos. Devuelve dos salidas: una probabilidad calibrada de que la publicación sea "viral" (definida como un rendimiento excepcional respecto al propio autor y a cuentas de tamaño similar ese mismo día) y una estimación mediana de impresiones con un intervalo conformal del 80%.

La versión 2.1 es el bundle por defecto, entrenado el 29 de noviembre de 2026 sobre 5.348 publicaciones; la versión 2.2 es una opción opt-in reentrenada el 1 de diciembre de 2026 sobre 13.337 publicaciones con la misma pipeline. La evaluación se realiza sobre un conjunto de test compartido de 2.428 publicaciones con 118 virales (tasa base del 4,86%). Es relevante para equipos de social media y marketing que quieran priorizar borradores o filtrar candidatos antes de publicar, sin depender de datos de engagement posteriores a la publicación.

El modelo está publicado con licencia MIT, en formato joblib (no safetensors ni GGUF), y su tamaño de repositorio es de 0,0 GB. No es un transformer ni un modelo generativo: es un artefacto de inferencia tabular con código Python asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ensemble tabular: LightGBM (clasificador `lgbm_reg_yrel` + regresor de impresiones), calibración Platt, PCA sobre embeddings, intervalos conformales |
| Parámetros totales | No disponible (modelo de árboles, no de parámetros densos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, no secuencia) |
| Tipos de cuantización | No disponible (no aplica a LightGBM; los árboles se serializan en joblib) |
| Idiomas soportados | Multilingüe y inglés (el embedding subyacente es `paraphrase-multilingual-MiniLM-L12-v2`) |
| Licencia | MIT |
| Formato de pesos | joblib (`virality_v2b.joblib`, `virality_v2c.joblib`) |

## Arquitectura y entrenamiento

La pipeline combina varias fuentes de características. Del texto se extraen rasgos hechos a mano (longitud, palabras, líneas, ratio de mayúsculas, recuentos de `!` y `?`, aperturas con pregunta o gancho, llamadas a la acción, formato de lista, números, emojis, hashtags, menciones, enlaces, inicio con `@`), puntuaciones VADER (compound, pos, neg, neu, abs) y tasas de emoción NRC (ira, anticipación, asco, miedo, alegría, tristeza, sorpresa, confianza, total). Además se usa un embedding de 384 dimensiones de `sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2` (ONNX vía `fastembed`, variante cuantizada de Qdrant) reducido a 32 componentes PCA.

Las características de publicación incluyen foto/vídeo/media, respuesta a otros, hilo (autorrespuesta), cita, hora de publicación en UTC codificada con seno y coseno, y fin de semana. Del autor se usa un perfil ligero: logaritmo de seguidores, verificado/tipo, logaritmo de seguidos, logaritmo de listas, ratio de seguidos y listas por cada 1.000 seguidores. El calendario de eventos aporta intensidad de día de noticias, coincidencia de palabras clave con eventos del día ±1 (especificidad y categoría) y festivos públicos de EE. UU., Reino Unido, India y Australia. El regresor de impresiones añade además PCA de embeddings de imagen y coincidencia con tendencias en vivo de X (neutro cuando no hay instantánea de tendencias).

La definición de viral es `y = log(1 + likes + reposts + replies + quotes)`; la línea base del autor es la media de `y` de sus publicaciones anteriores (sin look-ahead), contraída hacia la media del bucket de seguidores. Una publicación es viral si `y − baseline` está en el top 5% entre publicaciones del mismo bucket de seguidores (`<1k`, `1k–10k`, `10k–100k`, `100k–1M`, `1M+`) el mismo día de publicación, con retroceso a cohortes semanales o mensuales en días históricos dispersos. La calibración se realiza con Platt scaling y los intervalos de impresiones con split-conformal. El modelo no acepta datos de engagement en el momento de puntuar: solo entradas previas a la publicación.

## Capacidades

- Predicción de probabilidad calibrada de viralidad para un borrador de publicación en X, antes de publicarlo.
- Estimación mediana de impresiones con intervalo conformal del 80%.
- Ranking de borradores de un mismo autor entre sí (mejor en v2.2: precisión pairwise intra-autor de 0,662 frente a 0,630 en v2.1).
- Detección de virales con umbral de precisión/recall configurable (F1 y pantalla conformal al 80% de recall).
- Procesamiento de texto multilingüe e inglés mediante el embedding subyacente.
- Extracción de rasgos de sentimiento y emoción (VADER y NRC) a partir del texto.
- Uso de señales de contexto temporal y de calendario de eventos (festivos y noticias) para modular la predicción.
- Perfilado ligero del autor (seguidores, verificado, listas, ratio) para normalizar la predicción respecto a su propia línea base.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador tabular, no un modelo generativo.

## Casos de uso

- Priorización de borradores en un editor de social media: el equipo de contenido puntúa cada borrador antes de publicar y ordena la cola por P(viral) y por impresiones medianas, usando el intervalo conformal del 80% para decidir qué publicar primero.
- Filtrado de candidatos en un calendario editorial: con la pantalla conformal de alto recall (0,856–0,881 en test), se descartan borradores con baja probabilidad y se reserva la revisión humana para los que superan el umbral.
- Comparación A/B de variantes de un mismo tuit: la precisión pairwise intra-autor de v2.2 (0,662) permite elegir entre dos redacciones del mismo autor con una señal mejor que el azar.
- Planificación horaria: las características de hora UTC (seno/coseno) y fin de semana permiten estimar cómo cambia la probabilidad según la franja de publicación, útil para programar contenido.
- Ajuste de copy según emoción: las tasas NRC y VADER permiten experimentar con el tono (ira, sorpresa, confianza) y observar su efecto en la predicción antes de publicar.
- Contextualización por eventos: la coincidencia con el calendario de eventos y festivos permite decidir si un borrador se alinea con una noticia del día ±1 o con un festivo en EE. UU., Reino Unido, India o Australia.
- Análisis de cuentas de distinto tamaño: la normalización por bucket de seguidores permite evaluar cuentas de 200 seguidores y de 10M con el mismo criterio, útil en agencias que gestionan carteras heterogéneas.
- Monitorización de rendimiento esperado en un pipeline de contenido: el regresor de impresiones (Spearman 0,733 en v2.1) sirve como señal de planificación de alcance antes de la publicación.

## Benchmarks y rendimiento

Evaluación sobre conjunto de test compartido: 2.428 publicaciones, 118 virales (tasa base 4,86%), compuesto por publicaciones posteriores al 27 de noviembre de 2026 a las 16:10 UTC de autores vistos (1.229) y todas las publicaciones de 700 autores retenidos (1.199). Fuente: `model_v2c/metrics.json` → `test.test_all`.

| Métrica | v2.1 (por defecto) | v2.2 |
|---|---|---|
| ROC-AUC | 0,773 | 0,765 |
| PR-AUC | 0,162 | 0,148 |
| Precisión pairwise intra-autor | 0,630 | 0,662 |
| Spearman (score vs `y − baseline`) | 0,510 | 0,528 |
| Brier | 0,0438 | 0,0441 |
| ECE | 0,0142 | 0,0136 |
| Precisión @ top 5% | 0,207 | 0,198 |
| Precisión @ top 1% | 0,208 | 0,292 |
| Umbral F1 (precisión / recall en test) | 0,0924 (0,145 / 0,390) | 0,0801 (0,120 / 0,492) |
| Pantalla conformal 80% recall (precisión / recall) | 0,031 (0,086 / 0,881) | 0,0377 (0,087 / 0,856) |
| Solo publicaciones naturales (sin originales reposteados, n=2.314): ROC-AUC / PR-AUC | 0,751 / 0,093 | 0,744 / 0,083 |

Intervalo de confianza bootstrap al 90% por clúster de autor de v2.2 − v2.1: AUC [−0,026, +0,007], pairwise [+0,008, +0,056], Spearman [+0,003, +0,034]. v2.2 es fiablemente mejor para ordenar borradores de un mismo autor; v2.1 es ligeramente mejor (no significativo) en detección de virales, por lo que v2.1 sigue siendo el bundle por defecto.

Regresor de impresiones (test, n=2.402, escala log10): v2.1 Spearman 0,733, MAE 0,576, cobertura del intervalo del 80% de 76,3%; v2.2 Spearman 0,725, MAE 0,583, cobertura 79,6%.

ROC-AUC por bucket de seguidores (v2.1 / v2.2): <1k 0,798 / 0,809 · 1k–10k 0,797 / 0,809 · 10k–100k 0,857 / 0,803 · 100k–1M 0,778 / 0,783 · 1M+ 0,490 / 0,596 (n=231, 12 virales).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo son árboles LightGBM serializados en joblib más un embedding ONNX de 384 dimensiones. Cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Si se usa `fastembed` con ONNX Runtime, una GPU consumer pequeña (por ejemplo, RTX 3060) acelera el cálculo de embeddings, pero no es necesaria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer, aunque el despliegue habitual es en CPU.
- Opciones de despliegue: script `predict_v2.py` incluido en el repositorio; `joblib` + `lightgbm` en Python; `fastembed` u ONNX Runtime para los embeddings; servicio HTTP propio envolviendo el script. No aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de árboles con un embedding pequeño, la latencia esperada es de milisegundos por publicación en CPU, pero no se aporta una cifra medida.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de predicción de viralidad en X con la misma definición de objetivo y el mismo esquema de calibración. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X Virality Model v2.1 (Brainfish) | No aplica (árboles) | No aplica (tabular) | ROC-AUC 0,773; PR-AUC 0,162; ECE 0,0142 | MIT | Hugging Face |
| X Virality Model v2.2 (Brainfish) | No aplica (árboles) | No aplica (tabular) | ROC-AUC 0,765; PR-AUC 0,148; pairwise 0,662 | MIT | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El rendimiento en cuentas de más de 1M de seguidores es bajo: ROC-AUC de 0,490 en v2.1 y 0,596 en v2.2 con solo 231 publicaciones y 12 virales en test; las predicciones para cuentas muy grandes deben tratarse con cautela.
- La definición de viral es relativa al autor y al bucket de seguidores del mismo día, no un umbral absoluto de engagement; un resultado alto no implica alcance absoluto alto.
- El modelo solo acepta entradas previas a la publicación; no incorpora datos de engagement, lo que limita su uso para análisis posteriores.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración imperfecta: ECE de 0,0142–0,0136 y Brier de 0,0438–0,0441 indican buena calibración agregada, aunque la precisión @ top 5% es de solo 0,207–0,198.
- La cobertura del intervalo conformal del 80% para impresiones es de 76,3% en v2.1 y 79,6% en v2.2, por debajo del nominal en v2.1.
- El modelo se entrenó con datos hasta finales de noviembre de 2026; el calendario de eventos cubre del 1 de noviembre de 2024 al 28 de diciembre de 2026, por lo que fuera de ese rango las características de eventos quedan neutras.
- El embedding subyacente es multilingüe, pero la evaluación y las características hechas a mano (VADER, NRC, festivos de EE. UU., Reino Unido, India y Australia) están sesgadas hacia el inglés y esos mercados; el rendimiento en otros idiomas no está documentado.
- La licencia MIT permite uso comercial, pero el léxico NRC incluido tiene su propia atribución (Mohammad y Turney) que debe respetarse según la sección de datos de terceros de la model card.
- El repositorio tiene un tamaño de 0,0 GB y 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción externa ni de validación independiente.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es un error de categoría.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brainfish/x-virality-model
- Demo (Space): https://huggingface.co/spaces/brainfish/x-virality-demo
- Brainfish: https://www.brainfish.ai
- Perfil del autor del demo en X: https://x.com/ajainvivek
- Embedding subyacente: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Variante ONNX cuantizada del embedding: https://huggingface.co/Qdrant/paraphrase-multilingual-MiniLM-L12-v2-onnx-Q
