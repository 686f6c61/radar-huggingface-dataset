# mlx-community/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de vision-lenguaje con arquitectura de mezcla de expertos (MoE) desarrollado por Qwen. La publica el espacio comunitario mlx-community y esta disenada para ejecucion en Apple Silicon a traves de la libreria MLX. El modelo combina un backbone de lenguaje de 35 B de parametros con 3 B activos por token, un modulo de prediccion multi-token (MTP), un codificador de vision y una tabla de n-gram embedding de 20 B de parametros.

La relevancia de esta ficha radica en que aplica cuantizacion de precision mixta oQ4e (oQ, oMLX v0.8.5) con asignacion de bits por sensibilidad medida de cada capa y refinado de redondeo con matriz de importancia, logrando una media efectiva de 4,797 bits por peso en el backbone y 4,958 bits por peso en el checkpoint completo. Esto reduce el almacenamiento a 32,797 GiB frente a los mas de 70 GB que ocuparia en BF16, manteniendo el codificador de vision y las escalas en BF16.

El checkpoint incluye decodificacion especulativa mediante la cabeza MTP actualizada el 7 de diciembre de 2026, que solo modifica la cabeza MTP y por tanto no altera las salidas del modelo pero acelera la decodificacion. Es especialmente relevante para desarrolladores que quieran desplegar un modelo multimodal de 35 B en hardware Apple con memoria unificada de 64 GB o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams y cabeza MTP |
| Parametros totales | 56,823 B logicos en el checkpoint (35,038 B backbone de lenguaje + 20,480 B n-gram embedding + 0,447 B vision encoder + 0,859 B MTP head); el modelo base declara 35 B de parametros |
| Parametros activos | 3 B (segun la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e de precision mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, BF16 para escalas, sesgos y tensores no cuantizados (incluido el vision encoder); n-gram table a affine 4-bit grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un modelo vision-lenguaje de mezcla de expertos con 35 B de parametros totales y 3 B activados por token. Incorpora dos innovaciones arquitectonicas declaradas en la model card: Gated DeltaNet, un mecanismo de atencion lineal hibrido, y Qwen Sparse Attention (QSA), junto con Gated Residual streams. Ademas anade una cabeza MTP (multi-token prediction) para decodificacion especulativa y una tabla de n-gram embedding de 20,480 B de parametros logicos.

Esta version concreta ha sido cuantizada con oQ (oMLX v0.8.5) con oQe mejorado, que asigna bits segun la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de minimos cuadrados ponderados de escala y sesgo. La tabla de n-gram se cuantiza con su propia politica, a no menos de 4 bits, fuera del presupuesto de bits de los pesos residentes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en el backbone de lenguaje de 35 B con 3 B activos.
- Comprension de imagenes y generacion de texto a partir de imagen (pipeline image-text-to-text), gracias al codificador de vision de 0,447 B de parametros integrado en el checkpoint.
- Decodificacion especulativa mediante la cabeza MTP actualizada, que acelera la generacion sin cambiar las salidas respecto a la version anterior de la cabeza MTP.
- Atencion hibrida con Gated DeltaNet y Qwen Sparse Attention (QSA), disenada para reducir coste de atencion respecto a atencion completa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y se carga con la libreria MLX u oMLX, ocupando 32,8 GiB de pesos residentes en memoria (20,9 GiB si se activa SSD N-gram Offload), lo que permite ejecutar un MoE multimodal de 35 B en un Mac Studio o MacBook Pro con memoria unificada de 64 GB o mas.
- Descripcion y etiquetado de imagenes a gran escala: el pipeline image-text-to-text y el vision encoder integrado permiten generar descripciones y metadatos de conjuntos de imagenes en local, sin enviar datos a servicios externos, usando MLX en un Mac.
- Despliegue con decodificacion especulativa en latencia baja: la cabeza MTP actualizada acelera la generacion en bucle de tokens, adecuada para entornos interactivos como asistentes de escritorio donde la latencia percibida importa.
- Prototipado de aplicaciones multimodales en investigacion: el formato MLX y la cuantizacion oQ4e permiten cargar y evaluar un MoE vision-lenguaje de 35 B en un solo equipo Apple, util para experimentos de prompting, evaluacion de capacidades y comparativas sin infraestructura de GPU.
- Reduccion de huella de memoria con SSD N-gram Offload: activando la opcion de oMLX que deja los 12,8 GB de la tabla n-gram en SSD, el consumo de pesos baja a 20,9 GiB, lo que permite dejar mas espacio para cache KV y buffers en equipos de 32-48 GB de memoria unificada.
- Integracion en pipelines de codigo abierto: la licencia Apache 2.0 permite incorporar el checkpoint en productos y servicios comerciales con atribucion, y el formato MLX es compatible con herramientas del ecosistema Apple (oMLX, mlx-lm, mlx-vlm).
- Evaluacion de calidad tras cuantizacion: la model card detalla la distribucion de bits por formato (58,1 % en affine 4-bit grupo 64, 36,0 % en n-gram affine 4-bit grupo 32, 3,9 % en affine 8-bit grupo 64, 0,9 % en affine 6-bit, 0,8 % en BF16), lo que permite auditar la precision del checkpoint antes de adoptarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente en memoria unificada (pesos): 35,2 GB / 32,8 GiB con la tabla n-gram en memoria (modo por defecto); 22,4 GB / 20,9 GiB con SSD N-gram Offload activado. La cache KV y los buffers de ejecucion se suman a estas cifras.
- Repositorio en disco: 50,2 GB.
- Plataformas recomiendadas: equipos Apple Silicon (M1/M2/M3/M4) con memoria unificada de 64 GB o superior para el modo por defecto; de 32 a 48 GB si se activa SSD N-gram Offload y se limita la longitud de contexto.
- GPUs NVIDIA (A100, H100, RTX 4090): el formato MLX no es ejecutable directamente en CUDA; para esas plataformas seria necesario un checkpoint equivalente en otro formato, no disponible en esta informacion.
- Opciones de despliegue: libreria MLX, oMLX (v0.8.5 o superior; se recomienda 0.8.6 o superior para no requerir Trust Remote Code), y en general las herramientas del ecosistema MLX. No consta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles; solo consta cualitativamente que la cabeza MTP actualizada hace la decodificacion especulativa mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,823 B logicos en checkpoint; 35 B totales / 3 B activos en el base | no disponible | MLX safetensors cuantizado oQ4e (4,958 bits/peso medio) | Apache 2.0 | Cuantizacion mixta con MTP, vision encoder y tabla n-gram; 32,8 GiB en memoria |
| Qwen/Qwen4-35B-A3B | 35 B totales / 3 B activos (base sin cuantizar; el n-gram y MTP se detallan en la model card) | no disponible | safetensors original | Apache 2.0 | Modelo base sin cuantizar; requiere mas memoria que el checkpoint oQ4e |
| Otras cuantizaciones del mismo base (no listadas en la informacion) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otras cuantizaciones oficiales de Qwen4-35B-A3B en la informacion proporcionada |

No se dispone de datos de rendimiento comparado para modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo; al tratarse de un modelo de vision-lenguaje, cabe esperar los sesgos habituales de datos de entrenamiento web, pero no hay evidencia concreta en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible; conviene validar salidas en aplicaciones criticas.
- Idiomas soportados: no disponibles; la ficha original de Hugging Face tampoco especifica idiomas, lo que limita planificar despliegues multilingues sin pruebas previas.
- Longitud de contexto: no disponible en la documentacion, por lo que no se puede garantizar el rendimiento en tareas de contexto largo.
- Requisito de Trust Remote Code: en versiones de oMLX anteriores a 0.8.6 hay que activar Trust Remote Code porque el tokenizer y el chat rendering ejecutan codigo Python incluido en el repositorio; esto implica ejecutar codigo del autor del checkpoint y debe revisarse en entornos de produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al ser una cuantizacion derivada, conviene verificar tambien las condiciones del modelo base Qwen/Qwen4-35B-A3B (la model card indica "Apache 2.0, following the source model").
- El recuento de parametros del repositorio aparece sin verificar en los metadatos de Hugging Face; no se debe inferir tamano de pesos ni VRAM exclusivamente a partir de ese campo.
- La cuantizacion introduce perdida de precision: el backbone esta mayoritariamente en 4 bits (58,1 % en affine 4-bit grupo 64), por lo que cabe esperar degradacion frente al modelo en BF16, aunque no se aportan cifras de dicha degradacion.
- La tabla n-gram de 20,480 B de parametros logicos ocupa 12,8 GB y distorsiona el calculo de huella total; con SSD N-gram Offload el acceso a disco puede afectar a la latencia.
- Restriccion de plataforma: el formato MLX limita el despliegue a hardware Apple Silicon; no hay un checkpoint GGUF o safetensors CUDA disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto oQ / oMLX: https://github.com/jundot/omlx
- Pull request de mejora de oQe: https://github.com/jundot/omlx/pull/4930
- Pull request de refinado de redondeo oQe: https://github.com/jundot/omlx/pull/5292
