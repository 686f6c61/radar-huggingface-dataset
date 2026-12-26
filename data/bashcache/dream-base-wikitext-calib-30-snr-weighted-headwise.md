# BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise

## Resumen

`BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise` es una versión podada de pesos (weight-pruned) del modelo `Dream-org/Dream-v0-Base-7B`, publicado por el usuario BashCache en Hugging Face. El modelo base Dream-v0-Base-7B es un modelo de lenguaje de tipo diffusion language model desarrollado por Dream-org, de aproximadamente 7.000 millones de parámetros, y esta variante concreta se ha generado mediante pruning estructurado de las capas MLP usando puntuaciones SNR-weighted K-FAC calibradas sobre WikiText-2, con una tasa de esparsidad objetivo del 32 % en pesos de atención y MLP.

La innovación principal es de tipo técnico-experimental: el autor indica que la puntuación por cabeza de atención no produjo cabezas por debajo del umbral, de modo que solo se podaron canales MLP, dando lugar a anchuras intermedias por capa (`intermediate_sizes` en `config.json`) que el código estándar de Dream no carga sin parches de compatibilidad (`dream_compat_patches`). El repositorio incluye el adaptador LoRA asociado (`BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters`).

Su relevancia es limitada y experimental: se trata de un checkpoint publicado el 26 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados, y diseñado para validar una metodología de poda sobre una arquitectura de difusión de texto. No debe considerarse un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para lenguaje (Dream); el modelo base es un diffusion language model, con pesos safetensors y `custom_code` |
| Parametros totales | 5.527.513.600 (según metadatos del Hub, pesos completos) |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en el repositorio; no se listan formatos GGUF u otros) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 11,1 GB; requiere `custom_code` y parches de compatibilidad) |

## Arquitectura y entrenamiento

El modelo base `Dream-org/Dream-v0-Base-7B` es un diffusion language model de Dream-org, una arquitectura que genera texto mediante un proceso de difusión iterativo en lugar de la decodificación autorregresiva convencional. Sobre ese checkpoint base se ha aplicado un procedimiento de pruning de pesos guiado por puntuaciones SNR-weighted K-FAC, calibrado con el conjunto WikiText-2.

El autor especifica una tasa de esparsidad objetivo del 32 % sobre los pesos de atención y MLP, con puntuación por cabeza de atención (head-wise). Sin embargo, ninguna cabeza de atención quedó por debajo del umbral de poda, por lo que el pruning efectivo se aplicó únicamente a los canales de las MLP. El resultado son anchuras intermedias variables por capa (`intermediate_sizes` en `config.json`) que el código estándar de Dream no sabe cargar; es necesario aplicar antes `dream_compat_patches`, ubicado en `utils/dream_utils.py` del código de pruning. Se proporciona además un adaptador LoRA separado (`BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters`). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones adicionales del modelo base más allá de su naturaleza de difusión.

## Capacidades

- Generación de texto mediante decodificación por difusión (muestreo iterativo), heredada de la arquitectura Dream del modelo base.
- Razonamiento y generación condicionada por prompt, en la medida en que el modelo base lo soporte.
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidad de `thinking mode` o etiquetas think: no disponible.
- Visión o audio: no disponible.
- Capacidad especial: variante podada con MLPs de anchura variable por capa, que requiere parches de compatibilidad en el código de carga.

## Casos de uso

- Investigación sobre pruning estructurado en modelos de difusión de texto: permite reproducir y extender un experimento de poda con puntuaciones SNR-weighted K-FAC y comparar el efecto sobre la tasa de esparsidad y las anchuras intermedias por capa frente al modelo base Dream-v0-Base-7B.
- Evaluación de compresión de modelos de lenguaje de difusión: útil para medir la degradación de perplejidad o calidad de generación al mutar las MLP con un 32 % de esparsidad objetivo, siempre que se configuren correctamente los parches de compatibilidad.
- Estudio de metodologías de calibración: este checkpoint emplea WikiText-2 como conjunto de calibración, por lo que sirve como referencia para comparar calibraciones alternativas sobre la misma arquitectura.
- Desarrollo de infraestructura de carga no estándar: obliga a implementar la carga de `intermediate_sizes` variables, lo que puede servir de caso de prueba para pipelines de inferencia personalizados.
- Base para experimentos de LoRA: el autor publica un adaptador LoRA asociado que puede utilizarse para fine-tuning posterior o para validar el rendimiento de la combinación poda + adaptador.
- Comparaciones de coste-efectividad en investigación: al tener menos parámetros efectivos que el modelo base, es candidato a experimentos que midan el equilibrio entre reducción de tamaño y calidad en modelos de difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 11,1 GB en safetensors, por lo que cargar los pesos en bf16 requeriría aproximadamente un orden de 11 GB de VRAM (estimación habitual para pesos de ~5,5 mil millones de parámetros, no confirmada en la información proporcionada).
- GPU recomendadas: no disponible. Para modelos de ~7B, serían necesarias GPUs con al menos 16-24 GB (p. ej. RTX 4090, A100 40/80 GB, H100), pero no se aporta confirmación.
- Consumer GPU: posible en GPUs de 24 GB si la arquitectura y el código custom lo permiten, no confirmado.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI no están verificadas para esta arquitectura de difusión con MLPs de anchura variable; se requiere aplicar `dream_compat_patches` antes de cargar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | No. de arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise | 5.527.513.600 (podado, ~32 % objetivo en MLP) | No disponible | Dream (diffusion language model) | No disponible | Hugging Face, 0 descargas |
| Dream-org/Dream-v0-Base-7B | No disponible explícito (modelo base de ~7B) | No disponible | Dream (diffusion language model) | No disponible | Hugging Face |
| BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters | Adapter LoRA | No disponible | Adapter sobre Dream | No disponible | Hugging Face |

No se dispone de datos sobre rendimiento comparado ni de otros modelos de difusión comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental con 0 descargas y 0 likes, sin licencia ni idiomas declarados; no hay evidencia de uso en producción.
- Requiere parches de compatibilidad (`dream_compat_patches` de `utils/dream_utils.py`) porque el código estándar de Dream no carga las MLPs con `intermediate_sizes` variables; usarlo sin los parches fallará o degradará la carga.
- La poda afectó únicamente a canales MLP porque ninguna cabeza de atención quedó por debajo del umbral: la esparsidad real y su efecto sobre la calidad deben validarse, no asumirse equivalentes al 32 % nominal.
- No se han publicado benchmarks que cuantifiquen la pérdida de calidad respecto al modelo base.
- Riesgo de alucinación y sesgos: no disponible (no hay información específica para esta variante).
- Restricciones de licencia para uso comercial: no disponible; al no declararse licencia, debe tratarse como no licenciado a efectos de distribución.
- El modelo base Dream es de naturaleza no autorregresiva (difusión), lo que puede implicar latencias y patrones de decodificación distintos a los de transformers convencionales; la compatibilidad con herramientas estándar (vLLM, TGI) no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise
- Adaptador LoRA asociado: https://huggingface.co/BashCache/dream-base-wikitext-calib-30-snr-weighted-headwise-adapters
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
