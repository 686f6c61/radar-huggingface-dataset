# firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine

## Resumen

Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine es un checkpoint cuantizado del modelo Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR, publicado por el usuario firelzrd en Hugging Face. Se trata de una variante MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, derivada del modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud, sobre la que se ha aplicado un LoRA denominado Ungarbled-v2 (de Cold-Serve Labs) para reducir caracteres erroneos en idiomas distintos del ingles, y una ablacion de cabezas de atencion (RR, Repetition-Reduced) que desactiva las cabezas 9 y 12 de la ultima capa para mitigar bucles de repeticion durante el razonamiento.

El checkpoint esta disenado especificamente para el motor de inferencia QEngine (MIT, solo CUDA, version 1.7.3 o superior) y sigue el formato A-KF: los expertos enrutados se cuantizan a 4 bits sobre una rejilla no uniforme de 16 niveles ("kf"), mientras que la atencion, los expertos compartidos y `lm_head` se almacenan en BF16 (QEngine los redondea a INT8 al cargar). Incluye tambien la cabeza MTP y la tabla de n-gramas para decodificacion especulativa. Su relevancia radica en que ofrece una via de despliegue de un MoE de 35B en configuraciones de doble GPU consumer (probado en 2 x RTX 3090 con TP2 y DFlash2), con una perdida de calidad medida frente al BF16 de KL 0.0192 y una coincidencia top-1 del 95,3%.

