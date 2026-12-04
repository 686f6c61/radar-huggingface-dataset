# moconnor/gemma4-31b-qb2-regen

## Resumen

`moconnor/gemma4-31b-qb2-regen` es un paquete de despliegue (bundle) para el modelo multimodal `google/gemma-4-31B-it` de Google, empaquetado como motor de inferencia bare-metal en C++20 para hardware Tenstorrent Blackhole QuietBox 2. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada del Gemma 4 31B IT con pesos cuantizados en formato Block Floating-Point (BFP) nativo del hardware Tensix y un motor de inferencia propio (`gemma4-tt`) que incluye firmware BRISC/TRISC/ERISC1 embebido. Lo publica el usuario `moconnor` bajo licencia Apache 2.0.

El paquete resuelve el problema de ejecutar un modelo de 31.000 millones de parametros con vision y tool calling en aceleradores Tenstorrent sin depender de Python, PyTorch, TT-Metal, Docker ni JIT, eliminando el warmup y los resets entre overlays. Incorpora decodificacion especulativa mediante un asistente MTP de 4 capas, cache KV paginada en L1 con CoW y prefijo hasta 262K tokens, y una torre de vision de 480 nucleos. El repositorio pesa solo 0,3 GB porque los pesos (~27 GB) se descargan por separado desde `moconnor/Gemma-4-31B-IT-QB2-ttq`.

