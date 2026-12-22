# keinebenutzer/Qwen3-VL-4B-Instruct-GGUF

## Resumen

Qwen3-VL-4B-Instruct-GGUF es una cuantizacion de terceros del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por el usuario keinebenutzer en Hugging Face. El modelo original es un transformer de 4.022.468.096 parametros (aproximadamente 4.000 millones) con capacidades de vision y lenguaje, disenado para tareas de comprension visual y generacion de texto. Esta version GGUF esta pensada para inferencia en dispositivo, concretamente en un telefono MediaTek Helio G99 con 8 GB de RAM usando los backends Vulkan y CPU de MobiInfer-Android.

El repositorio ofrece dos cuantizaciones de baja precision (Q3_K_M e IQ3_XXS) generadas con llama.cpp a partir del archivo Q8_0 oficial, ambas con importance matrix especifica del modelo. Se incluye ademas el proyector de vision (mmproj) en F16 sin modificaciones, copiado del repositorio oficial de Qwen. La relevancia practica reside en que permite ejecutar un modelo vision-lenguaje de 4.000 millones de parametros en hardware movil con memoria muy limitada, a costa de una perdida de calidad medible en perplejidad y KL.

La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial siempre que se cumplan las condiciones de atribucion. El modelo esta etiquetado para ingles y aleman, aunque el modelo base Qwen3-VL tiene cobertura multilingue mas amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje), modelo base Qwen3-VL-4B-Instruct |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q3_K_M (k-quant, con imatrix) e IQ3_XXS (i-quant, con imatrix); proyector de vision mmproj en F16 |
| Idiomas soportados | en, de (etiquetados en el repo); el modelo base tiene cobertura multilingue mas amplia |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); archivos Qwen3VL-4B-Instruct-Q3_K_M.gguf (2.075.619.168 B), Qwen3VL-4B-Instruct-IQ3_XXS.gguf (1.670.189.408 B) y mmproj-Qwen3VL-4B-Instruct-F16.gguf (836.180.256 B) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-4B-Instruct, un transformer multimodal de la familia Qwen3-VL que combina una torre de vision con un modelo de lenguaje para tareas de comprension visual, descripcion de imagenes y razonamiento sobre entradas mixtas texto-imagen. Esta redistribucion no modifica la arquitectura: solo aplica cuantizacion post-entrenamiento con llama.cpp (build 7539534, CPU) sobre el archivo Q8_0 oficial, cuya huella sha256 es 054721f478bc5fa6beffb7f38eae575d45298f88cbb8d2f83ef675a727863eb1.

La cuantizacion emplea una importance matrix (llama-imatrix) generada con un corpus mixto de codigo y prosa de 252 entradas y 230 chunks, lo que permite asignar mas bits a los pesos mas sensibles. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y aleman (etiquetas del repo), con cobertura multilingue adicional heredada del modelo base.
- Comprension de imagenes y razonamiento multimodal mediante el proyector de vision mmproj en F16.
- Conversacion multi-turno (tag `conversational`).
- Uso en modo solo texto sin cargar el mmproj, segun indica la model card.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp (tag `llama-cpp`).
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Inferencia en dispositivo movil: el modelo esta construido expresamente para ejecutarse en un telefono MediaTek Helio G99 con 8 GB de RAM mediante MobiInfer-Android con backends Vulkan/CPU, donde Q3_K_M ocupa unos 2,08 GB y IQ3_XXS unos 1,67 GB, dejando margen para el proyector de vision y el resto del sistema.
- Asistente visual offline en el telefono: con el mmproj F16 cargado se pueden describir imagenes o responder preguntas sobre fotos sin conexion a la nube, usando IQ3_XXS cuando la RAM es el cuello de botella.
- Prototipado rapido en portatil con llama.cpp: para desarrolladores que quieren probar un modelo vision-lenguaje de 4.000 millones de parametros en CPU sin descargar el Q8_0 completo (4,6 GB de repo frente a los ~2 GB de Q3_K_M).
- Evaluacion comparativa de cuantizaciones: el repositorio publica perplejidad y KL frente a Q8_0, lo que permite medir el compromiso calidad-tamano antes de elegir Q3_K_M o IQ3_XXS en un pipeline concreto.
- Generacion de texto en ingles y aleman en entornos con poca memoria: para tareas de resumen, redaccion o respuesta a preguntas en esos dos idiomas sin necesidad del modulo de vision.
- Integracion en aplicaciones Android con backend Vulkan: el tag `endpoints_compatible` y el formato GGUF facilitan servir el modelo desde un runtime local compatible con llama.cpp en lugar de depender de API remotas.

## Benchmarks y rendimiento

