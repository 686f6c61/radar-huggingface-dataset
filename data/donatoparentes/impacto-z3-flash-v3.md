# donatoparentes/impacto-z3-flash-v3

## Resumen

Impacto Z3 Flash v3 es un ajuste fino (fine-tune) del modelo base vllm-sr/d3-flash, publicado por el usuario donatoparentes en Hugging Face bajo licencia Apache 2.0. El modelo cuenta con aproximadamente 8.390 millones de parámetros según los metadatos del Hub, un tamaño de repositorio de 16,8 GB y pesos en formato safetensors con código personalizado (tag `custom_code`, arquitectura declarada `qwen3_5`). No se dispone de información sobre longitud de contexto, idiomas soportados ni configuración de cuantización en la documentación proporcionada.

El ajuste se ha realizado sobre 3880 ejemplos sintéticos originales de toma de decisiones, según indica la model card. El autor reporta mejoras en dos conjuntos de prueba internos: 355/360 frente a 339/360 del modelo original en un test independiente local, y 217/256 frente a 208/256 del original (y por debajo de 230/256 de la versión v2) en un test de desafío previo. El propio autor advierte de que no se trata de un benchmark oficial, por lo que estos resultados deben interpretarse con cautela.

Es relevante ahora porque representa un caso típico de especialización mediante fine-tuning de un modelo de ~8B con pesos publicados en abierto, útil para quienes quieren evaluar adaptaciones de nicho en tareas de decisión. No obstante, la ausencia de descargas, likes y documentación detallada (sin pipeline, sin idiomas, sin benchmarks estándar) lo sitúa en una fase muy temprana de publicación, con información verificable limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (custom_code, safetensors); detalles internos no disponibles |
| Parametros totales | 8.392.695.024 (~8,39 mil millones, según metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código personalizado) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del tag `qwen3_5` y la etiqueta `custom_code`, que indica que requiere código personalizado (por ejemplo, `trust_remote_code`) para cargar los pesos. El modelo es un fine-tune del base model `vllm-sr/d3-flash`, con 8,39 mil millones de parámetros en pesos completos y 16,8 GB de repositorio, lo que es consistente con pesos en precisión bf16/fp16 sin cuantización incluida. No hay información sobre composición de capas, atención lineal, decodificación especulativa ni otras innovaciones técnicas.

En cuanto al entrenamiento, la única información disponible es que se ha ajustado sobre 3880 ejemplos sintéticos originales de toma de decisiones. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO, SFT u otra técnica. El autor reporta resultados en dos pruebas internas: 355/360 frente a 339/360 del original en un test independiente local, y 217/256 frente a 208/256 del original (pero inferior a 230/256 de v2) en un test de desafío previo. El autor reitera que no es un benchmark oficial.

## Capacidades

- Generación de texto y toma de decisiones: el modelo está especializado en ejemplos sintéticos de decisión, según la model card.
- Razonamiento y resolución de problemas: no hay confirmación explícita más allá de los resultados en las pruebas internas de decisión.
- Código y matemáticas: no disponible.
- Vision, audio o multimodalidad: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, vision, etc.): no disponible.

## Casos de uso

- Evaluación de fine-tunes de nicho: investigadores que quieran comparar una adaptación de ~8B sobre una tarea de decisión concreta frente al modelo base vllm-sr/d3-flash, usando los resultados citados (355/360 y 217/256) como referencia interna.
- Experimentos de decisión guiada por reglas o escenarios estructurados: los ejemplos sintéticos de decisión sugieren uso en tareas de selección entre opciones, aunque no hay documentación de formato de entrada/salida.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para iteraciones con datasets propios de decisión.
- Investigación reproducible sobre custom_code: requiere código personalizado para cargar, por lo que es relevante para estudiar la integración de pesos no estándar en servidores de inferencia.
- Pruebas de robustez en entornos controlados: los tests internos del autor (local y de desafío) permiten diseñar pruebas de regresión al aplicar cambios.
- Reproducción de protocolos de evaluación: útil para validar si los resultados reportados del original y v2 se replican.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta resultados de pruebas internas propias, que no constituyen benchmarks oficiales:

| Prueba interna | Impacto Z3 Flash v3 | Modelo original | Otra referencia |
|---|---|---|---|
| Test independiente local | 355/360 | 339/360 | no disponible |
| Test de desafío previo | 217/256 | 208/256 | 230/256 (v2) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,39 mil millones de parámetros en pesos completos, en bf16/fp16 se requiere aproximadamente 16-17 GB de VRAM solo para los pesos, más overhead de KV cache; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB. Estimaciones orientativas, no confirmadas por el autor.
- GPU recomendadas: no disponibles en la documentación. Por tamaño, cabría esperar GPU de 24 GB o superiores (A10G, L4, A100 40/80 GB, H100) para precisión completa, y RTX 4090 (24 GB) en bf16.
- Inferencia en GPU de consumo: plausible en RTX 3090/4090 (24 GB) con pesos bf16; también en tarjetas de 12-16 GB si se cuantiza, aunque no hay cuantizaciones publicadas.
- Opciones de despliegue: al usar `custom_code` de arquitectura `qwen3_5`, el soporte en vLLM, llama.cpp, Ollama o TGI no está garantizado y depende de que los implementen. No hay archivos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Impacto Z3 Flash v3 | ~8,39B | no disponible | Tests internos del autor (no oficiales) | Apache 2.0 | Hugging Face, 0 descargas, safetensors |
| vllm-sr/d3-flash (base) | no disponible | no disponible | 339/360 y 208/256 en tests internos del autor | no disponible | Referenciado como base_model |
| Impacto Z3 Flash v2 (versión previa) | no disponible | no disponible | 230/256 en test de desafío | no disponible | No se referencia enlace en la información disponible |

No se identifican alternativas externas comparables en la información proporcionada; los únicos puntos de comparación son el modelo base y la versión previa v2 del mismo autor.

## Limitaciones y advertencias

- Los resultados reportados son pruebas internas no oficiales; no deben presentarse como benchmarks homologados.
- En el test de desafío previo, v3 (217/256) obtiene un resultado inferior a v2 (230/256), lo que sugiere una posible regresión en ciertas condiciones frente a la versión anterior.
- No se documentan sesgos conocidos, pero el entrenamiento con 3880 ejemplos sintéticos de un único origen puede introducir sesgos específicos del generador y escasa diversidad.
- Riesgo de alucinación no cuantificado; sin benchmarks estándar no se puede estimar.
- Longitud de contexto e idiomas no disponibles: no se puede garantizar el comportamiento en textos largos ni en castellano.
- La licencia es Apache 2.0, permisiva para uso comercial, pero la etiqueta `custom_code` implica revisar el código personalizado antes de producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; madurez y mantenimiento no confirmados.
- No se han publicado cuantizaciones, lo que limita el despliegue en hardware modesto.

## Enlaces

- Hugging Face: https://huggingface.co/donatoparentes/impacto-z3-flash-v3
- Modelo base referenciado: vllm-sr/d3-flash (sin enlace directo en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
