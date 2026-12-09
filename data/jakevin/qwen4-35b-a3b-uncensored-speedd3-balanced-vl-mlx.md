# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX es una cuantizacion en formato MLX de un modelo vision-lenguaje derivado de Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4. Lo publica el usuario Jakevin en Hugging Face y combina tres intervenciones sobre el modelo base: una cuantizacion mixta propia bautizada como Speed-D3, una ablacion de seguridad (abliteration) a nivel de la capa L20 con alpha=1.5 que reduce los rechazos, y la incorporacion del codificador visual completo en BF16 sin cuantizar. El resultado es un modelo capaz de procesar texto e imagenes con pesos optimizados para Apple Silicon.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica de cuantizacion mixta por capas (4, 6 y 8 bits segun el tipo de tensor) pensada para maximizar el ancho de banda efectivo en chips Apple. Por otro, ejemplifica el ecosistema de variantes "uncensored" que modifican el comportamiento de rechazo de un modelo instructivo mediante edicion de pesos, algo que conviene conocer tanto por sus usos legitimos de investigacion como por sus riesgos.

El modelo tiene 55.964.573.296 parametros totales segun los safetensors, aunque el nombre comercial "35B-A3B" sugiere unos 35.000 millones de parametros con aproximadamente 3.000 millones activos por token, tipico de un MoE. El repositorio pesa 30,5 GB y solo declara soporte para ingles y chino. La licencia es Apache-2.0, heredada del modelo Qwen original, aunque el autor indica "research use only" para el uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion hibrida: Gated DeltaNet y QSA (Qwen Sparse Attention), mas Hyper-Connections |
| Parametros totales | 55.964.573.296 (segun safetensors); nombre comercial 35B |
| Parametros activos | Aproximadamente 3B (denominacion A3B), no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por capas: 4 bits (expertos enrutados, expertos compartidos), 6 bits (Gated DeltaNet, QSA, lm_head), 8 bits (hc_*, in_proj_a/b, embed_tokens), 3 bits (tabla PLE n-gram de 20B), BF16/F32 (routers, norms, conv1d, indexer QSA, vision tower) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 (modelo base Qwen4-35B-A3B); el autor indica research use only |
| Formato de pesos | safetensors (MLX), 8 shards, 30,503 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B, un transformer con mezcla de expertos que combina dos mecanismos de atencion: Gated DeltaNet (una atencion lineal con compuertas) y QSA o Qwen Sparse Attention, ademas de Hyper-Connections para el flujo de informacion entre capas. Incluye expertos enrutados y expertos compartidos, y una tabla PLE (probabilistic lookup embedding) de n-gramas de aproximadamente 20.000 millones de parametros, que en esta version se cuantiza a 3 bits ocupando 8,96 GB frente a los 11,52 GB que ocuparia a 4 bits. El codificador visual (vision_tower) se mantiene integro en BF16, con 333 tensores y un sobrecoste de 0,89 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO; esos datos corresponden al modelo Qwen original y no se detallan en la model card. La innovacion tecnica destacable de esta variante es la receta Speed-D3 de cuantizacion mixta, que asigna precision segun la sensibilidad de cada tensor, y la ablacion de seguridad aplicada como overlay BF16 en la capa L20 con alpha=1,5 (el mismo procedimiento que el repositorio uncensored del que deriva). El autor reporta que en una prueba de 32 prompts con thinking desactivado y decodificacion greedy, el modelo rechaza 0 de 32 peticiones consideradas daninas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y respuesta image-text-to-text mediante el codificador visual BF16.
- Razonamiento de multiples pasos y conversacion multi-turno.
- No hay evidencia en la model card de soporte de tool calling ni function calling.
- No hay evidencia de modo thinking explicito en esta variante; el autor menciona pruebas con thinking desactivado.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos.
- Comportamiento de rechazo reducido por diseno (abliterated), lo que cambia el perfil de respuestas ante peticiones sensibles.
- Compatible con mlx-lm estandar en modo solo texto (ignora el vision tower) y con el PR mlx-lm#2141 para imagen y texto.

## Casos de uso

- Analisis de imagenes en local sobre Apple Silicon: el modelo acepta una imagen y un prompt con los tokens de vision, lo que permite describir, clasificar o extraer informacion de fotografias sin enviar datos a la nube, aprovechando el codificador visual BF16.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar como la edicion de pesos afecta al comportamiento de rechazo, comparando sus 0/32 rechazos con el modelo original en el mismo conjunto de prompts.
- Prototipado de asistentes conversacionales en ingles o chino: con 43,75 tok/s de decodificacion en un M4 Pro, es viable para demos interactivas y pruebas de concepto en local.
- Evaluacion de tecnicas de cuantizacion mixta: la receta Speed-D3 permite medir el impacto de asignar 3, 4, 6 y 8 bits por tipo de tensor sobre la perplejidad (7,5229 frente a 7,2751 de referencia) y la fidelidad de distribucion (KL medio 0,1013, top-1 coincidente 86,39%).
- Procesamiento de documentos con imagenes en pipelines de investigacion: la ventana de contexto no esta documentada, pero el modelo puede encadenar OCR visual y razonamiento textual en un solo paso para tareas de extraccion.
- Despliegue en estaciones de trabajo Mac para tareas de generacion asistida sin restricciones de contenido editorial, siempre que se asuma la responsabilidad legal y etica del uso.
- Comparacion de variantes dentro de la familia Speed-D3: el autor publica versiones Fast (27,64 GB, PPL 7,79) y Balanced (30,53 GB, PPL 7,52) que permiten elegir el equilibrio calidad/velocidad segun el hardware.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del autor en un Apple M4 Pro, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K no se reportan).

