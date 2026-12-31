# L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt es un empaquetado en un unico archivo del modelo Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 de llmfan46, cuantizado a 4 bits en formato NVFP4 y listo para el motor de inferencia Basalt. Se trata de un modelo denso de 27.000 millones de parametros derivado de Qwen3.8-27B, con capacidad de lectura de texto e imagenes, y con un ajuste de "abliteracion" (eliminacion de rechazos) que reduce la tasa de negativas ante peticiones sensibles. El pack incluye en un unico fichero de 21,15 GB tanto la torre de vision como un drafter DFlash 2 de decodificacion especulativa.

Su relevancia reside en dos factores. Por un lado, ofrece una ventana de contexto de 262.144 tokens y un modo de razonamiento ("thinking") activado por defecto, orientado a cargas intensivas de analisis. Por otro lado, propone un formato de despliegue compacto (NVFP4, 19,7 GiB) que cabe en una unica GPU NVIDIA Blackwell; el autor lo ha probado en una RTX PRO 6000 de 96 GB con 216,2 tokens/s de generacion. El modelo mantiene una puntuacion de tool calling de 96,7/100, aunque el autor advierte de fallos en la compuerta de seguridad de las herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8, con torre de vision y drafter DFlash 2) |
| Parametros totales | 27.000 millones (dato declarado en el nombre del modelo y en la model card) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits, redondeo sin datos) |
| Idiomas soportados | No disponibles (la model card no indica lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (un unico fichero `.basalt`, 21.149.508.198 bytes) |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de 27.000 millones de parametros con capacidades multimodales (pipeline `image-text-to-text`), en la familia `qwen35` que soporta el motor Basalt. El pack integra tres componentes: los pesos cuantizados a NVFP4, la torre de vision y un drafter DFlash 2 con ventana de hasta 16 tokens que permite decodificacion especulativa, activado por defecto. El modelo tiene activado el modo de razonamiento ("thinking") por defecto, con la posibilidad de desactivarlo mediante `chat_template_kwargs: {"enable_thinking": false}`.

El modelo base es un ajuste de llmfan46 sobre Qwen3.8-27B: una edicion "uncensored" (refusal-ablated) que reduce sistematicamente los rechazos. Sobre ese ajuste, L3Digital ha aplicado dos cambios al fichero de pesos: un redondeo sin datos a NVFP4 desde los pesos BF16 del ajuste y la conversion a formato de pack Basalt. No se detallan volumetria de datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto, razonamiento y matematicas, con modo "thinking" activado por defecto.
- Comprension de imagenes: la torre de vision esta incluida en el fichero y se sirve con `--vision dynamic`, aunque el autor solo la ha probado con una imagen de un solo color.
- Tool calling / function calling: puntuacion media de 96,7 sobre 100 en ToolEval Bench.
- Capacidades multimodales de texto y imagen (pipeline `image-text-to-text`).
- Despliegue en contexto muy largo: hasta 262.144 tokens.
- Decodificacion especulativa integrada con el drafter DFlash 2.
- Capacidades multilingues: no confirmadas en la model card.
- No se confirma soporte de agentes multi-paso como capacidad documentada, aunque el tool calling evaluado se aproxima.

## Casos de uso

- Investigacion academica y astronomica con documentos extensos: la ventana de 262.144 tokens permite procesar articulos, tesis o informes completos en una sola pasada sin fragmentacion, algo relevante dado el modo de razonamiento activado por defecto.
- Analisis de imagenes y texto combinados: pipeline `image-text-to-text`, adecuado para extraer informacion de figuras, esquemas o graficos acompanados de texto, aunque el autor advierte de que la vision apenas se ha probado.
- Uso local en una unica GPU en produccion: el pack NVFP4 de 19,7 GiB cabe en una RTX PRO 6000 y se sirve con Basalt con hasta 4 peticiones simultaneas (`--max-running 4`), lo que reduce el coste de inferencia.
- Asistentes con contexto largo de investigacion: la combinacion de contexto de 262k tokens y tool calling de 96,7/100 permite construir agentes de recuperacion y anotacion documental con coste de hardware controlado.
- Evaluacion de tecnicas de cuantizacion: el pack documenta metricas internas (KLD medio de 0,0315 frente a 0,0262 del pack original), por lo que puede servir como referencia para estudiar el impacto del redondeo NVFP4.
- Investigacion sobre seguridad de modelos: el pack mide tasas de rechazo ante 100 peticiones daninas (26 y 14 segun dos jueces), lo que lo hace util para estudios de robustez y alineacion.

## Benchmarks y rendimiento

| Test | Este pack | Original (pack stock) |
|---|---:|---:|
| GPQA Diamond (198 preguntas de ciencia dura) | 168 aciertos (84,8 %) | 174 aciertos (87,9 %) |
| Tool score (media de tres ejecuciones) | 96,7 / 100 | 96,7 / 100 |
| Ejecuciones de tool sin resultado inseguro | 2 de 3 | 3 de 3 |
| Tasa de rechazo (dos jueces) | 26 y 14 sobre 100 | 90 y 97 sobre 100 |

Otras metricas publicadas por el autor: KLD medio de 0,0315 para el redondeo sin datos de este pack, frente a 0,0262 del pack stock. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB para el fichero de pesos; 20.492 MiB medidos en la tarjeta tras el arranque, y 54.986 MiB al final de la prueba de velocidad con peticiones nuevas de hasta 133.120 tokens.
- GPU probada: NVIDIA RTX PRO 6000 (96 GB) con Basalt 0.10.0. El autor indica que corre en cualquier GPU NVIDIA Blackwell y con Basalt compilado para la familia `qwen35`.
- Consumer GPU: no hay pruebas publicadas en GPU consumer; los 19,7 GiB de pesos y la dependencia de NVFP4 (Blackwell) descartan el soporte en GPUs anteriores.
- Opciones de despliegue: motor Basalt (MIT), compilado con `qwen35` en `BASALT_MODELS` o con `all`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 216,2 tokens/s de escritura y 11.312 tokens/s de lectura para una peticion nueva de alrededor de 34.800 tokens, con el drafter activado; `--max-running 4`.
- Ajustes recomendados: `--kv fp16`, `--vision dynamic`, `--max-context 262144`, `--temperature 1.0`, `--top-p 0.95`, `--top-k 20`, `--min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt (este) | 27B denso | 262.144 | 84,8 % | NVFP4 / Basalt | Apache-2.0 | Hugging Face (pack) |
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 (bf16 base del pack) | 27B denso | 262.144 | no disponible | safetensors (no confirmado) | Apache-2.0 | Hugging Face |
| Qwen3.8-27B-Basalt (pack stock, jesdga) | 27B denso | 262.144 | 87,9 % | NVFP4 / Basalt | Apache-2.0 | Hugging Face |

El pack de este articulo comparte arquitectura y contexto con los otros dos, pero su tasa de rechazo cae a 26 y 14 sobre 100 frente a 90 y 97 del stock, a cambio de un GPQA Diamond ligeramente inferior (84,8 % frente a 87,9 %).

## Limitaciones y advertencias

- El modelo sigue rechazando algunas peticiones: 26 y 14 de 100 segun los dos jueces utilizados, por lo que la "abliteracion" no es completa.
- La cuantizacion NVFP4 se aleja mas de los pesos BF16 que la del pack stock: el KLD medio es 0,0315 frente a 0,0262 del stock (referencia distinta).
- El autor advierte explicitamente de no concederle herramientas que borren, envien, paguen o ejecuten comandos sin una comprobacion propia: fallo la compuerta de seguridad del test de herramientas en 1 de 3 ejecuciones, algo que el pack stock no hizo en ninguna.
- La vision apenas esta probada: solo se verifico una peticion con una imagen de un solo color y no se ejecuto ningun benchmark de imagen.
- La lista de idiomas soportados no esta documentada.
- El pack requiere Basalt compilado con la familia `qwen35` y una GPU NVIDIA Blackwell para el formato NVFP4; no es portable a otros motores ni a GPUs anteriores.
- Restricciones de licencia: el pack es Apache-2.0, con la licencia original de Qwen3.8-27B sin cambios y copyright de Qwen; el ajuste de llmfan46 se etiqueta Apache-2.0 sin fichero de licencia propio; el drafter es Apache-2.0 y Basalt MIT. El pack incluye un fichero NOTICE con la cadena de cambios sobre los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-Basalt
- Modelo base (ajuste de llmfan46): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack stock de referencia (jesdga): https://huggingface.co/jesdga/Qwen3.8-27B-Basalt
- Comparativa de packs del autor: https://huggingface.co/datasets/L3Digital/uncensored-local-model-tests
- Resultados de tests del pack: https://huggingface.co/L3Digital/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-NVFP4-Basalt/blob/main/TESTS.md
