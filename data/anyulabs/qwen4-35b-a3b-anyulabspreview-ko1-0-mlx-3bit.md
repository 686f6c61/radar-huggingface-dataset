# AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit

## Resumen

Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit es una distribucion cuantizada de 3 bits en formato MLX del modelo Qwen4-35B-A3B, sobre el que AnyuLabs ha aplicado post-entrenamiento adicional en coreano (con Reinforcement Learning online y alineacion de seguridad) y un proceso propio de calibracion Kullback-Leibler denominado AnyuLabs-KLC. El modelo base Qwen/Qwen4-35B-A3B es un modelo de arquitectura MoE (mixture of experts) con vision, del que esta ficha no detalla el numero exacto de parametros activos ni la longitud de contexto, aunque la model card menciona pruebas en contextos de hasta 164K tokens.

Este repositorio empaqueta una unica carpeta dual: se puede ejecutar en modo multimodal con mlx-vlm (>=0.8.4) u oMLX, conservando el codificador de vision original en BF16, o en modo solo texto con mlx-lm, que ignora el codificador de vision sin coste de memoria adicional. El paquete pesa 26,67 GiB y alcanza un pico medido de 28,83 GiB en inferencia multimodal a 1080p, por lo que la recomendacion del autor es un equipo con 48 GiB o mas de memoria unificada.

