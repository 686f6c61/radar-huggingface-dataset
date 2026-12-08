# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw

## Resumen

VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw es una cuantizacion GGUF del modelo Qwen/Qwen4-35B-A3B realizada por el usuario karwin7664, especializada en la familia de herramientas VoltaXceed para inferencia en GPUs Tesla V100. Se trata de un artefacto de cuantizacion FITQ-128 (Formato de cuantizacion propietario de VoltaXceed) que reduce el modelo base a aproximadamente 4,5 bits por peso, con un nucleo GPU de 21,86 GB mas un shard adicional de 11,52 GB residente en RAM del host.

El modelo base Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) de 40 capas con 256 expertos enrutados y 8 activos mas 1 compartido, dimension oculta de 2048 y dimension de feed-forward de 512. El repositorio reporta 56.376.690.560 parametros totales segun los safetensors del modelo base, aunque el nombre comercial indica 35B, lo que sugiere que el conteo real incluye los expertos no activos.

La relevancia de esta ficha radica en que documenta un caso de cuantizacion agresiva orientada a hardware legacy (V100 de 16 GB y 32 GB), con adaptacion al coreano mediante LoRA fusionada y decodificacion especulativa MTP integrada. Es un ejemplo de ingenieria de despliegue de bajo nivel mas que un modelo nuevo, y su utilidad practica depende enteramente del ecosistema VoltaXceed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4-35B-A3B): 40 capas, H=2048, 256 expertos enrutados / 8 activos + 1 compartido, d.ff=512 |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 8 expertos enrutados + 1 compartido de 256 (no se especifica el conteo exacto de parametros activos) |
| Longitud de contexto | Hasta 128K tokens (configuracion KV f16 en 4x V100-16GB) |
| Tipos de cuantizacion | FITQ-128 (FITQ_T4 gate/up, FITQ_T5 down), Q8_0 en proyecciones densas, BF16 en routers, IQ4_NL en expertos del drafter MTP |
| Idiomas soportados | Coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tipos de tensor nativos FITQ_T2..FITQ_T5, IDs 58..63) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos: 40 capas, 256 expertos enrutados de los cuales 8 se activan por token, mas un experto compartido. La cuantizacion FITQ-128 es "calibration-free" (zero-imatrix), es decir, no requiere un dataset de calibracion para determinar los factores de escala, lo que simplifica el pipeline de compresion. Se aplican tipos de tensor diferenciados por capa: FITQ_T4 para las proyecciones gate y up, FITQ_T5 para down, Q8_0 para las proyecciones densas y BF16 para los routers, con un SQNR declarado de 22,25 / 27,95 dB.

La adaptacion al coreano se realiza mediante una LoRA con magnitud m=0,15 fusionada en las proyecciones densas Q8_0, que segun el autor reduce la probabilidad de fuga de tokens extranjeros en 87,7 veces (de 1,9206% a 0,0219%). El paquete incluye ademas un drafter MTP (Multi-Token Prediction) oficial actualizado el 7 de diciembre de 2026, con vocabulario de borrador de 64K que preserva Hangul, y soporte opcional para un drafter auxiliar DMTP-v3 de 770 MiB en una V100 adicional. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en coreano, ingles y chino.
- Razonamiento multi-turno con ventana de contexto de hasta 128K tokens.
- Decodificacion especulativa mediante MTP integrado (aceleracion de 1,58x a 1,91x segun configuracion).
- Soporte de solicitudes estructuradas JSON y GBNF (grammar-based generation).
- Guardia de idioma (`--lang-guard auto`) que evita fugas de tokens CJK no deseados en respuestas en coreano.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad de ejecucion en hardware V100 con offload parcial de un shard PLE a RAM del host.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 128K tokens y la LoRA coreana reduce fugas de otros idiomas, lo que lo hace adecuado para soporte en produccion con usuarios coreanohablantes.
- Generacion de contenido estructurado: gracias al soporte de JSON y GBNF, puede emplearse para extraer datos de documentos o generar respuestas con esquema fijo en pipelines automatizados.
- Despliegue en infraestructura legacy V100: organizaciones con servidores Tesla V100 de 16 o 32 GB pueden servir un MoE de gran tamano sin adquirir GPUs Ampere o Hopper, usando VoltaXceed como motor.
- Traduccion y localizacion ko-en-zh: el modelo cubre los tres idiomas del tag de la model card, util para equipos de localizacion que necesitan un unico modelo multilingue.
- Asistentes conversacionales de baja latencia: con decodificacion especulativa MTP y DMTP-v3 se alcanzan hasta 286,69 tok/s en 4x V100-16GB, suficiente para chat interactivo.
- Procesamiento por lotes de documentos largos: la ventana de 128K y el prefill fragmentado (hasta 7.938 tok/s en 32K) permiten resumir o analizar contratos y articulos extensos en una sola pasada.
- Investigacion en cuantizacion: sirve como referencia para estudiar el impacto de FITQ-128 en calidad (KL frente a Q8_0) y para comparar la escalera de 7 niveles del mismo autor.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card, medidos en 4x V100-16GB NVLink a 877,5 MHz:

