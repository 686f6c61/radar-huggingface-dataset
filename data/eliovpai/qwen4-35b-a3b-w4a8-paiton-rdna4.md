# EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4

## Resumen

Qwen4-35B-A3B-W4A8-Paiton-RDNA4 es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por EliovpAI (Eliovp-BV) para su ejecucion en una unica GPU AMD Radeon AI PRO R9700 de 32 GB. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, segun indica el nombre del modelo base. Esta version emplea cuantizacion W4A8: los expertos enrutados se almacenan en codigos de 4 bits con grupos de escala de 64 pesos (4,125 bits por peso de experto) y las capas de atencion, el experto compartido y el resto de pesos densos se guardan en coma flotante de 8 bits (e4m3) con una escala por fila.

La relevancia de esta publicacion es doble. Por un lado, demuestra que un modelo MoE de 35.000 millones de parametros puede servirse en una GPU de consumo profesional con 32 GB de VRAM manteniendo una calidad cercana al modelo de 16 bits (KL de 0,0349 frente al modelo completo, y un 92,89 % de coincidencia en el token mas probable). Por otro, introduce un stack de inferencia propio: los pesos no cargan en vLLM estandar y requieren la imagen de runtime Paiton, basada en vLLM 0.29 con el plugin paiton-vllm-plugin y kernels HIP propios para ROCm y RDNA4.

