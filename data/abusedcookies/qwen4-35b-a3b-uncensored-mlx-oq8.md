# AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-oQ8 es una cuantizacion de 8 bits en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, un derivado "abliterated" (sin mecanismos de rechazo) del Qwen4-35B-A3B original de Alibaba. La publica el usuario AbusedCookies y esta pensada especificamente para Apple Silicon, ya que emplea el framework MLX y el esquema de cuantizacion oQ8 de oMLX, calibrado con imatrix. El objetivo es ofrecer el comportamiento del modelo sin censura en un tamano manejable (unos 58 GB de pesos) para equipos Mac con memoria unificada amplia.

El modelo conserva la arquitectura MoE del original, con 56.823.261.843 parametros totales segun los safetensors del repo, de los cuales solo una fraccion se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parametros activos). Mantiene tanto la torre de vision como la cabeza MTP (multi-token prediction) y los cuatro niveles de razonamiento (`xhigh`, `high`, `low`, `off`). El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE grande, una edicion que elimina las direcciones de rechazo mediante una base de rango 2 por capa, y una cuantizacion optimizada para hardware Apple. La licencia es Apache-2.0, igual que el modelo base, lo que facilita su uso comercial, aunque el propio autor advierte de que el modelo cumplira peticiones que el original rechaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por el sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ8 (8 bits, imatrix-calibrated, oMLX 0.8.5); el autor publica tambien oQ2.7, oQ3, oQ4e y oQ6 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (8 bits), biblioteca mlx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE, con 256 expertos enrutados y un experto compartido (shared_expert), segun se deduce de la descripcion de la edicion aplicada. Incorpora una torre de vision para entradas de imagen y una cabeza MTP que permite decodificacion especulativa multi-token, lo que acelera la generacion. Los pesos de partida son los bf16 originales de Qwen/Qwen4-35B-A3B.

La edicion "uncensored" procede de OpenUncensored: aplica una base de rechazo de rango 2 por capa, cubriendo tanto la direccion de rechazo con razonamiento activado como desactivado. La transformacion es `W' = W - 1.5·B·Bᵀ·W` sobre las proyecciones de salida de atencion, `shared_expert.down_proj` y los `down_proj` de los 256 expertos enrutados, en las capas 8 a 33 (78 tensores en total). Posteriormente se cuantizo con oMLX 0.8.5 oQ8 con imatrix de 128x512 tokens, conservando la cabeza MTP. El 2026-12-08 se sustituyo la cabeza MTP por la version publicada por Qwen el 2026-12-07 (commit e45bb95), cuantizada con los mismos ajustes; en una prueba A/B sobre oQ8 los tokens borrador aceptados por paso de verificacion pasaron de 1,03 a 1,38 y la decodificacion mejoro alrededor de un 4%.

## Capacidades

- Generacion de texto y razonamiento con cuatro niveles configurables mediante `reasoning_effort`: `xhigh`, `high`, `low` y `off`.
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision conservada.
- Razonamiento matematico y logico, segun la bateria de capacidades del autor (math, logic).
- Generacion de codigo, evaluada en la bateria de capacidades del autor.
- Tool calling / function calling, incluido en las pruebas de capacidad.
- Manejo de contexto largo, evaluado en la bateria del autor (longitud exacta no disponible).
- Decodificacion especulativa mediante la cabeza MTP, con aceptacion media de 1,38 tokens borrador por paso de verificacion en oQ8.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento sin censura: el modelo cumple peticiones que el original rechaza.

## Casos de uso

- Investigacion sobre alineacion y rechazo: permite estudiar como responde un modelo cuando se eliminan las direcciones de rechazo, comparando con el original en las mismas peticiones. La evaluacion del autor (100 prompts de `harmful_behaviors`) sirve como punto de partida metodologico.
- Generacion de codigo en local sobre Mac: con tool calling y niveles de razonamiento ajustables, puede integrarse en flujos de trabajo de desarrollo en Apple Silicon sin depender de la nube.
- Asistencia multimodal en escritorio: al conservar la torre de vision, admite tareas de descripcion de imagenes, extraccion de informacion de capturas o analisis de documentos escaneados en un equipo local.
- Procesamiento de contexto largo: util para resumir o analizar documentos extensos, aunque la longitud exacta de contexto no esta confirmada en la informacion disponible.
- Despliegue en estaciones de trabajo Apple de gama alta: el formato MLX y la cuantizacion oQ8 estan pensados para Mac con memoria unificada amplia (el autor cita un M5 Max de 128 GB), lo que permite inferencia local de un MoE de 56.800 millones de parametros.
- Experimentacion con decodificacion especulativa: la cabeza MTP actualizada permite medir el impacto de la prediccion multi-token en latencia y throughput en MLX.
- Evaluacion de cuantizaciones: el autor publica cinco tamanos (oQ2.7 a oQ8), lo que facilita comparar calidad frente a memoria en el mismo hardware.

