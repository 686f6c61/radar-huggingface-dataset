# deerfieldgreen/kitsune-decider-laya-0.1

## Resumen

kitsune-decider-laya-0.1 es un ajuste fino (fine-tune) del modelo `convaiinnovations/laya`, desarrollado por el usuario deerfieldgreen, orientado a la clasificación de noticias financieras en inglés. El modelo parte de un encoder `answerdotai/ModernBERT-large` combinado con la cabeza de puntuación por marcadores de Laya, y se ha entrenado para responder cuatro preguntas tipadas sobre cada artículo: sentimiento alcista/bajista, identificación del ticker principal, materialidad de la noticia y probabilidad de movimiento de precio superior al 1% en la siguiente sesión bursátil.

El modelo se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,8 GB, lo que sugiere pesos en formato safetensors compatibles con la librería `laya`. Su relevancia es limitada: se trata de un artefacto de investigación con un corpus de evaluación muy reducido (13 artículos y 39 preguntas) y un veredicto de puerta de calidad (gate) fallido, por lo que no está pensado para uso en producción ni como base para decisiones de inversión.

La propuesta técnica es interesante como patrón: clasificación multi-cabeza con probabilidades calibradas y enrutamiento por confianza a revisión humana. Sin embargo, la calibración no se ha ajustado correctamente en varias cabezas y el rendimiento en la identificación de ticker (macro F1 de 0,5111 frente al mínimo de 0,8) queda lejos de los umbrales definidos por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large) con cabeza de puntuación por marcadores de Laya |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite del encoder Laya); entrada truncada a 2.500 caracteres antes de tokenizar |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `laya`) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura de Laya: un encoder `answerdotai/ModernBERT-large` acoplado a una cabeza de puntuación por marcadores que responde preguntas tipadas con distribuciones de probabilidad. El ajuste fino se realizó sobre Apple Silicon (MPS) con la librería `laya.train`, durante 3 épocas, con micro-lote de 1 y acumulación de gradiente de 64, tasa de aprendizaje de 2,5e-05 para el encoder y 1e-04 para la cabeza, weight decay de 0,01, pérdida soft cross-entropy, `calib_frac` de 0,1 y checkpointing de gradiente activado.

Los datos de entrenamiento combinan el dataset SEntFiN (licencia MIT), un corpus de Twitter (licencia MIT, aunque el texto está sujeto a los términos de X/Twitter) y artículos de noticias RSS raspados de Yahoo Finance y otros medios. Las etiquetas son en parte generadas por un LLM profesor y en parte heurísticas (`label_with_llm.py`, `bootstrap_labels.py`), por lo que la accuracy del modelo mide en realidad su acuerdo con ese profesor. El texto de entrada se construye como titular más cuerpo limpio, limitado a 2.500 caracteres y después a los 512 tokens del encoder.

## Capacidades

- Clasificación de sentimiento financiero (alcista/bajista) sobre noticias en inglés.
- Identificación del ticker principal al que se refiere un artículo, dentro de un universo fijo de tickers.
- Estimación de materialidad de la noticia mediante una puntuación continua.
- Predicción de probabilidad de que el precio se mueva ±1% en la siguiente sesión bursátil (señal de relevancia, no de retorno).
- Salida con probabilidades por cabeza, lo que permite enrutar respuestas de baja confianza a revisión humana mediante `min_confidence`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No soporta visión ni audio.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Triaje de noticias financieras en un pipeline de investigación: el modelo clasifica titulares y cuerpos de noticias sobre un universo fijo de tickers y permite priorizar qué artículos revisar primero según su materialidad estimada.
- Enrutamiento a analistas humanos: usando las probabilidades por cabeza y el umbral `min_confidence`, los artículos con baja confianza se derivan a revisión manual, reduciendo el volumen de lectura sin eliminar el control humano.
- Etiquetado asistido de corpus históricos: para construir datasets de sentimiento financiero en inglés, el modelo puede preetiquetar artículos que después se validan manualmente, aprovechando su naturaleza de investigación.
- Monitorización de sentimiento sectorial: agregando las predicciones de sentimiento sobre noticias de un conjunto de tickers, se puede obtener una señal descriptiva del tono informativo de un sector concreto.
- Filtrado de ruido en feeds RSS: el modelo puede descartar artículos con baja materialidad o sin ticker identificable antes de que lleguen a un sistema de análisis más costoso.
- Estudio de calibración y evaluación de modelos: sirve como ejemplo reproducible de un pipeline de clasificación multi-cabeza con calibración por temperatura y puertas de calidad, útil para investigadores que diseñen sistemas similares.