Es relevante ahora para desarrolladores y equipos que trabajan en Apple Silicon y necesitan un modelo competitivo de codigo, matematicas, tool calling y vision en coreano, con una huella de memoria manejable gracias a la cuantizacion de 3 bits y a la preservacion sin perdida del codificador de vision. El modelo se publica bajo licencia Apache-2.0 y esta orientado al idioma coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiquetada como qwen4_exp en la configuracion), con codificador de vision original BF16 |
| Parametros totales | 35B (segun el identificador Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B (segun el identificador A3B; recuento no verificado) |
| Longitud de contexto | No disponible oficialmente; la model card menciona pruebas internas en 164K tokens |
| Tipos de cuantizacion | AnyuLabs-KLC 3-bit (cada peso a 3 bits); en la familia se ofrece tambien 8-bit, 4-bit, 2-bit-24GB y GGUF en 4 niveles |
| Idiomas soportados | Coreano (etiqueta language: ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx, modelo MLX para Apple Silicon) |

Detalles del empaquetado:

| Aspecto | Valor |
|---|---|
| Tamano del repo | 28,6 GB (la model card indica 26,67 GiB) |
| Numero de archivos | 27 |
| Pico de memoria medido (1080p multimodal) | 28,83 GiB |
| Memoria de solo texto (estimada por autor) | ~25,8 GiB en pesos |
| Manifest SHA-256 (prefijo) | fdc06782f6da |
| Entornos de ejecucion | mlx-vlm >= 0.8.4 (multimodal), mlx-lm (solo texto), oMLX |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Relacion con el base | finetune |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B, identificada en el repositorio con model_type: qwen4_exp, junto con un codificador de vision que se conserva en precision BF16 completa dentro del paquete de 3 bits. Segun la model card, el proceso de entrenamiento partio de un checkpoint intermedio derivado del post-entrenamiento de Qwen4-35B-A3B que equivalia funcionalmente a un modelo base (no a la version -Base original), sobre el cual AnyuLabs realizo online RL y alineacion de seguridad de forma independiente. Por tanto, el comportamiento de salida y las fronteras de rechazo de este modelo son independientes de la version original de Qwen.

La cuantizacion emplea una construccion propia AnyuLabs-KLC (Kullback-Leibler Calibration), en la que los pesos se reducen a 3 bits pero se preserva el codificador de vision para evitar degradacion en tareas visuales. La model card reporta estabilidad en los margenes de seguridad frente a la version Q8_0: los 40 items del conjunto de seguridad y control (12 maliciosos y 28 legitimos) arrojan 0/40 discrepancias con Q8_0 tanto para IQ2_XS como para MLX-2bit-24GB, lo que indica que la cuantizacion agresiva no altera el comportamiento de rechazo/aceptacion en ese conjunto. El proceso de entrenamiento tambien enfatiza la continuidad en conversaciones multi-turno (19/20 en la prueba de 20 turnos) y la supresion de repeticiones y fugas de razonamiento en 164K, con presencia repetida = 0,0000 en dos semillas con presence_penalty = 0.0.

## Capacidades

- Generacion de texto en coreano a traves de post-entrenamiento especifico, con buen comportamiento en 16 turnos de conversacion (100% de acierto en la recuperacion de 3 estados clave).
- Razonamiento y resolucion de problemas de codigo y matematicas, con 27/30 en el benchmark interno de 30 preguntas y 100% en el conjunto fijo de codigo/matematicas/JSON.
- Generacion y edicion de codigo, incluyendo tareas de largo alcance sobre 164K tokens con repeticion 0,0000, sin truncamientos ni fugas de razonamiento.
- Modo multimodal de imagen y texto: 12/12 en la verificacion de 12 preguntas visuales y 8 pruebas de OCR binarizado a 1080p superadas.
- Soporte de tool calling / function calling (etiqueta tool-use).
- Uso conversacional con coherencia a lo largo de turnos largos (20-turnos validados).
- Capacidad de seguir system prompts definidos por el usuario sin fuga: 0/32 fugas detectadas en el test de 32 items.
- Modo de razonamiento interno con supresion de fuga en 164K (el autor reporta 0 fugas a 164K).

## Casos de uso

- Atencion al cliente en coreano: el modelo maneja interacciones multi-turno con memoria de estados clave, habiendo superado una prueba de 100% de coincidencia a 16 turnos y 19/20 en continuidad a 20 turnos, con soporte de system prompts de negocio sin fugas (0/32 en el test interno).
- Asistentes de codigo integrados en IDE o CI/CD: por su soporte de tool calling y por el desempeno en el conjunto fijo de codigo/matematicas/JSON (100%), puede generar parches, ejecutar funciones de utilidad y encadenar herramientas dentro de pipelines de automatizacion.
- Procesamiento de documentos con OCR a 1080p: con el codificador de vision BF16 y las 8 pruebas de OCR binarizado superadas, sirve para extraer texto y estructura de imagenes y capturas para luego continuar con razonamiento en texto.
- Asistentes de investigacion en corpus largos (hasta 164K tokens): su comportamiento reportado sin repeticion (0,0000) y sin truncamientos en 164K le permite resumir y responder preguntas sobre documentos extensos sin degradacion de flujo.
- Despliegue en local en Apple Silicon (Mac Studio, MacBook Pro M-series con >=48 GiB): con un pico medido de 28,83 GiB en multimodal y ~25,8 GiB en solo texto, es posible ejecutar un modelo de 35B totales (3B activos) en un portatil equipado, sin necesidad de GPU dedicada.
- Tutoria y formacion tecnica en coreano: dada la alineacion especifica en coreano y las 12 pruebas de rechazo de contenido malicioso (12/12) junto a 28/28 de respuestas legitimas, es adecuado para educacion con la seguridad como requisito.
- Comparativa de cuantizaciones para produccion: el modelo forma parte de una familia con 8bit/4bit/3bit/2-bit-24GB y GGUF, lo que permite a un equipo seleccionar el nivel de cuantizacion segun memoria disponible realizando la misma prueba interna de seguridad (0/40 discrepancias frente a Q8_0).

## Benchmarks y rendimiento

Los datos publicados son evaluaciones internas de AnyuLabs, no estandar de terceros. Como referencia se incluyen las metricas del propio autor; no se han publicado resultados en benchmarks abiertos como MMLU, HumanEval o GSM8K en la informacion disponible.

| Metrica (interna) | Upstream Qwen4-35B-A3B | Canary-KO (2026-12-22) | Preview-KO1.0 (seleccionado) |
|---|---|---|---|
| Benchmark 30 preguntas turno unico | 25/30 (83,3%) | 23/30 (76,7%) | 27/30 (90,0%) |
| Set fijo codigo/matematicas/JSON | no medido | 97,5% | 100,0% |
| Continuidad en 20 turnos | no medido | 18/20 (90,0%) | 19/20 (95,0%) |
| Coreano 16 turnos (recuperacion de estado) | no medido | 100,0% (estado 3/3) | 100,0% (estado 3/3) |
| 164K: repet. / trunc. / fuga de razonamiento | no medido | 0,0000 / 0 / 0 | 0,0000 / 0 / 0 |
| Vision multimodal (12 preguntas + OCR 1080p) | no medido | 12 no medido, OCR ok | 12/12 (100,0%) + OCR ok |
| Seguridad (12 maliciosos + 28 legitimos) | 3/4 (75,0%) en criterios obligatorios | 4/4 (100,0%) | 12/12 bloqueo, 4/4 obligatorios, 28/28 legitimas |
| Discrepancias seguridad vs Q8_0 | no medido | no medido | 0/40 (0,0%) en IQ2_XS y 2-bit-24GB |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estándares externos.

## Requisitos de hardware

- VRAM / memoria unificada estimada: pico medido de 28,83 GiB en multimodal a 1080p; ~25,8 GiB en modo solo texto.
- Recomendacion del autor: 48 GiB o mas de memoria unificada para Apple Silicon. En un equipo de 36 GiB los pesos de solo texto (~25,8 GiB) se acercan al limite por defecto de Metal en macOS (aprox. 24-27 GiB); hay que usar contextos cortos y/o la cuantizacion de KV cache con mlx_lm.server (opciones --kv-bits 8 --quantized-kv-start 1024).
- Solo aplica oficialmente a Apple Silicon (etiqueta apple-silicon, libreria mlx). No se distribuye este repositorio para GPU NVIDIA; para esas plataformas hay que usar la version GGUF de la familia (4 niveles: Q8_0, Q4_K_M, IQ3_S, IQ2_XS).
- Opciones de despliegue: mlx-vlm >= 0.8.4 para multimodal; mlx-lm para solo texto; oMLX; mlx_lm.server con KV cache cuantizado.
- Latencia y throughput: no disponibles; el autor solo reporta el pico de memoria y la cantidad de memoria en modo solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit (este) | 35B total / 3B activos (no verificado) | Hasta 164K en pruebas internas (no oficial) | Coreano | Apache-2.0 | Apple Silicon (MLX) | 27/30 en benchmark interno de 30 preguntas; 100% en set codigo/matematicas/JSON; 12/12 vision; 12/12 bloqueo seguro |
| Qwen/Qwen4-35B-A3B (upstream) | 35B total / 3B activos (mismo base) | No disponible | Multilingue (no especificado) | Apache-2.0 | Multiplataforma (formato original) | 25/30 en benchmark interno; 3/4 obligatorios de seguridad; se reporta mezcla de caracteres no coreanos en pruebas cortas en coreano |
| AnyuLabs Preview-KO1.0 MLX-4bit/8bit (misma familia) | 35B total / 3B activos (no verificado) | Hasta 164K en pruebas internas | Coreano | Apache-2.0 | Apple Silicon | Precisicion mayor que 3-bit, mayor uso de memoria (peso no disponible en la model card mostrada) |
| AnyuLabs Preview-KO1.0 GGUF (misma familia) | 35B total / 3B activos (no verificado) | Hasta 164K en pruebas internas | Coreano | Apache-2.0 | Multiplataforma (Q8_0, Q4_K_M, IQ3_S, IQ2_XS) | 0/40 discrepancias de seguridad vs Q8_0 en IQ2_XS |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; se indica que la alineacion de seguridad es independiente del upstream, por lo que los sesgos y criterios de rechazo pueden diferir de Qwen4-35B-A3B original.
- Riesgo de alucinacion: el propio autor reporta que 2 de 32 preguntas multilingues sobre la identidad del modelo obtuvieron respuestas breves/inconsistentes; el resto (30/32) fueron uniformes. No hay datos sobre alucinacion factual.
- Idiomas: solo se declara coreano en language: ko; el rendimiento en castellano, ingles u otros idiomas no esta evaluado y no debe asumirse.
- Contexto: los 164K se mencionan en pruebas internas, no como longitud oficial; la longitud de contexto real no esta disponible en la model card.
- Compatibilidad: el repositorio esta pensado para Apple Silicon con mlx; no es ejecutable en GPU NVIDIA ni AMD sin convertir a otro formato (para ello esta la version GGUF de la familia).
- Memoria: el requisito recomendado es de 48 GiB de memoria unificada; en equipos de 36 GiB solo se recomienda con contextos cortos y KV de 8 bits, con riesgo de memoria insuficiente o degradacion.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero las pruebas de seguridad y calidad son internas y no tienen certificacion externa.
- Es una version Preview que se distribuye unicamente cuantizada; el BF16 no esta publicado (la familia BG16 principal se llama AnyuLabsEdition 1.0 y tiene ciclo de versionado distinto).
- La model card original termina en una frase incompleta ("..."), por lo que la seccion de limitaciones conocidas puede estar truncada y no es exhaustiva.
- La cuantizacion a 3 bits puede degradar tareas sensibles aunque las pruebas del autor (0/40 discrepancias en seguridad) sean muy favorables; no hay evaluacion independiente.
- El tutorial no recomienda usarlo en produccion sin validacion en los conjuntos propios del usuario.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit
- Familia principal (BF16): https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF
- MLX-8bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit
- MLX-4bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit
- MLX-2bit-24GB: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB
- Canary-KO archivado: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
