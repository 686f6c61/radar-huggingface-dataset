# AegonInfer/Granite-4.2-3B-S-aegon

## Resumen

Granite-4.2-3B-S-aegon es un paquete de pesos cuantizados del modelo base ibm-granite/granite-4.2-3b, publicado por AegonInfer en formato `.aegon` v1 para su motor de inferencia on-device Aegon, orientado a Android y sin SDK propietario. El modelo resuelve el problema de ejecutar un LLM de 3B en un dispositivo movil con Snapdragon 8 Gen 3, mediante un archivo de 2,06 GB con cuantizacion q4 y soporte de tres backends: Vulkan (GPU Adreno), Hexagon v75 (NPU) e hibrido (prefill en Vulkan y decode en Hexagon).

La arquitectura del modelo base es un decoder transformer denso de 40 capas con GQA y SwiGLU (40 cabezas Q, 8 cabezas KV, hidden size 2560, intermediate size 8192, vocabulario de 100.352 tokens). El empaquetado conserva la licencia Apache 2.0 del upstream y esta disenado para arranque zero-copy mediante mmap, con todos los tensores alineados a 128 bytes y configuracion y tokenizador embebidos.

A fecha de 30 de diciembre de 2026 el repositorio acumula 0 descargas y 0 likes, por lo que se trata de una publicacion reciente y sin validacion independiente de la comunidad. Su relevancia radica en demostrar despliegue LLM en moviles con aceleracion NPU y GPU sin herramientas de conversion en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso, 40 capas, GQA + SwiGLU |
| Parametros totales | No disponible de forma explicita (modelo base de 3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (benchmarks con `--max-ctx 2048`) |
| Tipos de cuantizacion | q4: 4 bits simetrico grupo 32 (Q4_G32, 4,5 bits/peso); RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (pre-packed, zero-copy); pesos fuente BF16 safetensors |

## Arquitectura y entrenamiento

El modelo base es un decoder transformer denso de 40 capas con attention de grupo de consultas (40 cabezas de query, 8 de key/value), SwiGLU en las capas feed-forward, hidden size 2560, intermediate size 8192 y vocabulario de 100.352 tokens. Previo al empaquetado, los pesos oficiales en BF16 safetensors pertenecen a la revision `4e9c275e232f10211ec88644d106a1f6a1b60e06` de `ibm-granite/granite-4.2-3b`.

El archivo `Granite-4.2-3B-S.aegon` cuantiza todas las proyecciones lineales del tronco a Q4_G32 (nibbles de 4 bits empaquetados con escalas FP16 alineadas a 128 bytes por cada 32 elementos), lo que permite cargas directas en HVX, NEON y Vulkan. Cada tensor se alinea a 128 bytes para soportar `mmap` zero-copy; config y tokenizador van embebidos en el archivo. El detalle de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y otros idiomas del modelo base (la lista concreta de idiomas no esta disponible).
- Razonamiento y respuesta a preguntas (verificado con pruebas de tipo needle en contexto).
- Decodificacion especulativa mediante n-gramas integrada (`AEGON_SPECULATIVE=1`), sin drafter neuronal.
- Ejecucion on-device en Android con backends Vulkan, Hexagon NPU o hibrido.
- Arranque zero-copy por mmap y verificacion SHA-256 del archivo.
- Modelo solo texto: no tiene codificador de vision.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente multi-paso: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Asistente de texto offline en Android: el archivo de 2,06 GB se ejecuta en un Snapdragon 8 Gen 3 con Vulkan o Hexagon, permitiendo generar texto sin conexion con unos 20-24 tok/s de decode en GPU y 19-20 tok/s en NPU.
- Procesado de notas y documentos en el dispositivo: con `--max-ctx 2048` y prefill de 146 tok/s en Vulkan, se pueden resumir o responder preguntas sobre textos locales sin enviar datos a la nube.
- Clasificacion y extraccion de informacion en apps moviles: la cuantizacion q4 y el pico de RSS de 1,87-2,11 GB encajan en el presupuesto de memoria de un telefono de gama alta.
- Pruebas de inferencia con decodificacion especulativa: el modo `AEGON_SPECULATIVE=1` eleva el decode hasta 45,5 tok/s en pruebas Needle sobre Vulkan, util para evaluar tecnicas de optimizacion en dispositivo.
- Prototipado de apps sin SDK propietario: Aegon Bench y `aegon-cli` descargan el `.aegon` con verificacion SHA-256, evitando conversion GGUF en el telefono.
- Inferencia con perfil de bajo consumo en NPU: el backend Hexagon reduce el pico de RSS a 1,87 GB, aunque con menor throughput (prefill de 51 tok/s).

## Benchmarks y rendimiento

Medido en Samsung Galaxy S24 Ultra (SM-S928U1), Snapdragon 8 Gen 3, `--temp 0`, sin SDK propietarios, con `--max-ctx 2048` y 160 tokens nuevos. Los valores de Prose, Needle y Needle_long son tok/s de decode en formato `plain / spec` (con decodificacion especulativa por n-gramas).

| Backend | Prose | Needle | Needle_long | Prefill Needle (tok/s) | Peak RSS |
|---|---|---|---|---|---|
| Vulkan | 22,9 / 24,3 | 21,2 / 45,5 | 18,9 / 31,3 | 146 | 2,07 GB |
| Hexagon | 19,3 / 20,5 | 16,8 / 30,4 | 11,6 / 17,9 | 51 | 1,87 GB |
| Hybrid | 19,2 / 19,6 | 17,0 / 30,9 | 13,8 / 19,2 | 144 | 2,11 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas frente a otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de RSS de 2,07 GB (Vulkan), 1,87 GB (Hexagon) y 2,11 GB (hibrido) con el perfil q4 de 2,06 GB.
- GPU/NPU recomendados: Snapdragon 8 Gen 3 (Adreno 750 con Vulkan 1.3 y Hexagon v75 NPU) es el unico hardware verificado en la model card; no hay datos para otros SoC.
- Puede ejecutarse en telefono movil de gama alta con Snapdragon 8 Gen 3; no hay datos sobre ejecucion en GPU de escritorio o consumer GPU (RTX 4090, etc.).
- Opciones de despliegue: motor Aegon (Aegon Bench en Android y `aegon-cli`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- Latencia y throughput estimados: 19-24 tok/s de decode en Vulkan o Hexagon (hasta 45,5 tok/s con especulacion en Needle Vulkan); prefill de 51-146 tok/s segun backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| Granite-4.2-3B-S-aegon | 3B (q4) | No disponible | Apache 2.0 | Aegon (Vulkan/Hexagon) |
| ibm-granite/granite-4.2-3b (base BF16) | 3B | No disponible | Apache 2.0 | Safetensors BF16, cualquier runtime compatible |
| Otros 3B on-device | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de comparativas frente a modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles (no se documentan en la model card).
- Riesgo de alucinacion: inherente al modelo de 3B; no hay evaluacion publicada.
- La lista de idiomas soportados no esta disponible; el comportamiento multilingue no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; el archivo incluye el texto `LICENSE`.
- Publicado con 0 descargas y 0 likes: sin validacion comunitaria independiente.
- Solo ejecutable con el motor Aegon; no se ofrece compatibilidad con GGUF u otros runtimes.
- Contexto limitado de hecho en benchmarks a 2048 tokens; no se documenta la longitud maxima.
- Solo texto: no soporta vision, audio ni, segun la informacion disponible, tool calling.
- La cuantizacion q4 puede degradar la calidad respecto al modelo base BF16.
- En produccion conviene verificar las sumas SHA-256 publicadas en `manifest.json` antes del despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AegonInfer/Granite-4.2-3B-S-aegon
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
