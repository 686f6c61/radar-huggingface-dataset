# muzerai/Inkling-2-Mini-Merge-MLX-5bit

## Resumen

Inkling-2-Mini-Merge-MLX-5bit es una cuantizacion en formato MLX affine de 5 bits de un modelo resultante de una fusion lineal 50:50 entre Inkling-2-Mini (modelo base, desarrollado por Thinking Machines) y Inkling-2-Mini-DSFlash (modelo donante). El autor de la fusion y de la cuantizacion es el usuario muzerai, y se publica como un baseline experimental reproducible, no como un modelo optimizado. Resuelve el problema de establecer una referencia controlada para futuros experimentos de fusion adaptativa (LAAM, Loop-Aware Adaptive Merge) sobre la familia Inkling-2-Mini, preservando la arquitectura original.

El modelo conserva el enrutamiento de expertos, el control de bucles, los componentes de vision y las proyecciones de atencion y convolucion corta seleccionadas, mientras interpola los pesos de los expertos enrutados y algunas proyecciones concretas. No incorpora entrenamiento adicional ni cambios de arquitectura. Soporta entradas de texto e imagen a traves de los runtimes probados (mlx-vlm para MLX y llama.cpp para BF16).

Con 26.388.641.280 parametros totales (unos 26,4 mil millones) y un tamano de repositorio de 18,6 GB en pesos cuantizados, esta pensado para ejecutarse en Apple Silicon. Su relevancia actual es doble: por un lado, documenta de forma transparente una receta de fusion reproducible con proteccion de subconjuntos de tensores; por otro, sirve como punto de partida para la investigacion sobre coeficientes de fusion adaptativos por capa y grupo de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y estructura de bucles compartidos (loop structure), con componentes de vision; arquitectura preservada del modelo base Inkling-2-Mini |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 5-bit, group size 64; bits efectivos por peso reportados: 5,643 (incluye almacenamiento de precision mixta); vision y otros parametros no cuantizados permanecen en coma flotante |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); BF16 de referencia disponible en el maestro; no se incluyen pesos del drafter MTP |

## Arquitectura y entrenamiento

El modelo es una fusion lineal protegida de dos checkpoints de la familia Inkling-2-Mini. La receta aplica, para cada grupo de parametros seleccionado, una interpolacion en FP32 con coeficiente fijo 0,5: W_g = W_base,g + 0,5 · (W_donor,g − W_base,g). Se interpolan los expertos enrutados y proyecciones seleccionadas de atencion y convolucion corta, incluida la proyeccion Q de atencion (wq_du.weight). Se preservan intactos desde el modelo base las consultas residuales (attn_res.*), las consultas entre pasadas, los routers, los controladores de bucle, las puertas y sumideros de atencion, la normalizacion, las escalas de recorte, la vision, los embeddings y la cabeza de salida; tambien se preservan los tensores static_w y weight_proj de la convolucion corta.

De los 1.116 tensores de salida, 280 se seleccionan para la fusion y 836 se protegen; 144 de los tensores seleccionados presentan un delta distinto de cero respecto a la fuente. Estos conteos son de tensores, no de proporcion de parametros. La estructura de bucles compartidos no se modifica. El coeficiente fijo y las decisiones de proteccion son decisiones de diseno del baseline, no ajustes optimizados empiricamente; no hay una comparacion de fusion a nivel de modelo completo que demuestre que los grupos protegidos deban excluirse. No hubo entrenamiento adicional ni RLHF/DPO: es una operacion puramente de merging y cuantizacion. Los pesos cuantizados se derivan directamente del maestro BF16 con mlx-vlm 0.8.3.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento aritmetico basico, evaluacion de expresiones Python y logica (segun la suite de diagnostico del autor).
- Seguimiento de instrucciones y cumplimiento de formato de salida solicitado.
- Entrada de imagen junto con texto (image-text-to-text): identificacion de color en una prueba sintetica; el autor advierte que no establece calidad amplia de vision u OCR.
- Soporte de modo de razonamiento con etiquetas think (el autor menciona "thinking effort 0" en la evaluacion, lo que implica un modo de pensamiento configurable).
- Capacidades multilingues limitadas a coreano e ingles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del bucle interno de la arquitectura.

## Casos de uso

- Investigacion sobre fusion de modelos: sirve como baseline reproducible para comparar futuros experimentos de LAAM (busqueda de coeficientes por capa y grupo de expertos, eleccion de grupos protegidos). El propio autor lo plantea como referencia controlada.
- Evaluacion de recetas de cuantizacion MLX: permite medir el impacto de la cuantizacion affine 5-bit con group size 64 frente al maestro BF16 en tareas de diagnostico fijas, gracias a que el autor publica los resultados por caso.
- Prototipado en Apple Silicon: al estar empaquetado en formato MLX y ejecutarse con mlx-vlm, es adecuado para pruebas locales en Macs con memoria unificada amplia (el autor lo probo en un M1 Max de 64 GiB).
- Asistentes conversacionales bilingues coreano-ingles en entornos de investigacion: el modelo mantiene el idioma del base y puede gestionar conversaciones multi-turno, aunque no se documenta la longitud de contexto.
- Experimentos de vision-lenguaje controlados: util para pruebas de humo de pipelines image-text-to-text donde se quiera un modelo pequeno (26,4 mil millones de parametros) con vision preservada.
- Reproducibilidad de merges: la receta a nivel de tensor (merge_recipe.json) y la procedencia (provenance.json) permiten replicar el proceso y auditar que tensores se modificaron, util en entornos de investigacion que exigen trazabilidad.
- Comparacion de backends (MLX frente a llama.cpp): el autor documenta que las diferencias entre formatos combinan efectos de precision y de backend, lo que hace del modelo un caso de estudio para medir esa variabilidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en 32 diagnosticos de texto fijos (aritmetica, evaluacion de expresiones Python, logica, coreano y seguimiento de instrucciones; decodificacion greedy, semilla 42, limite de 256 tokens, thinking effort 0, en Apple M1 Max de 64 GiB):

