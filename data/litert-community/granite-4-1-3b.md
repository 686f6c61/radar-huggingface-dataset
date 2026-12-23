# litert-community/granite-4.1-3b

## Resumen

`litert-community/granite-4.1-3b` es la conversión al formato LiteRT-LM (`.litertlm`) del modelo denso instructivo Granite 4.1-3B de IBM, orientada a inferencia on-device y en el borde (edge). El modelo original es un transformer denso de 3.400 millones de parámetros, 40 capas, dimensión oculta 2560, atención con GQA 40:8, embeddings atados y vocabulario de 100.000 tokens, publicado en abril de 2026 con soporte de contexto largo y tool calling. Esta conversión la mantiene la comunidad `litert-community` y la ejecuta el runtime LiteRT-LM de Google (requiere litert-lm ≥ 0.16).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 3B con calidad razonable de razonamiento y matemáticas directamente en móviles, portátiles y GPUs de consumo, sin depender de la nube. El repositorio distribuye dos artefactos cuantizados: uno int4 (2,19 GB) con cuantización blockwise-32 más OCTAV en capas lineales y embeddings en int8, y otro int8 (3,83 GB) con cuantización dinámica. El modelo se publica bajo licencia Apache 2.0 y su tamaño total de repositorio es de 15,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (40 capas, hidden 2560, GQA 40:8, embeddings atados) |
| Parametros totales | 3,4 mil millones (3.4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en el bundle LiteRT-LM (presupuesto de KV); el modelo base declara contexto largo (100k de vocabulario), valor exacto no disponible |
| Tipos de cuantizacion | int4 blockwise-32 + OCTAV en lineales con embedding int8 (2,19 GB); int8 dinámico en lineales y embedding (3,83 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`); modelo base en safetensors (no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-4.1-3b` es un transformer denso de tipo decoder-only con 40 capas, dimensión oculta de 2560, atención con grouped-query attention en proporción 40:8, embeddings atados entre entrada y salida y un vocabulario de 100.000 tokens. Está diseñado como modelo instructivo con soporte de contexto largo y tool calling. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La conversión a LiteRT-LM introduce optimizaciones específicas para inferencia en dispositivo: cuantización blockwise de 32 elementos con OCTAV en las capas lineales, embeddings en int8, y un bundle que incluye el tokenizador y los marcadores de rol de Granite (`<|start_of_role|>…<|end_of_role|>`). El bundle fija un presupuesto de KV de 4096 tokens y seis firmas de prefill (1024, 256, 64, 16, 4 y 1); la reducción de once a seis firmas es deliberada para evitar el consumo de memoria del motor y permitir la inicialización en iOS con contexto completo de 4096 en un iPhone 17 Pro.

## Capacidades

- Generación de texto instructivo en inglés (idiomas no confirmados).
- Razonamiento matemático de tipo chain-of-thought (evaluado con GSM8K 0-shot).
- Tool calling y function calling según las capacidades declaradas del modelo base.
- Razonamiento multi-paso y uso en agentes (según el modelo base).
- Contexto largo en el modelo base; en el bundle LiteRT-LM limitado a 4096 tokens de KV.
- Ejecución on-device en GPU (Metal en Apple, OpenCL en Android, WebGPU en navegador) y en CPU.
- No se declaran capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistente conversacional en móvil sin conexión: el bundle int4 (2,19 GB) cabe en un smartphone y ejecuta decodificación a 15,3 tok/s en un Galaxy S26 y 7,1 tok/s en un Pixel 8a, lo que permite un chat local con TTFT inferior a 1 segundo.
- Aplicaciones de privacidad estricta: al ejecutarse íntegramente en el dispositivo mediante LiteRT-LM, los datos del usuario no salen del terminal, adecuado para notas, correo o documentos sensibles.
- Automatización de tareas matemáticas y de razonamiento en el borde: con un 84% en GSM8K en int4 y 87% en int8, es viable para calculadoras asistidas, resolución de problemas escolares o validación de cálculos en apps de finanzas personales.
- Prototipado web sin backend: la demo de LiteRT-LM Web chat carga el archivo int4 y lo ejecuta con WebGPU en el navegador, útil para demos y pruebas de concepto.
- Integración en pipelines de agentes con tool calling: el modelo base soporta function calling, por lo que puede orquestar llamadas a APIs locales en asistentes de escritorio o automatizaciones de sistema.
- Evaluación de cuantización en hardware de consumo: el repositorio publica comparativas int4 vs int8 en Mac M4 Max, Galaxy S26 y Pixel 8a, útil para decidir el artefacto según el dispositivo objetivo.
- Despliegue en portátiles Apple: en un Mac M4 Max el int4 alcanza 86,3 tok/s de decodificación y 1241 tok/s de prefill en Metal, suficiente para generación interactiva de texto en local.

## Benchmarks y rendimiento

GSM8K, greedy, 0-shot chain-of-thought, max-tokens 512, n=100, mismo harness y extracción de respuesta para todas las filas:

| Configuración | GSM8K |
|---|---|
| PyTorch bf16 (referencia, MPS) | 88,0% |
| LiteRT int8 | 87,0% |
| LiteRT int4 | 84,0% |

Rendimiento en dispositivo (LiteRT-LM 0.16.0, edge-compat):

| Dispositivo | Cuantización | Backend | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|---|
| Galaxy S26 | int4 | GPU | 15,3 | 243 | 900 ms |
| Pixel 8a | int4 | GPU | 7,1 | 20 | 990 ms |
| Mac M4 Max | int4 | GPU | 38,1 | 715 | 405 ms |
| Galaxy S26 | int8 | GPU | 9,5 | 162 | 1,35 s |
| Pixel 8a | int8 | GPU | 3,9 | 15 | 1,36 s |
| Mac M4 Max | int8 | GPU | 32,7 | 743 | 399 ms |

Benchmark de `litert-lm benchmark` en Apple M4 Max (`-p 256 -d 256 --cache no`, máquina en silencio, serializado):

| Archivo | Backend | Prefill (256) | Decode | TTFT | Init |
|---|---|---|---|---|---|
| int4 | GPU (Metal) | 1241 tok/s | 86,3 tok/s | 0,23 s | 5,96 s |
| int4 | CPU | 104 tok/s | 22,0 tok/s | 3,01 s | 12,5 s |
| int8 | GPU (Metal) | 1221 tok/s | 71,8 tok/s | 0,24 s | 5,19 s |
| int8 | CPU | 257 tok/s | 20,5 tok/s | 3,06 s | 43,2 s |

Prueba de corrección: el archivo int4 obtiene 8/8 en una comprobación de 8 preguntas en CPU y GPU en Mac (litert-lm 0.16.0) y 8/8 en iPhone 17 Pro con Metal (7/8 en CPU). En Pixel 8a, todos los nodos (1784/1784 en prefill de 1024 tokens y 1614/1614 en decode) se delegaron al delegate OpenCL sin operaciones rechazadas.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo int4 ocupa 2,19 GB en disco y pico de 1394 MiB en Galaxy S26; el int8 ocupa 3,83 GB y pico de 1476 MiB en el mismo dispositivo.
- GPU de escritorio: no se publican requisitos para A100/H100/RTX 4090; el modelo está pensado para GPU integradas y móviles. Se menciona una prueba en un PC Windows con GeForce RTX 5080 Laptop GPU (LiteRT-LM 0.21.0).
- GPU de consumo: funciona en Apple M4 Max (Metal), iPhone 17 Pro (Metal), Galaxy S26 y Pixel 8a (OpenCL), y en navegador con WebGPU.
- Opciones de despliegue: LiteRT-LM ≥ 0.16 (CLI `litert-lm run`, backend GPU o CPU), demo web con WebGPU. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tablas de benchmarks; en Mac M4 Max con int4 y Metal, TTFT de 0,23 s y 86,3 tok/s de decodificación; en Pixel 8a, TTFT de 990 ms y 7,1 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite 4.1-3B (LiteRT int4) | 3,4B denso | 4096 en bundle (mayor en base) | 84,0% | Apache 2.0 | LiteRT-LM, on-device |
| Granite 4.1-3B (LiteRT int8) | 3,4B denso | 4096 en bundle | 87,0% | Apache 2.0 | LiteRT-LM, on-device |
| Granite 4.1-3B (PyTorch bf16) | 3,4B denso | Contexto largo (valor no disponible) | 88,0% | Apache 2.0 | Hugging Face |
| Otros modelos de 3B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de tamaño similar (por ejemplo, familias de 3B de otros fabricantes) para una comparación cuantitativa rigurosa.

## Limitaciones y advertencias

- Riesgo de alucinación inherente a modelos de 3B; no se han publicado evaluaciones de fidelidad factual en la información disponible.
- Problema conocido en `granite-4.1-3b_int8_gpu.litertlm`: en GPU con configuración por defecto puede copiar mal números largos sin error cuando el prompt supera aproximadamente 2048 tokens (incluyendo system prompt y turnos previos). En pruebas con 9 prompts de 2300 a 3600 tokens copió correctamente un número de 48 dígitos en 0 de 9 casos, y en 9 de 9 con activaciones de 32 bits.
- Posible problema no probado en los archivos int4 e int8: en GPU y configuración por defecto podrían copiar mal números largos o entrar en repetición sin error con prompts de más de ~2048 tokens; se recomienda usar CPU si los prompts son largos.
- El bundle LiteRT-LM limita el contexto a 4096 tokens de KV, inferior al contexto largo del modelo base.
- Idiomas soportados no disponibles; no se garantiza un rendimiento multilingüe más allá del inglés.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar obligaciones de la licencia del modelo base.
- El repositorio tiene 547 descargas y 0 likes; es una conversión comunitaria, no oficial de IBM, lo que implica menor soporte y validación.
- El archivo int8 no es alcanzable en todos los dispositivos: en Galaxy S26 el pico fue de 1476 MiB y en Pixel 8a el rendimiento cae a 3,9 tok/s.
- La inicialización en iOS puede fallar con Metal si se exportan demasiadas firmas de prefill; el bundle actual usa seis firmas para mitigarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/granite-4.1-3b
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/granite-4.1-3b
- Ficha edge-compat int4: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int4/CARD.md
- Ficha edge-compat int8: https://github.com/john-rocky/edge-compat/blob/main/cards/granite-4.1-3b-int8/CARD.md
