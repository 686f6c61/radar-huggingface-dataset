# bambocher/Qwen3.6-35B-A3B-oQ4e-mtp

## Resumen

Qwen3.6-35B-A3B-oQ4e-mtp es una cuantización mixta de precisión del modelo Qwen3.6-35B-A3B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original de Qwen a formato MLX mediante la herramienta oQ (oMLX v0.7.1rc1), pensada para ejecución eficiente en hardware Apple Silicon. El sufijo A3B indica una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parámetros activos por token, y MTP hace referencia a la cabeza multi-token prediction incluida en el checkpoint.

El modelo conserva el backbone del Qwen3.6 original (familia Qwen3.5 MoE según el tag `qwen3_5_moe`) con un total de 35.951.822.704 parámetros reales en safetensors, de los cuales 34.661B corresponden al modelo de lenguaje, 0.447B a la torre de visión y 0.845B a la cabeza MTP. La cuantización resultante ocupa 20.128 GiB en disco, con una media efectiva de 4.809 bits por peso, lo que permite desplegar un modelo de casi 36B parámetros en equipos con memoria unificada de 32 GB o superior.

La relevancia de esta ficha radica en que es una de las pocas conversiones MLX publicadas de la familia Qwen3.6 MoE con visión y decodificación especulativa MTP integradas. Al ser una cuantización de terceros, la licencia, los idiomas y los datos de rendimiento no están documentados en el repositorio, por lo que su uso en producción exige verificar la licencia del modelo base antes de cualquier despliegue comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen3_5_moe`) con torre de visión y cabeza MTP |
| Parametros totales | 35.951.822.704 (35.952B) |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit group 64, 5-bit group 128, 6-bit group 128, 8-bit group 128, 8-bit group 64 y BF16; media efectiva 4.809 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio (depende de la licencia del Qwen3.6-35B-A3B original) |
| Formato de pesos | safetensors en formato MLX (librería `mlx`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del Qwen3.6-35B-A3B, un transformer de mezcla de expertos con 35.952B parámetros totales y aproximadamente 3B activos por token. La distribución de precisión es heterogénea: el 93,437% de los pesos lógicos (33.592B) se almacenan en affine 4-bit con grupo de 64, lo que ocupa 17.598 GiB; el 3,274% (1.177B) sube a 8-bit grupo 64; el 1,599% (0.575B) a 5-bit grupo 128; el 1,329% (0.478B) permanece en BF16; y el resto se reparte entre 6-bit y 8-bit grupo 128. Esta asignación selectiva de bits busca preservar la calidad en capas sensibles (probablemente embeddings, cabezas de atención y proyecciones de visión) mientras comprime agresivamente el cuerpo del MoE.

El componente de visión (0.447B) se almacena en 0.893 GB y la cabeza MTP (0.845B) en 0.503 GB, lo que confirma que el checkpoint soporta entrada multimodal y decodificación especulativa multi-token. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base empleó RLHF o DPO. La model card no documenta ningún proceso de ajuste adicional por parte del autor de la cuantización: es una conversión pura de pesos.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del Qwen3.6-35B-A3B base.
- Procesamiento de imágenes gracias a la torre de visión de 0.447B parámetros incluida en el checkpoint.
- Decodificación especulativa mediante la cabeza MTP de 0.845B parámetros, que permite proponer varios tokens por paso y acelerar la inferencia en MLX.
- Razonamiento multi-paso y modo thinking, presumiblemente con etiquetas think, aunque la model card no lo detalla.
- Capacidades multilingües: no disponibles en la documentación del repositorio.
- Tool calling y function calling: no documentado en la model card, aunque es una capacidad habitual en la familia Qwen3.
- Ejecución nativa en Apple Silicon mediante la librería MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 20.128 GiB cabe en equipos con 32 GB o 64 GB de memoria unificada (M2 Pro/Max, M3 Max, M4 Pro/Max), permitiendo ejecutar un MoE de 36B parámetros sin GPU dedicada.
- Asistente de análisis de documentos con imágenes: la torre de visión integrada permite procesar capturas, diagramas y páginas escaneadas junto con texto en una sola pasada.
- Generación de código asistida en local: un MoE con 3B activos ofrece latencia baja por token, adecuada para autocompletado en editores sobre hardware Apple.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP reduce el número de pasos de decodificación, lo que mejora el throughput en bucles de razonamiento multi-paso.
- Investigación en cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de asignar 4, 5, 6 y 8 bits por capa en la calidad final de un MoE.
- Despliegue en estaciones de trabajo sin conectividad: al ser un modelo local en formato MLX, permite escenarios de privacidad estricta donde no se puede enviar datos a la nube.
- Evaluación comparativa de decodificación especulativa: útil para medir la ganancia real de MTP frente a decodificación autoregresiva estándar en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20.128 GiB solo para pesos; con overhead de KV cache y activaciones, se recomienda un mínimo de 24-32 GB de memoria unificada.
- Hardware objetivo: Apple Silicon con memoria unificada (M1/M2/M3/M4 Pro, Max y Ultra). La librería MLX no está pensada para GPU NVIDIA.
- GPU NVIDIA: no aplicable de forma nativa; requeriría conversión a otro formato (GGUF, safetensors estándar) no incluida en este repositorio.
- Cabe en consumer GPU: no en el sentido tradicional; sí en Mac con 32 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX. No se proporcionan pesos GGUF ni integración con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; la model card no incluye mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-oQ4e-mtp (este) | 35.952B totales / ~3B activos | no disponible | MLX safetensors 4.809 bits/peso | no disponible | Hugging Face, 24 descargas |
| Qwen3.6-35B-A3B (original) | 35.952B totales / ~3B activos | no disponible | safetensors BF16 | según Qwen | Hugging Face (modelo base) |
| Otras cuantizaciones MLX 4-bit del mismo base | 35.952B totales / ~3B activos | no disponible | MLX safetensors 4-bit uniforme | según Qwen | Hugging Face |
| Versiones GGUF del mismo base | 35.952B totales / ~3B activos | no disponible | GGUF Q4_K_M, Q5_K_M, etc. | según Qwen | Hugging Face |

La ventaja diferencial de esta conversión frente a una cuantización 4-bit uniforme es la asignación selectiva de 5, 6, 8 bits y BF16 a un 6,5% de los pesos, lo que debería reducir la degradación en capas sensibles a costa de un tamaño ligeramente superior (20.128 GiB frente a los aproximadamente 18 GiB de un 4-bit puro). No se dispone de datos de benchmarks que cuantifiquen esa diferencia.

## Limitaciones y advertencias

- La licencia no está declarada en el repositorio; es imprescindible consultar la licencia del Qwen3.6-35B-A3B original antes de cualquier uso comercial.
- Es una cuantización de terceros con 24 descargas y 0 likes: no ha pasado por una validación comunitaria amplia.
- La cuantización mixta puede introducir degradaciones no medidas en tareas específicas; no hay benchmarks publicados que las cuantifiquen.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la falta de evaluación publicada tras la cuantización.
- La model card indica que el checkpoint se re-cuantizó el 2026-10-20 con oMLX v0.7.1rc1; versiones anteriores pueden tener pesos distintos.
- La cabeza MTP y la torre de visión requieren que el runtime MLX las soporte explícitamente; no todos los forks de `mlx-lm` lo hacen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.6-35B-A3B-oQ4e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base Qwen3.6-35B-A3B: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
