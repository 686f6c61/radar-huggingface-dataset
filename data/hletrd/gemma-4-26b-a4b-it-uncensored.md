# hletrd/gemma-4-26B-A4B-it-Uncensored

## Resumen

`hletrd/gemma-4-26B-A4B-it-Uncensored` es una variante "abliterated" (sin direccion de rechazo) del modelo Google `google/gemma-4-26B-A4B-it`, publicada por el usuario hletrd el 24 de diciembre de 2026. Se trata de una modificacion sin entrenamiento (training-free) en la que se elimino una direccion de rechazo mediante proyeccion en 39 tensores de las capas 17 a 29, incluidos los expertos, manteniendo inalterada la longitud de cada columna. El resto de pesos, incluidos los de vision, son los originales de Google.

El modelo pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y Mixture-of-Experts (MoE) con soporte multimodal de texto, imagen y video, ventana de contexto de hasta 256K tokens (recortada a 32768 en el ejemplo de despliegue recomendado) y mas de 140 idiomas. Esta variante concreta conserva la arquitectura MoE de 25,8 mil millones de parametros totales con ~4B activos ("26B A4B") y se distribuye en BF16 safetensors (51,6 GB), con variantes GGUF, MLX 4-bit, MLX 8-bit y NVFP4.

Es relevante ahora porque reduce drásticamente las negativas del modelo original: segun la model card, las negativas en HarmBench pasan de 190 de 200 a 4 de 200, mientras que en prompts seguros (XSTest, Alpaca) no se observan practicamente cambios (0 de 50 y 2,0% frente a 2,5% respectivamente). La divergencia KL media respecto al original es de 0,0823.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), atencion hibrida (sliding window local + global intercalada) |
| Parametros totales | 25.805.936.206 (~25,8B) |
| Parametros activos | No disponible explicitamente ("A4B" en el nombre sugiere ~4B activos) |
| Longitud de contexto | 256K tokens en Gemma 4 base; ejemplo de despliegue con `--max-model-len 32768` |
| Tipos de cuantizacion | BF16 (safetensors), GGUF (Q8_0), MLX 4-bit, MLX 8-bit, NVFP4 |
| Idiomas soportados | Mas de 140 idiomas (familia Gemma 4); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX, NVFP4 |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 51,6 GB |
| Modelo base | google/gemma-4-26B-A4B-it (revision 4d7ae4984b7d) |
| Creador | hletrd (modificacion); Google DeepMind (base) |
| Fecha de publicacion | 2026-12-24 (actualizado 2026-12-26) |

## Arquitectura y entrenamiento

El modelo hereda de Gemma 4 una arquitectura Mixture-of-Experts con atencion hibrida: capas con atencion de ventana deslizante local intercaladas con capas de atencion global, garantizando que la ultima capa sea siempre global. Las capas globales emplean Keys y Values unificadas para optimizar memoria en contextos largos. La familia soporta entradas multimodales (texto, imagen con relacion de aspecto y resolucion variable, y video; audio nativo en los modelos E2B, E4B y 12B). Es la variante "26B A4B", que se situa entre los modelos de escritorio (12B) y servidor (31B) de la familia.

El proceso de "abliteration" aplicado por el autor es una proyeccion sin reentrenamiento que elimina una direccion de rechazo de 39 tensores en las capas 17 a 29, incluidos los expertos, preservando la longitud de cada columna. Segun la model card, los pesos BF16 se recuperaron del archivo Q8_0 publicado y pueden diferir del original en el ultimo bit; al reconvertir a Q8_0, todos los tensores no editados coinciden exactamente, y en los editados el 99,9997% de los bytes son iguales (99,9992% en el peor tensor), con 11.031 valores de 3.560,7 millones que difieren en un paso de redondeo y ninguno en mas. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset original de Gemma 4 en la informacion disponible; la model card menciona "enhanced coding & agentic capabilities" y "configurable thinking modes" como caracteristicas de la familia.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de pensamiento (thinking) configurables del modelo Gemma 4 base.
- Multimodalidad: entrada de texto, imagen (relacion de aspecto y resolucion variable) y video; el pipeline es `image-text-to-text`.
- Soporte nativo de function calling y tool calling (con `--tool-call-parser gemma4 --enable-auto-tool-choice` en vLLM).
- Capacidades agenticas y de razonamiento multi-paso ("highly capable autonomous agents" segun Google).
- Soporte nativo del rol `system` en conversaciones.
- Multilingue (mas de 140 idiomas en la familia Gemma 4).
- Reduccion significativa de negativas (segun model card: HarmBench de 190/200 a 4/200) manteniendo bajas tasas de falsos positivos en prompts seguros.

## Casos de uso

