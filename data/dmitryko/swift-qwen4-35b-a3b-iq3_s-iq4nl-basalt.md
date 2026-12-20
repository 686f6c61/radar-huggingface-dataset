# dmitryko/Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt

## Resumen

Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt es un empaquetado cuantizado de un modelo MoE multimodal de la familia Qwen4, con 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura A3B), derivado de Qwen/Qwen4-35B-A3B y de la variante afinada ukisai/Swift-Qwen4-35B-A3B-Basalt. Lo publica el usuario dmitryko como un unico fichero `.basalt` de 29,16 GiB para el motor de inferencia Basalt (v0.3.13, Windows x64), no como pesos GGUF o safetensors convencionales.

Su interes practico esta en la gestion de memoria: sustituye la tabla PLE (n-gram table de `per_layer_token_embd.weight`, forma [128, 160003584]) en BF16 de 38,15 GiB por una version IQ4_NL de 10,73 GiB que se fija en RAM del sistema, de modo que en una GPU consumer de 12 GiB (RTX 4070 y similares) casi toda la VRAM queda libre para la cache de expertos. El autor reporta aproximadamente 143 tokens/s de generacion en un control A1 y 112,9 tokens/s en decodificacion caliente a 90K de contexto, con una reduccion del 48,4% del espacio en disco frente al pack IQ3_S original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4, variante A3B), con tabla PLE de n-gramas, torre de vision y modulo MTP |
| Parametros totales | 35B (35.000 millones, segun nomenclatura del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens (configurado en `max-context`); KV residente recomendado de 32.768 |
| Tipos de cuantizacion | IQ3_S mixto en expertos y capas densas; IQ4_NL (bloques de 32, escala fp16 con signo, codebook de 16 valores) en la tabla PLE; KV en int8 (soportado tambien nvfp4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt `.basalt` (fichero unico de 16 secciones: tokenizer, dense, experts, gguf, vision/mmproj, mtp, dflash2, hc8, meta) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos por token, ampliado con una torre de vision para entrada image-text-to-text. El pack incluye ademas secciones de MTP (multi-token prediction) y dflash2, que el motor Basalt aprovecha para decodificacion especulativa: en las pruebas de `basalt-bench` se observan longitudes de borrador de 2,09 a 6,91 tokens y tasas de aceptacion del 54,5% en prosa hasta el 93,7% en salida estructurada.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo fases de RLHF o DPO. La innovacion tecnica documentada de este pack es de tipo de despliegue, no de entrenamiento: la tabla PLE se cuantiza a IQ4_NL mediante `quant_codecs.iq4_nl` (redondeo por minimos cuadrados ponderados, mejor de 16 candidatos por bloque de 32) y se copia byte a byte del pack NVFP4 del mismo autor, con SHA-256 identico verificado; el resto de secciones se copian sin cambios del pack IQ3_S autoconvertido, con verificacion SHA-256 por seccion y comprobaciones puntuales de tensores GGUF (`output.weight`, `token_embd.weight`, `blk.7.attn_v.weight`).

## Capacidades

- Generacion de texto en modo conversacional, con soporte de contexto largo (hasta 262.144 tokens configurados).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida y ejecutable en CPU o en modo dinamico.
- Decodificacion especulativa mediante los modulos MTP y dflash2 del pack, con aceptacion de borradores dependiente del tipo de contenido (93,7% en salida estructurada frente a 54,5% en prosa).
- Razonamiento y generacion de codigo: no hay datos especificos del pack, pero la familia Qwen4 es de proposito general; no disponible confirmacion de tool calling ni de modo thinking en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Ejecucion hibrida GPU/RAM con cache de expertos residente y tabla PLE fijada en memoria del sistema.

## Casos de uso

- Asistente local en estacion de trabajo con RTX 4070 de 12 GiB: el pack coloca 8,8 GiB en VRAM, 12,5 GiB de expertos en RAM y 10,7 GiB de tabla PLE en RAM, dejando unos 6 GiB de VRAM para cache de expertos (unos 6100 slots) y permitiendo generacion a 143 tokens/s en prompts cortos.
- Procesamiento de documentos largos con contexto de 90K o superior: con `kv: int8` y `kv-resident: 32768` el autor mide 106,5 tokens/s en frio y 112,9 tokens/s en caliente a 90K, adecuado para resumen y extraccion sobre contratos o informes extensos.
- Generacion de salida estructurada (JSON, SQL, codigo): la aceptacion de borradores sube al 93,7% y el rendimiento a 333 tokens/s, lo que lo hace apto para pipelines que emiten respuestas con esquema fijo.
- Analisis de imagenes en local: la torre de vision permite describir capturas o extraer texto de imagenes sin enviar datos a la nube, con la vision ejecutandose en CPU para no consumir VRAM.
- Servidor de inferencia personal con API HTTP: el motor Basalt expone un servidor (`basalt serve --config config.json` en 127.0.0.1:8083) con prefill de 5.093 a 5.904 tokens/s, util para prototipos de agentes o asistentes de codigo en red local.
- Evaluacion comparativa de cuantizaciones: el pack sirve como referencia reproducible para medir el impacto de IQ4_NL en la tabla PLE frente a BF16, con paridad de rendimiento y 48,4% menos de disco.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX 4070 de 12 GiB, plan de energia Ultimate Performance, `kv: int8`, `kv-resident: 32768`, `resident-experts`, protocolo A1 control + B1-90K frio + B1-90K caliente x2, varianza entre ejecuciones de +-15-20% en tg:

| Metrica | Pack NVFP4 | IQ3_S grande (BF16) | Este pack (slim) |
|---|---|---|---|
| A1 tg / acc | 129,6 / 66,0 | 142,8 / 69,4 | 143,7 / 67,8 |
| B1 frio@90K tg / acc | 93,8 / 64,2 | 113,2 / 63,3 | 106,5 / 56,0 |
| B1 caliente@90K tg (media x2) | 104,8 | 105,1 | 112,9 |
| pp frio@90K (tok/s) | 5904 | 5083 | 5093 |
| Disco | 32,02 GiB | 56,58 GiB | 29,16 GiB |
| Tabla PLE | 10,73 GiB IQ4_NL (RAM) | 38,15 GiB BF16 (SSD) | 10,73 GiB IQ4_NL (RAM, huge pages) |

`basalt-bench` de este pack, con limite de 200 W y n=1:

| Test | t/s | Aceptacion % | Longitud de borrador |
|---|---:|---:|---:|
| pp16384 | 5502 | — | — |
| tg conv | 170 | 59,4 | 3,13 |
| tg struct | 333 | 93,7 | 6,91 |
| tg prose | 150 | 54,5 | 2,09 |

El motor arranca en 39 s. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 8,8 GiB de pesos en GPU mas unos 6 GiB de cache de expertos en una tarjeta de 12 GiB con `resident-experts: true` y `vram-reserve-mib: 512`.
- RAM: presupuesto de 10,7 GiB para la tabla PLE, unos 11,6 GiB de cuota de expertos y unos 2,6 GiB de KV fijado. Con 64 GiB de RAM es el escenario ideal; con 32 GiB puede funcionar o recurrirse a `ple-io: "direct"` (lecturas desde SSD NVMe, con hasta un 13% menos de tg en decodificacion caliente a 90K).
- GPU recomendadas: RTX 4070 y otras tarjetas de la serie 40 con 12 GiB (Ada Lovelace, `resident-experts` obligatorio). No hay datos para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer de 12 GiB; con menos VRAM el reparto dependeria de la cache de expertos y no esta documentado.
- Despliegue: exclusivamente motor Basalt v0.3.13 para Windows x64 (`basalt serve --config config.json`, validacion previa con `basalt config check config.json`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un formato GGUF ni safetensors.
- Rendimiento: prefill de 5.093-5.904 tokens/s a 90K; generacion de 143,7 tokens/s en A1, 106,5-112,9 tokens/s a 90K y 150-333 tokens/s segun tipo de contenido en `basalt-bench`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tg, RTX 4070 12 GiB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (IQ3_S + PLE IQ4_NL) | 35B totales / 3B activos | 262.144 | 143,7 A1; 112,9 caliente@90K | Apache 2.0 | Basalt `.basalt`, 29,16 GiB |
| Pack NVFP4 del mismo autor | 35B totales / 3B activos | 262.144 | 129,6 A1; 104,8 caliente@90K | Apache 2.0 | Basalt `.basalt`, 32,02 GiB |
| Pack IQ3_S grande (PLE BF16) | 35B totales / 3B activos | 262.144 | 142,8 A1; 105,1 caliente@90K | Apache 2.0 | Basalt `.basalt`, 56,58 GiB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks de terceros ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: solo funciona con el motor Basalt v0.3.13 en Windows x64; no es convertible directamente a GGUF ni usable en vLLM o llama.cpp sin reconversion.
- Dependencia fuerte de RAM: el modo recomendado `ple-io: "ram"` exige unos 25 GiB de RAM libre; con 32 GiB el margen es estrecho y puede degradarse el rendimiento o requerir `direct`.
- El pack no es un modelo nuevo: hereda integramente los sesgos, riesgos de alucinacion y limitaciones del modelo base Qwen4-35B-A3B y del afinado Swift, sobre los que no hay informacion en la ficha.
- La cuantizacion IQ3_S en expertos y capas densas y IQ4_NL en la tabla PLE introduce perdida de precision frente a BF16; el autor reporta paridad en sus pruebas, pero no hay evaluaciones de calidad (perplejidad, benchmarks academicos) publicadas.
- El rendimiento de generacion varia mucho con el contenido: 333 tokens/s en salida estructurada frente a 150 tokens/s en prosa, con varianza entre ejecuciones del 15-20%; las cifras de `basalt-bench` son n=1 y con limite de 200 W.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- La torre de vision en modo `cpu` reduce el uso de VRAM a costa de latencia en el procesamiento de imagenes, no cuantificada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dmitryko/Swift-Qwen4-35B-A3B-IQ3_S-IQ4NL-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Afinado Swift-Qwen4-35B-A3B-Basalt: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Variante GGUF GSQ-RCO: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