La model card publica mediciones de perplejidad con llama.cpp `llama-perplexity` (CPU, `-c 1024 -b 1024 -t 12`) sobre un corpus de validacion de 48 KB en ingles (Alice in Wonderland) y aleman (Zauberberg), fuera del corpus de imatrix:

| Cuantizacion | Perplejidad | Delta vs Q4_K_M | KL medio vs Q8_0 |
|---|---|---|---|
| Q8_0 (origen) | 10,35 ± 0,36 | -4,2% | — |
| Q4_K_M (oficial) | 10,80 ± 0,38 | — | 0,064 |
| Q3_K_M (este repo) | 12,20 ± 0,44 | +13,0% | 0,156 |
| IQ3_XXS (este repo) | 13,86 ± 0,50 | +28,4% | 0,307 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

En el dispositivo de referencia (Helio G99, 8 GB de RAM) la model card indica que la velocidad de decodificacion de Q3_K_M no fue superior a la de Q4_K_M, aproximadamente 2,0 frente a 2,3 tokens por segundo en backend CPU, porque el cuello de botella es el computo y la sobrecarga, no el ancho de banda de los pesos. La reduccion de tamano se traduce principalmente en ahorro de RAM y almacenamiento.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q3_K_M ~2,08 GB de pesos; IQ3_XXS ~1,67 GB; ademas, si se usa vision, el mmproj F16 suma ~0,84 GB. El repo completo ocupa 4,6 GB.
- GPU recomendadas: no se especifican en la informacion disponible. El caso de uso documentado es el SoC MediaTek Helio G99 con GPU Mali-G57 MC2 via Vulkan y CPU.
- Cabe en hardware movil de gama media con 8 GB de RAM; en consumer GPU (RTX 3060, 4060, 4090, etc.) cabe con holgura, pero no hay datos de rendimiento publicados para esas tarjetas.
- Opciones de despliegue: llama.cpp (backend CPU y Vulkan), llama.cpp mtmd para vision, y MobiInfer-Android segun la model card.
- Latencia y throughput: en Helio G99 con backend CPU, alrededor de 2,0 t/s para Q3_K_M y 2,3 t/s para Q4_K_M. No hay datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct (Q8_0 oficial) | ~4.000 M | no disponible | GGUF Q8_0 | Apache 2.0 | Fuente de esta cuantizacion; PPL 10,35; ~4,6 GB |
| Qwen3-VL-4B-Instruct Q4_K_M oficial | ~4.000 M | no disponible | GGUF Q4_K_M | Apache 2.0 | PPL 10,80; KL 0,064 vs Q8_0 |
| Qwen3-VL-4B-Instruct Q3_K_M (este repo) | ~4.000 M | no disponible | GGUF Q3_K_M | Apache 2.0 | PPL 12,20; KL 0,156 vs Q8_0 |
| Qwen3-VL-4B-Instruct IQ3_XXS (este repo) | ~4.000 M | no disponible | GGUF IQ3_XXS | Apache 2.0 | PPL 13,86; KL 0,307 vs Q8_0 |

No se dispone de datos en la informacion proporcionada para comparar con modelos de otras familias (por ejemplo, Llama o Gemma en versiones de ~4B), por lo que la comparativa se limita a las cuantizaciones del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad de forma medible: Q3_K_M aumenta la perplejidad un 13,0% y IQ3_XXS un 28,4% respecto a Q4_K_M, con KL de 0,156 y 0,307 frente a Q8_0. No es recomendable para tareas sensibles a la precision sin validacion previa.
- En el dispositivo documentado (Helio G99) la cuantizacion a 3 bits no aporta velocidad frente a Q4_K_M; solo ahorra RAM y almacenamiento.
- El modelo base es un modelo de lenguaje y puede alucinar; no se documentan mitigaciones especificas en esta redistribucion.
- La model card solo etiqueta ingles y aleman; el rendimiento en castellano no esta verificado en esta informacion.
- La cuantizacion es de terceros (keinebenutzer), no oficial de Qwen; la procedencia y la integridad dependen de la huella sha256 indicada del archivo fuente.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener avisos de atribucion y el texto de la licencia; conviene revisar tambien los terminos del modelo base Qwen3-VL-4B-Instruct.
- No hay datos publicados de benchmarks estandar ni de longitud de contexto efectiva tras la cuantizacion.
- El proyector de vision mmproj se distribuye en F16 sin modificar; su tamano (~0,84 GB) puede ser un cuello de botella en dispositivos con poca RAM si se usa vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keinebenutzer/Qwen3-VL-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Repositorio GGUF oficial de Qwen: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MobiInfer-Android: no disponible (mencionado en la model card sin enlace)
