# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-mtp

## Resumen

Qwen4-35B-A3B-oQ3e-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros lógicos en el módulo de lenguaje y 3.000 millones activos por token, según la nomenclatura del nombre. La ha publicado el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.6rc1), un esquema de cuantización de precisión mixta orientado a la librería MLX de Apple, lo que la hace ejecutable en hardware Apple Silicon.

El checkpoint completo almacena 56.823 millones de parámetros, de los cuales 20.480 millones corresponden a una tabla de embeddings N-gram y 0.447 millones a un módulo de visión; el resto se reparte entre el modelo de lenguaje (35.038 millones) y una cabeza MTP (multi-token prediction) de 0.859 millones. La cuantización resultante ocupa 30,9 GB en disco con una media efectiva de 4,345 bits por peso (3,976 sin contar los embeddings N-gram), lo que permite servir un MoE de esta escala en equipos con memoria unificada de 32-64 GB.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización mixta poco habitual (asignación de 3 a 8 bits por tensor según sensibilidad, más una tabla N-gram en 4 bits), y por otro advierte de que se trata de una publicación sin descargas ni validación comunitaria, con licencia e idiomas no declarados, lo que exige cautela antes de usarla en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`) con cabeza MTP y módulo de visión; pesos en formato MLX |
| Parámetros totales | 56.823.261.843 (incluye 20.480B de embeddings N-gram, 0.447B de visión y 0.859B de cabeza MTP) |
| Parámetros activos | 3B según el nombre del modelo (no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: affine 3/4/5/6/8 bits (grupo 64), affine 8 bits (grupo 128), BF16, N-gram affine 4 bits (grupo 32); media efectiva 4,345 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors en formato MLX (`mlx`, `safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.000 millones de parámetros en el módulo de lenguaje y 3.000 millones activos por token, según el nombre `35B-A3B`. Incorpora tres componentes adicionales que sí detalla la model card: una tabla de embeddings N-gram de 20.480 millones de parámetros (el 36 % del total), un codificador de visión de 0.447 millones y una cabeza de predicción multi-token (MTP) de 0.859 millones, utilizada habitualmente para decodificación especulativa y aceleración de la generación.

No hay información sobre el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO) ni sobre el proceso de cuantización más allá de la herramienta empleada. La model card solo documenta la distribución de bits: la mayor parte de los pesos del lenguaje (32.212 millones, 56,7 %) se almacenan en affine 3 bits con grupo 64, mientras que capas sensibles se elevan a 4, 5, 6 y 8 bits, y 0.470 millones se mantienen en BF16. Los embeddings N-gram usan affine 4 bits con grupo 32. Esta asignación selectiva busca preservar la calidad en las capas críticas a costa de un tamaño ligeramente superior al de una cuantización uniforme de 4 bits.

## Capacidades

- Generación de texto y razonamiento: el módulo de lenguaje de 35B (3B activos) está diseñado para tareas de comprensión y generación, aunque no se detallan evaluaciones.
- Procesamiento de visión: el checkpoint incluye un módulo de visión de 0.447 millones de parámetros, lo que sugiere capacidad multimodal imagen-texto (no confirmada en la model card).
- Decodificación especulativa: la cabeza MTP de 0.859 millones permite generar varios tokens por paso, reduciendo la latencia en inferencia.
- Tool calling y agentes: no disponible; la model card no menciona soporte de function calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible.
- Ejecución en Apple Silicon: al estar en formato MLX, se integra con el ecosistema `mlx` y `mlx-lm` para Mac con chip M-series.

## Casos de uso

- Inferencia local en Mac: el checkpoint de 30,9 GB cabe en equipos con 32-64 GB de memoria unificada (Mac Studio, MacBook Pro M3/M4 Max), permitiendo ejecutar un MoE de 35B sin GPU dedicada.
- Prototipado de asistentes multimodales: el módulo de visión incluido permite experimentar con flujos imagen-pregunta en local, útil para demos y validación de concepto.
- Investigación en cuantización: la distribución mixta de bits (3 a 8) sirve como caso de estudio para medir el impacto de la precisión selectiva en la calidad de un MoE.
- Generación de texto asistida en escritorio: con 3B parámetros activos, el modelo ofrece un equilibrio entre calidad y velocidad adecuado para autocompletado, resumen y redacción en aplicaciones de escritorio.
- Aceleración mediante MTP: la cabeza de predicción multi-token puede aprovecharse en pipelines de generación de bajo coste para reducir el número de pasos de decodificación.
- Evaluación comparativa de formatos: útil para comparar el rendimiento de MLX frente a GGUF o safetensors estándar en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint ocupa 30,9 GB en disco (28,742 GiB); en inferencia se necesita al menos esa cantidad más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 36-40 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 48-64 GB o superior (M2 Ultra, M3 Max, M4 Max); no está pensado para GPUs NVIDIA por el formato MLX.
- GPU de consumo: cabe en Mac con 32 GB solo si se reduce el contexto o se recorta la tabla N-gram; en 36 GB o más es viable con margen ajustado.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles; dependerán del chip Apple y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ3e-mtp | 35B lógicos (3B activos) + 20,5B N-gram | no disponible | MLX safetensors | no disponible | 0 descargas |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no disponible | safetensors | no disponible | no disponible en la información |
| Cuantizaciones GGUF equivalentes de MoE 30-35B | ~30-35B | variable | GGUF | según autor | amplia en Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones del modelo original que permitan una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Publicación sin validación: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de que el checkpoint funcione correctamente.
- Licencia no declarada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier despliegue.
- Idiomas no declarados: se desconoce la cobertura multilingüe real.
- Cuantización agresiva: el 56,7 % de los pesos del lenguaje está en 3 bits, lo que puede degradar razonamiento, matemáticas y código frente al modelo original.
- Tabla N-gram de 20,5B: representa el 36 % del checkpoint y su función exacta no se documenta; puede inflar el uso de memoria sin beneficio claro en todas las tareas.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta publicación.
- Dependencia de Apple Silicon: el formato MLX limita el despliegue a hardware Apple; no hay ruta directa a CUDA.
- Sesgos: no disponibles; no se han publicado evaluaciones de sesgo o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ3e-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