El repositorio ocupa 44,6 GB e incluye los pesos en formato safetensors, la tabla n-gram (PLE), la capa de prediccion multi-token (MTP) y los ficheros del procesador de imagenes para el modo vision. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) con capa MTP; cuantizacion W4A8 |
| Parametros totales | 35.000 millones (modelo base); 1.534.110.464 tensores reportados en safetensors del repo cuantizado |
| Parametros activos | 3.000 millones por token (segun denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens por peticion; cache KV total de 582.656 tokens (fp8 QSA pages) |
| Tipos de cuantizacion | Expertos enrutados: 4 bits con grupo de escala de 64 pesos (4,125 bits/peso); atencion, experto compartido y densos: fp8 e4m3 con escala por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (organizados en `layers/`, `mtp/`, `common/`; `manifest.json` con checksums SHA256) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del autor del modelo base. Esta version cuantizada conserva la topologia completa e incluye la capa de prediccion multi-token (MTP) del modelo original, cuyos expertos se almacenan en el directorio `mtp/` del repositorio. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen en la informacion disponible.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion y el stack de inferencia. Los expertos enrutados usan una cuantizacion de 4 bits con escala compartida cada 64 pesos, mientras que el resto de pesos se mantienen en fp8 e4m3 con escala por fila, una decision que preserva la precision de las capas de atencion y del experto compartido. El autor reporta una divergencia KL de 0,0349 [0,0316, 0,0383] frente al modelo de 16 bits (el propio modelo de 16 bits contra si mismo da 0,0142), calculada sobre los 64 tokens mas probables por posicion en 118 conversaciones de chat y agentes (169.310 tokens puntuados). Ademas, el runtime integra un drafter especulativo propio (Paiton-Q4-35B-Draft) activado por defecto y una opcion `--fast-prefill` que acelera la lectura de prompts a costa de una mayor divergencia (KL 0,0385) y de reducir la cache KV a 421.840 tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens por peticion.
- Razonamiento con modo thinking opcional: desactivado por defecto y activable por peticion mediante `chat_template_kwargs` con `enable_thinking: true`.
- Capacidades de codigo y matematicas, evidenciadas por los resultados reportados en HumanEval (95,7 %) y GSM8K (93,3 %).
- Procesamiento de imagenes en modo vision, activable con `--vision`; el repositorio incluye los ficheros del procesador de imagenes.
- Decodificacion especulativa integrada mediante el drafter Paiton-Q4-35B-Draft, activado por defecto.
- Servidor compatible con la API de OpenAI en el puerto 8000 bajo el nombre de modelo `qwen4`.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 esta orientado a agentes.
- Capacidades multilingues: no disponibles en la documentacion del repositorio.

## Casos de uso

- Asistente conversacional de contexto largo: con 262.144 tokens por peticion, el modelo puede mantener conversaciones con documentacion extensa adjunta o historiales de chat muy largos sin truncar, adecuado para soporte tecnico especializado.
- Generacion de codigo en produccion: los resultados de HumanEval (95,7 %) y la integracion con un servidor compatible con OpenAI permiten desplegarlo como backend de autocompletado o generacion de funciones en pipelines de CI/CD.
- Razonamiento matematico asistido: GSM8K al 93,3 % lo hace util para tutoria automatica, verificacion de calculos y resolucion paso a paso de problemas con modo thinking activado.
- Analisis de documentos con imagenes: el modo `--vision` permite procesar capturas, diagramas o paginas escaneadas junto con texto, util para extraccion de datos de facturas o informes.
- Agentes autonomos multi-paso: la capa MTP y el drafter especulativo reducen la latencia en bucles de agente donde se encadenan muchas llamadas cortas; los 650,3 tok/s agregados con 8 peticiones concurrentes lo hacen viable para orquestaciones con varios agentes en paralelo.
- Despliegue on-premise en hardware AMD: al caber en una unica Radeon AI PRO R9700 de 32 GB, es adecuado para entornos con requisitos de soberania de datos que quieran evitar GPUs NVIDIA, siempre que acepten el stack Paiton sobre ROCm.
- Procesamiento por lotes de resumenes y clasificacion: el rendimiento de prefill (10.281 tok/s en prompts de 23.560 tokens, o 13.106 tok/s con `--fast-prefill`) permite procesar grandes volumenes de documentos en lotes.

## Benchmarks y rendimiento

Resultados de tareas reportados por el autor (thinking activado, comparando drafter on/off):

| Benchmark | 3-bit, drafter on / off | 4-bit, drafter on / off |
|---|---|---|
| GSM8K (1.319 preguntas) | 94,2 / 94,1 % | 93,3 / 94,0 % |
| HumanEval (164) | 98,8 / 97,0 % | 95,7 / 95,7 % |
| MMLU-Pro (subconjunto emparejado) | 84,5 / 84,5 % | 84,2 / 83,8 % |

El autor indica que ninguna de las diferencias es estadisticamente significativa (todos los intervalos de confianza al 95 % contienen cero). El subconjunto de MMLU-Pro compara solo las preguntas que ambos brazos completaron (1.306 para 3 bits, 1.193 para 4 bits).

Metricas de velocidad en una R9700 (BetterBench 0.6.0, temperatura 0,7, thinking off, drafter on, tarjeta a 300 W):

| Metrica | Valor |
|---|---|
| Decodificacion, 1 peticion (ponderada) | 330,3 tok/s |
| Total con 1 / 2 / 4 / 8 peticiones simultaneas | 271,7 / 306,6 / 492,0 / 650,3 tok/s |
| Lectura de prompts de 1.528 / 5.906 / 11.813 / 23.560 / 47.028 tokens | 10.361 / 10.499 / 10.424 / 10.281 / 10.166 tok/s |
| Lo mismo con `--fast-prefill` | 11.602 / 13.111 / 13.110 / 13.106 / 12.813 tok/s |
| Primer token, prompt corto | 58 ms |

Metricas de fidelidad frente al modelo de 16 bits:

| Metrica | Valor |
|---|---|
| KL (64 tokens mas probables) | 0,0349 [0,0316, 0,0383] (16 bits contra si mismo: 0,0142) |
| Mismo token top que el modelo de 16 bits | 92,89 % |
| Diferencia de log-verosimilitud | -0,0013 [-0,0034, +0,0009] |

## Requisitos de hardware

- VRAM: los pesos ocupan 44,6 GB en disco; el modelo esta disenado para caber en una GPU de 32 GB (Radeon AI PRO R9700). La cache KV fp8 QSA admite hasta 582.656 tokens en total (476.160 con `--vision`, 421.840 con `--fast-prefill`).
- GPU recomendada: AMD Radeon AI PRO R9700 de 32 GB, la unica configuracion validada por el autor. No hay datos de funcionamiento en GPUs NVIDIA ni en otras GPU AMD.
- GPU de consumo: no disponible; el autor solo reporta la R9700, una tarjeta profesional de workstation, no una GPU de consumo domestica.
- Despliegue: exclusivamente mediante la imagen de runtime Paiton (vLLM 0.29 con el plugin paiton-vllm-plugin y kernels HIP propios). Los pesos no cargan en vLLM estandar, y no se menciona soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: primer token en 58 ms con prompt corto; 330,3 tok/s en decodificacion de una peticion y 650,3 tok/s agregados con 8 peticiones concurrentes; prefill de hasta 13.106 tok/s con `--fast-prefill`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A8-Paiton-RDNA4 (esta ficha) | 35B totales / 3B activos | 262.144 tokens | W4A8 (4 bits expertos, fp8 resto) | Apache 2.0 | AMD R9700 32 GB |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | 16 bits | Apache 2.0 | no disponible |
| Version 3-bit del mismo autor (mencionada en la model card) | 35B totales / 3B activos | no disponible | 3 bits | Apache 2.0 | AMD R9700 32 GB |

No se dispone de datos de benchmarks ni especificaciones de modelos competidores de otros fabricantes en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo base y de la familia de cuantizaciones del autor.

## Limitaciones y advertencias

- Dependencia de un runtime propietario: los pesos no cargan en vLLM estandar y requieren la imagen Paiton y el plugin paiton-vllm-plugin, lo que limita la portabilidad y ata el despliegue al ecosistema del autor.
- Divergencia respecto al modelo de 16 bits: KL de 0,0349 y solo un 92,89 % de coincidencia en el token top, lo que implica que aproximadamente 1 de cada 14 tokens generados difiere del modelo completo en la posicion mas probable.
- `--fast-prefill` es una opcion con perdida: aumenta la KL a 0,0385 y reduce la cache KV disponible a 421.840 tokens.
- Hardware validado unico: solo se reportan mediciones en una Radeon AI PRO R9700; no hay datos de rendimiento o estabilidad en otras GPU, y el soporte ROCm/RDNA4 puede presentar incompatibilidades con drivers o versiones futuras.
- Idiomas soportados no documentados en el repositorio; no se puede confirmar el comportamiento multilingue de esta cuantizacion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva de los expertos puede amplificarlo en dominios poco representados.
- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse a partir del modelo base Qwen4-35B-A3B.
- Uso comercial: permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base y del runtime Paiton antes de un despliegue en produccion.
- El repositorio tiene un unico like y 436 descargas en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Qwen4-35B-A3B-W4A8-Paiton-RDNA4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Plugin de vLLM Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guia del modelo (opciones, requisitos y tabla completa de velocidad): https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/qwen4-35b-a3b-rocm10-vllm029-20261209-r2.2/models/Qwen4-35B-A3B/README.md
