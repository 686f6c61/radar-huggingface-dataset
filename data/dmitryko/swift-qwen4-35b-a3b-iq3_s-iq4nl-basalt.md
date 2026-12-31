# dmitryko/Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt

## Resumen

Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt es un pack cuantizado en formato `.basalt` (fichero unico de 16 secciones) del modelo Swift-Qwen4-35B-A3B, un modelo MoE multimodal derivado de Qwen4-35B-A3B con 35 000 millones de parametros totales y 3 000 millones activos. Lo publica el usuario dmitryko en Hugging Face con fecha de creacion 19 de diciembre de 2026, y esta pensado para el motor de inferencia Basalt v0.3.13 en Windows x64.

El pack aplica una reduccion de tamano de 56,58 GiB a 29,16 GiB (-48,4 %) respecto al pack IQ3_S original, sustituyendo la tabla PLE n-gram en BF16 (38,15 GiB) por una tabla cuantizada en IQ4_NL (10,73 GiB) que se fija en RAM en lugar de leerse de SSD. Los expertos, la parte densa y el tower de vision se copian byte a byte del pack IQ3_S auto-convertido.

Su relevancia practica es que permite ejecutar un modelo MoE de 35B totales y capacidades multimodales en tarjetas de 12 GiB de VRAM de la serie RTX 40 (por ejemplo, RTX 4070), dejando el grueso de la VRAM al cache de expertos mientras la tabla PLE permanece en RAM del sistema. El autor reporta velocidades de generacion de 143,7 tok/s en prueba corta y 106,5-112,9 tok/s en contexto profundo de 90K, con prefill de ~5 100 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con tabla PLE n-gram y vision tower; paquete formateado para el motor Basalt |
| Parametros totales | ~35B (deducido del nombre del modelo; no confirmado en la informacion disponible) |
| Parametros activos | ~3B (deducido del nombre del modelo; no confirmado en la informacion disponible) |
| Longitud de contexto | 262144 tokens configurados en Basalt (`max-context`); rendimiento medido hasta 90K |
| Tipos de cuantizacion | Expertos densos y vision en IQ3_S/mixto; tabla PLE `per_layer_token_embd.weight` [128, 160003584] en IQ4_NL (bloques de 32 con escala fp16 con signo y codebook [-127, -104, ..., 113]); KV cache int8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (pack unico de 16 secciones: tokenizer, dense, experts, gguf, vision/mmproj, mtp, dflash2, hc8, meta); 31,3 GB en repo, 29,16 GiB en disco |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un modelo MoE con aproximadamente 35B parametros totales y 3B activos por token, mas un tower de vision que le permite procesar entradas de imagen y texto (pipeline `image-text-to-text`). Sobre esa base se ha aplicado un finetune de la variante ukisai/Swift-Qwen4-35B-A3B-Basalt con linaje GSQ-RCO. El pack anade una tabla PLE (per-layer token embedding) n-gram de 128 x 160 003 584 entradas, que actua como memoria o embedding adicional consultado por capa.

La cuantizacion no ha consistido en reconvertir los pesos, sino en un empalme determinista (script `ple_iq4nl_splice.py`) entre dos packs existentes: los expertos, la parte densa y el vision tower se copian byte a byte del pack `Swift-Qwen4-35B-A3B-IQ3_S.basalt` con verificacion SHA-256 por seccion; la tabla PLE se sustituye por la del pack NVFP4 en IQ4_NL, generada con `quantize_iq4_nl` de ggml (mejor de 16 codebooks por minimos cuadrados ponderados). El autor verifica que el SHA-256 de la tabla resultante coincide exactamente con el del pack NVFP4 y que la correlacion por filas entre packs es de 0,997-0,998.

Incluye decodificacion especulativa con modulo MTP/dflash2 integrado en el pack (el motor reporta aceptacion de borradores del 93,7 % en salida estructurada y 54,5 % en prosa) y soporte de proceso KV en int8 con `kv-resident` de 32768 tokens. No se dispone de detalles sobre el dataset de entrenamiento, numero de tokens, composicion ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto con 262144 tokens de contexto configurados en el motor Basalt.
- Entrada multimodal imagen-texto: incluye vision tower (`vision: cpu` o `dynamic`).
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen4-35B-A3B; sin benchmarks detallados disponibles).
- Decodificacion especulativa con aceptacion alta en salida estructurada (333 tok/s, 93,7 % de aceptacion) y mas baja en prosa (150 tok/s, 54,5 %).
- Soporte de KV cache en int8 y modo `resident-experts` para tarjetas de gama consumer.
- Capacidades multilingues: no disponibles (no se documentan idiomas).
- Tool calling y modo agente: no documentados en la informacion disponible.

