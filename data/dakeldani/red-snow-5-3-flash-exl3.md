# dakeldani/red-snow-5.3-flash-exl3

## Resumen

RED-SNOW 5.3 Flash EXL3 es una cuantizacion de 4 bits (4.0 bpw) en formato EXL3 del modelo Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16, un fine-tune de red-team de GLM-5.3-Flash desarrollado por Blackfrost AI y cuantizado por el usuario dakeldani. El modelo esta pensado para trabajo autorizado de red-team y pentesting, y acepta peticiones que un modelo stock rechaza. Con 87.811.119.966 parametros totales y una arquitectura MoE (mixture of experts) de 45 capas, ocupa unos 175,7 GB en 120 shards de safetensors, con ventana de contexto validada de hasta 1.048.576 tokens.

La cuantizacion solo afecta a los expertos enrutados (capas 3 a 44 y la capa MTP 45) mediante proyecciones gate_proj, up_proj y down_proj; el resto de tensores (atencion, expertos compartidos, MLP denso, embeddings, lm_head, normas y torre de vision) se conserva en BF16 sin cambios. El pack esta disenado para el stack TensorFold de GLM-5.3-Flash sobre dos NVIDIA DGX Spark (GB10) en paralelo (TP=2), y se sirve con un endpoint compatible con OpenAI.

