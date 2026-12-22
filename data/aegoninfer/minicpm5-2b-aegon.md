# AegonInfer/MiniCPM5-2B-aegon

## Resumen

MiniCPM5-2B-aegon es un paquete de pesos cuantizados en formato `.aegon` v1 del modelo base openbmb/MiniCPM5-2B, publicado por AegonInfer para su motor de inferencia on-device Aegon, orientado a Android (Snapdragon Adreno Vulkan y Hexagon v75 NPU). No se trata de un modelo nuevo, sino de una redistribucion optimizada para ejecucion en telefono movil con arranque zero-copy mediante `mmap` y alineacion de tensores en fronteras de 128 bytes.

El modelo subyacente es un decoder denso de 42 capas con GQA y SwiGLU (16 cabezas Q, 2 cabezas KV, hidden size 2048, intermediate size 6144, vocabulario de 130.560 tokens). La relevancia actual reside en que permite inferencia de un LLM de 2B parametros en un Galaxy S24 Ultra sin SDK propietario, con decodificacion especulativa n-gram integrada y soporte de tres backends (Vulkan, Hexagon y Hybrid).

El artefacto publicado ocupa 1,42 GB (1,32 GiB) en cuantizacion q4 y declara licencia Apache 2.0 heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso de 42 capas, GQA (16 Q / 2 KV heads) + SwiGLU |
| Parametros totales | 2B (segun nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (los benchmarks usan `--max-ctx 2048`) |
| Tipos de cuantizacion | q4: simetrica por grupos de 32, 4 bits SoA (`Q4_G32`, 4,5 bits/peso), escalas FP16 alineadas a 128 bytes; RMSNorm en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.aegon` v1 (archivo zero-copy con config y tokenizer embebidos); fuente: safetensors BF16 upstream |

## Arquitectura y entrenamiento

La arquitectura declarada es un decoder transformer denso de 42 capas con attention de queries agrupadas (GQA) de 16 cabezas Q y 2 cabezas KV, hidden size 2048, intermediate size 6144 y vocabulario de 130.560 tokens, con activacion SwiGLU. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo upstream.

La innovacion tecnica del artefacto reside en el empaquetado: todos los tensores se alinean en fronteras de 128 bytes, las escalas FP16 por grupo de 32 elementos se alinean para cargas directas HVX/NEON/Vulkan, y la configuracion y el tokenizer van embebidos para permitir `mmap` zero-copy al arrancar. El motor Aegon incluye decodificacion especulativa n-gram (no se incluye drafter DSpark en esta version; segun el autor, DSpark no compensa en prosa libre en telefono).

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (idiomas exactos no disponibles).
- Ejecucion on-device en Android sobre Snapdragon 8 Gen 3 mediante tres backends: Vulkan (GPU Adreno), Hexagon v75 (NPU) y Hybrid (prefill en Vulkan, decode en Hexagon).
- Decodificacion especulativa n-gram integrada en el motor.
- Modelo solo texto: no incluye encoder de vision.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible en la informacion proporcionada.
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en Android: el modelo se ejecuta en el propio telefono con 1,27-1,63 GB de RSS pico segun backend, lo que permite conversaciones sin conexion ni envio de datos a la nube.
- Clasificacion y resumen de texto en dispositivos: con 29-30 tok/s de decodificacion en Vulkan, es viable procesar notas, correos o mensajes locales en tiempo interactivo.
- Autocompletado y generacion de borradores en apps de productividad: la decodificacion especulativa n-gram acelera tareas con repeticion lexica (hasta 67,8 tok/s en la prueba Needle con Vulkan).
- Procesamiento de contexto largo en dispositivo: la prueba Needle_long con `--max-ctx 2048` alcanza 28,3 tok/s en Vulkan y 249 tok/s de prefill, adecuado para consultas sobre documentos cortos locales.
- Integracion en pipelines de CI o herramientas de escritorio mediante `aegon-cli`, para pruebas de prompts y validacion de salidas del modelo empaquetado.
- Evaluacion comparativa de backends (Vulkan vs Hexagon vs Hybrid) en hardware movil: util para equipos que deciden que acelerador usar segun el equilibrio entre throughput de prefill (Vulkan 249 tok/s frente a Hexagon 85 tok/s) y consumo de memoria.

## Benchmarks y rendimiento

Resultados medidos en Samsung Galaxy S24 Ultra (SM-S928U1, Snapdragon 8 Gen 3, Adreno 750 Vulkan 1.3 + Hexagon v75), `--temp 0`, 160 tokens nuevos, `--max-ctx 2048`, sin SDK propietario. Las columnas de decodificacion muestran `plain / spec` (tok/s) con decodificacion especulativa n-gram.

| Backend | Prose (tok/s) | Needle (tok/s) | Needle_long (tok/s) | Prefill Needle (tok/s) | RSS pico |
|---|---|---|---|---|---|
| Vulkan | 30,1 / 31,7 | 29,7 / 67,8 | 28,3 / 52,1 | 249 | 1,63 GB |
| Hexagon | 29,7 / 31,4 | 26,7 / 49,0 | 21,0 / 36,6 | 85 | 1,27 GB |
| Hybrid | 29,9 / 31,6 | 26,9 / 49,8 | 22,8 / 36,3 | 239 | 1,51 GB |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo q4 ocupa 1,42 GB; el RSS pico medido en S24 Ultra es de 1,27 GB (Hexagon), 1,51 GB (Hybrid) y 1,63 GB (Vulkan).
- GPU/NPU objetivo: Snapdragon 8 Gen 3 con Adreno 750 (Vulkan 1.3) y Hexagon v75 NPU. No se documenta soporte para otras plataformas.
- GPU de escritorio (A100, H100, RTX 4090): no disponible; el formato `.aegon` esta orientado a Android y al motor Aegon.
- Despliegue: app Aegon Bench (Android, descarga con verificacion SHA-256) y CLI `aegon-cli` con seleccion de backend (`--backend vulkan|hexagon|hybrid`).
- Throughput: 29-30 tok/s en prosa y hasta 67,8 tok/s con especulacion n-gram en Vulkan; prefill de 249 tok/s en Vulkan frente a 85 tok/s en Hexagon.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible (el formato `.aegon` es especifico del motor Aegon).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-aegon (este) | 2B | no disponible | `.aegon` v1, motor Aegon (Android) | Apache 2.0 | Cuantizado q4, benchmarks en S24 Ultra |
| openbmb/MiniCPM5-2B | 2B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base upstream, sin cuantizar |
| Alternativas de 2B on-device | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se incluye comparacion cuantitativa.

## Limitaciones y advertencias

- Es un artefacto de cuantizacion q4 (4,5 bits/peso): se espera cierta perdida de calidad frente al BF16 upstream, aunque el autor no publica evaluaciones de degradacion.
- Modelo solo texto: no tiene encoder de vision, pese a que otros modelos de la familia MiniCPM si ofrecen variantes multimodales.
- Sin informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion documentado por el autor.
- El formato `.aegon` v1 solo es utilizable con el motor Aegon; no es portable a llama.cpp, vLLM u otros runtimes sin conversion.
- Los benchmarks se limitan a un unico dispositivo (Galaxy S24 Ultra) y a `--max-ctx 2048`; el rendimiento en otros chips o contextos mayores no esta verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base upstream y del motor Aegon.
- El autor indica que no se incluye drafter DSpark y que la decodificacion especulativa n-gram es la unica disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegonInfer/MiniCPM5-2B-aegon
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Motor Aegon: https://aegoninfer.dev
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
