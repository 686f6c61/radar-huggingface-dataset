# litert-community/Ministral-3-3B-Instruct-2512

## Resumen

Ministral-3-3B-Instruct-2512 es la conversion al formato LiteRT-LM (.litertlm) del modelo mistralai/Ministral-3-3B-Instruct-2512, publicada por la comunidad litert-community para ejecucion en dispositivo (on-device) mediante el runtime LiteRT-LM de Google, el motor que da soporte a los modelos oficiales litert-community/*. Se trata de una conversion solo de texto: se conserva el decodificador de texto de Ministral-3 y se descarta la torre de vision Pixtral del modelo original.

El paquete se distribuye en tres variantes cuantizadas en int4 blockwise de 2,34 GB cada una, orientadas a GPU de Mac, GPU de movil o PC y CPU de Mac o movil, respectivamente. Todas comparten pesos, plantilla de chat, token de parada y tokenizador, con una ventana maxima de 4.096 tokens para texto de sistema, prompt y respuesta combinados (el texto de sistema por defecto consume 523 tokens, dejando unos 3.570 utiles). La relevancia actual radica en que permite ejecutar un modelo de 3B parametros en telefonos, portatiles y navegadores con WebGPU y latencias de decodificacion de decenas a centenares de tokens por segundo, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decodificador de texto de Ministral-3; sin torre de vision Pixtral) |
| Parametros totales | 3B (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (texto de sistema + prompt + respuesta; 523 tokens del sistema por defecto) |
| Tipos de cuantizacion | int4 blockwise (block32 en la variante CPU); tres ficheros .litertlm de 2,34 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); tres variantes: q4_mac_gpu_v0200, q4_gpu_composite_v0200 y q4_block32_ekv4096 |
| Libreria | litert-lm |
| Modelo base | mistralai/Ministral-3-3B-Instruct-2512 |
| Tamano del repo | 16,4 GB |
| Descargas / likes | 5.288 / 3 |

## Arquitectura y entrenamiento

La conversion emplea los pesos cuantizados del decodificador de texto de Ministral-3-3B-Instruct-2512 y los empaqueta en el formato .litertlm para el runtime LiteRT-LM. La cuantizacion es int4 blockwise, con dos grafos alternativos: `q4_gpu_composite_v0200` (para GPU de movil, PC y Mac) y `q4_mac_gpu_v0200` (mismo contenido de pesos en un grafo con menos pasos por token, para GPU de Mac). La variante `q4_block32_ekv4096` esta pensada para CPU y para versiones de LiteRT-LM anteriores a 0.20.0.

No se proporcionan datos de entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible. El modelo original es multimodal (incluye torre de vision Pixtral), pero esta conversion descarta esa torre y solo incluye el decodificador de texto. LiteRT es el nuevo nombre de TensorFlow Lite y `litert-torch` (antes `ai-edge-torch`) es su convertidor de PyTorch; segun la model card, una conversion sin modificar con `litert_torch.convert` coincidio con el original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16, 2026-09-05).

## Capacidades

- Generacion de texto en modo chat con plantilla integrada y token de parada.
- Copia fiel de numeros largos con la variante `q4_gpu_composite_v0200` (validado hasta prompts de 2.300-3.600 tokens en una prueba de 12 prompts).
- Ejecucion on-device en Android, iOS, macOS, Windows y Linux via LiteRT-LM, con delegacion de operaciones a GPU (todos los operadores delegados: 1.210 en GPU de Galaxy S26 y Mac M4 Max; 1.187 en Pixel 8a).
- Ejecucion en navegador con WebGPU mediante la demo web de LiteRT-LM.
- Backend CPU disponible (`--backend cpu`) para PC con LiteRT-LM 0.21.0.
- Capacidades de vision: no disponibles (la torre Pixtral fue descartada en la conversion).
- Tool calling, agentes, razonamiento multi-paso y modo pensamiento: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Asistente de chat embebido en aplicaciones moviles Android/iOS: el modelo corre en la GPU del telefono via LiteRT-LM (22,1 tok/s de decodificacion en Galaxy S26) sin enviar datos a la nube, con 4.096 tokens de contexto compartido entre sistema, prompt y respuesta.
- Chat en navegador sin backend: la demo WebGPU carga `q4_block32_ekv4096.litertlm` (2,34 GB) y genera texto localmente en el cliente, util para prototipos y demos sin infraestructura.
- Procesamiento local en portatiles: en una Mac Studio M4 Max la variante GPU alcanza 129,5 tok/s de decodificacion, 1.340 tok/s de prefill y 201 ms de TTFT, adecuado para asistencia de escritura offline.
- Transcripcion y extraccion de numeros o identificadores desde prompts largos: la variante `q4_gpu_composite_v0200` copia correctamente numeros de 48 digitos y cadenas largas en prompts de hasta 3.600 tokens, donde la variante `block32` falla (con prompts por encima de ~2.048 tokens en GPU).
- Clasificacion y generacion de texto en PC sin GPU dedicada: con `--backend cpu` y 4 hilos alcanza 17,9 tok/s en Ryzen 7 5800X y 18,7 tok/s en Core Ultra 9 386H, suficiente para tareas de baja concurrencia.
- Integracion en pipelines de CI/CD o herramientas de desarrollador offline: al ser un fichero autonomo de 2,34 GB con pesos, plantilla y tokenizador, se puede versionar y distribuir sin dependencias de red; util para resumenes o generacion de texto en entornos aislados.
- Prototipado de aplicaciones edge con presupuesto de memoria reducido: el fichero ocupa 3,4 GB de memoria en CPU (con `--cache no` sube a 15,1 GB), apto para dispositivos con 8 GB o menos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Se incluyen mediciones de rendimiento en dispositivo de la model card:

| Dispositivo / runtime | Backend | Decode | Prefill | TTFT | Fecha |
|---|---|---|---|---|---|
| Galaxy S26 (SM8850), LiteRT-LM prebuilt-adac974b | GPU (1.210 ops delegadas) | 22,1 tok/s | 338 tok/s | 3,07 s | 2026-10-05 |
| Mac Studio M4 Max, LiteRT-LM 0.17.1 | GPU (1.210 ops delegadas) | 129,5 tok/s | 1.340 tok/s | 201 ms | 2026-10-05 |
| Pixel 8a, LiteRT-LM 0.16.0 | GPU (1.187 ops delegadas) | no disponible | no disponible | no disponible | 2026-08-17 |
| Linux PC Ryzen 7 5800X, 4 hilos, LiteRT-LM 0.21.0 | CPU, prompt 128 tokens | 17,9 tok/s | no disponible | no disponible | no disponible |
| Windows PC Core Ultra 9 386H, 4 hilos, LiteRT-LM 0.21.0 | CPU, prompt 1.024 tokens | 18,7 tok/s | no disponible | no disponible | no disponible |

Comparativa relativa entre variantes: en Mac M4 Max, `q4_mac_gpu_v0200` genero respuestas 1,04 veces mas rapido que `q4_gpu_composite_v0200` (contexto 4.096); en iPhone 18 Pro, `q4_gpu_composite_v0200` leyo un prompt de 1.024 tokens 1,54 veces mas rapido y genero 1,03 veces mas rapido que `q4_block32_ekv4096`; en CPU, `q4_gpu_composite_v0200` genero 17,9/18,7 tok/s frente a 9,6/12,6 de `q4_block32_ekv4096` (Linux/Windows), y 13,4 frente a 10,0 tras un prompt de 3.000 tokens en Linux.

## Requisitos de hardware

- VRAM/memoria: los ficheros pesan 2,34 GB; en CPU el uso medido es de 3,4 GB (15,1 GB si se usa `--cache no`, que no debe añadirse).
- GPU compatibles: Galaxy S26 (Snapdragon SM8850), Pixel 8a, iPhone 18 Pro, Mac Studio M4 Max, Windows PC con GeForce RTX 5080 Laptop GPU; todas con delegacion de operadores a GPU en LiteRT-LM 0.20.0 o posterior.
- CPU: Ryzen 7 5800X, Core Ultra 9 386H y CPUs de Mac, telefono y PC con LiteRT-LM 0.21.0 o anterior (variante `q4_block32_ekv4096`).
- Navegador: WebGPU para la demo web (descarga de 2,34 GB).
- Runtime: LiteRT-LM 0.20.0 o posterior obligatorio para los ficheros `v0200`; Android GPU requiere 0.19.0+; para CPU con versiones anteriores usar `q4_block32_ekv4096`.
- Latencia/throughput: ver tabla de benchmarks (TTFT de 201 ms en M4 Max; 3,07 s en Galaxy S26; decode de 17,9-18,7 tok/s en CPU con 4 hilos).
- Arranque en CPU Windows: primer inicio 46 s; posteriores 4-5 s mas lentos que con `q4_block32_ekv4096`; ~710 lineas `ERROR: allow_blockwise was not true` al inicio que no impiden el funcionamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| litert-community/Ministral-3-3B-Instruct-2512 | 3B | 4.096 tokens | Apache 2.0 | LiteRT-LM (.litertlm), 2,34 GB por variante | Conversion solo texto, cuantizada int4, on-device |
| mistralai/Ministral-3-3B-Instruct-2512 | 3B | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo original multimodal (incluye torre Pixtral) |
| Alternativas edge comparables | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos |

## Limitaciones y advertencias

- Contexto limitado a 4.096 tokens para sistema + prompt + respuesta; el texto de sistema por defecto consume 523 tokens, dejando ~3.570 utiles.
- La torre de vision Pixtral se descarta: el modelo es solo de texto.
- En GPU, la variante `q4_block32_ekv4096` copia mal numeros largos cuando el prompt completo (incluido el sistema) supera ~2.048 tokens (observado en Mac, Windows PC y Galaxy S26); usar `q4_gpu_composite_v0200`.
- No añadir `--cache no`: el consumo de memoria sube de 3,4 GB a 15,1 GB.
- En Android con la variante `q4_mac_gpu_v0200` las respuestas no fueron mas rapidas que con `q4_gpu_composite_v0200`; la card recomienda cronometrar ambos ficheros con versiones posteriores.
- Mediciones anteriores al 2026-10-30 corresponden a versiones previas de los ficheros.
- Las cuantizaciones int4 blockwise pueden degradar la precision numerica; no hay datos de sesgos ni de tasa de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0 del fichero de conversion; verificar los terminos del modelo base mistralai/Ministral-3-3B-Instruct-2512 antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Fichero para GPU de Mac: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_mac_gpu_v0200.litertlm
- Fichero para GPU de movil o PC: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_gpu_composite_v0200.litertlm
- Fichero para CPU de Mac o movil: https://huggingface.co/litert-community/Ministral-3-3B-Instruct-2512/blob/main/Ministral-3-3B-Instruct-2512_q4_block32_ekv4096.litertlm
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web (WebGPU): https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Ministral-3-3B-Instruct-2512
- Mediciones edge-compat: https://github.com/john-rocky/edge-compat/blob/main/cards/ministral3-3b/CARD.md
- Mediciones de conversion LiteRT: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
