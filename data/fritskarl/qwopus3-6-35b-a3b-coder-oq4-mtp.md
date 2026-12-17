# fritskarl/Qwopus3.6-35B-A3B-Coder-oQ4-mtp

## Resumen

Qwopus3.6-35B-A3B-Coder-oQ4-mtp es una cuantización de 4 bits en formato MLX safetensors de un modelo de tipo `qwen3_5_moe`, publicada por el usuario fritskarl. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: el autor ha aplicado cuantización de precisión mixta con la herramienta oQ (oMLX v0.4.5.dev1) sobre un modelo base de arquitectura Qwen 3.5 MoE, presumiblemente orientado a código por el sufijo "Coder" del nombre.

El interés de esta ficha es práctico: ofrece una versión de 4 bits (group size 64) pensada para ejecutarse con la librería MLX de Apple, lo que la hace relevante para desarrolladores que quieren correr un modelo MoE de gran tamaño en hardware Apple Silicon con memoria unificada, en lugar de GPU NVIDIA. El repositorio ocupa 21,6 GB y no incluye model card técnica detallada más allá de los parámetros de cuantización.

La información disponible es muy limitada: no hay licencia declarada, no se especifican idiomas, no hay benchmarks ni descripción de la arquitectura interna del modelo base. Todo lo que no aparece en la model card o en los metadatos de Hugging Face se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tipo `qwen3_5_moe` según metadatos) |
| Parametros totales | No disponible (el nombre sugiere 35B, sin verificar) |
| Parametros activos | No disponible (el nombre sugiere 3B activos, sin verificar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits, precisión mixta, group size 64 (formato oQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `qwen3_5_moe`, es decir, una arquitectura de mezcla de expertos (MoE) de la serie Qwen 3.5. El nombre del repositorio indica "35B-A3B", nomenclatura habitual para señalar aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, aunque estos datos no están verificados en la información proporcionada y deben tratarse como indicativos.

No hay información sobre el entrenamiento del modelo base: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones técnicas del modelo original. Lo único documentado es el proceso de cuantización: se aplicó oQ (oMLX v0.4.5.dev1), una herramienta de cuantización de precisión mixta, con 4 bits y group size 64, generando pesos en formato MLX safetensors. El sufijo "mtp" del nombre sugiere multi-token prediction, pero no hay confirmación en la model card.

## Capacidades

- Generación de texto y, presumiblemente, de código, dado el sufijo "Coder" del nombre; no hay documentación que lo confirme.
- Razonamiento y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en Apple Silicon mediante MLX: confirmada por la librería declarada (`mlx`).

## Casos de uso

- Asistencia de código en local sobre Mac: el formato MLX permite cargar el modelo en Apple Silicon con memoria unificada, útil para autocompletado y generación de código sin depender de la nube. La idoneidad concreta depende del rendimiento real, que no está documentado.
- Prototipado de agentes de código en estaciones de trabajo Mac: si el modelo base soporta tool calling (no confirmado), podría integrarse en flujos de edición de repositorios locales.
- Evaluación de cuantizaciones: este repositorio sirve para comparar la calidad de la cuantización oQ de 4 bits frente al modelo base en tareas de código, midiendo degradación de calidad.
- Despliegue en entornos con restricciones de memoria: al ocupar 21,6 GB en disco, es una opción para equipos con 32 GB o más de memoria unificada donde no cabría una versión en fp16.
- Experimentación académica con modelos MoE cuantizados: útil para estudiar el efecto de la precisión mixta con group size 64 en modelos de mezcla de expertos.
- Inferencia offline en portátiles: al no requerir GPU NVIDIA, permite trabajar sin conexión en flujos de generación de código o documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 21,6 GB en disco; en inferencia se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de contexto y caché KV (no cuantificado en la información disponible).
- GPU recomendadas: Apple Silicon con memoria unificada (la librería MLX solo funciona en hardware Apple). No hay datos para GPU NVIDIA.
- Cabe en consumer GPU: no aplica en el formato MLX; para NVIDIA habría que reconvertir los pesos.
- Opciones de despliegue: MLX (librería declarada). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables ni métricas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; hay que consultar la licencia del modelo base Qwen 3.5 MoE antes de usarlo en producción.
- La cuantización a 4 bits con precisión mixta puede degradar la calidad respecto al modelo original, especialmente en tareas de razonamiento y código; no hay evaluación publicada.
- El nombre sugiere 35B totales y 3B activos, pero no está verificado; no dimensionar infraestructura basándose solo en el nombre.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación.
- El formato MLX limita el despliegue a hardware Apple; no es directamente portable a ecosistemas CUDA sin conversión.
- Repositorio con muy poca tracción (32 descargas, 2 likes) y sin pipeline declarado; conviene validar la integridad de los pesos antes de usarlo.
- El sufijo "mtp" no está explicado en la model card; no asumir que la decodificación especulativa esté activa.

## Enlaces

- Hugging Face: https://huggingface.co/fritskarl/Qwopus3.6-35B-A3B-Coder-oQ4-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Perfil del autor en Hugging Face: https://huggingface.co/fritskarl
- Perfil del autor en X: https://x.com/FritsKarl
- Patrocinio / builds personalizados: https://fritskarl.com/sponsor/
