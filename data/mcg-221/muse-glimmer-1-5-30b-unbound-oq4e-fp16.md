# McG-221/Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16

## Resumen

Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16 es una conversión a formato MLX del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound, realizada por el usuario McG-221 y publicada en Hugging Face el 25 de diciembre de 2026. Se trata de una cuantización de 4 bits con el esquema `oQ4e` de MLX, orientada a la ejecución en Apple Silicon (chips M de Apple) mediante la librería `mlx-vlm`, lo que permite cargar un modelo nominal de 30B parámetros en memoria unificada de equipos Mac.

La ficha del repositorio indica que la torre de visión se ha corregido a BF16, lo que sugiere que el modelo base es multimodal (visión-lenguaje), aunque la model card original no detalla la arquitectura interna, la composición del dataset de entrenamiento ni el número exacto de parámetros activos. El repositorio ocupa 48,8 GB y cuenta con 176 descargas y 0 likes en el momento de redactar esta ficha.

Su relevancia radica en que permite ejecutar localmente un modelo de 30B con capacidades de visión en hardware de consumo de Apple, evitando la dependencia de GPUs NVIDIA o servicios en la nube. No obstante, la información pública disponible es muy escasa y muchos parámetros críticos para evaluación en producción (licencia, idiomas, benchmarks) no están publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere multimodal con torre de visión por la mención al vision tower en BF16) |
| Parámetros totales | no disponible (el nombre indica 30B, dato no verificado por el autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, esquema oQ4e de MLX; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX) |
| Librería de inferencia | mlx (mlx-vlm) |
| Plataforma objetivo | Apple Silicon |
| Modelo base | nokeepai/Muse-Glimmer-1.5-30B-Unbound |
| Tamaño del repositorio | 48,8 GB |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura del transformer subyacente, el número de capas, la dimensión de los embeddings ni la estrategia de atención. La única información técnica concreta es que el modelo dispone de una torre de visión que, según el autor de la conversión, se ha fijado en BF16 mientras el resto de los pesos del modelo de lenguaje se cuantizan a 4 bits con el esquema `oQ4e` (un formato de cuantización optimizado de MLX pensado para pesos y activaciones de bajo bit-width).

Tampoco se documentan los datos de entrenamiento: no hay mención al número de tokens, la composición del dataset, si se aplicó RLHF o DPO, ni a técnicas como decodificación especulativa o atención lineal. Se recomienda consultar la ficha del modelo base (nokeepai/Muse-Glimmer-1.5-30B-Unbound) para obtener información detallada sobre el entrenamiento original.

## Capacidades

- Generación de texto en inglés o multilingüe: no confirmado por la documentación.
- Procesamiento de imágenes: sí, el modelo incorpora torre de visión (mencionada explícitamente y corregida a BF16 en esta conversión).
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento (thinking mode): no disponible.
- Ejecución local en Apple Silicon vía `mlx-vlm`: confirmada.

## Casos de uso

- **Asistente visual local en Mac**: al ejecutarse con `mlx-vlm` sobre Apple Silicon, el modelo puede procesar imágenes y describirlas o responder preguntas sobre ellas sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- **Prototipado de aplicaciones multimodales en macOS**: desarrolladores que quieran probar pipelines de visión-lenguaje antes de pasar a producción pueden usar este checkpoint como banco de pruebas gratuito con el ecosistema MLX.
- **Automatización de tareas de escritorio con privacidad**: integrando el modelo en scripts locales que lean capturas de pantalla o PDFs escaneados y extraigan información estructurada, siempre que se validen las capacidades reales de visión y texto.
- **Investigación en cuantización de modelos de 30B**: el repositorio sirve como referencia para comparar el esquema `oQ4e` de MLX frente a otras cuantizaciones (GGUF Q4_0, AWQ, etc.) en la misma arquitectura base.
- **Evaluación offline de modelos abiertos**: periodistas o analistas que necesiten auditar el comportamiento de un modelo de 30B en equipos Mac portátiles (por ejemplo, MacBook Pro con 64 GB de memoria unificada).
- **Generación de código y texto asistida en local**: si el modelo base demuestra capacidad de código, esta cuantización permite usarla en editores integrados con inferencia local y sin dependencia de APIs, aunque requiere validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **Memoria**: el repositorio ocupa 48,8 GB, por lo que se requiere al menos 64 GB de memoria unificada en un Mac para cargar los pesos en memoria con margen para el KV-cache y la torre de visión en BF16. En modelos de 30B cuantizados a 4 bits, se estima un rango de 18-25 GB si los pesos se almacenan en 4 bits efectivos, cifra no confirmada por el autor.
- **GPU recomendadas**: Apple Silicon (M1/M2/M3/M4 Max o Ultra con 64 GB o más de memoria unificada). No es ejecutable en GPUs NVIDIA con la librería `mlx`.
- **¿Cabe en GPU de consumo?**: sí, en Apple Silicon de gama alta con memoria unificada suficiente; no aplica a RTX 4090 por incompatibilidad con MLX.
- **Opciones de despliegue**: `mlx-vlm` (librería indicada por el autor). No se publican conversiones a GGUF ni compatibilidad con llama.cpp, vLLM, TGI u Ollama.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound (base) | 30B (sin verificar) | no disponible | no disponible | Hugging Face | Modelo original; esta conversión es una cuantización MLX del mismo |
| Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16 (este) | 30B (sin verificar) | no disponible | no disponible | Hugging Face | Cuantizado 4-bit para Apple Silicon, 48,8 GB repo |
| Otras alternativas de la misma familia | no disponible | no disponible | no disponible | no disponible | No se han identificado modelos comparables en la información disponible |

## Limitaciones y advertencias

- La licencia no está publicada en el repositorio, por lo que **no se puede verificar el uso comercial** sin consultar al autor o al modelo base.
- No hay información sobre idiomas soportados; el rendimiento en castellano no está garantizado.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en tareas de razonamiento, matemáticas y código; no hay benchmarks que lo confirmen.
- La torre de visión se mantiene en BF16, pero no se documenta su tamaño ni el impacto en memoria.
- Riesgo de alucinación no evaluado; no se publican resultados de MMLU, HumanEval ni similares.
- No se indica si el modelo admite tool calling o razonamiento multi-paso, por lo que su uso en pipelines de agentes requeriría validación empírica.
- El repositorio tiene 0 likes y 176 descargas; es una conversión reciente (diciembre de 2026) sin comunidad de usuarios ni issues conocidos.
- La única ruta de inferencia confirmada es `mlx-vlm` en Apple Silicon; no hay soporte documentado para GPUs NVIDIA, vLLM o llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/McG-221/Muse-Glimmer-1.5-30B-Unbound-oQ4e-fp16
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
