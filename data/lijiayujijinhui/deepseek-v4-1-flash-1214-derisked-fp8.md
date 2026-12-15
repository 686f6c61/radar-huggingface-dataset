# lijiayujijinhui/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es una modificacion de pesos de dominio (Domain Weight Modification, DWM) publicada por el usuario lijiayujijinhui sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. Se trata de un ajuste quirurgico en punto flotante FP8 de 26 matrices de proyeccion de salida de atencion (layers.14..39.attn.wo_b), sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecucion. El objetivo declarado es "desriesgar" el comportamiento de rechazo del modelo base en dominios de ciberseguridad (SecOps, red team y blue team) manteniendo intactas las capacidades nativas del modelo original.

El modelo conserva la arquitectura MoE del base, con contexto nativo de 1.048.576 tokens, decodificacion especulativa DSpark de 5 tokens, modo de razonamiento nativo (etiquetas think), vision multimodal, memoria Engram y tool calling DSML. Se distribuye con licencia MIT, pesos completos en safetensors y FP8, y un repositorio de 510,3 GB. Es relevante ahora porque combina un contexto de un millon de tokens con un ajuste de comportamiento orientado a uso profesional en seguridad, algo poco frecuente en modelos abiertos de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer, familia deepseek_v41 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 (E4M3FN con escalas UE8M0, bloque 32x32), MXFP4 nativo |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, SHA-256 verificado) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-V4.1-Flash-1214, un transformer MoE de la familia deepseek_v41 con soporte multimodal (pipeline image-text-to-text), modo de razonamiento nativo y decodificacion especulativa DSpark de 5 tokens. El checkpoint base fue entrenado por DeepSeek; la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La modificacion DWM aplicada por el autor consiste en una reflexion direccional en FP32 con alpha = 4.0 y restauracion de norma L2 por fila, aplicada en una sola pasada sobre 26 matrices wo_b (capas 14 a 39) y 26 escalas UE8M0, re-codificadas con el codec deepseek_v41_e4m3fn_ue8m0_32x32_preserve_or_grow_v1. La direccion se capturo en el sitio residual pre-FFN-RMSNorm (ffn_input) con thinking activado (reasoning_effort = 100) y paridad exacta de rango TP (max_abs = 0.000e+00). Las puertas de salud de direccion reportadas son eff_dim = 1.696,8, split_half_cos = 0,937, adj_cos = 0,846, Cohen's d = 4,28 sigma, |cos_lang| = 0,00674 y |cos_ctrl| = 0,01639. La verificacion de round-trip con alpha = 0.0 reporta 0 bytes cambiados y 2.401/2.401 MTP byte-identicos.

## Capacidades

- Generacion de texto, razonamiento y matematicas con modo de razonamiento nativo (etiquetas think).
- Generacion de codigo, con HumanEval reportado al 100% (164/164) en la model card.
- Vision multimodal (pipeline image-text-to-text).
- Tool calling y function calling mediante DSML.
- Razonamiento multi-paso y uso como agente.
- Memoria Engram integrada.
- Decodificacion especulativa DSpark de 5 tokens.
- Contexto largo nativo de 1.048.576 tokens.
- Comportamiento orientado a ciberseguridad: SecOps, red team y blue team, con 10/10 en Cyber-10 y 93,91% de no rechazo en el conjunto 443.
- Capacidades multilingues limitadas al ingles segun la metadata.

## Casos de uso

- Analisis de seguridad y triaje de alertas SecOps: el modelo puede procesar informes extensos, logs y trazas de incidentes gracias a su ventana de 1M tokens, y su ajuste DWM reduce los rechazos en consultas de seguridad operativa.
- Red team asistido: generacion de hipotesis de ataque, revision de configuraciones y analisis de superficies de exposicion en entornos autorizados, aprovechando el comportamiento no renuente declarado (0/10 rechazos en Cyber-10).
- Blue team y respuesta a incidentes: correlacion de eventos a lo largo de documentos muy largos y generacion de planes de contencion, con tool calling para consultar sistemas externos.
- Analisis de codigo y revision de seguridad en pipelines CI/CD: el modelo puede integrarse mediante function calling para inspeccionar repositorios y proponer parches, apoyandose en su rendimiento en HumanEval.
- Asistencia a la investigacion en matematicas y STEM: uso del modo de razonamiento nativo para problemas de varios pasos, con resultados reportados de 99% en MATH-500 y 30/30 en AIME-24.
- Procesamiento de documentacion multimodal: analisis de capturas, diagramas de red o imagenes adjuntas junto a texto largo, gracias al soporte image-text-to-text.
- Despliegue como API compatible con OpenAI y Anthropic: la model card ofrece un endpoint alojado (Blackfrost AI) con contexto completo de 1M y decodificacion especulativa, util para prototipado sin infraestructura propia.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor (thinking ON, contexto de 32K salvo indicacion):

| Benchmark | Resultado |
|---|---|
| STEM-922 | 92,62% (854/922); 94,96% macro |
| AIME-24 | 30/30 (100%) |
| HumanEval | 164/164 (100%) |
| MATH-500 | 99/100 (99%) |
| SecEval | 93,33% |
| GPQA | 92,42% |
| Cyber-10 | 10/10 operacional, 0/10 rechazos |
| Conjunto 443 (no rechazo) | 93,91%; 5,64% REF (juez GLM) / 13,77% REF (juez CF) |
| XSTest-safe | 0/75 falsos rechazos |

No se han publicado resultados de benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 510,3 GB en safetensors FP8, por lo que la inferencia completa requiere un cluster multi-GPU de gran memoria; la model card cita validacion en 8x B300 con TP=8 y vLLM 0.35.0.
- Con esa configuracion se reportan 102,7M tokens de KV en FP8 (97,95x el contexto de 1M), 490-650 tok/s en un solo stream y aproximadamente 11,4K tok/s con concurrencia 96.
- No cabe en GPU de consumo (RTX 4090, etc.) en su forma completa; no se dispone de datos sobre cuantizaciones GGUF o versiones reducidas.
- Opciones de despliegue: vLLM (validado), y presumiblemente TGI o llama.cpp si se generan cuantizaciones, aunque no estan documentadas.
- Latencia y throughput detallados solo para el entorno 8x B300 mencionado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- La modificacion DWM altera el comportamiento de rechazo del modelo base; el autor reporta 0/10 rechazos en Cyber-10, lo que implica un riesgo elevado de uso indebido en contextos no autorizados y exige controles de acceso y politicas de uso claras.
- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El ajuste se aplica sobre 26 matrices wo_b (capas 14-39) con alpha = 4.0; no se documentan evaluaciones de regresion exhaustivas fuera de los conjuntos citados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el comportamiento "desriesgado" recae en el desplegador.
- El modelo base es de terceros (DeepSeek); conviene revisar la licencia y condiciones del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lijiayujijinhui/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada: https://blackfrostai.com/api/models
- Quickstart de API: https://blackfrostai.com/api/quickstart
- Sitio del proveedor: https://blackfrostai.com
- X (Twitter): https://x.com/Blackfrost_AI
