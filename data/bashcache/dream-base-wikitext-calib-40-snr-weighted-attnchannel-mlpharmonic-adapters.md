# BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters

## Resumen

`BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters` es un adaptador LoRA en formato PEFT publicado por el usuario BashCache, diseñado para aplicarse sobre el checkpoint podado `BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic`, derivado a su vez de Dream-org/Dream-v0-Base-7B. El adaptador fue entrenado con LoRA (r=8, alpha=32, dropout 0.1) sobre WikiText-2 y C4 tras una poda estructurada que elimina el 40% de los pesos de atención y MLP según puntuaciones SNR-weighted K-FAC calibradas con WikiText-2.

La relevancia de esta publicación es fundamentalmente metodológica: documenta una receta concreta de poda estructurada (puntuando filas q/k/v y columnas o de forma individual, y usando la media armónica de las puntuaciones de gate/up/down para canales MLP) combinada con un ajuste LoRA posterior para recuperar capacidad. El resultado son MLPs con anchuras intermedias por capa (`intermediate_sizes` en config.json) que el código estándar de Dream no carga sin parches, lo que exige aplicar `dream_compat_patches` del repositorio de poda (utils/dream_utils.py) antes de la inferencia.

El modelo base sobre el que opera es Dream-v0-Base-7B, un modelo de 7.000 millones de parámetros de Dream-org orientado a generación de texto con decodificación no autoregresiva por difusión; el adaptador hereda su ventana de contexto y su tokenizador, aunque la model card no detalla estos datos de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA sobre un modelo base Dream-v0-Base-7B podado (atención no autoregresiva por difusión); anchuras MLP variables por capa (`intermediate_sizes`) |
| Parametros totales | No disponible (modelo base de 7B; el adaptador LoRA con r=8 añade un número de parámetros no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador requiere el checkpoint base podado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se añade mediante PEFT/LoRA (r=8, alpha=32, dropout 0.1) sobre las matrices de atención y MLP de un checkpoint podado de Dream-v0-Base-7B. La poda se realizó con puntuaciones SNR-weighted K-FAC calibradas en WikiText-2, con un objetivo de esparsidad estructurada del 40% en los pesos de atención y MLP. Para la atención, las filas de las proyecciones q, k y v y las columnas de la proyección o se puntúan individualmente; para los MLP, la puntuación de cada canal es la media armónica de las puntuaciones de gate, up y down.

El ajuste del adaptador se realizó sobre WikiText-2 y C4. La model card no detalla número de tokens, número de pasos, hiperparámetros de optimización ni si se aplicó RLHF o DPO; tampoco documenta ninguna innovación de decodificación especulativa o atención lineal más allá de la propia arquitectura de difusión del modelo base. La peculiaridad técnica más relevante es que la poda deja MLPs con anchuras intermedias distintas por capa, registradas en `intermediate_sizes` de config.json: el código estándar de Dream no las carga y es necesario aplicar `dream_compat_patches` (utils/dream_utils.py del código de poda) antes de cargar el modelo.

## Capacidades

- Generación de texto mediante el modelo base Dream-v0-Base-7B, con adaptador LoRA entrenado en WikiText-2 y C4 para ajustar el dominio.
- Capacidad de modelado de lenguaje en el estilo de los corpus de entrenamiento (texto enciclopédico y web filtrado), sin confirmación explícita de rendimiento en otras tareas.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni lista de idiomas.
- No se documentan capacidades de visión, audio ni modo de pensamiento (etiquetas think).
- La poda estructurada del 40% y el ajuste LoRA pueden degradar capacidades respecto al modelo base; no hay datos de evaluación que cuantifiquen esta degradación.

## Casos de uso

- Investigación sobre poda estructurada de LLMs: el checkpoint permite reproducir y validar la receta de poda SNR-weighted K-FAC con calibración en WikiText-2, comparando antes y después del ajuste LoRA con el 40% de esparsidad objetivo.
- Evaluación de adaptadores LoRA sobre modelos podados: sirve como referencia para estudiar el efecto de r=8, alpha=32 y dropout 0.1 en la recuperación de perplexity tras eliminar el 40% de pesos de atención y MLP.
- Perplejidad en corpus de dominio: el adaptador se entrenó en WikiText-2 y C4, por lo que puede utilizarse para medir la mejora en perplexity sobre esos dominios en flujos de validación de técnicas de compresión.
- Prototipos de generación de texto con Dream: permite probar la decodificación por difusión del modelo base en entornos de investigación con modelos comprimidos y adaptados, siempre aplicando `dream_compat_patches` antes de la carga.
- Estudio de anchuras variables por capa: los `intermediate_sizes` permiten analizar cómo afecta la heterogeneidad estructural de los MLP a la velocidad de inferencia y al pico de memoria.
- Benchmarking de pipelines de compresión en 7B: sirve como punto de partida para comparar esta receta frente a otras de poda (magnitud, movimiento de pesos, etc.) manteniendo la arquitectura Dream como base común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el adaptador LoRA es pequeño, pero requiere cargar el checkpoint base podado de Dream-v0-Base-7B (7B parámetros) junto con el adaptador.
- GPU recomendadas: no disponibles en la información proporcionada.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: la model card indica librería PEFT; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Es necesario aplicar `dream_compat_patches` (utils/dream_utils.py del código de poda) para cargar las anchuras `intermediate_sizes`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters (este) | Base 7B, adaptador no especificado | No disponible | No disponible | Hugging Face (PEft) | Adaptador LoRA sobre Dream podado al 40% (SNR-weighted K-FAC, WikiText-2) |
| BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic | 7B con MLP podado al 40% | No disponible | No disponible | Hugging Face | Checkpoint base podado sobre el que se carga el adaptador |
| Dream-org/Dream-v0-Base-7B | 7B | No disponible | No disponible | Hugging Face | Modelo base Dream original, sin poda |
| Otras variantes Dream-org | No disponible | No disponible | No disponible | Hugging Face | No se dispone de datos comparativos en la información |

No se dispone de resultados de benchmarks para ninguno de los modelos citados en la información proporcionada, por lo que la comparación debe considerarse estructural y no de rendimiento.

## Limitaciones y advertencias

- La poda del 40% en atención y MLP puede degradar la calidad del modelo; no hay evaluación cuantitativa en la model card.
- La carga requiere aplicar `dream_compat_patches` (utils/dream_utils.py del código de poda) porque las MLP tienen anchuras `intermediate_sizes` que el código estándar de Dream no lee; sin los parches, el modelo probablemente no cargue o falle.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor y del modelo base.
- Idiomas no disponibles: no se garantiza cobertura multilingüe.
- Riesgo de alucinación y sesgos: no evaluados; el ajuste en WikiText-2 y C4 puede reforzar el sesgo de esos corpus.
- Al ser un adaptador LoRA sobre un checkpoint podado específico, no es trasladable a otras versiones de Dream sin `intermediate_sizes` compatibles.
- Publicación reciente (2026-12-29) con 0 descargas y 0 likes: no hay evidencia externa de estabilidad ni de calidad en uso real.

## Enlaces

- Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic-adapters
- Modelo base podado: https://huggingface.co/BashCache/dream-base-wikitext-calib-40-snr-weighted-attnchannel-mlpharmonic
- Modelo original Dream (referenciado en la model card): Dream-org/Dream-v0-Base-7B
- No se han encontrado en la búsqueda web otros enlaces (paper, blog, repo o demo) para este modelo.
