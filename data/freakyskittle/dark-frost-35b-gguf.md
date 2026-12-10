# freakyskittle/Dark-Frost-35B-GGUF

## Resumen

Dark-Frost-35B-GGUF es una colección de cuantizaciones GGUF del modelo Blackfrost-AI/Dark-Frost-35B, un fine-tune experimental del modelo Qwen4-35B-A3B orientado a ciberseguridad y con un sesgo declarado hacia un menor rechazo de peticiones (lower-refusal). El autor de las cuantizaciones es el usuario de Hugging Face freakyskittle, mientras que el modelo base procede de Blackfrost-AI. El problema que aborda es el de facilitar el despliegue local de un modelo MoE de gran tamaño mediante formatos GGUF optimizados para llama.cpp.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, derivado de la arquitectura Qwen4 e identificado en GGUF como `qwen4exp`. Incorpora innovaciones técnicas como hyper-connections, atención dispersa QSA, una tabla PLE de n-gramas, una cabeza MTP (multi-token prediction) y capacidad de visión. El fine-tune solo modifica el puente de gating PLE de la capa 1; el resto de componentes son idénticos al modelo original.

La relevancia de esta ficha radica en que permite ejecutar en hardware de consumo un modelo de 35B con solo 3B de parámetros activos, aunque con la advertencia explícita de que el modelo fuente está etiquetado como 100 % experimental y de que las cuantizaciones solo han superado una prueba básica de humo, no una evaluación de calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp) con hyper-connections, QSA sparse attention, PLE n-gram table y MTP head |
| Parámetros totales | 56.376.690.560 (según safetensors del modelo base; la model card indica 35B totales) |
| Parámetros activos | 3B (MoE, según la model card) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso emplea `-c 32768` |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos derivada de Qwen4-35B-A3B, con 35.000 millones de parámetros totales y 3.000 millones activos por token. Según la model card, el fine-tune solo ajusta el puente de gating PLE de la capa 1; los expertos, la cabeza MTP, la visión y la tabla PLE de n-gramas son byte-idénticos al modelo upstream. La arquitectura GGUF se etiqueta como `qwen4exp`, la misma que emplean `unsloth/Qwen4-35B-A3B-GGUF` y `freakyskittle/Cyber-Frost-35B-GGUF`, por lo que cualquier build de llama.cpp compatible con esos modelos ejecuta estos ficheros.

