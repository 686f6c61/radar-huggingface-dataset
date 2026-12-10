# muzerai/Inkling-2-Mini-Merge-GGUF-Q5_K_M

## Resumen

Inkling-2-Mini-Merge-GGUF-Q5_K_M es una cuantización GGUF de 5 bits en precisión mixta del modelo fusionado Inkling-2-Mini-Merge, publicado por el usuario muzerai. Se trata de un experimento de fusión de pesos (model merging) que combina el modelo base thinkingmachines/Inkling-2-Mini con el modelo donante Jackrong/Inkling-2-Mini-DSFlash mediante una interpolación lineal fija 50:50 sobre pesos seleccionados de expertos enrutados y proyecciones de atención y convolución corta, preservando el resto de componentes del modelo base.

El resultado es un checkpoint multimodal (texto e imagen) de aproximadamente 26.070 millones de parámetros, orientado a conversación y con soporte declarado para coreano e inglés. La relevancia del lanzamiento es metodológica: sirve como línea base reproducible y protegida para futuros experimentos de Loop-Aware Adaptive Merge (LAAM), no como un modelo optimizado ni validado de forma amplia.

La model card es explícita al señalar que se trata de un baseline experimental, con evaluaciones limitadas a 32 diagnósticos de texto fijos y una única prueba de imagen. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF con un proyector multimodal separado en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con expertos enrutados, atención y convolución corta; estructura de bucle (loop-control) preservada del base |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (5 bits en precisión mixta); 156 tensores de loop-control en FP32; proyector mmproj-F16.gguf para imagen |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M) + mmproj-F16.gguf; maestro BF16 de origen |

## Arquitectura y entrenamiento

El modelo deriva de una fusión lineal protegida de dos checkpoints. Para cada grupo de parámetros seleccionado, se decodifican los pesos del experto, se fusionan en FP32 y se restaura el tipo de dato de salida según la fórmula W_g = W_base,g + 0,5·(W_donor,g − W_base,g). Se interpolan los expertos enrutados y proyecciones seleccionadas de atención y convolución corta (incluida la proyección Q `wq_du.weight`). Se preservan intactos desde el base las consultas residuales (`attn_res.*`), consultas entre pasadas, routers, controladores de bucle, puertas y sumideros de atención, normalización, escalas de recorte, visión, embeddings y cabeza de salida, así como los tensores `static_w` y `weight_proj` de la convolución corta.

De los 1.116 tensores de salida, 280 son seleccionados y 836 protegidos; 144 tensores seleccionados presentan un delta de origen distinto de cero. No hubo entrenamiento adicional ni cambios de arquitectura: es una fusión de pesos pura. El coeficiente 50:50 y las decisiones de protección son elecciones de diseño del baseline, no ajustes optimizados empíricamente. Los pesos MTP del drafter no están incluidos. La cuantización Q5_K_M se convirtió directamente desde el maestro BF16, con precisión mixta (no 5 bits uniformes), y los 156 tensores de loop-control exportados permanecen en FP32.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj-F16.gguf, con pruebas limitadas a identificación de color.
- Razonamiento aritmético y evaluación de expresiones Python (evaluado en los diagnósticos del autor).
- Razonamiento lógico y seguimiento de instrucciones con formato solicitado.
- Soporte de modo thinking con esfuerzo configurable (las pruebas se hicieron con esfuerzo 0).
- Estructura de bucle (loop-control) preservada del base, sin cambios en el comportamiento de pasadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en model merging: sirve como línea base reproducible y protegida (con receta de fusión y receta a nivel de tensor) para comparar futuros experimentos LAAM con búsqueda de coeficientes por capa y grupo de expertos.
- Evaluación de cuantización GGUF: permite medir la degradación de precisión entre el maestro BF16 y Q5_K_M en tareas de razonamiento y formato, usando el conjunto de 32 diagnósticos fijos incluido.
- Despliegue local en Apple Silicon: con 20,55 GB de pesos empaquetados, es viable en equipos con 64 GiB de memoria unificada (probado en M1 Max) usando llama.cpp, útil para prototipos sin GPU dedicada.
- Asistente conversacional bilingüe coreano-inglés: para aplicaciones que requieran conversación multi-turno en esos dos idiomas, con la advertencia de que no hay evaluación amplia de calidad.
- Prototipado multimodal ligero: preguntas simples sobre imágenes (por ejemplo, identificación de color) mediante el proyector F16, adecuado para pruebas de concepto y no para OCR o visión de producción.
- Reproducción de pipelines de fusión: la receta `merge_recipe.json` y los archivos de procedencia permiten replicar la fusión y auditar qué tensores se modificaron y cuáles se protegieron.
- Comparación de backends: útil para contrastar inferencia con llama.cpp frente a mlx-vlm y observar diferencias entre formatos y precisión.