## Benchmarks y rendimiento

Los datos de evaluación proceden del propio informe de puerta de calidad del autor, con un tamaño de muestra insuficiente (13 artículos, 39 preguntas) y sin intervalos de confianza fiables.

| Métrica | Resultado | Umbral | Veredicto |
|---|---|---|---|
| materiality.mae | 0,6154 | máx. 0,7 | pasa |
| sentiment.mae | 0,2308 | máx. 0,6 | pasa |
| primary_symbol.macro_f1 | 0,5111 | mín. 0,8 | falla |
| Diferencia de accuracy (no inferioridad) | +0,3846 (IC 95%: +0,1538 a +0,5897) | ≥ -0,01 | pasa |
| Tamaño de muestra | 13 artículos / 39 preguntas | mín. 150 artículos | falla |
| Calibración market_impact (ECE) | no medida | medida | falla |
| Veredicto global de la puerta | FAIL | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,8 GB, lo que sugiere que el modelo cabe holgadamente en GPUs de consumo, aunque el tamaño exacto de parámetros no se especifica.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en precisión completa o media, dado el tamaño del repositorio.
- Cabe en GPU de consumo: probablemente sí (RTX 3060, RTX 4060, RTX 4090), aunque no hay datos confirmados.
- Opciones de despliegue: la librería `laya` es el método documentado (`laya.load` con `device="cpu"` o GPU); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kitsune-decider-laya-0.1 | no disponible | 512 tokens | Clasificación financiera multi-cabeza | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | no disponible | 512 tokens | Clasificación genérica por marcadores | no disponible | Hugging Face |
| FinBERT | ~110M | 512 tokens | Sentimiento financiero | Apache 2.0 | Hugging Face |

La comparación con FinBERT es la más directa por tarea (sentimiento financiero en inglés), aunque kitsune-decider-laya-0.1 añade cabezas de ticker y materialidad. No se dispone de datos de rendimiento comparables entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Corpus de evaluación muy pequeño (13 artículos, 39 preguntas), insuficiente para extraer conclusiones estadísticas fiables; el propio autor marca la puerta de calidad como FAIL.
- El macro F1 de identificación de ticker (0,5111) está muy por debajo del umbral de 0,8, lo que limita su utilidad para esa tarea.
- Las etiquetas de `market_impact` no están ancladas a precios reales en todos los casos; deben tratarse como señal de relevancia, no como pronóstico de retorno.
- Las etiquetas provienen en parte de un LLM profesor, por lo que la accuracy mide acuerdo con ese profesor y no verdad objetiva.
- Los artículos largos se truncan (2.500 caracteres y después 512 tokens), ignorando hechos que aparecen al final del texto.
- Varias temperaturas de calibración no se han ajustado (choice, noul), por lo que las probabilidades pueden ser demasiado confiadas.
- El modelo solo funciona en inglés y sobre un universo fijo de tickers; no cubre redes sociales ni otros idiomas.
- No debe usarse como base para decisiones de inversión ni como asesoramiento financiero; es un artefacto de investigación.
- El texto de las noticias raspadas es contenido con copyright de terceros y no se redistribuye con el modelo.
- El enrutamiento por confianza reduce errores pero no los elimina; los elementos enrutados requieren revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/deerfieldgreen/kitsune-decider-laya-0.1
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Encoder base: https://huggingface.co/answerdotai/ModernBERT-large
- Dataset SEntFiN: no disponible como enlace directo en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