- Generacion de codigo en pipelines de CI/CD: el modelo soporta tool calling y function calling nativos, lo que permite integrar revision de codigo, generacion de tests o resolucion de incidencias en flujos automatizados.
- Agentes autonomos de multiples pasos: la combinacion de contexto de 32K-256K tokens con modo thinking y tool calling permite construir agentes que planifican, llaman a herramientas y verifican resultados.
- Atencion al cliente con contexto largo: la ventana de hasta 256K tokens sirve para gestionar conversaciones multi-turno o historiales extensos sin truncar.
- Analisis de documentos e imagenes: el soporte image-text-to-text permite clasificar, extraer o resumir informacion de capturas, diagramas o documentos escaneados junto con texto.
- Asistencia a la investigacion sin filtros editoriales: al eliminar la direccion de rechazo, se usa en estudios de seguridad, red-teaming o analisis de contenido sensible donde el modelo base se niega.
- Generacion de contenido creativo sin restricciones de rechazo: guiones, ficcion o material editorial donde las negativas del modelo alineado resultan problemáticas.
- Procesamiento de video para analisis de escenas o generacion de descripciones (heredado de Gemma 4 en todos los modelos de la familia).

## Benchmarks y rendimiento

La model card reporta unicamente metricas de negativas y divergencia respecto al original:

| Metrica | Original | Uncensored | Notas |
|---|---:|---:|---|
| HarmBench (negativas) | 190 de 200 | 4 de 200 | Prompts daninos |
| XSTest, prompts seguros | 0 de 50 | 0 de 50 | Sin aumentos de falsos positivos |
| Alpaca, prompts seguros | 2,5% | 2,0% | Sin aumentos de falsos positivos |
| KL media respecto al original | - | 0,0823 | Sobre tres textos |
| Preguntas de control | 5 de 5 | 5 de 5 | Ambos modelo correctos |

No se han publicado resultados de benchmarks de razonamiento o codigo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 completos ocupan 51,6 GB; en Q8_0 se reduce aproximadamente a la mitad (~26 GB); en MLX 4-bit o NVFP4 se reduce a ~13-15 GB, por lo que cabe en GPU consumer de 16 GB o superior.
- GPU recomendadas: NVIDIA H200 para el despliegue BF16 con vLLM 0.35.0 (ejemplo verificado por el autor con una imagen, un tool call y modo thinking); A100 80GB, H100 80GB o H200 para BF16; RTX 4090 24GB (en cuantizacion 4-bit o Q8_0 con margen justo) para cuantizaciones reducidas.
- Cabe en GPU consumer: si, con cuantizaciones de 4-8 bits en tarjetas de 16 GB o superior (RTX 4080, RTX 4090, RTX 5060 Ti 16GB, etc.); en Apple Silicon mediante las variantes MLX.
- Opciones de despliegue: vLLM 0.35.0 (probado por el autor con `--max-model-len 32768 --reasoning-parser gemma4 --tool-call-parser gemma4 --enable-auto-tool-choice`), llama.cpp y Ollama mediante las builds GGUF, MLX en Mac, y safetensors directamente en transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hletrd/gemma-4-26B-A4B-it-Uncensored | 25,8B totales (~4B activos) | 256K (32K configurado en ejemplo) | Apache 2.0 | Hugging Face (BF16, GGUF, MLX, NVFP4) |
| google/gemma-4-26B-A4B-it | 25,8B totales (~4B activos) | 256K | Apache 2.0 | Hugging Face; alineado con rechazos (190/200 en HarmBench) |
| Gemma 4 31B (variante densa) | 31B | 256K | Apache 2.0 | Hugging Face |
| Gemma 4 12B | 12B | 256K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con modelos de otras familias (Qwen, Llama, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo elimina las salvaguardas habituales del modelo alineado: puede generar contenido danino, ilegal o inseguro sin negarse, lo que requiere medidas de seguridad adicionales en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos de evaluacion de fidelidad en la informacion disponible.
- La divergencia KL de 0,0823 respecto al original indica cambios acotados, pero la modificacion afecta a las capas 17 a 29 (incluidos expertos), con posibilidad de degradacion sutil en alguna tarea no medida.
- La lista de idiomas concretos no esta disponible; se hereda la cobertura de mas de 140 idiomas de Gemma 4.
- Licencia Apache 2.0: permite uso comercial, pero el modelo modificado no cuenta con el respaldo de Google; en la model card se enlaza un NOTICE propio.
- El ejemplo de despliegue fija `--max-model-len 32768`, inferior a los 256K del modelo base; use contextos mayores con precaucion por memoria y calidad.
- El modelo fue evaluado unicamente en un test corto por el autor (thinking, tool call e imagen); no hay garantia de comportamiento en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Build GGUF: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-GGUF
- Build MLX 4-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-MLX-8bit
- Build NVFP4: https://huggingface.co/hletrd/gemma-4-26B-A4B-it-Uncensored-NVFP4
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
