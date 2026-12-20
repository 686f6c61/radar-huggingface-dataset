# flyinweb/evoninfer-weights

## Resumen

MemoryLake-Agent-IQ1 es una cuantización GGUF experimental de precisión mixta del modelo Qwen4-35B-A3B, publicada por el usuario flyinweb bajo el paraguas del proyecto EvonInfer. No es un modelo nuevo entrenado desde cero, sino una modificación selectiva de los pesos cuantizados IQ1_S de Unsloth: determinados tensores se elevan a mayor precisión y ciertos bloques de expertos se reajustan, mientras la tabla n-gram permanece intacta.

El paquete se distribuye en dos shards GGUF que forman un único modelo (un shard de expertos modificado de 10,13 GB y un shard de tabla n-gram sin modificar de 11,52 GB), más un delta opcional (`iq1.evondelta`) para quienes ya dispongan de los ficheros originales de Unsloth. El objetivo declarado es la inferencia en Apple silicon con un motor propio (EvonInfer/EvonWork), con un límite de memoria de 12 GiB en un M2 Max de 96 GiB.

Su relevancia es acotada: se trata de material de investigación con 0 descargas y 0 likes en el momento de la consulta, con una configuración que el propio autor indica que no ha superado la puerta de evaluación independiente de llamadas no deseadas. Resulta útil como referencia de técnicas de cuantización mixta y ajuste de expertos en MoE, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Qwen4-35B-A3B (transformer con mezcla de expertos) |
| Parametros totales | 56.376.690.560 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_S (precisión mixta con tensores elevados); delta alternativo `iq1.evondelta` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en dos shards (`evon-00001-of-00002.gguf`, `evon-00002-of-00002.gguf`) + delta opcional |

Otros datos del repositorio: tamaño total 23,3 GB, creado el 20 de diciembre de 2026, actualizado el mismo día, pipeline no disponible.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B en su variante cuantizada UD-IQ1_S de Unsloth. La modificación consiste en elevar la precisión de tensores seleccionados y reajustar bloques de expertos concretos usando las cuantizaciones fijadas en `recipe.json`, que referencia entradas IQ2 y Q4 del manifiesto como material de construcción del delta. La tabla n-gram no se toca. El resultado se empaqueta en dos ficheros GGUF que deben mantenerse juntos y cargarse desde el primer shard en un lector compatible con Qwen4 GGUF.

No hay información sobre el entrenamiento original de Qwen4-35B-A3B en los datos proporcionados (número de tokens, composición del dataset, RLHF/DPO), ni sobre innovaciones de decodificación o atención. El proceso de reconstrucción local sí está documentado: se descargan los dos ficheros IQ1_S fijados a un commit concreto de Unsloth, se prepara el código de EvonInfer v0.8.0 con `uv sync --locked` y se ejecuta el importador offline `evoninfer.frozen_import`, que verifica hashes antes de publicar el directorio de salida y permite reanudar una importación interrumpida.

## Capacidades

- Generación de texto conversacional en inglés y chino, según los idiomas declarados.
- Razonamiento y código: heredados de la base Qwen4-35B-A3B, aunque no se documentan capacidades específicas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la documentación; el autor advierte explícitamente que la configuración de investigación no ha superado la puerta independiente de llamadas no deseadas.
- Soporte de agentes y razonamiento multi-paso: el nombre del paquete (MemoryLake-Agent) sugiere orientación a agentes, pero no hay especificación técnica que lo respalde.
- Capacidades multilingües: limitadas a inglés y chino.
- Capacidades especiales: no disponible (no se mencionan visión, audio ni modo de razonamiento explícito).

## Casos de uso

