# kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora

## Resumen

Loyal-Puli-1.5-30B-abliteration-lora es un adaptador LoRA de rango 2 (15,5 MB) desarrollado por el usuario kelsey1337 que convierte el modelo base LoyalAI/Loyal-Puli-1.5-30B en una version "uncensored" mediante tecnicas de abliteration. El modelo base es, a su vez, una construccion ternaria (pesos en -1/0/+1) de Meta Muse Glimmer 1.5 30B realizada por Loyal AI, con 27,85B de parametros almacenados en 6,9 GB.

La relevancia de esta publicacion radica en que permite eliminar el comportamiento de rechazo del modelo sin necesidad de descomprimir los pesos ternarios a 16 bits ni de generar un GGUF de gran tamano: el LoRA se aplica directamente sobre los pesos empaquetados, tanto en MLX como en llama.cpp mediante parches especificos. Incluye runners parcheados, scripts de instalacion automatica y correcciones para decodificacion especulativa DFlash2.

El repositorio ocupa 7,0 GB e incluye, ademas del LoRA, ficheros de soporte (parches, scripts) para ejecutar el modelo en Apple Silicon con MLX o en llama.cpp con el formato TQ1_G.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Meta Muse Glimmer 1.5 30B, con pesos ternarios (-1/0/+1) empaquetados |
| Parametros totales | 27,85B (segun la model card; el recuento del Hub figura como no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los ejemplos de ejecucion usan `-c 4096`) |
| Tipos de cuantizacion | Ternaria empaquetada TQ1_G (GGUF); formato MLX sobre pesos empaquetados |
| Idiomas soportados | no disponibles |
| Licencia | no-anthropic-license-v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | MLX (pesos empaquetados ternarios) y GGUF TQ1_G; LoRA en GGUF (15,5 MB) |

## Arquitectura y entrenamiento

El modelo base es una version ternaria de Meta Muse Glimmer 1.5 30B: 27,85B de parametros cuyos pesos se almacenan como -1, 0 o +1, ocupando 6,9 GB. Sobre esa base, kelsey1337 ha generado un adaptador de abliteration de rango 2 con 104 pares de tensores distribuidos en las 52 capas, afectando a `attn_output` y `ffn_down`. El adaptador pesa 15,5 MB y su objetivo es eliminar la conducta de rechazo del modelo.

Una particularidad tecnica importante es que el LoRA se calculo contra los pesos originales no rotados de Muse Glimmer, por lo que debe aplicarse en la base primal sobre la salida final. En llama.cpp, el parche `llama.cpp-puli-tq1g-lora.patch` corrige la colocacion del LoRA, que de otro modo se aplicaria sobre la entrada rotada. Adicionalmente, el parche `llama.cpp-puli-tq1g-dflash.patch` corrige la decodificacion especulativa DFlash2 con TQ1_G (sin el, los tokens aceptados eran 0/609 con LoRA y 0/245 sin LoRA). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, "low") en `chat_template_kwargs`.
- Soporte de tool calling / function calling (segun los tags del repositorio).
- Capacidades de razonamiento y multi-step reasoning (tags "reasoning" y "tool-use").
- Comportamiento "uncensored" / "abliterated": se ha eliminado el comportamiento de rechazo del modelo base.
- Decodificacion especulativa DFlash2 con el draft de Muse Glimmer 1.5 (opcional, desactivada por defecto en llama.cpp).
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Experimentacion en investigacion sobre alineacion y abliteration: el LoRA permite estudiar el efecto de eliminar el comportamiento de rechazo sobre un modelo ternario sin tener que reconstruir pesos completos, gracias a su tamano de 15,5 MB y a su aplicacion directa sobre los pesos empaquetados.
- Despliegue en Apple Silicon con MLX: el runner `puli_mlx_lora.py` permite ejecutar el modelo en un M3 Max con comandos sencillos, lo que resulta adecuado para entornos de desarrollo locales sin GPU dedicada.
- Servidor local en llama.cpp: los scripts `setup_llama_cpp.sh` y `run_llama_server.sh` levantan un `llama-server` en el puerto 8087 con endpoint compatible con `/v1/chat/completions`, util para prototipos de agentes y tool calling.
- Aceleracion de inferencia mediante decodificacion especulativa: con el draft DFlash2 y el parche correspondiente se obtienen mejoras de velocidad en prompts adecuados (10,66 a 11,65 tok/s en el prompt de prueba), lo que sirve para evaluar tecnicas de drafting en modelos ternarios.
- Evaluacion de cuantizacion extrema: el formato TQ1_G (7,6 GB para 27,85B parametros) es un caso de estudio para medir la degradacion de calidad en pesos ternarios frente a cuantizaciones convencionales de 4 u 8 bits.
- Integracion en pipelines con LoRA intercambiables: al estar el adaptador separado del modelo base, se pueden aplicar o retirar variantes (por ejemplo, con y sin abliteration) sobre los mismos pesos empaquetados sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El unico dato de rendimiento proporcionado es la velocidad de decodificacion especulativa en un M3 Max con Metal y contexto de 4096 tokens, en ejecuciones greedy emparejadas:

