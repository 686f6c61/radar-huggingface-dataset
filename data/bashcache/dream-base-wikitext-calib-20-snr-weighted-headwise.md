# BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise

## Resumen
`dream-base-wikitext-calib-20-snr-weighted-headwise` es una variante podada del modelo `Dream-org/Dream-v0-Base-7B`, publicada por el usuario BashCache en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una versión en la que se han eliminado pesos de atención y MLP mediante puntuaciones SNR-weighted K-FAC, con el objetivo de reducir conectividad estructural manteniendo el comportamiento del modelo base.

La ficha del Hub indica una poda del 23 % de los pesos de atención y MLP, con calibración sobre WikiText-2 y puntuación a nivel de cabeza de atención y de canal en MLP. El modelo conserva la mayor parte de los parámetros del base (6.114.798.592 parámetros en los pesos), por lo que no es una cuantización ni un destilado, sino una reestructuración de la topología interna.

Es relevante porque el modelo base Dream-v0-Base-7B pertenece a la familia Dream (difusión discreta para lenguaje) de Dream-org y este experimento documenta una receta concreta de poda selectiva con LoRA adapters asociados. La información disponible es escasa: no hay licencia declarada, ni idiomas, ni benchmarks, ni pipeline.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención y MLP podadas (modelo base Dream-v0-Base-7B, Dream de difusión discreta según el nombre del modelo) |
| Parametros totales | 6.114.798.592 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `Dream-org/Dream-v0-Base-7B` y aplica una poda estructurada/no estructurada híbrida según la model card: 23 % de sparseidad objetivo en pesos de atención y MLP, usando puntuaciones SNR-weighted K-FAC con calibración en WikiText-2. La atención se puntúa a nivel de cabeza (`headwise`) y la MLP a nivel de canal. Como consecuencia, las MLP podadas tienen anchuras por capa específicas (`intermediate_sizes` en `config.json`).

La model card advierte de que el código estándar de Dream no carga esas anchuras por capa: es necesario aplicar los parches de compatibilidad `dream_compat_patches` (ubicados en `utils/dream_utils.py` del código de poda) antes de cargar el modelo. Se publica también un adaptador LoRA asociado: `BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters`. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, ni métodos de alineación como RLHF o DPO.

## Capacidades
- Generación de texto y modelado de lenguaje, heredados del modelo base Dream-v0-Base-7B.
- Arquitectura de tipo Dream (difusión discreta para lenguaje según la nomenclatura del modelo base), con el comportamiento correspondiente a esa familia.
- Capacidad de carga mediante `custom_code` y `safetensors`, con los parches de compatibilidad indicados.
- No se documentan capacidades específicas de tool calling, agentes, visión o audio en la información disponible.
- No se documenta soporte multilingüe ni lista de idiomas.
- Capacidades de razonamiento, código o matemáticas no verificables con los datos disponibles.

## Casos de uso
- Experimentación en compresión de modelos de lenguaje: evaluación del impacto de una poda SNR-weighted K-FAC al 23 % sobre un modelo Dream-v0-Base-7B de 6.100 M de parámetros, comparando perplejidad en WikiText-2 con el base.
- Investigación en poda consciente de estructura: análisis de cómo afecta la poda headwise de atención y por canal de MLP a la calidad de generación, usando los LoRA adapters publicados como referencia.
- Reproducción de recetas de poda: validación de la implementación `dream_compat_patches` y de `intermediate_sizes` por capa en `config.json` para reutilizar el pipeline en otros modelos.
- Base para cuantización posterior: el modelo podado en safetensors puede servir como punto de partida para cuantizaciones GGUF o de otro tipo, reduciendo ligeramente el coste de almacenamiento antes de cuantizar.
- Laboratorio docente o de prototipado: estudio de la interacción entre sparseidad y la carga de modelos con código personalizado en entornos de investigación.
- Evaluación de trade-offs de despliegue: medición de latencia y memoria de un modelo de 6,1B con capas MLP de anchura variable frente al modelo base sin podar.

En todos los casos, el modelo no muestra un pipeline definido y su uso en producción queda supeditado a resolver la compatibilidad con Dream (parches) y a la ausencia de licencia explícita.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño de repositorio en el Hub: 12,2 GB, correspondiente al peso del modelo en safetensors (6.114.798.592 parámetros).
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 12-13 GB solo de pesos, más el sobrecoste de activaciones, KV cache y runtime; en la práctica, por encima de 14-16 GB según longitud de secuencia y batch.
- GPU recomendadas: A100, H100 u otras GPU de 24 GB o más para fp16/bf16 cómodamente; en consumer, RTX 4090 (24 GB) es la opción más segura. No se garantiza encaje en GPUs de 16 GB sin cuantización previa.
- Opciones de despliegue: no se documenta soporte directo en vLLM, TGI ni llama.cpp en la información disponible. La model card exige aplicar `dream_compat_patches` (utils/dream_utils.py) y respetar `intermediate_sizes` por capa, por lo que la carga estándar con el código de Dream fallará sin esos parches.
- Se publica un adaptador LoRA asociado (`BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters`) que conviene cargar según el procedimiento habitual de LoRA.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Poda/estructura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise | 6.114.798.592 | no disponible | Poda 23 % atención/MLP, MLP con `intermediate_sizes` por capa | no disponible | Hub Hugging Face, 0 descargas |
| Dream-org/Dream-v0-Base-7B (modelo base) | no disponible en la información | no disponible | Sin poda (modelo base) | no disponible | Hub Hugging Face |
| BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters | Adapter LoRA (no son pesos completos) | no disponible | LoRA asociado a la poda | no disponible | Hub Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Riesgo de degradación de calidad tras podar un 23 % de los pesos de atención y MLP: no hay benchmarks ni perplejidad publicados para cuantificarla.
- Incompatibilidad con el código estándar de Dream si no se aplican `dream_compat_patches` y se usa `intermediate_sizes` por capa; un despliegue ingenuo puede fallar al cargar el modelo.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar con el autor.
- Idiomas no disponibles: no se conocen coberturas lingüísticas específicas.
- Pipeline no disponible: no hay tarea declarada en el Hub, lo que complica el uso directo desde `transformers`.
- Sesgos: no documentados; al derivar de un base sin información de alineamiento (RLHF/DPO no disponibles), se heredan los sesgos típicos del base.
- Alucinación: no evaluada en la información disponible.
- Modelo con 0 descargas y 0 likes, publicado el 27 de diciembre de 2026: es un artefacto experimental sin validación de la comunidad.
- La arquitectura de difusión discreta (según nomenclatura Dream) puede requerir un bucle de generación específico y no es intercambiable con decodificación autoregresiva convencional.
- El repositorio usa `custom_code`: requiere `trust_remote_code=True` en la carga, con la consiguiente exposición a código de terceros.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise
- LoRA asociado (referenciado en la model card): https://huggingface.co/BashCache/dream-base-wikitext-calib-20-snr-weighted-headwise-adapters
- Modelo base: https://huggingface.co/Dream-org/Dream-v0-Base-7B
- Código de poda / parches: `utils/dream_utils.py` del repositorio de poda (ruta indicada en la model card; URL no disponible)
