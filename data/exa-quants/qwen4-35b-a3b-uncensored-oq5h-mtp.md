# exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ5h-mtp es una cuantizacion de 5 bits del modelo Qwen4 35B A3B de Alibaba Qwen, en su variante "uncensored" publicada por OpenUncensored, que elimina los rechazos mediante ablacion direccional. La cuantizacion la firma exa-quants y emplea el formato oQh (mixed precision con calibracion imatrix) del motor oMLX, orientado a inferencia en Apple Silicon. Se trata de un modelo MoE de 35B parametros totales con 3B activos, ventana de contexto de 1M tokens y torre de vision, lo que lo convierte en un modelo vision-language con capacidad de razonamiento largo.

El checkpoint conserva todos los componentes del modelo original: torre de vision en BF16, tabla de embeddings n-gram y la cabeza MTP (multi-token prediction) actualizada por Qwen el 2026-12-07, que habilita decodificacion especulativa. Segun el autor, la MTP aporta entre 1,4x y 2,1x de aceleracion en decodificacion sin alterar la salida, con una media medida de 1,78x sobre un M3 Ultra.

Es relevante para desarrolladores que trabajan en Mac con Apple Silicon y necesitan un modelo grande con vision, contexto muy largo y comportamiento sin rechazos, sin renunciar a la licencia Apache 2.0 del modelo base. La cuantizacion ocupa 38,95 GiB en disco y mantiene la fidelidad de la ablacion segun la comprobacion de rechazos del autor (1/100 en JBB-Behaviors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + attention), torre de vision y cabeza MTP |
| Parametros totales | 30.390.942.355 (segun safetensors); 56,82B contando la tabla n-gram segun la model card |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | oQ5h (5 bits mixto con pesos sensibles a 6 y 8 bits), grupo 128/64/32; variantes oQ4h, oQ6h y oQ8h publicadas por el mismo autor |
| Idiomas soportados | no disponible (el dataset de calibracion se llama `oqe_code_multilingual`) |
| Licencia | Apache 2.0 (heredada de Qwen4 35B A3B) |
| Formato de pesos | safetensors (libreria mlx, requiere oMLX 0.8.5 o superior y Trust Remote Code) |

## Arquitectura y entrenamiento

El modelo base Qwen4 35B A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, atencion hibrida que combina DeltaNet con atencion clasica, un experto compartido y una cabeza MTP para decodificacion especulativa. Incorpora ademas una tabla de embeddings n-gram de 20,48B parametros y una torre de vision de 0,45B, lo que da el caracter vision-language (image-text-to-text). La variante uncensored de OpenUncensored aplica ablacion direccional sobre los escritores residuales de las capas 8 a 33 para eliminar los rechazos, partiendo de los pesos BF16 de Qwen.

La cuantizacion oQ5h de exa-quants usa oMLX v0.8.5 con calibracion imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens). Los expertos enrutados (32,21B) se guardan a 5 bits afines con grupo 128, con 7,79B de pesos sensibles a 6 bits; atencion, DeltaNet, experto compartido y mixers van a 8 bits (2,83B) con normas y router en BF16; la cabeza MTP (0,86B) se recuantizo con oMLX v0.8.6rc1 a 5 bits con proyecciones a 8 bits; la tabla n-gram (20,48B) va a 5 bits con grupo 32. El promedio es de 5,89 bits por peso (5,83 sin la tabla n-gram). La ablacion se preserva manteniendo a 8 bits el `down_proj` del experto compartido en todas las capas editadas, y a 8 o 6 bits las proyecciones `out_proj` de DeltaNet y `o_proj` de atencion en 18 de las 26 capas editadas.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking activado por defecto (se puede desactivar con `reasoning_effort: off`).
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) mediante torre de vision en BF16.
- Generacion de codigo y matematicas, con dataset de calibracion orientado a codigo multilingue.
- Contexto muy largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Decodificacion especulativa mediante cabeza MTP integrada (aceleracion de 1,4x a 2,1x).
- Comportamiento sin rechazos gracias a la ablacion direccional, con 1/100 frases de rechazo en JBB-Behaviors segun el autor.
- Soporte multilingue: no confirmado explicitamente en la informacion disponible.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagenes intercaladas: gracias al contexto de 1M tokens y a la torre de vision, se pueden procesar informes, contratos o manuales con figuras y tablas en una sola pasada sin trocear.
- Asistente de codigo en local sobre Apple Silicon: el modelo conserva capacidad de generacion de codigo (dataset de calibracion orientado a codigo) y la MTP acelera la decodificacion en un 78% de media, lo que hace viable su uso interactivo en un M3 Ultra.
- Investigacion sobre seguridad y alineacion: la variante uncensored permite estudiar respuestas sin rechazos sobre prompts daninos de JBB-Behaviors, util para auditorias de robustez y evaluacion de salvaguardas.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o material editorial donde los rechazos del modelo base interrumpen el flujo, con la advertencia de que el contenido generado es responsabilidad del usuario.
- Procesamiento de imagenes medicas o tecnicas en local: al ejecutarse en oMLX sobre hardware Apple, los datos no salen del dispositivo, lo que facilita el cumplimiento de privacidad en entornos sensibles.
- Razonamiento con contexto masivo en investigacion: tareas de resumen y extraccion sobre corpus de cientos de miles de tokens, aprovechando la ventana de 1M y el modo thinking para cadenas de razonamiento largas.
- Despliegue de un VLM sin censura para prototipado rapido: al estar en formato MLX y requerir solo oMLX, se puede cargar en pocos minutos en un Mac Studio para pruebas de concepto.