- Evaluación de técnicas de cuantización mixta: el paquete permite comparar el comportamiento de tensores elevados y expertos reajustados frente al IQ1_S original de Unsloth, usando `manifest.json` y `recipe.json` como referencia reproducible.
- Investigación en inferencia local en Apple silicon: sirve para probar el motor EvonInfer/EvonWork 0.9.0 con el perfil GGUF UD-IQ1_S y medir consumo de memoria bajo un límite de 12 GiB en equipos M2 Max.
- Reproducción de pipelines de importación offline: el importador `frozen_import` con verificación de hashes y reanudación es un caso práctico para estudiar flujos de distribución verificable de pesos.
- Experimentos de ajuste de expertos en MoE: los bloques de expertos refit permiten analizar el impacto de reajustar subconjuntos de expertos sin reentrenar el modelo completo.
- Evaluación aislada de seguridad de tool calling: dado que el autor recomienda herramientas de evaluación aisladas y de solo lectura, el modelo puede usarse como sujeto de pruebas para medir llamadas no deseadas antes de cualificar una configuración.
- Docencia y divulgación sobre formatos GGUF: los dos shards con propósitos diferenciados (expertos modificados y tabla n-gram intacta) ilustran cómo se estructura un GGUF shardeado y cómo se aplica un delta sobre pesos fijados por commit.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente menciona mediciones en un M2 Max de 96 GiB con un límite de motor de 12 GiB, sin cifras de latencia, throughput ni puntuaciones de evaluación, y aclara que esas mediciones no cualifican máquinas físicas de 16 GB, ni todos los chips de la serie M, ni la aplicación firmada.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 23,3 GB en disco; los dos shards suman 21,65 GB (10.131.267.680 + 11.520.258.240 bytes). El delta opcional ocupa 1,61 GB y requiere al menos 10.131.267.680 bytes más 256 MiB de reserva en el volumen APFS de salida.
- GPU recomendadas: no disponible. El autor solo documenta pruebas en Apple silicon (M2 Max de 96 GiB con límite de motor de 12 GiB).
- Cabe en GPU de consumo: no disponible; no hay datos para GPUs NVIDIA ni AMD.
- Opciones de despliegue: EvonWork 0.9.0 (Server → Model setup → GGUF UD-IQ1_S → MemoryLake-Agent-IQ1) y el importador offline de EvonInfer v0.8.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemoryLake-Agent-IQ1 (este) | 56.376.690.560 totales | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en HF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | no disponible en la información | no disponible | no disponible | no disponible en la información | HF |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ1_S) | no disponible en la información | no disponible | no disponible | no disponible en la información | HF, commit fijado 252c8a4e |

La comparación se limita a la relación de derivación: este paquete es una modificación del IQ1_S de Unsloth sobre la base Qwen4-35B-A3B. No hay datos de rendimiento ni de contexto para ninguno de los tres en la información proporcionada.

## Limitaciones y advertencias

- Estado experimental: el propio autor lo etiqueta como experimental y de investigación; no ha superado la puerta independiente de llamadas no deseadas (no-unwanted-call gate).
- Riesgo de tool calling erróneo: al no superar esa puerta, no es apto para agentes en producción sin evaluación aislada previa.
- Cualificación de hardware incompleta: las mediciones en M2 Max de 96 GiB con límite de 12 GiB no avalan máquinas físicas de 16 GB, ni todos los chips M, ni la aplicación firmada.
- Idiomas limitados a inglés y chino; no hay soporte documentado de castellano.
- La cuantización IQ1_S implica pérdida de precisión significativa; la elevación selectiva de tensores no equivale a un modelo en precisión completa.
- Requiere mantener los dos shards juntos y cargar desde el primer shard; un lector incompatible con Qwen4 GGUF no funcionará.
- EvonWork 0.8.0 no selecciona automáticamente estos ficheros de investigación; hay que conservar los pesos originales para revertir.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la falta de cualificación desaconsejan su despliegue en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flyinweb/evoninfer-weights
- Receta de cuantización: https://huggingface.co/flyinweb/evoninfer-weights/blob/main/recipe.json
- Manifiesto con tamaños, hashes SHA-256 y revisiones upstream: https://huggingface.co/flyinweb/evoninfer-weights/blob/main/manifest.json
- Distribución alternativa en GitHub: https://github.com/memorylake-ai/evoninfer-weights
- Código fuente de EvonInfer v0.8.0: https://github.com/flyinweb/evoninfer/tree/v0.8.0
- Registro de cualificación de rendimiento: https://github.com/flyinweb/evoninfer/blob/v0.8.0/docs/performance/frozen-mma.md
- Ficheros IQ1_S fijados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/252c8a4e6592fd0e6e9a603f0230eb55eddcbe5c/UD-IQ1_S
- Guía de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
