# 0xBakeer/TandemLLM-MiniCPM-o-5_5-EXL3-2.65

## Resumen

TandemLLM-MiniCPM-o-5_5-EXL3-2.65 es una cuantizacion EXL3 de 2,65 bits por peso del modelo multimodal MiniCPM-o 5.5 de OpenBMB, publicada por el usuario 0xBakeer el 31 de diciembre de 2026. El pack ocupa 18,04 GB en 42 ficheros e incluye el decodificador de lenguaje cuantizado junto con todos los torres multimodales (vision, audio, TTS) y el vocoder causal en BF16 canonico. El modelo original tiene 7.967.398.098 parametros segun los metadatos del Hub y una arquitectura MoE con 40 capas de lenguaje, 256 expertos por capa y 8 activos por token.

La particularidad de esta publicacion es la granularidad de la cuantizacion: los 30.720 matrices de expertos enrutados se cuantizan a 2,5 bits, las 250 proyecciones densas del tronco (30 capas Gated DeltaNet, 10 de atencion completa GQA y 40 expertos compartidos) se mantienen a 6 bits, y todo lo sensible a precision (embeddings, lm_head con vocabulario de 248.168 tokens, routers, gates y las 1.028 tensores multimodales) queda en BF16 byte a byte. El autor publica auditorias estructurales, comprobaciones de fidelidad frente al BF16 y un parche para cargar la arquitectura en exllamav3 1.6.7.

El modelo es relevante porque permite ejecutar un modelo multimodal any-to-any con audio y vision en VRAM de consumo, con una perdida de perplejidad moderada (4,5345 frente a 4,4431 del BF16 en el conjunto agrupado) y un acuerdo de top-1 del 93,68 % (97,92 % en posiciones confiadas). El repo lleva 0 descargas y 0 likes en el momento del analisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) con capas hibridas: 30 Gated DeltaNet + 10 de atencion completa GQA, 40 capas en total, 256 expertos por capa y 8 activos por token; predecesor multimodal Omni con torres de vision, audio y TTS |
| Parametros totales | 7.967.398.098 (metadatos del Hub); el checkpoint cuantizado ocupa 18,04 GB |
| Parametros activos | No disponible (256 expertos por capa y 8 activos por token, sin cifra total publicada) |
| Longitud de contexto | No disponible en la informacion suministrada (la calibracion uso secuencias de hasta 2.048 tokens) |
| Tipos de cuantizacion | EXL3 (exllamav3): 2,65 bits/peso medio; expertos enrutados a 2,5 bits (`kb=25`), tronco denso a 6 bits, BF16 canonico en embeddings, head, routers y torres multimodales |
| Idiomas soportados | Ingles y chino (`en`, `zh`) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3 con codebook `mul1`, mas exports FP32 de vocoder en safetensors, assets ONNX/vocoder, `SHA256SUMS`, indice y metadatos) |

## Arquitectura y entrenamiento

El modelo base, MiniCPM-o-5_5 de OpenBMB, es una arquitectura hibrida de tipo mixtura de expertos: 30 capas de Gated DeltaNet y 10 capas de atencion completa con Grouped Query Attention, 40 capas de decodificador en total, con un tronco denso de 250 proyecciones lineales y un vocabulario de 248.168 tokens con head sin atar (`lm_head`). Cada capa enruta tokens entre 256 expertos y activa 8, lo que da 30.720 matrices de expertos enrutados. Ademas de las 40 capas de lenguaje, incorpora cinco torres multimodales (1.028 tensores: `vpm.*`, `resampler.*`, `apm.*`, `audio_projection_layer.*`, `tts.*`) y un vocoder causal para la salida de audio.