Es relevante para desarrolladores que trabajan con hardware Tenstorrent y necesitan servir un modelo multimodal de gran tamano con throughput medido y latencias de prefill competitivas frente a soluciones GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con atencion deslizante y global; motor de inferencia bare-metal C++20 (`gemma4-tt`) |
| Parametros totales | 31B (modelo base `google/gemma-4-31B-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (cache KV paginada con CoW de prefijo) |
| Tipos de cuantizacion | BFP4_b (4,50 bits/peso) y BFP8_b (8,50 bits/peso), RTN de una sola pasada desde BF16; cache KV en BFP8; acumulacion FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ttq` (formato propietario Tenstorrent); el bundle incluye binario `x86_64` precompilado con firmware embebido |
| Pipeline | image-text-to-text |
| Hardware objetivo | Tenstorrent Blackhole QuietBox 2 (4x p300c), KMD >= 2.11.0 |
| Tamano del repo | 0,3 GB (bundle); pesos ~27 GB aparte |

## Arquitectura y entrenamiento

El modelo subyacente es `google/gemma-4-31B-it`, un transformer multimodal con atencion hibrida: 50 capas con atencion deslizante (sliding-window) y 10 capas con atencion global, segun se deduce del desglose de pesos de la model card. El bundle no reentrena el modelo: parte de los safetensors BF16 oficiales de Google y aplica cuantizacion RTN de una sola pasada a BFP4_b y BFP8_b, sin calibracion ni tecnicas AWQ/GPTQ/imatrix. Los datos de entrenamiento originales (tokens, composicion, RLHF/DPO) no se detallan en la informacion disponible.

La innovacion tecnica esta en el motor de inferencia: decodificacion especulativa con un asistente MTP de 4 capas y cabeza LM en BFP4 con muestreo Leviathan Top-64 exacto; prefill con DVFS a 950 MHz sobre 120 nucleos co-residentes con chunks de 4096 y sin NOPs estaticos, que vuelve a 1.350 MHz para decode y vision en menos de 2,2 ms; torre de vision de 480 nucleos con PCC 0,9983; y validacion estricta de esquemas JSON en dispositivo mediante PDA a traves de las transiciones de etiquetas think.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Modo de pensamiento (thinking) con transiciones controladas entre etiquetas think.
- Tool calling compatible con OpenAI: `tool_choice="required"`, herramientas con nombre y llamadas multi-turno con thinking.
- Salida estructurada garantizada mediante PDA de esquema JSON en dispositivo.
- Decodificacion especulativa MTP para acelerar la generacion.
- Cache de prefijo con CoW para reutilizacion de contexto largo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Servidor HTTP compatible con la API de OpenAI en `127.0.0.1:20000` por defecto.

## Casos de uso

- Servicio de inferencia multimodal en produccion sobre hardware Tenstorrent: el bundle arranca un servidor compatible con OpenAI con `tt-model serve` y soporta hasta 8 usuarios concurrentes con contexto de 262K, adecuado para entornos donde no se quiere depender de CUDA.
- Agentes con tool calling en pipelines automatizados: el soporte de `tool_choice="required"` y llamadas multi-turno con thinking permite integrar el modelo en orquestadores de agentes que necesitan invocar funciones de forma fiable.
- Extraccion de datos estructurados de documentos e imagenes: la validacion de esquema JSON en dispositivo garantiza salidas parseables sin post-procesado, util para facturas, formularios o informes.
- Atencion al cliente con contexto largo: la cache KV paginada de hasta 262K tokens permite mantener historiales de conversacion extensos con reutilizacion de prefijo.
- Analisis de imagenes tecnicas: la torre de vision de 480 nucleos con PCC 0,9983 habilita tareas de descripcion, clasificacion y respuesta a preguntas sobre imagenes.
- Inferencia de baja latencia en edge o laboratorio: el motor bare-metal sin Python ni Docker reduce dependencias y simplifica el despliegue en entornos controlados con QuietBox 2.
- Evaluacion comparativa de stacks de cuantizacion: los formatos BFP4/BFP8 documentados permiten comparaciones apples-to-apples frente a W4A16, AWQ, GPTQ o GGUF.

## Benchmarks y rendimiento

Los datos publicados en la model card son de rendimiento del motor, no de calidad de tareas estandar (MMLU, HumanEval, etc.), que no se han publicado en la informacion disponible.

| Metrica | Valor |
|---|---|
| Decode bruto B=1, 8K | 85,6 t/s/u (95,6% del ancho de banda DRAM) |
| Decode bruto B=8, 8K | 495,9 t/s |
| Decode con MTP especulativo B=1, 8K | 226,2-236,8 t/s/u |
| Decode con MTP B=8, 8K | 380,1 t/s agregado; 407,7 t/s sostenido |
| Decode con MTP B=1, 1K | 273,6 t/s/u |
| TTFT prefill 8K | 1,16 s |
| TTFT prefill 32K | 4,11 s |
| TTFT prefill 64K | 8,59 s |
| TTFT prefill 128K | 20,20 s (3,14x mas rapido que RTX PRO 6000 con vLLM) |
| PCC torre de vision | 0,9983 |
| Potencia sostenida 5 s por tarjeta | <= 516,9 W |
| Potencia dual-card 5 s / 1 s | <= 1.023 W / 1.061 W |
| Temperatura maxima | <= 62,3 grados C |

## Requisitos de hardware

- Hardware obligatorio: Tenstorrent Blackhole QuietBox 2 con 4x p300c y KMD >= 2.11.0. No es un modelo ejecutable en GPU convencional en este formato.
- Espacio en disco: bundle de ~18 MB mas pesos pre-cuantizados de ~27 GB (11,71 GB de MLP BFP4 en total, 2.926,3 MB por chip).
- Memoria por chip: los pesos se distribuyen entre los 4 chips; el desglose completo de atencion y otras capas no esta disponible en la informacion proporcionada.
- No cabe en GPU de consumo (RTX 4090, etc.): el formato `.ttq` y el firmware estan ligados a Tensix Blackhole.
- Despliegue: `tt-model pull` y `tt-model serve` del gestor `tt-model-manager` v6; servidor HTTP compatible con OpenAI. No requiere vLLM, llama.cpp, Ollama ni TGI en el host.
- Latencia y throughput: ver tabla de benchmarks; prefill a 950 MHz y decode a 1.350 MHz con conmutacion en menos de 2,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| `moconnor/gemma4-31b-qb2-regen` | 31B | 262K | QuietBox 2 (4x p300c) | Apache 2.0 | Motor bare-metal, MTP, vision, tool calling |
| `google/gemma-4-31B-it` | 31B | no disponible | GPU convencional | Gemma (terminos de Google) | Modelo base oficial en BF16 |
| RTX PRO 6000 con vLLM (referencia de la model card) | segun modelo servido | no disponible | GPU NVIDIA | no disponible | Usado como baseline de TTFT a 128K; 3,14x mas lento segun el autor |

No se dispone de datos de benchmarks de calidad que permitan una comparacion cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle esta atado al hardware Tenstorrent Blackhole QuietBox 2; no es portable a GPU ni a otros aceleradores.
- La cuantizacion es RTN de una sola pasada sin calibracion ni AWQ/GPTQ, lo que puede degradar la calidad frente al BF16 original; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Los pesos viven en un repositorio separado (`moconnor/Gemma-4-31B-IT-QB2-ttq`) con revision fijada (`a37f443c`); hay que descargarlos aparte.
- El modelo base es Gemma de Google, con sus propios terminos de uso; la licencia Apache 2.0 del bundle no sustituye necesariamente las condiciones del modelo subyacente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos de mitigacion en la informacion disponible.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- La model card contiene afirmaciones de rendimiento muy detalladas del autor; conviene validarlas de forma independiente antes de usarlas en produccion.
- El servidor escucha en `127.0.0.1` por defecto; exponerlo en LAN requiere configuracion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/moconnor/gemma4-31b-qb2-regen
- Pesos cuantizados: https://huggingface.co/moconnor/Gemma-4-31B-IT-QB2-ttq
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Gestor de modelos: https://github.com/tenstorrent/tt-model-manager
