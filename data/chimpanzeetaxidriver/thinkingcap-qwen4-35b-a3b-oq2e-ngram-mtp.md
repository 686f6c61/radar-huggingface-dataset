# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ2e-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ2e-ngram-mtp es un checkpoint cuantizado del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de aproximadamente 35.000 millones de parámetros lógicos en el backbone de lenguaje, con unas 3.000 millones de activaciones por token segun la nomenclatura A3B. Lo publica el usuario chimpanzeetaxidriver en Hugging Face y esta pensado para ejecutarse con MLX, el framework de Apple para inferencia en silicio propio (Apple Silicon).

El checkpoint aplica cuantizacion mixta con la herramienta oQ (oMLX v0.8.6rc2), combinando pesos en 2, 4, 8 bits y BF16 segun la sensibilidad de cada capa, y anade una tabla de embeddings N-gram de 20.480 millones de pesos junto con una cabeza MTP (multi-token prediction) de 0.859 mil millones. El resultado es un repositorio de 55,4 GB con una media efectiva de 7,804 bits por peso en el checkpoint completo, o 3,185 bits por peso si se excluye la tabla N-gram.

Su relevancia es acotada: no es un modelo base nuevo sino una receta de compresion experimental orientada a despliegue local en Mac, con decodificacion especulativa mediante MTP y refuerzo de contexto por N-gram. No hay informacion publicada sobre licencia, idiomas ni evaluaciones de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe) con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 56,823B logicos en el checkpoint (35,038B en el modelo de lenguaje, 20,480B en N-gram, 0,447B en vision, 0,859B en MTP) |
| Parametros activos | Aproximadamente 3B segun la nomenclatura A3B del nombre (no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit group 64, affine 4-bit group 64, affine 8-bit group 128, affine 8-bit group 64 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El backbone es un transformer MoE identificado en los tags como `qwen4_moe`, con 35,038 mil millones de pesos logicos en el modelo de lenguaje. Sobre esa base se anaden tres componentes: un modulo de vision de 0,447 mil millones de parametros, una cabeza MTP de 0,859 mil millones para prediccion multi-token (util como borrador en decodificacion especulativa) y una tabla de embeddings N-gram de 20,480 mil millones de pesos, que constituye el 36% del almacenamiento del repositorio (38,148 GiB).

La cuantizacion se realizo con oQ de oMLX v0.8.6rc2 en precision mixta. La distribucion de bits es la siguiente: 32,212B en affine 2-bit group 64 (56,688% de los pesos logicos, 2,50 bits/peso efectivos), 0,842B en affine 4-bit group 64, 0,129B en affine 8-bit group 128, 2,689B en affine 8-bit group 64 y 20,950B en BF16 (36,869%, 16 bits/peso). El total almacenado es de 51,624 GiB. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento mediante el backbone MoE Qwen4.
- Procesamiento de vision: el checkpoint incluye un modulo de vision de 0,447B parametros, lo que sugiere capacidades multimodal imagen-texto (no confirmado en la model card).
- Decodificacion especulativa mediante la cabeza MTP, que permite generar varios tokens por paso de verificacion.
- Refuerzo de contexto por tabla de embeddings N-gram de gran tamano, orientada a mejorar la prediccion de secuencias frecuentes.
- Soporte de tool calling y agentes: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en Macs con memoria unificada alta, aunque el checkpoint completo de 51,6 GiB exige equipos con al menos 64 GB de RAM unificada.
- Prototipado de decodificacion especulativa: la cabeza MTP incluida permite investigar y medir el speedup de tecnicas de draft-and-verify en entornos MLX.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de la distribucion de bits por capa generada por oQ, con informes detallados de bits/peso por componente.
- Evaluacion de refuerzo N-gram: la tabla de 20,480B pesos permite estudiar el impacto de embeddings N-gram en la perplejidad y en tareas de completado de texto.
- Despliegue offline en estaciones de trabajo Mac: para tareas de generacion de texto y analisis de imagenes sin conexion a servicios en la nube, siempre que la licencia lo permita (no disponible).
- Experimentos academicos de compresion: comparar la calidad de un MoE de 35B en 2-bit mixto frente al modelo original en BF16 en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el checkpoint ocupa 51,624 GiB en disco; la inferencia requiere al menos esa cantidad de memoria mas overhead de activaciones y cache KV, por lo que se recomienda un minimo de 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). No es compatible con CUDA de forma nativa al estar en formato MLX.
- Cabe en GPU consumer: si, en Macs de gama alta con 64 GB o mas de memoria unificada. En GPUs NVIDIA consumer (RTX 4090 de 24 GB) no cabe sin una cuantizacion adicional.
- Opciones de despliegue: MLX (libreria nativa del checkpoint), mlx-lm y servidores compatibles con MLX. No hay pesos GGUF publicados en este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ2e-ngram-mtp | 56,8B logicos (35B LM + 20,5B N-gram + MTP + vision) | No disponible | MLX safetensors | No disponible | Hugging Face (0 descargas) |
| Qwen3-30B-A3B | 30,5B totales, ~3,3B activos | 32K-128K segun variante | safetensors, GGUF | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-32B | 32,5B densos | 128K | safetensors, GGUF | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B totales, ~12,9B activos | 32K | safetensors, GGUF | Apache 2.0 | Hugging Face |

La comparativa con Qwen3-30B-A3B es la mas directa por tratarse de un MoE de tamano y activaciones similares, pero no se dispone de datos de rendimiento del checkpoint cuantizado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion agresiva a 2 bits en el 56,7% de los pesos logicos implica una perdida de calidad potencialmente significativa frente al modelo original en BF16; no hay evaluaciones publicadas que la cuantifiquen.
- La tabla N-gram de 20,480B pesos domina el almacenamiento (38,148 GiB) y no aporta capacidad de razonamiento, solo refuerzo estadistico de secuencias.
- Licencia no disponible: no se puede asumir uso comercial sin verificar los terminos del modelo base Qwen4 subyacente.
- Idiomas soportados no disponibles.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- El checkpoint esta en formato MLX, lo que limita su despliegue a ecosistema Apple y complica su uso en servidores Linux con GPU NVIDIA.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de estabilidad en produccion.
- El recuento de parametros del autor no esta verificado y no debe usarse para inferir VRAM sin comprobar los pesos reales.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en tareas sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ2e-ngram-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