No se dispone de informacion detallada sobre el entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO). La cuantizacion EXL3 se genero con exllamav3 1.6.7 desde el revision `b2edea78` de `openbmb/MiniCPM-o-5_5` usando `mul1` codebook y `--scaled_hessian --out_scales auto`. La calibracion se hizo sobre un corpus bilingue (ingles y chino) de 7 dominios, 1.024 filas de hasta 2.048 tokens (1.797.985 tokens activos, longitud media 1.755,84), con `-mae 0.25 -mar 2097152`, y con chequeos de disjointness de n-gramas (16 tokens) y shingles (64 caracteres) frente a eval y WikiText-2. Se registraron 10.240 expertos en `quality/router_coverage.jsonl`: ninguno con cero hits y ninguno con respaldo al Hessian compartido (minimo 43 hits, minimo ESS 40,91). Stock exllamav3 1.6.7 no carga esta arquitectura directamente; el pack incluye `convert/exllamav3-1.6.7-minicpm-o55.patch` que anade `MiniCPMOConfig`, `MiniCPMOModel` y soporte de evaluacion.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con trazas nativas de razonamiento.
- Capacidades multimodales any-to-any: vision (`vpm`, `resampler`) y audio (`apm`, `audio_projection_layer`).
- Sintesis de voz y audio (TTS) mediante el vocoder causal incluido en `assets/token2wav_causal_vocoder/`, con exports FP32 de `vocoder_flow.safetensors` y `vocoder_hift.safetensors`.
- Comunicacion full-duplex (etiqueta `full-duplex` en el repo).
- Tool calling / function calling en formato XML nativo (`<tool_call>`), con el 100,00 % de acuerdo top-1 frente al BF16 en la rebanada `assistant_tool_call`.
- Generacion y comprension de codigo (95,80 % de acuerdo top-1 en la rebanada de codigo).
- Conversacion multi-turno y prosa templada.
- Capacidades multilingues limitadas a ingles y chino.
- Modo de razonamiento con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada con entrada de voz: al combinar audio (`apm`), razonamiento y salida TTS via vocoder causal, el modelo puede gestionar conversaciones habladas multi-turno en ingles o chino; el modo thinking permite respuestas deliberadas y el tool calling XML nativo permite consultar sistemas de backoffice.
- Asistentes de voz full-duplex en dispositivo: la cuantizacion a 2,5 bits en expertos reduce el peso del decodificador a ~15,95 GB, lo que hace viable ejecutar un asistente hablante local en GPUs de 24-48 GB sin servidor externo.
- Automatizacion de flujos con function calling: generacion de llamadas XML `<tool_call>` con acuerdo top-1 del 100 % frente al BF16, adecuada para integrar en pipelines de agentes que invocan APIs de terceros.
- Generacion de codigo asistida en producción: la rebanada de codigo presenta una PPL de 2,3145 frente a 2,2886 del BF16 y 95,80 % de acuerdo top-1, lo que permite usarlo en asistentes de codigo autohospedados que no pueden enviar datos fuera.
- Transcripcion y analisis de audio con posterior resumen: la torre `apm` y la proyeccion de audio permiten pasar audio a texto y continuar con razonamiento o generacion de informe en un mismo checkpoint.
- Procesamiento de screenshots o documentos escaneados con salida textual o hablada: la torre de vision (`vpm` + `resampler`) permite leer imagenes y, con el TTS, producir una descripcion hablada, util para accesibilidad.
- Evaluacion comparativa de cuantizaciones: los informes `quality/kld_bf16_vs_exl3.json` y `quality/router_coverage.jsonl` permiten a investigadores reproducir la metodologia de KL y cobertura de routers frente a BF16 para validar otras recetas EXL3.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (sin MMLU, HumanEval, GSM8K ni similares). El autor publica metricas de fidelidad de la cuantizacion frente al BF16 de `openbmb/MiniCPM-o-5_5` en la misma ventana; se recogen a continuacion.

| Rebanada de evaluacion | Tokens evaluados | KL medio | KL mediana | KL p99 | Top-1 vs BF16 | Top-1 en posiciones confiadas | PPL EXL3 (BF16) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Agrupado held-out assistant (6 dominios) | 74.285 | 0,029482 | 0,006741 | 0,343885 | 93,68 % | 97,92 % | 4,5345 (4,4431) |
| Tool calls XML (`assistant_all`) | 1.679 | 0,004010 | 0,000001 | 0,082492 | 98,75 % | 99,02 % | 1,8003 (1,8118) |
| Tool calls XML (`assistant_tool_call`) | 798 | 0,000134 | 0,000000 | 0,002225 | 100,00 % | 100,00 % | 1,0665 (1,0731) |
| Thinking (`assistant_all`) | 18.813 | 0,010404 | 0,001375 | 0,106271 | 96,54 % | 98,14 % | 2,3529 (2,3410) |
| Thinking (`assistant_reasoning`) | 16.530 | 0,010110 | 0,001493 | 0,101280 | 96,53 % | 98,08 % | 2,4218 (2,4111) |
| Code (`assistant_all`) | 10.430 | 0,019811 | 0,000907 | 0,237600 | 95,80 % | 98,41 % | 2,3145 (2,2886) |
| Conversation (`assistant_all`) | 13.296 | 0,023951 | 0,004609 | 0,215910 | 94,76 % | 98,04 % | 2,9779 (2,9290) |
| Omni-grounded (`assistant_all`) | 2.414 | 0,016886 | 0,004208 | 0,128023 | 94,86 % | 99,60 % | 6,6985 (6,7800) |
| Templated prose (`assistant_all`) | 27.653 | 0,051415 | 0,020007 | 0,564633 | truncado en la informacion disponible | truncado en la informacion disponible | truncado en la informacion disponible |