| Metrica | Valor |
|---|---|
| KL_mean vs KO-Q8_0 (N=27 prompts, 4.946 posiciones) | 0,07574 [0,0626, 0,0899] |
| KL_med vs KO-Q8_0 | 0,01422 |
| p95 KL | 0,29241 |
| Argmax agreement | 90,17% (4.460/4.946) |
| Throughput sin MTP | 141,46 tok/s |
| Throughput con MTP embebido (estricto) | 223,38 tok/s |
| Throughput con DMTP-v3 4+1 (estricto) | 254,27 tok/s (1,80x) |
| Throughput con DMTP-v3 4+1 (relajado, chain7) | 269,60 tok/s (1,91x) |
| Throughput R=8 sostenido | 703,30 tok/s |
| Prefill 4K / 16K / 32K / 64K / 128K (def) | 4.540 / 5.204 / 5.070 / 4.742 / 4.273 tok/s |
| Prefill 4K / 16K / 32K / 64K / 128K (pf_hi) | 6.190 / 7.823 / 7.938 / 7.241 / 6.354 tok/s |
| Servicio batch N=2 / N=4 (DMTP-v3) | 353,89 / 421,60 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 21,86 GB de nucleo en GPU mas 11,52 GB de shard PLE en RAM del host.
- Configuraciones recomendadas: 4x V100-16GB con NVLink (KV f16 a 128K), 1x V100-32GB, o 2x V100-16GB en configuracion "flagship" con cero fallos de cache.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GB no cubre el nucleo mas el shard sin offload adicional).
- Motor de inferencia: exclusivamente VoltaXceed (PR #7 / PR #8+), que implementa los tipos de tensor FITQ nativos. No es compatible con llama.cpp estandar; para ello existe la variante Q8_0 del mismo autor.
- Latencia y throughput: ver tabla de benchmarks (141 a 703 tok/s segun configuracion y decodificacion especulativa).
- Drafter auxiliar opcional DMTP-v3 (770 MiB) en una V100 adicional para maximizar velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs Q8_0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw | 56,4B totales (MoE) | 128K | 0,07574 | Apache 2.0 | Solo VoltaXceed |
| VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw | 56,4B totales (MoE) | 128K | 0,04593 | Apache 2.0 | Solo VoltaXceed |
| VX-Qwen4-35B-A3B-KO-Q8_0 | 56,4B totales (MoE) | 128K | 0,00000 (referencia) | Apache 2.0 | VoltaXceed / llama.cpp |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales (MoE) | no disponible | no disponible | Apache 2.0 | Ecosistema estandar |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4,5 bpw introduce una divergencia medible frente a Q8_0 (KL_mean 0,07574, argmax 90,17%), lo que puede afectar a tareas de alta precision como matematicas o codigo.
- El modelo esta especializado en coreano; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Dependencia total del motor VoltaXceed: no es ejecutable en llama.cpp, Ollama, vLLM ni TGI estandar, lo que limita su portabilidad y aumenta el riesgo de mantenimiento.
- El shard PLE de 11,52 GB en RAM del host introduce latencia adicional y requiere una maquina con al menos esa cantidad de memoria libre.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el ecosistema VoltaXceed puede tener sus propias condiciones que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos conocidos del modelo base ni del proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante Q8_0: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- Repositorio VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Escalon FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Escalon FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
- Escalon FITQ-3.4bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.4bpw
- Escalon FITQ-3.7bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-3.7bpw
- Escalon FITQ-4.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-4.2bpw
- Escalon FITQ-5.1bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-5.1bpw