El modelo se publica bajo licencia Apache-2.0, aunque el NOTICE del modelo base Unbound de nokeep exige atribucion ("Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai) a cualquiera que lo ofrezca como servicio alojado, API o parte de un producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), sin capas en bucle |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de despliegue con `--max-ctx 262144`) |
| Tipos de cuantizacion | Expertos enrutados en 4 bits (rejilla kf de 16 niveles, GPTQ, grupo 128, escala fp16); atencion, expertos compartidos y `lm_head` en BF16 (redondeados a INT8 por QEngine al cargar); etiqueta adicional "8-bit" |
| Idiomas soportados | No disponible (la model card menciona calibracion con datos en ingles y japones, pero no declara la lista oficial de idiomas) |
| Licencia | Apache-2.0 (con obligacion de atribucion a nokeep si se ofrece como servicio) |
| Formato de pesos | safetensors (layout A-KF de QEngine) |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE de tipo transformer con 35.000 millones de parametros totales y 3.000 millones activos por token. No es una arquitectura de capas en bucle (looped-layer). Sobre el modelo base Qwen4-35B-A3B se aplico el LoRA Ungarbled-v2 de Cold-Serve Labs, fusionado en todos los modulos BF16, incluidos los expertos compartidos, con el objetivo de reducir caracteres de alfabeto incorrecto en salidas en idiomas distintos del ingles. Ademas, se aplico la modificacion RR (Repetition-Reduced): las cabezas de atencion 9 y 12 de la ultima capa se desactivan poniendo a cero sus columnas de entrada en `o_proj`, lo que busca reducir bucles de repeticion durante el modo de razonamiento.

La cuantizacion de los expertos se realizo capa por capa con GPTQ (grupo de 128, damping 0.01, sin act-order, escala = absmax/8 multiplicada por el mejor de seis factores, nivel mas cercano en la rejilla kf de 16 niveles leida del checkpoint A-KF publicado por bpx03). Las activaciones se propagaron a traves de las capas ya cuantizadas y los pesos densos se redondearon a INT8 como hace QEngine. La calibracion uso 128 fragmentos de 2048 tokens de fuentes publicas con la siguiente composicion por caracteres: codigo de la biblioteca estandar de Python (35%), `glaiveai/glaive-function-calling-v2` (20%), `wikimedia/wikipedia` 20231101.en (13%), `wikimedia/wikipedia` 20231101.ja (12%), `openai/gsm8k` train (10%) y `kunishou/databricks-dolly-15k-ja` (10%). El checkpoint se basa en Unbound v1.4 (commit `51d1db6`); los archivos anteriores, construidos sobre una release previa de Unbound, estan en la revision `7c0e278`.

## Capacidades

- Generacion de texto conversacional y de tipo instruccion (pipeline `text-generation`).
- Razonamiento con modo de pensamiento (la model card menciona "thinking-loops" y etiquetas think).
- Soporte de function calling / tool calling, evidenciado por la inclusion de `glaiveai/glaive-function-calling-v2` en el conjunto de calibracion.
- Capacidades multilingues (etiqueta `multilingual`; el LoRA Ungarbled-v2 reduce caracteres erroneos en idiomas distintos del ingles).
- Razonamiento matematico (se incluye `openai/gsm8k` en la calibracion).
- Decodificacion especulativa mediante la cabeza MTP incluida en el checkpoint y la tabla de n-gramas (`ngram_int8.safetensors`), compatible con el modelo borrador opcional DFlash2.
- Capacidad de vision: el ejemplo de despliegue pasa `--vision 0`, lo que indica que el motor soporta un modo de vision pero se desactiva en esta configuracion; no se detalla si el checkpoint conserva pesos de vision.
- Ejecucion en modo servidor con QEngine (TP2, DFlash2, `FLASH_PAR=pp_prefill`).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 262.144 tokens, y su modo de razonamiento permite resolver consultas complejas; la modificacion RR reduce el riesgo de bucles de repeticion en respuestas largas.
- Generacion de codigo en produccion: el soporte de tool calling y el entrenamiento de calibracion con codigo Python lo hacen adecuado para integrarse en pipelines de CI/CD que invocan herramientas externas (linters, ejecutores de tests) mediante function calling.
- Asistentes de razonamiento matematico: la inclusion de GSM8K en la calibracion y el modo de pensamiento permiten resolver problemas aritmeticos paso a paso, con la cabeza MTP y la tabla de n-gramas acelerando la generacion.
- Despliegue de un MoE de 35B en hardware consumer: al cuantizar los expertos a 4 bits, el modelo cabe en configuraciones de 2 x RTX 3090 con QEngine (TP2), lo que permite servir un modelo de gran tamano en infraestructura de gama alta consumer.
- Servicio multilingue con salida limpia: el LoRA Ungarbled-v2 reduce caracteres de alfabeto incorrecto en idiomas distintos del ingles, util para aplicaciones de traduccion o generacion en japones y otras lenguas.
- Agentes multi-paso con decodificacion especulativa: la combinacion de MTP, tabla de n-gramas y el borrador opcional DFlash2 acelera la generacion en flujos de agente con muchas llamadas a herramientas.
- Evaluacion de tecnicas de cuantizacion y ablacion de cabezas: el checkpoint documenta KL 0.0192 y coincidencia top-1 del 95,3% frente al BF16, lo que lo convierte en un caso de estudio reproducible para investigacion sobre cuantizacion GPTQ en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion frente al modelo BF16 (Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR), medidas sobre 16 fragmentos retenidos de 2048 tokens:

| Metrica | Valor |
|---|---|
| KL de siguiente token | 0.0192 |
| Coincidencia top-1 | 95,3% |
| NLL de los tokens verdaderos (BF16) | 1.4688 |
| NLL de los tokens verdaderos (cuantizado) | 1.4723 |

El autor advierte que estas cifras no son comparables con las de la model card del checkpoint A-KF, que usan otro texto y procedimiento. El efecto de la ablacion de cabezas (RR), la velocidad y la precision en tareas no se midieron en este checkpoint.

## Requisitos de hardware

- VRAM estimada: el autor probo el checkpoint en 2 x RTX 3090 (24 GB cada una, 48 GB en total) con QEngine en TP2 y DFlash2. El tamano del repositorio es de 66,4 GB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada o un esquema de descarga parcial.
- GPU recomendadas: el motor QEngine es solo CUDA; el autor lo probo en 2 x RTX 3090. No se documentan pruebas en A100, H100 ni otras GPU.
- GPU consumer: si cabe en 2 x RTX 3090 segun el autor; no se indica si cabe en una sola GPU consumer.
- Opciones de despliegue: QEngine (version 1.7.3 o superior; probado con 2.1.0 mediante la imagen `ghcr.io/bpx03/qengine:2.1.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que la velocidad no se midio en este checkpoint; la decodificacion especulativa con DFlash2 es opcional y acelera la generacion.
- Configuracion de ejemplo: `--max-ctx 262144 --replicas 0 --vision 0`, `FLASH_PAR=pp_prefill`, `FLASH_DFLASH=1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine (este) | 35B totales / 3B activos | 262.144 tokens | Expertos 4-bit GPTQ (rejilla kf), resto BF16/INT8 | Apache-2.0 (con atribucion a nokeep) | Hugging Face, 119 descargas, 2 likes |
| firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR | 35B totales / 3B activos | No disponible en la informacion | BF16 (modelo de referencia) | Apache-2.0 | Hugging Face (modelo base de este checkpoint) |
| bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine | 35B totales / 3B activos | No disponible en la informacion | Expertos 4-bit kf, densos INT8 | No disponible en la informacion | Hugging Face (checkpoint A-KF de referencia de layout) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible en la informacion | BF16 | Apache-2.0 | Hugging Face (modelo base original de Alibaba Cloud) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental: el autor indica explicitamente que el efecto de la ablacion de cabezas (RR), la velocidad y la precision en tareas no se midieron en este checkpoint.
- La cuantizacion introduce perdida de calidad: KL 0.0192 y coincidencia top-1 del 95,3% frente al BF16; el NLL aumenta de 1.4688 a 1.4723.
- `expert_prior.bin` es una copia del checkpoint A-KF y no se volvio a medir para este modelo; solo afecta a los modos de ahorro de memoria.
- Dependencia de un motor concreto: el checkpoint esta disenado para QEngine (solo CUDA, version 1.7.3 o superior); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- El modelo borrador DFlash2 no esta incluido y debe descargarse por separado (opcional, Apache-2.0).
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo derivado de Qwen4-35B-A3B, hereda los sesgos del modelo base, pero no se detallan.
- Restriccion de licencia: aunque la licencia es Apache-2.0, el NOTICE de nokeep exige que cualquiera que ofrezca este modelo o un derivado como servicio alojado, API o parte de un producto incluya la atribucion "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai.
- La lista oficial de idiomas soportados no esta disponible; la calibracion cubre principalmente ingles y japones.
- El modo de vision se desactiva en el ejemplo de despliegue (`--vision 0`); no se detalla si el checkpoint conserva pesos de vision.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del mismo; el tamano del repositorio (66,4 GB) es la referencia disponible.

## Enlaces

- Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine
- Modelo base: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Revision anterior: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR-QEngine/tree/7c0e2784f43f956fdfc6b847e41db34f4ef626bc
- Checkpoint A-KF de referencia: https://huggingface.co/bpx03/Qwen4-35B-A3B-KF4-DenseINT8-QEngine
- Motor QEngine: https://github.com/bpx03/QEngine
- Modelo borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- nokeep: https://nokeep.ai
- Discusion de la ablacion de cabezas: discussion #130 en https://huggingface.co/Qwen/Qwen4-35B-A3B