Auditorias adicionales: `quality/audit_pack.json` confirma 125.271/125.271 tensores, 30.970/30.970 marcadores `mul1` (0x83DCD12D), 1.391/1.391 tensores BF16 canonicos con SHA-256 coincidente, 8/8 ficheros de vocoder upstream y 0 problemas. `quality/eot_check.json`: 10/10, con `p(EOT) = 0,9970` a 1,0000 en turnos completados y `<= 1e-6` en incompletos. `quality/smoke_check.json`: 4/4 (QA factuelo en ingles, QA en chino, razonamiento aritmetico con etiquetas think: 17*23=391 y generacion XML `<tool_call>`).

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB para los pesos EXL3 del tronco (15,95 GB) mas overhead de KV cache, activaciones y torres multimodales; el pack completo en disco es de 18,04 GB.
- GPU recomendadas: RTX 4090 (24 GB) con margen para contexto moderado; GPUs de 32-48 GB (A6000, L40S, A100 40/80 GB, H100) si se necesita contexto largo o procesado de audio y vision simultaneos.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y en GPUs de 32 GB o mas; para GPUs de 16 GB o menos no hay margen para operar el pack completo.
- Opciones de despliegue: exllamav3 1.6.7 con el parche `convert/exllamav3-1.6.7-minicpm-o55.patch` (stock no carga la arquitectura); el repo es de libreria `exllamav3` y usa `custom_code`. No se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI) compatibles con EXL3.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TandemLLM-MiniCPM-o-5_5-EXL3-2.65 (este) | 7.967.398.098 (metadatos Hub); 18,04 GB en disco | No disponible en la informacion | KL media 0,029482 y top-1 93,68 % frente al BF16 base en held-out agrupado | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| openbmb/MiniCPM-o-5_5 (BF16 base) | 7.967.398.098 | No disponible en la informacion | Referencia de las metricas de fidelidad | Apache 2.0 | Hugging Face (revision b2edea78 citada) |
| Otras cuantizaciones EXL3 de MiniCPM-o 5.5 | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

## Limitaciones y advertencias

- Cobertura linguistica limitada a ingles y chino; no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion: los benchmarks de fidelidad miden solo proximidad al BF16, no exactitud factual; el modelo puede generar contenido erroneo igual que el original.
- La longitud de contexto no se ha publicado en la informacion disponible; la calibracion se hizo con secuencias de hasta 2.048 tokens, lo que no garantiza calidad a contextos mayores.
- Restricciones de licencia: Apache 2.0, por lo que el uso comercial esta permitido siempre que se cumplan las condiciones de redistribucion y atribucion de la licencia.
- exllamav3 1.6.7 stock no carga la arquitectura; hay que aplicar el parche `convert/exllamav3-1.6.7-minicpm-o55.patch`, lo que implicita acoplamiento a una version concreta del motor.
- El repo tiene 0 descargas y 0 likes, sin validacion externa conocida; la calidad reportada procede exclusivamente de las auditorias del propio autor.
- La rebanada de prosa templada en la tabla de KL aparece truncada en la informacion disponible, por lo que no se puede valorar ese dominio concreto.
- Los pesos multimodales permanecen en BF16 canonico y el vocoder ocupa 2,02 GB adicionales, de modo que el ahorro de VRAM se concentra en el decodificador y el pico de memoria con audio y vision activos puede ser mayor del que sugiere el tamano del tronco.
- La cuantizacion a 2,5 bits en expertos degrada la perplejidad de 4,4431 a 4,5345 (~2 %), lo que puede acumularse en generaciones largas.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/0xBakeer/TandemLLM-MiniCPM-o-5_5-EXL3-2.65
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Informe de auditoria estructural: `quality/audit_pack.json` (en el repo)
- Informe de cobertura de routers: `quality/router_coverage.jsonl` (en el repo)
- Informe de divergencia KL frente a BF16: `quality/kld_bf16_vs_exl3.json` (en el repo)
- Check EOT: `quality/eot_check.json` (en el repo)
- Check de humo: `quality/smoke_check.json` (en el repo)
- Digests de integridad: `SHA256SUMS` (en el repo)
- Parche de exllamav3: `convert/exllamav3-1.6.7-minicpm-o55.patch` (en el repo)
- Assets de vocoder causal: `assets/token2wav_causal_vocoder/` (en el repo)
