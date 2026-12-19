# gpillon/Qwen4-35B-A3B-NVFP4-ignis

## Resumen

Qwen4-35B-A3B-NVFP4-ignis es un empaquetado del modelo Qwen/Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) realizado por el usuario gpillon para el servidor de inferencia ignis, compatible con la API de OpenAI. El paquete cuantiza los 10.240 expertos enrutados en NVFP4, el formato de 4 bits que multiplican los tensor cores FP4 de las GPU Blackwell, mientras que el resto de pesos se mantiene en 8 bits. El objetivo es ejecutar el modelo completo, con todos los expertos residentes en memoria, en tarjetas Blackwell de 32 GB o mas, como la RTX 5090.

El artefacto es un unico fichero propietario de ignis (`qwen4_35b_a3b_nvfp4.ignis`, 33,6 GB) que no es un checkpoint de Transformers, safetensors ni GGUF. Incluye ademas la cabeza MTP del modelo original, un drafter DFlash2 para decodificacion especulativa, la torre de vision para entradas de imagen y una tabla de n-gramas de 11,52 GB. La licencia es Apache 2.0, heredada del modelo base, del checkpoint NVFP4 de RadixArk y del drafter.

Su relevancia radica en que demuestra que un MoE de 35B con vision y decodificacion especulativa puede servirse integramente en una GPU de consumo de 32 GB (RTX 5090) con contextos de hasta 983.040 tokens y velocidades de decodificacion de hasta 790 tok/s en codigo con DFlash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (10.240 expertos enrutados), con torre de vision y cabeza MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 983.040 tokens (con cabeza MTP cargada); pool KV de ~1,04 millones de tokens |
| Tipos de cuantizacion | NVFP4 para expertos enrutados; 8 bits para el resto de pesos; activaciones en 4 bits |
| Idiomas soportados | No disponible de forma explicita; evaluado en ingles, italiano, chino, aleman y japones |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ignis` (formato propietario de ignis; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token, con 10.240 expertos enrutados. Esta version empaquetada para ignis cuantiza esos expertos en NVFP4 (4 bits con escalas, tal como los almacena el checkpoint de RadixArk/Qwen4-35B-A3B-NVFP4 en la revision `7d83fac3`), verificando cada experto frente a los pesos dequantizados del checkpoint durante la conversion. El resto de pesos (atencion, embeddings, etc.) se mantiene en 8 bits, tomado byte a byte del fichero `gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis` (revision `d3144f02`). La torre de vision y la tabla de n-gramas tambien provienen de ese fichero.

La cabeza MTP (multi-token prediction) procede de la revision `c93e56b8` de Qwen/Qwen4-35B-A3B ("Update MTP weights") y fue convertida por ignis; segun la model card, acierta aproximadamente el 0,82 de las veces en el cuarto borrador frente al 0,29 de la cabeza anterior. El drafter DFlash2 proviene de RadixArk/Qwen4-35B-A3B-Dflash2 (revision `cb9d9b2`), convertido a NVFP4. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica principal de este empaquetado es la combinacion de expertos en NVFP4 con decodificacion especulativa dual (cabeza MTP y drafter DFlash2) y ejecucion de las activaciones de prompt en 4 bits sobre los tensor cores FP4 de Blackwell.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (etiquetas think) segun la naturaleza del modelo base Qwen4.
- Generacion de codigo en multiples lenguajes (evaluado en codigo generico y Python).
- Matematicas y resolucion de problemas numericos (evaluado en el conjunto de math).
- Vision: pipeline `image-text-to-text`, con torre de vision de 0,48 GB para imagenes en chat.
- Capacidades multilingues: evaluado en ingles, italiano, chino, aleman y japones.
- Decodificacion especulativa mediante cabeza MTP y drafter DFlash2, con hasta 790 tok/s en codigo.
- Servidor compatible con la API de OpenAI (endpoint `/v1`) y Playground web en `/ui/`.
- Soporte de conversaciones multi-turno con contexto de hasta 983.040 tokens.
- No se menciona soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Asistente de codigo en local sobre RTX 5090: el modelo alcanza 790 tok/s en generacion de codigo con DFlash2 y 533 tok/s con la cabeza MTP, lo que permite completar funciones y refactorizaciones en tiempo real dentro de un IDE o pipeline de CI/CD sin depender de la nube.
- Atencion al cliente automatizada: con 983.040 tokens de contexto y un pool KV de ~1,04 millones de tokens, puede mantener conversaciones multi-turno muy largas con historial completo de cliente, politicas y documentacion sin truncar.
- Analisis de documentos e imagenes: el pipeline `image-text-to-text` y la torre de vision permiten procesar capturas, diagramas o documentos escaneados junto con texto en una misma conversacion.
- Generacion de JSON estructurado a alta velocidad: 732 tok/s con DFlash2 en salida JSON, adecuado para extraccion de datos, clasificacion y rellenado de formularios en pipelines de datos.
- Procesamiento por lotes en servidor local: con 4 peticiones simultaneas alcanza 865 tok/s agregados con MTP, util para tareas de anotacion, resumen o traduccion en lote sobre hardware de consumo.
- Razonamiento matematico y analisis tecnico: el modelo mantiene una divergencia KL de 0,075 nats en math respecto al BF16 original, con 93,1% de coincidencia en el token top, suficiente para asistencia en calculo y verificacion de formulas.
- Despliegue de agentes conversacionales multilingues en local: cobertura evaluada en ingles, italiano, chino, aleman y japones con divergencias KL entre 0,065 y 0,081 nats, apto para soporte multilingue en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Rendimiento de decodificacion medido con `ignis-bench qwen4-compare` el 2026-12-08 en RTX 5090 (host PCIe Gen 3), tarjeta completa, cache KV hq-e8-2b, tabla de n-gramas en RAM y todos los expertos en memoria de la GPU:

| Tarea | Sin drafting (tok/s) | Cabeza MTP (tok/s) | DFlash2 (tok/s) |
|---|---:|---:|---:|
| Codigo, 1 peticion | 320 | 533 | 790 |
| JSON, 1 peticion | 321 | 512 | 732 |
| Conversacion, 1 peticion | 320 | 439 | 439 |
| Prosa, 1 peticion | 322 | 381 | 360 |
| 4 peticiones simultaneas (agregado) | 751 | 865 | 802 |

Latencia del primer token: ~0,48 s para un prompt de 8.192 tokens y ~3,8 s para uno de 65.536 tokens.

Fidelidad frente a los pesos BF16 originales (4 peticiones simultaneas, cache KV hq-e8-2b):

| Texto | Divergencia KL (nats) | Mismo token top (%) |
|---|---:|---:|
| Chat | 0,024 | 95,6 |
| Codigo | 0,042 | 92,6 |
| Python | 0,045 | 96,7 |
| Prosa en ingles | 0,066 | 88,4 |
| Italiano | 0,067 | 89,3 |
| Chino | 0,065 | 86,1 |
| Matematicas | 0,075 | 93,1 |
| Aleman | 0,079 | 89,2 |
| Japones | 0,081 | 87,3 |
| Conjunto | 0,053 | 91,2 |

Las activaciones de prompt en 4 bits se sitúan a 0,072 nats del original (89,9% mismo token top). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero completo ocupa 33,6 GB; el texto del modelo pesa 21,05 GB, la tabla de n-gramas 11,52 GB (puede residir en RAM), MTP 0,36 GB, vision 0,48 GB y DFlash2 0,22 GB. Con todos los expertos en la GPU se necesita una tarjeta Blackwell de 32 GB o mas.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB) es el objetivo declarado; cualquier Blackwell de 32 GB o mas. No es compatible con tarjetas sin tensor cores FP4 para el formato NVFP4.
- GPU de consumo: si cabe en RTX 5090; no en RTX 4090 (24 GB) por capacidad de VRAM.
- Despliegue: exclusivamente mediante `ignis-server` (servidor compatible con OpenAI, Playground en `/ui/`). No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ignis` es propietario.
- Latencia y throughput: primer token en ~0,48 s (prompt de 8.192 tokens) y ~3,8 s (65.536 tokens); decodificacion de 320 a 790 tok/s segun tarea y metodo de drafting; 865 tok/s agregados con 4 peticiones y MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | No disponible | Referencia BF16 | Apache 2.0 | Transformers/safetensors |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | No disponible | Checkpoint NVFP4 de expertos | Apache 2.0 | NVFP4 (checkpoint) |
| gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis | 35B totales / 3B activos | No disponible | Pesos en 3 bpw trellis | Apache 2.0 | `.ignis` |
| Qwen4-35B-A3B-NVFP4-ignis (este) | 35B totales / 3B activos | 983.040 tokens | Hasta 790 tok/s en codigo (RTX 5090) | Apache 2.0 | `.ignis` (solo ignis) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.ignis` es propietario y solo lo lee el servidor ignis; no es utilizable con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Requiere GPU NVIDIA Blackwell de 32 GB o mas; no funciona en RTX 4090 ni en tarjetas sin tensor cores FP4.
- La cuantizacion NVFP4 introduce divergencia respecto al BF16 original: KL de 0,053 nats global (91,2% mismo token top), con peor fidelidad en japones (87,3%) y chino (86,1%).
- Las activaciones de prompt en 4 bits anaden divergencia adicional (0,072 nats, 89,9% mismo token top).
- La tabla de n-gramas ocupa 11,52 GB; si no se coloca en RAM reduce el espacio disponible en la GPU.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de seguridad ni de sesgos en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de un artefacto reciente y poco validado por la comunidad.
- No se documenta soporte explicito de tool calling, function calling ni flujos de agentes multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y los checkpoints de origen deben verificarse por separado si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gpillon/Qwen4-35B-A3B-NVFP4-ignis
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de origen: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4/tree/7d83fac3c8f038eebf69d6373e332853fb5001a7
- Paquete trellis de origen: https://huggingface.co/gpillon/Qwen4-35B-A3B-trellis-3bpw-ignis/tree/d3144f025312f89092fb8e43b1a87eb8016a0223
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio ignis: https://github.com/gpillon/ignis
- Guia para agentes de ignis: https://raw.githubusercontent.com/gpillon/ignis/main/docs/user/paths/agent.md
- Issue de ignis sobre la cabeza MTP: https://github.com/gpillon/ignis/issues/972