## Benchmarks y rendimiento

| Modelo | Contenido correcto / total | Precisión | Formato solicitado correcto |
|---|---|---|---|
| Base Inkling-2-Mini, BF16 | 28/32 | 87,5 % | 21/32 |
| Donante Inkling-2-Mini-DSFlash, BF16 | 27/32 | 84,4 % | 23/32 |
| Maestro fusionado BF16 | 28/32 | 87,5 % | 23/32 |
| Inkling-2-Mini-Merge-GGUF-Q5_K_M | 27/32 | 84,4 % | 23/32 |

Medido en Apple M1 Max (64 GiB) con 32 diagnósticos de texto fijos (aritmética, evaluación de expresiones Python, lógica, coreano y seguimiento de instrucciones), decodificación greedy, semilla 42, límite de 256 tokens y esfuerzo de thinking 0. Son diagnósticos personalizados pequeños, no un benchmark amplio. La prueba sintética de imagen de este formato arrojó 1/1 en contenido y 1/1 en formato estricto, con una sola pregunta de identificación de color. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: pesos empaquetados de 20,55 GB (decimal) más el proyector mmproj-F16; se recomienda al menos 24 GB de memoria para inferencia con margen de contexto.
- Probado en Apple M1 Max con 64 GiB de memoria unificada usando llama.cpp.
- GPU dedicadas: no disponible en la información proporcionada (no se especifican A100, H100 ni RTX 4090).
- Viabilidad en GPU de consumo: con 20,55 GB de pesos, encaja en GPUs de 24 GB (por ejemplo, RTX 3090/4090) solo si el contexto y el proyector caben en el margen restante; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (runtime usado y recomendado para este formato); mlx-vlm se usó para referencia BF16 con MLX, pero este formato GGUF no usa MLX Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en diagnósticos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge-GGUF-Q5_K_M | ~26,07 B | no disponible | 84,4 % (27/32) | Apache 2.0 | GGUF en HF |
| Base Inkling-2-Mini (BF16) | no disponible | no disponible | 87,5 % (28/32) | no disponible | HF (thinkingmachines) |
| Donante Inkling-2-Mini-DSFlash (BF16) | no disponible | no disponible | 84,4 % (27/32) | no disponible | HF (Jackrong) |

La comparación se limita a los tres modelos implicados en la fusión, con los diagnósticos del propio autor. No se dispone de datos de modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Coeficiente fijo 50:50 no optimizado de forma adaptativa por bucle, experto ni tarea; la búsqueda de coeficientes queda como trabajo futuro.
- La decodificación de checkpoints NVFP4/MXFP8 publicados no recupera información previa a la cuantización.
- La compatibilidad de tensores y valores finitos no garantiza mejor comportamiento del modelo.
- Evaluación muy limitada: 32 diagnósticos deterministas con thinking desactivado no establecen capacidad general, seguridad ni tasas de alucinación.
- Visión preservada pero no optimizada: los ejemplos de imagen no se usaron para ajustar coeficientes; las comprobaciones visuales son pruebas de humo posteriores a la fusión.
- Diferencias entre formatos combinan efectos de precisión y de backend; los resultados Q5 no son directamente comparables con BF16.
- Idiomas limitados a coreano e inglés; sin datos sobre otros idiomas.
- Modelo marcado como experimental; no apto para producción sin validación propia.
- Licencia Apache 2.0 permite uso comercial, pero sin garantías del autor sobre calidad o idoneidad.
- Los pesos MTP del drafter no están incluidos, por lo que no se puede usar decodificación especulativa con ellos.

## Enlaces

- Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge-GGUF-Q5_K_M
- Modelo base: https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Fuente base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Fuente donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Método y limitaciones: METHOD.md (en el repositorio)
- Receta de fusión: merge_recipe.json (en el repositorio)
- Procedencia: provenance.json (en el repositorio)
- Resultados revisados: evaluation-reviewed.json (en el repositorio)
- Comparación BF16: comparison-bf16.json (en el repositorio)
- Resultados de imagen: multimodal-test-results.json (en el repositorio)
- Suite fija: evaluation-suite.json (en el repositorio)