Las cuantizaciones se generan a partir del fichero Q8_0 con `--allow-requantize`, no directamente desde BF16, y se verifica el SHA256 contra el `SHA256SUMS` del modelo fuente. Las cuantizaciones IQ emplean la imatrix de unsloth calculada sobre el modelo base `Qwen4-35B-A3B`, no sobre este fine-tune. La tabla PLE (`per_layer_token_embd`, unos 20.500 millones de parámetros con filas de 128) no admite K-quants y se almacena como Q8_0, Q5_1 o IQ4_NL según la cuantización. En IQ2_M, los bloques `output_hc_down/up` y el bloque MTP (`blk.40.*`) se guardan en Q4_K porque la imatrix no contiene datos para ellos. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset del fine-tune.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja compatible con Qwen.
- Razonamiento con esfuerzo configurable mediante `chat_template_kwargs` (`reasoning_effort`: off, low, medium, high, xhigh).
- Capacidad de visión mediante el fichero `mmproj` (pipeline image-text-to-text), aunque el propio autor indica que el fichero de visión no está probado.
- Predicción multi-token (MTP head incluida en el fichero principal como `blk.40.nextn.*`), ignorada por builds sin soporte qwen4exp MTP.
- Enfoque declarado hacia ciberseguridad y menor rechazo de peticiones (lower-refusal), heredado del modelo base.
- Compatibilidad con borradores de decodificación especulativa DFlash2 de Cyber-Frost-35B (no probado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un modelo MoE de 35B en hardware de consumo: gracias a las cuantizaciones desde IQ2_M (23,8 GB) hasta Q8_0 (60 GB), se puede ejecutar en equipos con VRAM limitada manteniendo los expertos y la tabla PLE en CPU mediante `-ot "per_layer_token_embd=CPU,exps=CPU"`.
- Investigación en ciberseguridad ofensiva y defensiva: el modelo está orientado a este dominio y presenta un sesgo de menor rechazo, útil para analizar código malicioso, redactar reglas de detección o estudiar técnicas de ataque en entornos controlados.
- Evaluación de fine-tunes experimentales: sirve como banco de pruebas para estudiar el efecto de modificar únicamente el puente de gating PLE sobre el comportamiento del modelo base.
- Generación de código en local: la prueba de humo valida la generación de scripts Python correctos (por ejemplo, `is_prime`), por lo que puede emplearse en tareas de programación con llama-server.
- Prototipado de asistentes conversacionales con contexto de 32.768 tokens: el ejemplo de la model card configura `-c 32768`, adecuado para conversaciones largas y documentos extensos.
- Experimentación con decodificación especulativa: permite combinar el modelo con borradores DFlash2 de Cyber-Frost-35B para acelerar la inferencia, aunque esta combinación no está probada.
- Investigación sobre razonamiento con esfuerzo variable: el parámetro `reasoning_effort` permite comparar calidad y coste computacional entre niveles off y xhigh.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los números de benchmark del modelo fuente corresponden a los pesos BF16 sobre vLLM y no son trasladables a estas cuantizaciones. La única validación realizada es una prueba de humo (generación de un script `is_prime` correcto a temperatura 0) sobre llama-server con Vulkan en una Radeon 680M.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ2_M 23,8 GB, Q3_K_M 28,9 GB, IQ4_XS 31,0 GB, Q4_K_M 33,5 GB, Q5_K_M 41,0 GB, Q6_K 51,3 GB, Q8_0 60,0 GB. El fichero de visión mmproj F16 añade 0,9 GB.
- GPU recomendadas: no disponible de forma explícita; la prueba de humo se realizó en una Radeon 680M integrada con Vulkan, lo que indica que el modelo puede ejecutarse en hardware modesto descargando expertos y tabla PLE a CPU.
- Cabe en GPU de consumo: sí, en configuraciones con suficiente RAM de sistema y descargando `per_layer_token_embd` y `exps` a CPU; las cuantizaciones IQ2_M y Q3_K_M son las más viables para equipos con 24 GB de VRAM o menos.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de Vulkan; los builds deben soportar la arquitectura `qwen4exp`. No se mencionan vLLM, Ollama ni TGI para estos ficheros GGUF.
- Latencia y throughput: no disponible. El autor recomienda mantener `per_layer_token_embd` en CPU porque es grande y solo se leen unas pocas filas por token.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Frost-35B-GGUF | 35B / 3B (MoE) | No disponible (ejemplo con 32.768) | Apache-2.0 | GGUF | Fine-tune experimental de ciberseguridad, lower-refusal |
| Qwen4-35B-A3B (unsloth GGUF) | 35B / 3B (MoE) | No disponible | No disponible | GGUF | Modelo base upstream, misma arquitectura `qwen4exp` |
| Cyber-Frost-35B-GGUF | 35B / 3B (MoE) | No disponible | No disponible | GGUF | Hermano con mayor rechazo, misma arquitectura; incluye borradores DFlash2 |

## Limitaciones y advertencias

- El modelo fuente está etiquetado como 100 % experimental por sus autores; no debe considerarse un modelo de calidad validada.
- Las cuantizaciones solo han superado una prueba de humo básica; no se ha realizado una evaluación de calidad sobre ellas.
- El fichero de visión (mmproj) no está probado.
- La imatrix usada en las cuantizaciones IQ proviene del modelo base, no de este fine-tune, lo que puede degradar ligeramente la calidad en las cuantizaciones más agresivas.
- El sesgo lower-refusal implica un mayor riesgo de generar contenido dañino o inseguro; requiere supervisión y filtros adicionales en producción.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a los modelos de lenguaje.
- Idiomas soportados: no disponible; la tokenización usa el vocabulario BPE `qwen35`, pero no se documenta cobertura multilingüe.
- Compatibilidad limitada: requiere builds de llama.cpp con soporte de la arquitectura `qwen4exp` y, para MTP, soporte específico; los builds sin él ignoran la cabeza MTP.
- La combinación con borradores DFlash2 de Cyber-Frost-35B no está probada.
- Licencia Apache-2.0 permite uso comercial, pero el carácter experimental y el sesgo de rechazo reducido desaconsejan su uso directo en producción sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/freakyskittle/Dark-Frost-35B-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Cuantizaciones GGUF del modelo base Qwen4: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cuantizaciones del modelo hermano: https://huggingface.co/freakyskittle/Cyber-Frost-35B-GGUF
- Plantilla de tokenizer compatible: https://huggingface.co/Qwen4-35B-A3B/tokenizer-compat