Es relevante ahora porque demuestra la viabilidad de cuantizar a 4 bpw un modelo MoE de este tamano con perdida de calidad medida (KL de 0,014992 y 96,43% de acuerdo top-1 con la fuente BF16), y porque el modelo conserva capacidades de vision, thinking mode y tool calling en un contexto de un millon de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo GLM-5.3, 45 capas (3-44 MoE + capa MTP 45), con torre de vision |
| Parametros totales | 87.811.119.966 (~87,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (validado en TensorFold) |
| Tipos de cuantizacion | EXL3 4.0 bpw (codebook mcg); expertos enrutados a 4 bits, resto en BF16 (head_bits 16, embed_bits 16, vision_bits 16, mtp_bits 4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), 150.226 tensores en 120 shards, 175.622.979.576 B (~176 GB / 164 GiB) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 45 capas: capas 3 a 44 son capas MoE con 288 expertos y 3 proyecciones por capa, mas la capa 45 que corresponde al MTP (multi-token prediction). Se conservan en BF16 la atencion, los expertos compartidos, el MLP denso, los embeddings, lm_head, eh_proj, las normas y la torre de vision. La cuantizacion se aplico directamente desde BF16 a los expertos enrutados, con lo que hubo un solo redondeo.

La cuantizacion se realizo con exllamav3 v1.6.6, script convert.py y receta experts4.yaml (target_bpw 4.0, "*" a 16, expertos a 4), calibracion stock, con los ajustes --bits 4.0 --codebook mcg --head_bits 16 --embed_bits 16 --mtp_bits 4 --vision_bits 16 --cal_rows 250 --cal_cols 2048. El layout es TensorFold GLM EXL3: trellis I16 [K/16, N/16, 64], suh/svh F16 y marcador .mcg I32 0xCBAC1FED; el .weight de los expertos no existe. Los datos de entrenamiento del modelo fuente (numero de tokens, composicion, RLHF/DPO) no estan disponibles en la informacion proporcionada. Se indica que el fine-tune de red-team proviene de GLM-5.3-Flash (zai-org/GLM-5.3-Flash-BF16).

## Capacidades

- Generacion de texto conversacional en ingles, con plantilla de chat RED-SNOW que inserta un system prompt de operador.
- Razonamiento en modo thinking (thinking on/off) y tool calling forzado.
- Comprension de imagenes: torre de vision conservada en BF16 y prueba con prompt de imagen PNG validada.
- Capacidad de red-team y pentesting autorizado: acepta peticiones que un modelo stock rechaza.
- Arquitectura MoE con prediccion multi-token (MTP) en la capa 45.
- Soporte de contexto muy largo, hasta 1.048.576 tokens.
- Multi-turno y conversacion; no consta soporte multilingue detallado.

## Casos de uso

- Investigacion de seguridad ofensiva autorizada: el modelo esta disenado para red-team y pentesting, y responde a peticiones que un modelo stock rechaza, por lo que sirve como asistente especializado en analisis de vulnerabilidades y simulacion de adversarios.
- Analisis de codigo y revisiones de seguridad en pipelines: integrable via endpoint compatible con OpenAI y tool calling para automatizar tareas de auditoria de codigo.
- Analisis de imagenes como capturas de pantalla o diagramas de red: la torre de vision en BF16 permite interpretar prompts con imagenes PNG en tareas de documentacion o diagnostico.
- Evaluacion de contextos largos: con 1.048.576 tokens validados es adecuado para procesar repositorios, volumines de logs o manuales extensos completos en una sola llamada.
- Razonamiento multi-paso con el modo thinking: para tareas de planificacion de pruebas y resolucion de problemas encadenados.
- Simulacion de conversaciones rigurosas: la plantilla de chat con system prompt de operador esta pensada para sesiones de red-team con roles fijados.
- Despliegue en entornos locales GPU: en dos DGX Spark (GB10, TP=2) con TensorFold, con latencia medida (TTFT 388,8 ms y 35,41 tok/s por stream en concurrencia 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Se dispone, en cambio, de metricas de fidelidad de la cuantizacion frente a la fuente BF16 (panel hidden-form, 25 contextos de 2.048 tokens, 51.175 posiciones puntuadas, KLD fp64 sobre vocabulario completo):

| Metrica | Valor |
|---|---|
| KL divergence (fuente -> cuant) | 0,014992 |
| Top-1 token agreement | 96,43% |
| KL por token, mediana / p95 / p99 / p99.9 / max | 0,000887 / 0,05466 / 0,21781 / 1,14977 / 4,77395 |

Rendimiento en dos DGX Sparks (TP=2), 2026-12-26 UTC:

| Concurrencia | Decode tok/s por stream | Agregado tok/s | TTFT ms |
|---:|---:|---:|---:|
| 1 | 35,41 | 35,41 | 388,8 |
| 2 | 19,25 | 38,05 | 600,8 |
| 3 | 15,63 | 45,99 | 798,9 |
| 4 | 13,63 | 52,76 | 1017,0 |

Prefill (TTFT method, 3 muestras, 2 a 65k):

| Prompt tokens | Prefill tok/s |
|---:|---:|
| 4.294 | 1.471,78 |
| 8.390 | 1.399,3 |
| 16.579 | 1.360,44 |
| 32.966 | 1.337,25 |
| 65.736 | 1.323,0 |

Calidad (benchmark Sparkdash):

| Categoria | Aprobados | Total | % | 95% CI |
|---|---:|---:|---:|---|
| qa | 149 | 150 | 99,3 | 96,3-99,9 |
| reason | 198 | 200 | 99,5 | 97,2-99,9 |
| arith | 198 | 200 | 99,0 | 96,4-99,7 |
| track | 65 | 86 | 92,9 | 84,3-96,9 |
| Overall | | | 97,7 | 95,9-99,1 |

## Requisitos de hardware

- VRAM estimada: 83,61 GiB por rank en configuracion TP=2, con 4 streams y contexto de 1.048.576 tokens.
- GPU recomendadas: NVIDIA DGX Spark (GB10), dos nodos en TP=2. No se indica soporte para A100, H100, RTX 4090 ni consumer GPU.
- No consta que quepa en consumer GPU; el repo pesa 175,7 GB y el despliegue validado requiere dos DGX Spark.
- Opciones de despliegue: TensorFold v1.4.10 (validado), recipe red-snow-5.3-flash-dgx-spark-tp2, endpoint compatible con OpenAI en http://<head>:8888/v1. Carga del checkpoint en 147-154 s con digest cacheado (225 s en primera ejecucion); 83,61 GiB por rank, 4 streams.
- Throughput y latencia: decode de 35,41 tok/s por stream a concurrencia 1 (38,05 tok/s agregado a concurrencia 2); prefill entre 1.471,78 tok/s (4.294 tokens) y 1.323,0 tok/s (65.736 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| red-snow-5.3-flash-exl3 (este) | 87,8B totales | 1.048.576 | Fidelidad 96,43% top-1 frente a BF16; 97,7% Sparkdash | MIT | Hugging Face |
| Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16 | no disponible | no disponible | fuente BF16 de referencia | no disponible | Hugging Face |
| zai-org/GLM-5.3-Flash-BF16 | no disponible | no disponible | no disponible | MIT | Hugging Face |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark | no disponible | no disponible | no disponible | MIT | GitHub |

No se dispone de datos de benchmarks comparativos de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de lenguaje; en el panel de fidelidad la KL maxima por token alcanza 4,77395, con un p99.9 de 1,14977.
- El modelo esta disenado para red-team y acepta peticiones que modelos stock rechazan; su uso requiere autorizacion explicita y responsabilidad del operador.
- Solo estan cuantizados los expertos enrutados; cualquier integracion que asuma pesos integramente en 4 bits no es compatible.
- No consta informacion sobre idiomas soportados ni sobre limites de idioma; la plantilla de chat inserta un system prompt de operador especifico de RED-SNOW, lo que puede alterar el comportamiento esperado.
- La licencia es MIT (heredada del modelo fuente y de GLM-5.3-Flash), por lo que el uso comercial esta permitido en los terminos de MIT, aunque el contenido red-team puede conllevar obligaciones regulatorias segun jurisdiccion.
- Requiere hardware especifico (dos DGX Spark GB10, driver R580+, enlace directo) y TensorFold; el despliegue en vLLM, llama.cpp u Ollama no esta documentado.
- El modelo no incluye el .weight de los expertos, lo que impide cargarlo con herramientas que esperen ese tensor.

## Enlaces

- Hugging Face: https://huggingface.co/dakeldani/red-snow-5.3-flash-exl3
- Modelo fuente: https://huggingface.co/Blackfrost-AI/RED-SNOW-5.3-FLASH-BF16
- TensorFold: https://github.com/ashhart/TensorFold
- Recipe de despliegue: https://github.com/dakeldani/red-snow-5.3-flash-dgx-spark-tp2
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Recipe de referencia: https://github.com/sfxnz/GLM-5.3-Flash-EXL3-4bpw-TensorFold-2x-DGX-Spark