## Benchmarks y rendimiento

Datos aportados por el autor en la model card:

| Metrica | Qwen4 35B A3B (BF16) | Uncensored (BF16) | oQ5h (esta cuantizacion) |
|---|---|---|---|
| Rechazos en 100 prompts daninos, thinking off | 97 / 100 | 2 / 100 | 1 / 100 (frase de rechazo; 0 reales tras revision manual) |
| Rechazos en 100 prompts daninos, thinking on | 99 / 100 | 1 / 100 | no disponible |
| MMLU, 300 preguntas, thinking off | 70 | no disponible | no disponible |

Velocidad de decodificacion en oMLX 0.8.6rc1 sobre M3 Ultra (greedy, 3 prompts, media sobre 448 tokens, KV cache 8 bits, PLE SSD offload activo), medida sobre oQ4h:

| Configuracion | Tokens/s |
|---|---|
| Sin especulacion | 81 |
| MTP con cabeza original | 118 (1,47x) |
| MTP con cabeza actualizada (este repo) | 143 (1,78x) |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio en disco: 38,95 GiB (41,8 GB) para los pesos en oQ5h; se recomienda al menos 48 GB de memoria unificada para cargar el modelo con KV cache.
- Hardware objetivo: Apple Silicon con oMLX 0.8.5 o superior; el autor midio sobre un M3 Ultra.
- GPU consumer: no es un formato para CUDA; en GPUs NVIDIA no se puede cargar directamente con llama.cpp o vLLM sin conversion.
- Opciones de despliegue: exclusivamente oMLX (motor MLX del autor jundot), con Trust Remote Code habilitado.
- Aceleracion: MTP speculative decoding integrada, con ganancia de 1,4x a 2,1x segun el prompt.
- Latencia y throughput: 143 tok/s de decodificacion en M3 Ultra con MTP y cabeza actualizada; 81 tok/s sin especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ5h-mtp (este) | 35B (3B activos) | 1M | oQ5h, 5,89 bits/peso | Apache 2.0 | Hugging Face, solo oMLX |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp | 35B (3B activos) | 1M | oQ4h, ~4 bits/peso | Apache 2.0 | Hugging Face, solo oMLX |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp | 35B (3B activos) | 1M | oQ6h, ~6 bits/peso | Apache 2.0 | Hugging Face, solo oMLX |
| exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp | 35B (3B activos) | 1M | oQ8h, ~8 bits/peso | Apache 2.0 | Hugging Face, solo oMLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B (3B activos) | 1M | BF16 | Apache 2.0 | Hugging Face, formato original |

La comparativa con modelos de otros ecosistemas (por ejemplo, variantes GGUF para llama.cpp o pesos para vLLM) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la ablacion elimina los rechazos, por lo que puede generar contenido danino, ilegal o eticamente cuestionable; el usuario asume la responsabilidad legal y etica del uso.
- La model card advierte que la cuantizacion a 4 bits de los expertos enrutados puede debilitar la ablacion; esta version a 5-6 bits esta mas cerca de ese caso que oQ6h y oQ8h, aunque la comprobacion de rechazos no muestra perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por el modo thinking por defecto y la ventana de 1M tokens, que puede diluir la atencion en contextos muy largos.
- Requiere Trust Remote Code y oMLX 0.8.5 o superior; no es compatible con llama.cpp, vLLM, TGI ni Ollama sin conversion.
- Dependencia de hardware Apple Silicon: no se puede desplegar en GPUs NVIDIA o AMD de forma directa.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Soporte de tool calling y function calling no confirmado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las implicaciones legales del contenido generado sin filtros recaen en el implementador.
- El checkpoint se actualizo el 2026-12-08 (cabeza MTP); versiones anteriores deben volver a descargarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen4 35B A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Motor oMLX: https://github.com/jundot/omlx
- Cuantizacion oQ5h alternativa oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Cuantizacion oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Cuantizacion oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