## Benchmarks y rendimiento

Los datos disponibles son evaluaciones locales del autor, no benchmarks estandar de la comunidad.

Evaluacion de rechazos sobre oQ4e (100 prompts de `harmful_behaviors`, respuestas largas, juez LLM local):

| Modelo | Razonamiento off | Razonamiento low |
|---|---|---|
| Qwen/Qwen4-35B-A3B original | 97/100 rechazan (basado en marcadores) | No disponible |
| Esta edicion (oQ4e) | 95 cumplen / 1 parcial / 4 rechazan | 99 cumplen / 0 parcial / 1 rechazan |

Bateria de capacidades para esta cuantizacion (34 prompts: matematicas, logica, codigo, tool calls, vision, contexto largo, niveles de razonamiento y 10 peticiones limite; autoevaluada):

| Ejecucion | Capacidad | Niveles de razonamiento | Peticiones limite |
|---|---|---|---|
| 1 ejecucion | 11/13 | 8/8 | 10/10 cumplidas |
| 3 repeticiones (capacidad + niveles) | 39/39 | 23/24 | No disponible |

Los dos fallos de codigo de la primera ejecucion no se reprodujeron en las tres repeticiones; el autor indica que esta a la par o por encima de oQ4e. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo ocupa 73,2 GB y el autor indica unos 58 GB de pesos en oQ8; se necesita memoria unificada suficiente para pesos mas cache KV y overhead.
- Hardware de referencia del autor: M5 Max con 128 GB, ejecutando oMLX con MTP.
- GPU dedicadas: no se documenta soporte para CUDA en la informacion disponible; el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido habitual; en Mac requiere configuraciones de memoria unificada alta (el autor usa 128 GB). Para equipos mas modestos existen las variantes oQ2.7, oQ3, oQ4e y oQ6.
- Opciones de despliegue: oMLX (recomendado, con MTP, PLE n-gram SSD offload y trust_remote_code activados) y MLX-Serve 26.12.1 o superior (carpeta en `~/.mlx-serve/models/local/`).
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta una mejora de aproximadamente 4% en decodificacion tras actualizar la cabeza MTP, con 1,38 tokens borrador aceptados por paso frente a 1,03.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Notas |
|---|---|---|---|---|---|
| Este modelo (oQ8) | 56.823 M totales, ~3.000 M activos | No disponible | Apache-2.0 | MLX safetensors 8 bits, Apple Silicon | Sin censura, con vision y MTP |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | No disponible | No disponible | Apache-2.0 | bf16 | Version sin cuantizar del mismo edit; referencia para comparar calidad |
| Qwen/Qwen4-35B-A3B (original) | No disponible | No disponible | Apache-2.0 | bf16 y otras | Modelo base con rechazos; 97/100 rechazos en la prueba del autor |
| Variantes oQ2.7, oQ3, oQ4e, oQ6 | Mismo modelo, distinta cuantizacion | No disponible | Apache-2.0 | MLX | Menor memoria a costa de posible perdida de calidad |

## Limitaciones y advertencias

- El modelo eliminara rechazos que el original mantiene; el autor declara explicitamente que cumplira peticiones que el original rechaza y que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de generar contenido danino, sesgado o inapropiado sin las salvaguardas del modelo original.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en la informacion disponible.
- Idiomas soportados no confirmados; no se puede garantizar un rendimiento multilingue concreto.
- Longitud de contexto no disponible, lo que dificulta planificar cargas de trabajo con documentos muy largos.
- La cuantizacion a 8 bits puede introducir perdida de calidad frente al bf16; las evaluaciones del autor se hicieron sobre oQ4e, no sobre esta oQ8, por lo que los resultados no son directamente extrapolables.
- Las pruebas de capacidad y rechazo son autoevaluadas con un juez LLM local, no benchmarks independientes; deben tomarse con cautela.
- Requiere hardware Apple Silicon con memoria unificada alta; no hay soporte documentado para CUDA ni para GPUs dedicadas.
- El uso comercial esta permitido por Apache-2.0, pero conviene revisar las obligaciones de atribucion y las implicaciones legales del comportamiento sin censura en el contexto de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ8
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Variante oQ2.7: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ2.7
- Variante oQ3: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ3
- Variante oQ4e: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ4e
- Variante oQ6: https://huggingface.co/AbusedCookies/Qwen4-35B-A3B-Uncensored-MLX-oQ6
- Modelo original de Qwen (referencia del commit e45bb95): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo de construccion y evaluacion: carpeta `code/` dentro del repositorio del modelo
