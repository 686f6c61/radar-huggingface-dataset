# larql/gpt2

## Resumen

`larql/gpt2` es un contenedor del modelo GPT-2 small (124M parámetros) de OpenAI, publicado por el usuario `larql` bajo el formato VINDEX3 para su uso con el runtime LARQL. No se trata de un modelo entrenado desde cero ni de un fine-tuning: los pesos originales en F32 se repaquetan sin modificar, junto con la estructura del modelo expresada como un grafo ejecutable e inspeccionable. El objetivo es permitir la observabilidad interna del modelo (atención por cabeza y por capa, intervenciones sobre la caché clave/valor) desde la propia herramienta LARQL.

El interés de esta ficha es acotado: no aporta mejoras de capacidad respecto a GPT-2 small, sino una vía para estudiar el comportamiento interno de un transformer pequeño con fines de investigación en interpretabilidad. Requiere LARQL v0.4.0 o superior, ya que la tabla de posiciones aprendidas de GPT-2 no es legible por la versión v0.3.0.

La relevancia práctica es limitada para producción: el modelo base tiene 124M parámetros, una ventana de contexto de 1024 tokens y fue entrenado en 2019. Su valor está en servir como banco de pruebas reproducible para experimentos de mecanística interna (induction heads, intervenciones sobre atención) con un stack open source.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 small) |
| Parámetros totales | 124M (según model card del base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (GPT-2 small) |
| Tipos de cuantización | F32 (pesos originales sin modificar); no se documentan otras |
| Idiomas soportados | no disponible (GPT-2 es predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | Contenedor VINDEX3 (runtime LARQL); no safetensors ni GGUF |
| Modelo base | openai-community/gpt2 (commit 607a30d783dfa663caf39e06633721c8d4cfcd7e) |
| Versión mínima de runtime | LARQL v0.4.0 |
| Tamaño del repo | 0.5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de GPT-2 small: un transformer decoder-only con atención multi-cabeza, capas de normalización previas a la atención y al feed-forward, y una tabla de posiciones aprendidas (no RoPE). El contenedor VINDEX3 no altera los pesos ni el grafo computacional; añade una representación estructural que LARQL puede recorrer, inspeccionar y sobre la que puede aplicar intervenciones, por ejemplo sobre las filas de la caché clave/valor o sobre qué cabezas de atención leen qué posiciones.

No hay entrenamiento adicional, RLHF, DPO ni ajuste de ningún tipo en este repositorio: es un repaquetado. Los datos de entrenamiento son los del GPT-2 original de OpenAI (WebText, ~40 GB de texto, no documentado en detalle en esta ficha). La innovación técnica, si se puede llamar así, es el propio formato VINDEX3 y la capacidad de `vindex3 observe` para registrar la actividad de cada cabeza y cada capa durante la generación, incluyendo intervenciones sobre la caché KV.

## Capacidades

- Generación de texto autoregresiva estándar de GPT-2 small.
- Inspección interna por capa y por cabeza de atención mediante `vindex3 observe`.
- Intervenciones sobre filas de la caché clave/valor durante la inferencia.
- Registro de trazas de ejecución en formato JSONL (`--record run.jsonl`).
- Ejecución mediante CLI LARQL (`larql run`) y consultas LQL.
- Ejemplo documentado de intervención sobre induction heads en `examples/gpt2-interventions`.
- No dispone de tool calling, function calling, modo thinking, visión ni audio.
- Capacidades multilingües limitadas a las del GPT-2 original (predominantemente inglés).

## Casos de uso

- Investigación en interpretabilidad mecanística: usar `vindex3 observe` para registrar la activación de cada cabeza de atención y estudiar qué patrones aprende GPT-2 en tareas de copia e inducción, con trazabilidad reproducible por commit del modelo base.
- Docencia sobre transformers: ejecutar el modelo con LARQL y mostrar en clase cómo fluye la información capa a capa, con intervenciones controladas sobre la caché KV para ilustrar el efecto de modificar la atención.
- Experimentos de edición de activaciones: alterar qué posiciones leen las induction heads y medir el cambio en la distribución de salida, usando el ejemplo `gpt2-interventions` como plantilla.
- Reproducibilidad de estudios: al fijar el commit `607a30d…` y los digests de PROVENANCE.md, sirve como base estable para replicar resultados de papers de mecanística sobre GPT-2 small.
- Prototipado de pipelines LARQL: validar la integración de un runtime con formato VINDEX3 antes de aplicarlo a modelos de mayor tamaño, usando GPT-2 por su bajo coste computacional.
- Generación de texto de bajo coste en entornos de prueba: completar prompts cortos en inglés para tests de integración de aplicaciones, sin expectativas de calidad de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y al tratarse de un repaquetado de GPT-2 small los valores serían los del modelo base original, no medidos en este contenedor.

## Requisitos de hardware

- VRAM estimada: en F32, 124M parámetros ocupan aproximadamente 0,5 GB de pesos; con overhead de runtime y caché KV para 1024 tokens, el consumo cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en CPU: sí, con latencia aceptable para generación corta; también en iGPU y en placas tipo Raspberry Pi para pruebas.
- Opciones de despliegue: exclusivamente el runtime LARQL (v0.4.0 o superior) mediante `larql pull` y `larql run`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato VINDEX3 no es estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| larql/gpt2 (este) | 124M | 1024 | VINDEX3 (LARQL) | MIT | Repaquetado para observabilidad interna |
| openai-community/gpt2 | 124M | 1024 | safetensors/PyTorch | MIT | Modelo base original |
| gpt2-medium | 355M | 1024 | safetensors/PyTorch | MIT | Mayor capacidad, sin soporte VINDEX3 documentado |
| Modelos tipo TinyLlama / Qwen2.5-0.5B | 0,5B aprox. | 2048-32768 | safetensors, GGUF | Apache-2.0 / otras | Alternativas modernas para generación real |

La comparación relevante no es de rendimiento, sino de propósito: frente a GPT-2 original, este contenedor añade inspección estructural y ejecutable; frente a modelos pequeños modernos, pierde calidad y contexto pero gana trazabilidad interna.

## Limitaciones y advertencias

- No es un modelo mejorado: la calidad de generación es la de GPT-2 small de 2019, con tendencia a divagar y a producir texto incoherente en secuencias largas.
- Ventana de contexto de solo 1024 tokens, insuficiente para la mayoría de aplicaciones actuales.
- Entrenado predominantemente en inglés; el rendimiento en castellano es deficiente y no está documentado.
- Riesgo alto de alucinación y de reproducir sesgos presentes en WebText (género, raza, estereotipos), sin mitigaciones documentadas.
- Dependencia exclusiva del runtime LARQL v0.4.0 o superior; no es portable a stacks estándar (vLLM, llama.cpp, Ollama, TGI).
- Licencia MIT heredada del modelo base, permisiva para uso comercial, pero el valor comercial del contenedor es prácticamente nulo salvo para investigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento a largo plazo.
- El tamaño del repo (0,5 GB) y la fecha de creación (2026-11-28) deben verificarse contra PROVENANCE.md antes de confiar en la integridad de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/gpt2
- Modelo base: https://huggingface.co/openai-community/gpt2
- Sitio de VINDEX3: https://vindex3.org
- Runtime LARQL: https://github.com/chrishayuk/larql
- Ejemplo de intervenciones sobre GPT-2: https://github.com/chrishayuk/larql/tree/main/examples/gpt2-interventions
- PROVENANCE.md (digests y verificación): incluido en el repositorio, ruta relativa `PROVENANCE.md`
