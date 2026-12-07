# muzerai/Inkling-2-Mini-Merge-GGUF-Q5_K_M

## Resumen

Inkling-2-Mini-Merge-GGUF-Q5_K_M es una cuantizacion GGUF Q5_K_M de un merge experimental de modelos multimodal (texto e imagen) publicado por el usuario muzerai en Hugging Face. El modelo subyacente, Inkling-2-Mini-Merge, se construye mediante una interpolacion lineal protegida 50:50 entre el checkpoint base thinkingmachines/Inkling-2-Mini y el modelo donante Jackrong/Inkling-2-Mini-DSFlash, ambos basados en una arquitectura de mezcla de expertos con bucles (looped MoE). El autor lo describe explicitamente como una linea base experimental, no como un algoritmo optimizado.

El checkpoint resultante conserva la estructura de bucles y los componentes criticos (vision, routers, controladores de bucle, embeddings, cabezal de salida) del modelo base, y solo interpola pesos de expertos enrutados y algunas proyecciones de atencion y convolucion corta. El paquete GGUF incluye el proyector multimodal mmproj-F16.gguf para entrada de imagenes y mantiene los 156 tensores de control de bucle en FP32.

Es relevante para desarrolladores que quieran experimentar con tecnicas de model merging sobre arquitecturas MoE con bucles y evaluar el impacto de la cuantizacion Q5_K_M en un checkpoint fusionado, con la advertencia de que se trata de un artefacto experimental sin validacion amplia ni benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos y bucles (looped MoE), inferida del modelo base Inkling-2-Mini |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (5 bits de precision mixta) con mmproj-F16; 156 tensores de control de bucle en FP32 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (20,55 GB en archivos de pesos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini, descrita por el autor como una arquitectura de mezcla de expertos con bucles (looped MoE). No se realizo entrenamiento adicional ni cambios de arquitectura: el merge es una interpolacion de pesos. Concretamente, para cada grupo de parametros seleccionado se aplica W_g = W_base,g + 0,5 * (W_donor,g - W_base,g), decodificando los pesos de origen a FP32, fusionando y restaurando el tipo de dato de salida.

Solo se interpolan los pesos de expertos enrutados y determinadas proyecciones de atencion y convolucion corta. De los 1.116 tensores de salida, 280 se seleccionan para interpolacion y 836 se protegen (vision, routers, controladores de bucle, queries, gates, normalizacion, escalas de recorte, embeddings y cabezal de salida). La estructura de bucle compartida no se modifica. La cuantizacion Q5_K_M se deriva directamente del maestro BF16, con precision mixta y no uniforme en 5 bits. Los pesos del drafter MTP no se incluyen. No hay datos disponibles sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento aritmetico y evaluacion de expresiones Python (segun las diagnosticas del autor).
- Razonamiento logico basico y seguimiento de instrucciones, incluyendo cumplimiento de formato de salida solicitado.
- Entrada de imagen a texto (image-text-to-text) mediante el proyector mmproj-F16, con soporte probado en un unico caso de identificacion de color.
- Capacidad de "thinking mode" con un parametro de esfuerzo de razonamiento (thinking effort), segun la evaluacion del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de model merging: el checkpoint sirve como referencia reproducible para estudiar como afecta una interpolacion 50:50 protegida al comportamiento de un MoE con bucles frente al modelo base y al donante, usando la suite de diagnosticas fija incluida en el repositorio.
- Investigacion sobre cuantizacion de modelos fusionados: permite comparar la precision del maestro BF16 con la version Q5_K_M en tareas de aritmetica, logica y seguimiento de formato, con los JSON de resultados incluidos como punto de partida.
- Prototipado de asistentes conversacionales en coreano e ingles: el modelo puede gestionar dialogos de varios turnos en esos dos idiomas, aunque sin garantias de calidad por encima de un checkpoint validado.
- Pruebas de pipelines multimodales ligeros: con el proyector mmproj-F16 y llama.cpp se puede montar un servidor local que acepte texto e imagen, util para validar infraestructura antes de pasar a un modelo en produccion.
- Despliegue local en Apple Silicon: el autor documenta compilacion de llama.cpp con Metal y ejecucion en un M1 Max de 64 GiB, adecuado para entornos de desarrollo sin GPU dedicada.
- Docencia y demostraciones de merging: el repositorio incluye receta a nivel de tensor (merge_recipe.json), metodologia y procedencia, lo que facilita explicar el proceso completo en cursos o talleres.
- Analisis de robustez de formato: la evaluacion del autor separa contenido correcto de formato correcto, lo que permite usar el modelo para estudiar como la fusion y la cuantizacion afectan al cumplimiento de instrucciones de formato.

## Benchmarks y rendimiento

El autor publica una evaluacion con 32 diagnosticas fijas de texto (aritmetica, evaluacion de expresiones Python, logica, coreano y seguimiento de instrucciones), decodificacion greedy, semilla 42, limite de 256 tokens y thinking effort 0, medidas en un Apple M1 Max de 64 GiB. No son benchmarks estandar.

| Modelo | Contenido correcto / total | Precision | Correcto + formato solicitado |
|---|---|---|---|
| Base Inkling-2-Mini, BF16 | 28/32 | 87,5% | 21/32 |
| Donante Inkling-2-Mini-DSFlash, BF16 | 27/32 | 84,4% | 23/32 |
| Maestro fusionado BF16 | 28/32 | 87,5% | 23/32 |
| Inkling-2-Mini-Merge-GGUF-Q5_K_M | 27/32 | 84,4% | 23/32 |

Prueba de imagen sintetica de este formato: 1/1 contenido correcto y 1/1 formato estricto, sobre una unica pregunta de identificacion de color, que el autor advierte que no establece calidad visual ni OCR general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete de pesos ocupa 20,55 GB en Q5_K_M; con overhead de contexto y el proyector mmproj-F16 se recomienda al menos 24 GB de memoria unificada o VRAM para texto, y mas si se procesan imagenes de gran resolucion.
- GPU recomendadas: no hay datos especificos del autor; por tamano, encajan GPU con 24 GB o mas (RTX 3090, RTX 4090, A10G, L40S, A100 40/80 GB, H100).
- Cabe en GPU de consumo: si, en RTX 3090/4090 de 24 GB en Q5_K_M, con margen ajustado; en GPUs de 16 GB requeriria cuantizaciones menores no publicadas en este repositorio.
- Opciones de despliegue: llama.cpp (runtime probado, revision ec002f71ea36cde46c33e6da55aa0ccf325e6936 con Metal en Apple Silicon), llama-server; el autor indica que este formato usa llama.cpp y no MLX Python, aunque menciona mlx-vlm para la inferencia BF16 de referencia.
- Latencia y throughput: no disponibles de forma numerica; el autor solo documenta la plataforma de medida (M1 Max, 64 GiB) y ajustes de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Merge-GGUF-Q5_K_M | 26,07 mil millones | no disponible | Apache 2.0 | GGUF en Hugging Face | Merge experimental, 27/32 en diagnosticas del autor |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Base del merge; 28/32 en las mismas diagnosticas |
| Jackrong/Inkling-2-Mini-DSFlash (donante) | no disponible | no disponible | no disponible en la informacion | Hugging Face | Donante del merge; 27/32 en las mismas diagnosticas |

No se dispone de datos de benchmarks estandar ni de contexto para comparar con modelos de la misma categoria fuera de la familia Inkling-2-Mini.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como linea base de merging, no como algoritmo optimizado, y advierte que la compatibilidad de tensores y valores finitos no garantiza mejor comportamiento.
- Coeficiente fijo 50:50 no adaptativo por bucle, experto o tarea.
- La decodificacion de checkpoints publicados en NVFP4/MXFP8 no recupera informacion previa a la cuantizacion.
- Evaluacion limitada: 32 diagnosticas deterministas con thinking desactivado no permiten establecer capacidades generales, seguridad ni tasas de alucinacion.
- Vision preservada pero no optimizada: los ejemplos de imagen no se usaron para ajustar coeficientes; la prueba visual es un unico caso de identificacion de color.
- Idiomas limitados a coreano e ingles; no hay soporte declarado de castellano.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin validacion propia.
- Los pesos del drafter MTP no estan incluidos, lo que puede limitar tecnicas de decodificacion especulativa.
- Diferencias entre formatos combinan efectos de precision y de backend (llama.cpp frente a mlx-vlm), segun el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muzerai/Inkling-2-Mini-Merge-GGUF-Q5_K_M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo donante: https://huggingface.co/Jackrong/Inkling-2-Mini-DSFlash
- Modelo fusionado en BF16: https://huggingface.co/muzerai/Inkling-2-Mini-Merge
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivos de evaluacion citados en la model card: evaluation-reviewed.json, comparison-bf16.json, multimodal-test-results.json, evaluation-suite.json, METHOD.md, merge_recipe.json, provenance.json, LICENSE (dentro del repositorio de Hugging Face)