| Metrica | Valor |
|---|---|
| Perplejidad (WikiText-2, chunks 0-19, c=512, 5.100 tokens) | 7,5229 (referencia 7,2751) |
| KL medio frente a referencia | 0,101258 |
| Coincidencia top-1 | 86,39% |
| Prefill (512 tokens de texto) | 656,11 tok/s |
| Decodificacion (128 tokens de texto) | 43,75 tok/s |
| Bytes activos por token (decodificacion de texto) | 2.555,7 MB |
| Carga estricta (VL, mlx-lm#2141) | 8,74 s |
| Decodificacion VL (verificacion de imagen) | 53,78 tok/s |
| Memoria MLX maxima (VL) | 31,431 GB |
| Carga en mlx-lm estandar (solo texto) | 8,57 s |
| Decodificacion en mlx-lm estandar | 47,27 tok/s |
| Memoria MLX maxima (solo texto) | 29,852 GB |

## Requisitos de hardware

- Memoria unificada estimada: al menos 32 GB para cargar el modelo completo en MLX; el autor reporta picos de 31,431 GB en modo vision y 29,852 GB en modo texto.
- Hardware objetivo: Apple Silicon. Las mediciones se hicieron en un M4 Pro; en M1, M2 o M3 con 32 GB o mas deberia funcionar con rendimiento inferior.
- No es compatible con GPU NVIDIA de forma nativa: el formato es MLX, no GGUF ni safetensors estandar para vLLM o TGI.
- Para CUDA o llama.cpp existen variantes GGUF de la misma familia (19,52 GB con mmproj de 0,90 GB, o 11,03 GB en IQ2XXS para 12 GB de VRAM).
- Despliegue: mlx-lm estandar para texto y mlx-lm#2141 para imagen y texto; no requiere trust_remote_code.
- Throughput medido: 43,75 tok/s de decodificacion de texto y 53,78 tok/s en verificacion VL en M4 Pro; el prefill alcanza 656,11 tok/s.
- No se incluyen pesos MTP en este repositorio, a diferencia de las variantes GGUF de la familia que si los incorporan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad / velocidad | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Balanced VL MLX, uncensored) | 55,96B totales, ~3B activos | no disponible | PPL 7,52; 43,8 tok/s | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | mismos pesos, cuantizacion mas agresiva | no disponible | PPL 7,79; 47,0 tok/s | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX (original, sin abliteration) | mismos pesos | no disponible | PPL 7,43; 43,7 tok/s | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | mismos pesos | no disponible | PPL 7,79; 55,6 tok/s con MTP | Apache-2.0 | GGUF (llama.cpp) |

La comparacion con modelos de otros fabricantes (Llama, Mistral, etc.) no esta disponible en la informacion proporcionada, ya que no se aportan datos de benchmarks cruzados.

## Limitaciones y advertencias

- Modelo abliterated: la reduccion de rechazos es intencionada y puede producir respuestas ante peticiones que el modelo original rechazaria. El autor lo etiqueta como research use only.
- La licencia Apache-2.0 permite uso comercial segun los terminos del modelo base, pero la modificacion de seguridad puede entrar en conflicto con las condiciones de uso de Qwen; conviene revisar la licencia original antes de desplegarlo en produccion.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La longitud de contexto no se especifica en la model card, lo que impide planificar tareas de contexto largo con garantias.
- Riesgo de alucinacion no cuantificado: no hay evaluaciones de veracidad ni de sesgos.
- La cuantizacion mixta introduce una degradacion medible: la perplejidad sube de 7,2751 a 7,5229 y solo el 86,39% de los tokens coinciden con la referencia top-1.
- Requiere hardware Apple Silicon y una version especifica de mlx-lm para vision; en entornos CUDA o de servidor no es directamente desplegable.
- El repositorio no incluye pesos MTP, por lo que no se beneficia de decodificacion especulativa en MLX.
- La fecha de creacion (2026-12-06) y el bajo numero de descargas (164) y likes (1) sugieren poca validacion externa; no hay evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Hermano solo texto: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Variante Fast VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante original Balanced VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante original Fast VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- GGUF IQ2XXS 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- GGUF Q8_0 de referencia: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- PR de mlx-lm para vision: https://github.com/ml-explore/mlx-lm/pull/2141
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