| Modelo | Contenido correcto / total | Precision | Correcto + formato solicitado |
|---|---|---|---|
| Inkling-2-Mini base, BF16 decodificado | 28/32 | 87,5% | 21/32 |
| Inkling-2-Mini-DSFlash (donante), BF16 decodificado | 27/32 | 84,4% | 23/32 |
| Maestro fusionado BF16 | 28/32 | 87,5% | 23/32 |
| Inkling-2-Mini-Merge-MLX-5bit | 28/32 | 87,5% | 23/32 |

Prueba de imagen sintetica empaquetada para este formato: 1/1 contenido correcto y 1/1 formato estricto (una unica pregunta de identificacion de color). El autor advierte que son diagnosticos pequenos y personalizados, no un benchmark amplio, y que la fusion BF16 no establece superioridad general. La inferencia BF16 de referencia uso llama.cpp; la inferencia MLX uso mlx-vlm.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio de pesos cuantizados ocupa 18,61 GB (decimal); en Apple Silicon se usa memoria unificada. El maestro BF16 probado por el autor requirio un Mac de 64 GiB.
- GPU recomendadas: el autor solo documenta ejecucion en Apple Silicon (M1 Max de 64 GiB). No se documenta soporte probado en GPU NVIDIA (A100, H100, RTX 4090) para este formato MLX.
- Cabe en consumer GPU: no confirmado; el formato MLX esta orientado a Apple Silicon. Para GPU NVIDIA habria que reconvertir desde el maestro BF16.
- Opciones de despliegue: mlx-vlm 0.8.3 (con Python 3.12 y dependencias MLX fijadas) para el formato MLX; llama.cpp para el BF16 de referencia. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en diagnosticos del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge-MLX-5bit | 26,4 mil millones | no disponible | 28/32 (87,5%) | Apache 2.0 | Hugging Face (MLX, 5-bit) |
| Inkling-2-Mini (base) | no disponible | no disponible | 28/32 (87,5%) | no disponible en la informacion | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-DSFlash (donante) | no disponible | no disponible | 27/32 (84,4%) | no disponible en la informacion | Hugging Face (Jackrong/Inkling-2-Mini-DSFlash) |
| Maestro fusionado BF16 | no disponible | no disponible | 28/32 (87,5%) | Apache 2.0 (segun este repo) | Referencia interna del autor |

No se dispone de datos de benchmarks estandar ni de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Coeficiente fijo: el 50:50 no esta optimizado de forma adaptativa por bucle, experto o tarea; la busqueda y validacion de coeficientes con conciencia de bucle queda como trabajo futuro.
- Precision de las fuentes: decodificar checkpoints publicados en NVFP4/MXFP8 no recupera informacion previa a la cuantizacion.
- Composicion: la compatibilidad de tensores y la ausencia de valores no finitos no garantizan una mejora del comportamiento del modelo.
- Alcance de la evaluacion: diagnosticos deterministas pequenos con el pensamiento desactivado no permiten establecer capacidad general, seguridad ni tasas de alucinacion.
- Alcance multimodal: la vision se preserva, pero los ejemplos de imagen no se usaron para optimizar los coeficientes de fusion; las comprobaciones visuales son pruebas de humo posteriores a la fusion.
- La cuantizacion no es uniformemente de 5 bits: los 5,643 bits efectivos por peso incluyen almacenamiento de precision mixta.
- No se incluyen los pesos del drafter MTP, por lo que no se puede usar decodificacion especulativa con ese componente.
- Idiomas limitados a coreano e ingles; no se documenta cobertura de castellano.
- No se documenta la longitud de contexto, lo que impide planificar casos de uso con contexto largo.
- Modelo marcado como experimental y de investigacion; no hay evidencia de validacion en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la falta de evaluacion amplia y la naturaleza experimental desaconsejan su uso en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge-MLX-5bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Modelo base de la fusion: https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Metodo y limitaciones (METHOD.md, referenciado en la model card): no disponible como URL directa en la informacion
- Receta a nivel de tensor (merge_recipe.json): no disponible como URL directa en la informacion
- Procedencia (provenance.json): no disponible como URL directa en la informacion
- Resultados revisados (evaluation-reviewed.json): no disponible como URL directa en la informacion
- Licencia (LICENSE): no disponible como URL directa en la informacion