## Casos de uso

- Asistente multimodal local en equipo de escritorio con RTX 4070 de 12 GiB: el pack cabe en disco (29,16 GiB) y reparte pesos entre 8,8 GiB de VRAM y 12,5 GiB de RAM (mas 10,7 GiB de tabla PLE en RAM), permitiendo conversaciones con imagenes sin depender de la nube.
- Analisis de documentos largos (hasta 90K tokens): el motor mantiene KV residente de 32768 tokens y el autor mide prefill de 5 5093 tok/s y generacion de 106,5 tok/s en frio y 112,9 tok/s en caliente a 90K, por lo que es apto para resumir, extraer y consultar documentos extensos.
- Generacion de salida estructurada (JSON, codigo, plantillas): con decodificacion especulativa, la aceptacion de borradores alcanza el 93,7 % y se logran 333 tok/s, lo que reduce la latencia en pipelines que rellenan formularios o generan respuestas validables por esquema.
- Prototipos de aplicaciones de IA locales con Basalt server: el servidor expone HTTP en 127.0.0.1:8080 con configuracion JSON minima y se valida con `basalt config check`, por lo que sirve para integrar el modelo en aplicaciones locales mediante API.
- Investigacion sobre cuantizacion de modelos MoE: el pack documenta un metodo reproducible (empalme de tabla PLE IQ4_NL, verificacion SHA-256 por seccion, A/B entre packs), util como referencia metodologica en laboratorio.
- Despliegue en entornos con RAM abundante y GPU consumer: con 64 GiB de RAM el autor recomienda fijar `ple-io: "ram"` (huge pages de 2 MiB) para evitar lecturas de SSD, lo que permite servir el modelo en una estacion de trabajo sin GPUs de datacenter.
- Evaluacion comparativa de cuantizaciones (NVFP4 vs IQ3_S vs IQ4_NL): el pack incluye datos de A/B con metricas de latencia y aceptacion, utiles para decidir que formato desplegar segun VRAM y RAM disponibles.

## Benchmarks y rendimiento

Mediciones del autor (RTX 4070 12 GiB, esquema de energia Ultimate Performance, protocolo A1 control + B1-90K frio + B1-90K caliente x2; varianza run-to-run en tg de +-15-20 %):

| Metrica | Pack NVFP4 | IQ3_S grande (BF16) | Este pack (slim) |
|---|---|---|---|
| A1 tg / acc | 129,6 / 66,0 | 142,8 / 69,4 | 143,7 / 67,8 |
| B1 frio@90K tg / acc | 93,8 / 64,2 | 113,2 / 63,3 | 106,5 / 56,0 |
| B1 caliente@90K tg (media x2) | 104,8 | 105,1 | 112,9 |
| pp frio@90K tok/s | 5904 | 5083 | 5093 |
| Disco | 32,02 GiB | 56,58 GiB | 29,16 GiB |
| Tabla PLE | 10,73 GiB IQ4_NL (RAM) | 38,15 GiB BF16 (SSD) | 10,73 GiB IQ4_NL (RAM, huge pages) |

`basalt-bench` con este pack (limite de 200 W, n=1):

| Test | t/s | Aceptacion % | Longitud de borrador |
|---|---:|---:|---:|
| pp16384 | 5502 | — | — |
| tg conv | 170 | 59,4 | 3,13 |
| tg struct | 333 | 93,7 | 6,91 |
| tg prose | 150 | 54,5 | 2,09 |