| Test | Sin draft | DFlash2, umbral 0.5 | Aceptados / propuestos |
|---|---:|---:|---:|
| Prompt original de chat (numeros cuadrados) | 10,66 tok/s | 11,65 tok/s | 68/85 |
| Cuatro completaciones cortas, agrupadas | 10,37 tok/s | 10,45 tok/s | 86/118 |

En prosa libre, la velocidad con draft bajo de 10,52 a 6,23 tok/s, por lo que la decodificacion especulativa no siempre aporta ganancias.

## Requisitos de hardware

- El modelo base ternario ocupa 6,9 GB y el GGUF TQ1_G, 7,6 GB; el LoRA anade 15,5 MB.
- Probado en Apple Silicon (M3 Max) con MLX y con Metal en llama.cpp.
- La decodificacion especulativa opcional requiere el draft DFlash2 de Muse Glimmer 1.5 (1,88 GB, INT4-Q4_K).
- No se indica si cabe en GPU consumer (RTX 4090, etc.); dado el tamano del fichero GGUF (7,6 GB) seria teoricamente posible en tarjetas con al menos 8-10 GB de VRAM, pero no hay datos que lo confirmen.
- Opciones de despliegue: MLX (`puli_mlx_lora.py`) y llama.cpp en la version `b13449` (commit `0e66caddc718cfabf35b7c04c4097a8cfa26eb4e`) con los parches de Loyal y de kelsey1337, que construyen `llama-server`.
- Throughput en M3 Max: aproximadamente 10,4-11,65 tok/s segun el prompt y el uso de drafting.
- El runner MLX no implementa decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora (este) | 27,85B (ternarios, empaquetados) | no disponible | no-anthropic-license-v1.0 | MLX / GGUF TQ1_G + LoRA GGUF | Version abliterated mediante LoRA de rango 2 |
| LoyalAI/Loyal-Puli-1.5-30B | 27,85B (ternarios) | no disponible | no disponible | no disponible | Modelo base sin abliteration |
| Meta Muse Glimmer 1.5 30B | no disponible | no disponible | no disponible | GGUF (entre otros) | Modelo original de Meta; se distribuye un draft DFlash2 INT4-Q4_K de 1,88 GB para decodificacion especulativa |

## Limitaciones y advertencias

- La abliteration elimina la conducta de rechazo del modelo, por lo que puede producir contenido inadecuado; requiere supervisacion en entornos de produccion.
- La licencia "no-anthropic-license-v1.0" (NAL) impone restricciones especificas; conviene revisar el fichero LICENSE-NAL antes de cualquier uso comercial.
- El LoRA debe aplicarse en la base primal sobre la salida final; usar un llama.cpp sin el parche `llama.cpp-puli-tq1g-lora.patch` daria resultados incorrectos.
- La decodificacion especulativa DFlash2 esta desactivada por defecto y puede degradar el rendimiento en prosa libre (de 10,52 a 6,23 tok/s en las pruebas citadas).
- El modelo solo se ha probado en MLX sobre M3 Max; no hay datos de rendimiento en GPU NVIDIA u otros entornos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion mas alla de lo que implican los modelos de 30B de proposito general.
- El recuento de parametros del Hub figura como no verificado.
- El contexto de entrenamiento y la longitud maxima de contexto no estan documentados; los ejemplos usan 4096 tokens.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- GGUF del modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Draft DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Licencia NAL: https://huggingface.co/kelsey1337/Loyal-Puli-1.5-30B-abliteration-lora/blob/main/LICENSE-NAL.txt
- llama.cpp: https://github.com/ggml-org/llama.cpp
