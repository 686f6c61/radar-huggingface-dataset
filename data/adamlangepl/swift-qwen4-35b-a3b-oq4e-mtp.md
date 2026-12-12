# AdamLangePL/Swift-Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ4e-mtp es una version cuantizada del modelo Qwen4-35B-A3B, distribuida por el usuario AdamLangePL en Hugging Face. Se trata de un checkpoint en formato MLX (Apple Silicon) generado con la herramienta oQ (oMLX v0.8.6rc1) mediante cuantizacion de precision mixta, con un promedio efectivo de 4,958 bits por peso sobre el checkpoint completo. El modelo base pertenece a la familia Qwen4 con arquitectura MoE (mixture of experts), segun indican los tags `qwen4_moe` y la nomenclatura A3B (aproximadamente 3 mil millones de parametros activos).

El checkpoint contiene 56.823 millones de parametros totales, de los cuales 35.038 millones corresponden al modelo de lenguaje, 20.480 millones a una tabla de embeddings N-gram, 0.447 millones a un modulo de vision y 0.859 millones a una cabeza MTP (multi-token prediction). Esta estructura sugiere un modelo multimodal con decodificacion especulativa integrada, orientado a inferencia eficiente en hardware Apple.

La relevancia de esta ficha es principalmente practica: permite evaluar el coste de almacenamiento y despliegue de un modelo MoE multimodal cuantizado para MLX, asi como entender la distribucion de bits por componente. No obstante, la informacion publicada por el autor es muy limitada (sin model card descriptiva, sin licencia declarada y sin benchmarks), por lo que muchos datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con modulo de vision y cabeza MTP; familia Qwen4 |
| Parametros totales | 56.823.261.843 (56,823B) |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16, N-gram affine 4-bit grupo 32; promedio efectivo 4,958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repo | 35,2 GB (32,797 GiB de pesos) |

## Arquitectura y entrenamiento

El checkpoint deriva de un modelo Qwen4 con arquitectura MoE, tal como reflejan los tags `qwen4_moe` y la convencion de nombres A3B (parametros activos reducidos frente a los totales). La distribucion de pesos revela cuatro componentes diferenciados: el modelo de lenguaje (35,038B parametros logicos, almacenados en 19,569 GiB), una tabla de embeddings N-gram de 20,480B parametros (11,921 GiB), un modulo de vision de 0,447B (0,832 GiB) y una cabeza MTP de 0,859B (0,475 GiB). La presencia de la cabeza MTP apunta a multi-token prediction, tecnica habitual para decodificacion especulativa y mejora del throughput.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc1), que aplica precision mixta por tensor: la mayor parte de los pesos del modelo de lenguaje se almacena en affine 4-bit con grupo 64 (33,018B parametros, 4,50 bits/peso efectivos), mientras que una fraccion pequena se mantiene en 6-bit, 8-bit o BF16 (0,470B parametros en BF16, probablemente capas sensibles como normas o embeddings criticos). La tabla N-gram usa affine 4-bit con grupo 32, lo que arroja 5,00 bits/peso efectivos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF, DPO u otras fases de alineamiento.

## Capacidades

- Generacion de texto y razonamiento: el modelo de lenguaje de 35B parametros logicos (aproximadamente 3B activos) soporta tareas generativas y de razonamiento, aunque no se han publicado evaluaciones que lo confirmen.
- Procesamiento de vision: incluye un modulo de vision de 0,447B parametros, lo que indica capacidad multimodal imagen-texto.
- Prediccion multi-token (MTP): la cabeza dedicada de 0,859B parametros sugiere soporte de decodificacion especulativa para acelerar la generacion.
- Embeddings N-gram: la tabla de 20,480B parametros podria emplearse para recuperacion o modelado de secuencias largas, aunque su funcion exacta no esta documentada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible; la model card no menciona etiquetas think.

## Casos de uso

- Inferencia local en Apple Silicon: al estar en formato MLX y ocupar 32,8 GiB, el checkpoint puede cargarse en equipos Mac con memoria unificada de 64 GB o superior (M2 Max, M3 Max, M4 Max), permitiendo ejecutar un modelo MoE multimodal sin GPU dedicada.
- Prototipado de aplicaciones multimodales: el modulo de vision integrado permite construir demos de descripcion de imagenes o respuesta visual a preguntas en entornos de desarrollo sobre macOS, sin necesidad de infraestructura en la nube.
- Evaluacion de tecnicas de cuantizacion mixta: investigadores interesados en oQ/oMLX pueden usar este checkpoint como referencia para medir el impacto de la precision mixta (4/6/8 bits) en calidad frente al modelo original en BF16.
- Generacion asistida con decodificacion especulativa: la cabeza MTP permite experimentar con estrategias de prediccion multi-token para reducir la latencia por token en tareas de generacion larga.
- Investigacion sobre embeddings N-gram: la tabla de 20,480B parametros puede estudiarse como mecanismo de memoria o recuperacion en pipelines de generacion aumentada, aunque su API no esta documentada.
- Despliegue en estaciones de trabajo con memoria unificada: para equipos con 64-128 GB de RAM unificada, el modelo ofrece una alternativa de gran tamano con consumo de almacenamiento moderado (35,2 GB) frente a versiones BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 33-36 GB para cargar los pesos en memoria; se recomienda 64 GB de memoria unificada para dejar margen a cache KV y contexto.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1/M2/M3/M4, especialmente variantes Max y Ultra). No es compatible de forma nativa con CUDA.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 64 GB o mas; no es viable en GPUs NVIDIA de 24 GB (RTX 4090) sin conversion de formato y posiblemente sin reducir contexto.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm y herramientas del ecosistema oMLX. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ4e-mtp | 56,823B | aproximadamente 3B (no confirmado) | no disponible | MLX safetensors 4,958 bits/peso | no disponible | Hugging Face (0 descargas) |
| Modelo base Qwen4-35B-A3B (BF16) | no disponible | aproximadamente 3B | no disponible | safetensors | no disponible | no disponible en la informacion |
| Alternativas MoE cuantizadas para MLX | no disponible | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion proporcionada no incluye benchmarks ni especificaciones del modelo base.

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan capacidades, idiomas, contexto ni comportamiento esperado, lo que dificulta su uso en produccion sin validacion previa.
- Licencia no declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor o consultarse la licencia del modelo base Qwen4 antes de cualquier despliegue.
- Riesgo de degradacion por cuantizacion: la precision mixta de 4,958 bits/peso puede introducir perdida de calidad frente al modelo original, especialmente en tareas de razonamiento o codigo; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay informacion sobre alineamiento o mitigaciones aplicadas.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto e idioma: no disponibles.
- Dependencia de hardware Apple: el formato MLX limita el despliegue a ecosistema Apple Silicon; no es directamente portable a CUDA sin conversion.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria y el soporte.
- Fecha de creacion futura (2026-12-12): el metadato indica una fecha posterior a la actual, lo que puede reflejar un error de publicacion o un repositorio de prueba; conviene verificar la integridad del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/AdamLangePL/Swift-Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
