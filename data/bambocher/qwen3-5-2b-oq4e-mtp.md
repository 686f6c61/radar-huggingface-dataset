# bambocher/Qwen3.5-2B-oQ4e-mtp

## Resumen

Qwen3.5-2B-oQ4e-mtp es una cuantizacion mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos ya entrenados, recomprimidos mediante la herramienta oQ de oMLX v0.7.3 con precision mixta. El checkpoint resultante ocupa 1,849 GB en almacenamiento (1,722 GiB) frente a los 2.274.069.824 parametros logicos del modelo original, con un promedio efectivo de 6,504 bits por peso.

La relevancia de esta ficha reside en que combina tres elementos poco habituales en un modelo de 2B: cuantizacion por capas con asignacion diferenciada de bits (4, 5, 6 y BF16), una cabeza MTP (multi-token prediction) para decodificacion especulativa, y un modulo de vision de 0,331B parametros. El resultado es un checkpoint orientado a inferencia local en Apple Silicon mediante MLX, con un peso en disco que permite ejecutarlo en equipos con memoria unificada modesta.

No se dispone de informacion sobre el proceso de entrenamiento original del Qwen3.5-2B, ni sobre su licencia, idiomas o resultados de evaluacion, ya que la model card unicamente documenta el proceso de cuantizacion. Cualquier dato relativo al modelo base debe consultarse en la ficha oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con cabeza MTP y modulo de vision; pesos cuantizados con oQ (oMLX v0.7.3) |
| Parametros totales | 2.274.069.824 (2,274B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4-bit grupo 64, affine 5-bit grupo 64, affine 6-bit grupo 64 y BF16; promedio efectivo 6,504 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 5,5 GB (checkpoint empaquetado 1,849 GB; almacenamiento de tensores 1,722 GiB) |

Desglose de la cuantizacion por tipo de tensor:

| Formato de almacenamiento | Pesos logicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 1,293B | 56,836% | 0,677 GiB | 4,50 |
| Affine 5-bit, grupo 64 | 0,639B | 28,104% | 0,409 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 0,002B | 0,092% | 0,002 GiB | 6,50 |
| BF16 | 0,340B | 14,967% | 0,634 GiB | 16,00 |
| Total | 2,274B | 100% | 1,722 GiB | 6,504 |

Desglose por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 1,882B | 1,060 GiB |
| Vision | 0,331B | 0,617 GiB |
| Cabeza MTP | 0,061B | 0,044 GiB |
| Total | 2,274B | 1,722 GiB |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3.5 de 2B parametros, del que esta publicacion no modifica la topologia sino unicamente la representacion numerica de los pesos. El checkpoint incorpora tres bloques diferenciados: el modelo de lenguaje (1,882B parametros logicos), un codificador o proyector de vision (0,331B) y una cabeza MTP de 0,061B parametros. La presencia de la cabeza MTP indica soporte para prediccion multi-token, tecnica habitual para acelerar la decodificacion mediante verificacion especulativa de varios tokens por paso.

El proceso de cuantizacion, realizado con oQ de oMLX v0.7.3, aplica precision mixta: el 56,836% de los pesos logicos se almacena en 4 bits, el 28,104% en 5 bits, una fraccion marginal (0,092%) en 6 bits y el 14,967% restante se conserva en BF16. Esta distribucion sugiere que las capas consideradas mas sensibles (probablemente embeddings, normalizaciones, proyecciones de vision y la cabeza MTP) se mantienen en mayor precision, mientras que las matrices de proyeccion de atencion y MLP se comprimen a 4 y 5 bits. No se documenta el criterio exacto de asignacion de bits ni si se realizo calibracion con un conjunto de datos especifico.

No hay informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni sobre si se aplicaron fases de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se detalla la innovacion arquitectonica del Qwen3.5 original mas alla de lo inferible por los componentes presentes.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de vision: el checkpoint incluye 0,331B parametros dedicados a vision, lo que habilita entrada de imagenes junto a texto.
- Prediccion multi-token mediante cabeza MTP, orientada a acelerar la generacion.
- Cuantizacion mixta con preservacion en BF16 de los tensores mas sensibles, lo que busca mantener calidad respecto a una cuantizacion uniforme a 4 bits.
- Ejecucion nativa en MLX sobre Apple Silicon.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con memoria unificada: al ocupar 1,722 GiB de tensores, el modelo puede cargarse en equipos Apple Silicon de 16 GB o mas, dejando margen para el contexto y el runtime de MLX.
- Prototipado de asistentes multimodales en local: la inclusion del modulo de vision permite experimentar con flujos imagen-texto sin depender de APIs externas.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como caso de estudio de precision mixta con oQ, comparando su salida frente al modelo original en BF16.
- Pruebas de decodificacion especulativa: la cabeza MTP permite medir la ganancia de throughput al predecir varios tokens por paso en MLX.
- Aplicaciones de escritorio con privacidad estricta: al ejecutarse en local, es apto para procesar texto e imagenes que no deben salir del dispositivo.
- Desarrollo y depuracion de pipelines MLX: util como modelo pequeno de referencia para validar integraciones con la libreria mlx antes de escalar a modelos mayores.
- Educacion e investigacion: tamano reducido y peso en disco contenido facilitan su uso en entornos docentes y experimentos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 1,722 GiB solo para pesos; con contexto y buffers de ejecucion, un entorno practico requiere al menos 4-6 GB.
- GPU compatibles: el formato es MLX, por lo que el destino natural son chips Apple M1, M2, M3 y M4 (variantes base, Pro, Max y Ultra). No es un checkpoint GGUF, por lo que no esta pensado para CUDA ni para llama.cpp.
- Cabida en GPU de consumo: si, en cualquier Mac con memoria unificada de 16 GB o superior. En GPUs NVIDIA de consumo no es directamente utilizable sin conversion.
- Opciones de despliegue: runtime MLX (mlx-lm) y herramientas compatibles con el formato oQ de oMLX. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ4e-mtp | 2,274B | no disponible | Mixta 4/5/6-bit + BF16 (6,504 bits/peso) | no disponible | safetensors MLX |
| Modelo base Qwen3.5-2B | 2B (aprox.) | no disponible | BF16 original | no disponible | safetensors |
| Cuantizaciones GGUF 4-bit equivalentes | 2B (aprox.) | no disponible | Q4 uniforme (aprox. 4,5 bits/peso) | segun autor | GGUF |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento que permitan contrastarlo con alternativas de otros fabricantes. La diferencia principal frente a una cuantizacion uniforme de 4 bits es el mayor tamano (6,504 frente a aproximadamente 4,5 bits/peso) a cambio de preservar en BF16 el 15% de los pesos y en 5 bits el 28%, lo que en teoria reduce la degradacion en capas sensibles.

## Limitaciones y advertencias

- No se dispone de licencia declarada, lo que impide determinar si el uso comercial esta permitido; debe verificarse en la ficha del modelo base Qwen3.5-2B antes de cualquier despliegue en produccion.
- La cuantizacion introduce perdida de precision inevitable; no hay evaluaciones publicadas que cuantifiquen la degradacion frente al modelo en BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 2B parametros, potencialmente agravado por la compresion de pesos.
- No hay informacion sobre sesgos, idiomas soportados ni calidad en lenguas distintas del ingles o el chino.
- El checkpoint esta atado al ecosistema MLX; no es portable a CUDA, ROCm ni a runtimes GGUF sin conversion adicional.
- El repositorio tiene 58 descargas y 0 likes, con una unica actualizacion documentada (re-cuantizacion con oMLX v0.7.3 el 2026-11-12); se recomienda descargar la version mas reciente.
- El tamano del repositorio (5,5 GB) duplica aproximadamente el del checkpoint empaquetado (1,849 GB), probablemente por artefactos adicionales o versiones previas; conviene revisar los archivos antes de descargar.
- No se documenta la longitud de contexto soportada, lo que impide planificar cargas de trabajo con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ4e-mtp
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