Conclusiones del autor: paridad o mejora en tg frente a NVFP4 en casi todas las pruebas; NVFP4 mantiene ventaja en prefill profundo (+16 %); el pack grande IQ3_S y el slim son equivalentes en rendimiento, y la diferencia real esta en recursos (disco y RAM). Tiempo de arranque del motor: 39 s. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Disco: 29,16 GiB para el pack `.basalt` (el repo ocupa 31,3 GB).
- VRAM medida en la prueba del autor: 8,8 GiB de pesos en VRAM (RTX 4070, 12 GiB) tras reserva fija de 512 MiB y ~6 GiB para cache de expertos (~6100 slots).
- RAM del sistema: tabla PLE 10,7 GiB + parte de expertos en RAM ~11,6 GiB + KV fijado ~2,6 GiB. El autor recomienda 64 GiB y permite probar con 32 GiB (o caer a `ple-io: "direct"` con lecturas SSD).
- GPU recomendadas: RTX 4070 12 GiB y, en general, tarjetas RTX 40 (Ada) de 12 GiB, que es el objetivo declarado del pack; no se documentan requisitos para datacenter (A100, H100).
- `resident-experts: true` es obligatorio en Ada segun el autor.
- Despliegue: motor Basalt v0.3.13 para Windows x64 (`basalt serve --config config.json`, `basalt config check config.json`). El repo de modelo base incluye variante GGUF (`ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF`), pero no se detalla despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (prefill ~5,0-5,9K tok/s; tg 143-170 tok/s en pruebas cortas y 106-113 tok/s a 90K segun pack y temperatura de cache).

## Comparativa con modelos similares

| Aspecto | Este pack (slim) | Pack IQ3_S grande (BF16) | Pack NVFP4 | Modelo base Qwen/Qwen4-35B-A3B |
|---|---|---|---|---|
| Parametros totales/activos | ~35B / ~3B (deducido del nombre) | ~35B / ~3B (deducido del nombre) | ~35B / ~3B (deducido del nombre) | ~35B / ~3B (deducido del nombre) |
| Contexto | 262144 (config Basalt) | 262144 (config Basalt) | 262144 (config Basalt) | no disponible |
| Formato | `.basalt`, 29,16 GiB | `.basalt`, 56,58 GiB | `.basalt`, 32,02 GiB | no disponible |
| Tabla PLE | IQ4_NL 10,73 GiB en RAM | BF16 38,15 GiB en SSD | IQ4_NL 10,73 GiB en RAM | no disponible |
| tg corto / a 90K | 143,7 / 106,5-112,9 tok/s | 142,8 / 113,2-105,1 tok/s | 129,6 / 93,8-104,8 tok/s | no disponible |
| pp a 90K | 5093 tok/s | 5083 tok/s | 5904 tok/s | no disponible |
| Licencia | Apache 2.0 | Apache 2.0 (segun model card del autor) | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- El pack solo funciona con el motor Basalt v0.3.13 para Windows x64; no es directamente utilizable en llama.cpp, vLLM u otros motores sin reconversion.
- No se documentan idiomas soportados, sesgos ni rendimiento en benchmarks academicos (MMLU, HumanEval, GSM8K), por lo que no es posible evaluar calidad frente a alternativas.
- La decodificacion especulativa con aceptacion del 54,5 % en prosa penaliza el throughput en generacion libre (150 tok/s frente a 333 tok/s en salida estructurada).
- El rendimiento depende fuertemente del tipo de contenido y de la cache; el autor advierte de varianza del 15-20 % entre ejecuciones.
- La parte de expertos y vision se copia byte a byte de un pack IQ3_S/X mixto, con posibles perdidas de precision respecto al modelo original en BF16 o FP16.
- Requiere RAM considerable: sin fijar la tabla en RAM (`ple-io: "direct"`) se pierde hasta ~13 % de tg en decodificacion caliente a 90K; con 32 GiB de RAM puede haber presion de memoria.
- No se han publicado detalles de datos de entrenamiento ni limitaciones de idioma; el riesgo de alucinacion no se puede acotar con la informacion disponible.
- La licencia del pack es Apache 2.0, pero no se ha verificado la licencia del finetune `ukisai/Swift-Qwen4-35B-A3B-Basalt` ni del modelo base Qwen4-35B-A3B en la informacion proporcionada.
- El pack tiene solo 171 descargas y 0 likes en la fecha de consulta, y fue creado el 2026-12-19; conviene revisar la reproducibilidad del empalme antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dmitryko/Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Finetune Swift (Basalt): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Finetune Swift (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Basalt: no disponible (no se enlaza repositorio en la informacion proporcionada)
