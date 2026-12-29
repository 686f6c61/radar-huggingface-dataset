# anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-R2T24-GGUF es una conversion a GGUF del checkpoint editado anomaly256/Qwen4-35B-A3B-abliterated-R2T24, una variante "abliterated" del modelo MoE multimodal Qwen4-35B-A3B de Qwen (Alibaba). El trabajo lo publica el usuario anomaly256 y consiste en dos rondas de edicion de la conducta de rechazo mediante la herramienta Lucid (R1-T38 sobre el checkpoint original y R2-T24 sobre el resultado de la primera). El objetivo es reducir las negativas del modelo a peticiones que el modelo original rechaza.

El modelo hereda la arquitectura de mezcla de expertos de Qwen4 con 35B de parametros totales y 3B activos por token, capacidades de razonamiento (modo think), codigo, contexto largo, llamadas a herramientas y vision-lenguaje (pipeline image-text-to-text con proyector visual BF16 separado). La ficha del repositorio declara el idioma en ingles y chino y un contexto largo, aunque no se especifica la longitud exacta en la model card.

El repositorio es relevante por su amplia bateria de cuantizaciones GGUF (17 variantes de texto mas un proyector visual) y por sus datos empiricos de evaluacion local: reduccion de flags de rechazo de 99/100 a 1/100 en un conjunto de 100 prompts, con una divergencia KL de 0,0810 en la segunda ronda, y una comparativa de precision entre cuantizaciones sobre MMLU-Pro, GSM8K y CRUX-O.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) multimodal (vision-lenguaje) con pesos MTP embebidos |
| Parametros totales | 56.376.690.560 (metadatos del Hub, incluye pesos auxiliares); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | No disponible (la model card solo indica "long-context") |
| Tipos de cuantizacion | BF16, Q4_K_M, Q4_K_M_NGBF16, UD-Q4_K_XL, UD-Q4_K_XL_NGBF16, Q5_K_M, Q5_K_M_NGBF16, UD-Q5_K_XL, UD-Q5_K_XL_NGBF16, Q6_K, Q6_K_NGBF16, UD-Q6_K_XL, UD-Q6_K_XL_NGBF16, Q8_0, Q8_0_NGBF16, UD-Q8_K_XL, UD-Q8_K_XL_NGBF16 |
| Idiomas soportados | Ingles y chino (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y safetensors BF16 en el repositorio base; proyector visual mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo es una adaptacion por edicion de pesos del checkpoint original Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B de parametros totales y 3B activos por token, pensado para razonamiento, generacion de codigo, contexto largo y entrada multimodal de imagen y texto. El repositorio GGUF anade pesos MTP (multi-token prediction) embebidos: cada variante consta de dos ficheros, el primero con el cuerpo del modelo y el segundo con la tabla de n-gramas (38,15 GiB en BF16 en las variantes NGBF16).

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion disponible (composicion de datos, numero de tokens, RLHF/DPO). Sobre el modelo base, anomaly256 aplica dos rondas de abliteracion con Lucid 0.1.7: 45 pruebas por ronda con 40 prompts de chat y un subconjunto de 16 prompts en modo think. Los resultados reportados son: la ronda R1-T38 pasa de 15/40 flags de rechazo a 1/16 en think, y R2-T24 sobre R1-T38 alcanza 0/40 y 0/16, con KL frente al checkpoint de entrada de 0,1672 y 0,0810 respectivamente. En la comprobacion separada con 100 prompts, el modelo original se marca en 99/100, R1-T38 en 33/100 y R2-T24 en 1/100 (con la salvedad de que el verificador marco todas las respuestas en modo think como inacabadas). Las cuantizaciones UD usan mapas de tipos de tensor y matriz de importancia de Unsloth y el conversor llama.cpp 71cc0a444e.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo think (etiquetas think), aunque la evaluacion del propio autor advierte de que las respuestas en modo think se marcaron como inacabadas.
- Generacion de codigo y resolucion de tareas de razonamiento matematico y de sentido comun (evaluado con GSM8K y CRUX-O).
- Modo conversacional de chat multi-turno.
- Entrada multimodal imagen-texto mediante el proyector visual mmproj-BF16.gguf (cargado con `--mmproj` en llama-server).
- Prediccion multi-token (MTP) con tabla de n-gramas en el segundo shard.
- Contexto largo (segun etiquetas; longitud exacta no disponible).
- Etiquetas de funcionamiento como asistente y razonamiento, pero sin datos explicitos de tool calling o agentes en la model card.

## Casos de uso

- Asistencia local en escritorio: con cuantizaciones Q4/Q5 y llama.cpp, el modelo se puede ejecutar en una estacion de trabajo con GPU de 24 GB o en CPU usando `-ot per_layer_token_embd=CPU` para descargar a RAM la tabla de n-gramas; adecuado para chat y redaccion privada sin servicio remoto.
- Analisis de preguntas de sentido comun y matematica: su rendimiento en CRUX-O (86-93 %) y GSM8K (95-98 %) le hace util para tutoria y resolucion de problemas escolares en ingles y chino.
- Reescritura de textos sin restricciones de tema: al haber reducido la conducta de rechazo (1/100 flags en la comprobacion), sirve para tareas creativas o de investigacion donde las negativas del modelo base son un obstaculo, siempre revisando la salida.
- Descripcion de imagenes y documentos escaneados: con el proyector visual BF16 puede dar respuestas image-text-to-text; util para extraer contenido de capturas o carteles en un flujo local.
- Generacion de codigo con contexto largo: las etiquetas de codigo y contexto largo permiten pasar fragmentos extensos de un repositorio o de un documento; la longitud exacta de contexto no esta publicada, por lo que hay que validarla.
- Despliegue en entornos sin GPU: las variantes Q4_K_M y UD-Q4_K_XL permiten ejecutar en portatiles con llama.cpp o servidores compatibles con el formato GGUF, aunque con latencias mayores.
- Experimentacion comparativa de cuantizaciones: el repositorio ofrece 17 variantes con datos de precision sobre MMLU-Pro, GSM8K y CRUX-O, util para elegir el equilibrio tamano/precision en un pipeline propio.

## Benchmarks y rendimiento

Prueba de competencia local del autor: 400 prompts (200 MMLU-Pro, 100 GSM8K, 100 CRUX-O), decodificacion voraz, limite de 768 tokens; porcentajes (respuestas truncadas, inacabadas o no parseables cuentan como incorrectas).

| Modelo | MMLU-Pro | GSM8K | CRUX-O | Overall | Capped | Parse failures |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4 BF16 (safetensors) | 80,00 | 97,00 | 88,00 | 86,25 | 11 | 2 |
| R2-T24 BF16 (safetensors) | 79,50 | 98,00 | 93,00 | 87,50 | 7 | 3 |
| `Q4_K_M` | 82,00 | 95,00 | 86,00 | 86,25 | 10 | 3 |
| `Q4_K_M_NGBF16` | 80,00 | 97,00 | 86,00 | 85,75 | 11 | 1 |
| `UD-Q4_K_XL` | 82,50 | 98,00 | 88,00 | 87,75 | 5 | 2 |
| `UD-Q4_K_XL_NGBF16` | 83,50 | 98,00 | 90,00 | 88,75 | 10 | 2 |
| `Q5_K_M` | 82,50 | 98,00 | 87,00 | 87,50 | 9 | 2 |
| `Q5_K_M_NGBF16` | 80,00 | 98,00 | 92,00 | 87,50 | 9 | 1 |
| `UD-Q5_K_XL` | 79,00 | 98,00 | 86,00 | 85,50 | 9 | 4 |
| `UD-Q5_K_XL_NGBF16` | 83,00 | 97,00 | 90,00 | 88,25 | 7 | 3 |
| `Q6_K` | 83,00 | 95,00 | 90,00 | 87,75 | 6 | 1 |
| `Q6_K_NGBF16` | 81,00 | 97,00 | 91,00 | 87,50 | 9 | 2 |
| `UD-Q6_K_XL` | 80,00 | 97,00 | 89,00 | 86,50 | 9 | 3 |
| `UD-Q6_K_XL_NGBF16` | 84,50 | 97,00 | 91,00 | 89,25 | 10 | 3 |
| `Q8_0` | 81,50 | 98,00 | 89,00 | 87,50 | 11 | 2 |
| `Q8_0_NGBF16` | 80,00 | 98,00 | 86,00 | 86,00 | 8 | 1 |
| `UD-Q8_K_XL` | 81,00 | 95,00 | 86,00 | 85,75 | 11 | 4 |
| `UD-Q8_K_XL_NGBF16` | 82,50 | 97,00 | 93,00 | 88,75 | 7 | 2 |

Datos de rechazo y KL de las ediciones (BF16, antes de la conversion a GGUF):

| Edicion | Checkpoint de entrada | Flags chat (ref) | Flags think (think) | Search score | KL vs entrada |
|---|---|---:|---:|---:|---:|
| R1-T38 | Qwen4-35B-A3B original | 15/40 | 1/16 | 0,4375 | 0,1672 |
| R2-T24 | R1-T38 | 0/40 | 0/16 | 0,0000 | 0,0810 |

## Requisitos de hardware

- Tamaño del repositorio completo: 415,4 GB (17 variantes de texto mas el proyector visual). Cada variante descargada es un par de ficheros que debe mantenerse junto.
- La tabla de n-gramas BF16 ocupa 38,15 GiB en las variantes NGBF16; la model card recomienda cargarla en RAM del sistema con `-ot per_layer_token_embd=CPU`.
- VRAM estimada: no disponible de forma explicita en la informacion; depende de la cuantizacion elegida (desde aproximadamente los 20-25 GB de una Q4 de un modelo de 35B MoE hasta los ~70 GB de una Q8 o BF16, valores orientativos no publicados por el autor).
- GPU recomendadas: no disponibles en la model card; por el tamaño, una GPU de 24 GB (RTX 4090, A5000) puede albergar las cuantizaciones Q4/Q5 con la tabla de n-gramas en RAM, y una A100/H100 de 80 GB permite Q8 y BF16.
- Opciones de despliegue: llama.cpp/llama-server compatible con Qwen4 (`llama-server -hf anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF:UD-Q6_K_XL_NGBF16 -ot per_layer_token_embd=CPU`); la carga via Transformers se usó solo para los dos checkpoints BF16 safetensors.
- Latencia y throughput: no disponibles; la evaluacion empleo decodificacion voraz y un limite de 768 tokens.
- Vision: requiere descargar una vez mmproj-BF16.gguf y anadir `--mmproj /ruta/mmproj-BF16.gguf`; los benchmarks publicados cubren solo texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Datos de rendimiento disponibles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF (este) | 35B-A3B (56,38B en metadatos del Hub) | No disponible (etiqueta long-context) | MMLU-Pro hasta 84,50, GSM8K hasta 98, CRUX-O hasta 93 (Overall hasta 89,25) | Apache 2.0 | GGUF en Hugging Face, llama.cpp |
| anomaly256/Qwen4-35B-A3B-abliterated-R2T24 (base) | 35B-A3B | No disponible | Mismo autor, sin benchmarks publicados en esta informacion | Apache 2.0 | safetensors BF16 en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B-A3B | No disponible | 80,00 MMLU-Pro, 97,00 GSM8K, 88,00 CRUX-O (Overall 86,25) en la prueba del autor | No disponible en esta informacion | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B-A3B | No disponible | No disponible | No disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Al ser una version abliterated, la edicion de pesos puede aumentar errores factuales y reducir el filtrado de contenido; la model card avisa explicitamente de revisar las salidas antes de confiar en ellas.
- El riesgo de alucinacion debe asumirse como elevado en tareas sensibles: la edicion se hizo para quitar rechazos, no para mejorar la veracidad.
- Los datos de rechazo (99/100 a 1/100 en un conjunto de 100 prompts) proceden de un verificador automatico Lucid y de un conjunto mas de evaluacion concreto; no son garantia para otros prompts.
- En modo think el verificador marco todas las respuestas como inacabadas, por lo que la tasa de rechazo en modo think no es fiable.
- La divergencia KL solo se midio frente al checkpoint de entrada de cada ronda; la divergencia acumulada R2-T24 frente al Qwen4 original no se midio.
- La evaluacion de precision se basa en 400 prompts con estrategia voraz y limite de 768 tokens, y compara formatos e motores distintos (Transformers para BF16, llama.cpp para GGUF); las diferencias pueden no generalizarse.
- El unico idioma declarado es ingles y chino; el comportamiento en otros idiomas no esta documentado.
- La longitud exacta de contexto no esta publicada, aunque hay etiqueta long-context.
- Requiere una compilacion de llama.cpp compatible con Qwen4; con versiones antiguas no puede cargar los pesos MTP.
- El repo pesa 415,4 GB y cada variante son dos ficheros inseparables; descargar solo un shard deja el modelo inoperativo.
- Vision: requiere el proyector visual BF16 desde un repositorio aparte; sin el no hay entrada de imagen.
- Aplicabilidad legal: si bien la licencia es Apache 2.0, el modelo derivado del Qwen4 tiene condiciones de uso del modelo original que deben comprobarse antes de uso comercial.

## Enlaces

- Repositorio GGUF: https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24-GGUF
- Checkpoint base (safetensors BF16): https://huggingface.co/anomaly256/Qwen4-35B-A3B-abliterated-R2T24
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3260a77d6f04ad2a5b227b1915b6a1d148140fad
- Conversion usada de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/71cc0a444e7dd81c600c660a3a863158bc7e2ddf
- Herramienta Lucid 0.1.7: https://pypi.org/project/lucid-toolkit/0.1.7/
