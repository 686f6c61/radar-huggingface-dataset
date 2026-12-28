# jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202

## Resumen

WARMIND-1214 BVT v3.3 PAIR8K DUO v4.0 es un paquete de ejecución FLARE, firmado con Ed25519, publicado por el usuario jcartu sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y la cuantización QAD v2.2 de Festr. Se trata de una distribución de pesos MoE cuantizados a 2,6000 bits por peso (543,6 millones de parámetros totales según la model card) optimizada específicamente para dos GPU Blackwell RTX PRO 6000 de 96 GB (SM120) en configuración TP=2 y DCP=2 con KV cache íntegramente en VRAM.

Su relevancia radica en que combina una cuantización de muy baja precisión (2,600 bpw) con decodificación especulativa MTP-7 BVT v3.2, un pool de KV en VRAM de 4,49 millones de tokens, visión multimodal nativa y un mecanismo de dirección por petición («DUO steering») sin recarga del modelo. La model card reporta métricas medidas en hardware real: prefill en frío de 128K a 34.371 tok/s, decodificación de 270,4 tok/s con C=1 y 1.376,5 tok/s con C=16, y un KL OOD15 de 0,02582.

Está pensado para despliegues de inferencia local de alta concurrencia sobre hardware de gama profesional Blackwell, no para GPUs de consumo. La licencia declarada es MIT y el formato de pesos es safetensors, con un tamaño de repositorio de 402,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (DeepSeek-V4.1-Flash-1214) con espina dorsal no-MoE reentrenada, integración multimodal y decodificación especulativa MTP-7 BVT v3.2 |
| Parametros totales | 543,6B (cifra declarada en la model card; recuento de parámetros no verificado por Hugging Face) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (según el sobre de servicio declarado) |
| Tipos de cuantizacion | QAD v2.2 PAIR8K a 2,6000 bits por peso (8-bit en el tag del repositorio, con perfiles cuantizados QAD) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería y runtime: flare >= v0.7.9) |

Otros datos técnicos relevantes de la ficha del repositorio:

| Parametro | Valor |
|---|---|
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Modelo base de cuantización | local-inference-lab/DeepSeek-V4.1-Flash-1214-BVT33-PAIR8K-2.60bpw-FLARE |
| Perfil de despliegue | gb202-tp2-dcp2 (TP=2, DCP=2, VRAM pura) |
| Firma | Ed25519 de producción, 4 firmas verificadas, publicador jcartu |
| SHA-256 de model.safetensors | 066b73618ab005898eb74d0a9a07594e7311de222f67a0b3defb9a3c70d587b9 |
| Sobre de servicio | C=16, spec_cap=64, spec_budget=48 (MTP-7 con anchos 1..8), prefill_chunk=8.192, image_concurrency=4 |
| KV en GPU | 4,49 millones de tokens (175.000 más que el PAIR8K de origen) |
| Hardware verificado | 2x 96 GB Blackwell RTX PRO 6000 (SM120) + 188,8 GiB de nivel Engram en RAM de host o caché en disco |
| Tamaño del repositorio | 402,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una cuantización de DeepSeek-V4.1-Flash-1214, un MoE multimodal con capacidades de visión nativa de cuatro vías y salida image-text-to-text. WARMIND v4.0 combina los pesos MoE completos de 543,6B de Festr cuantizados con QAD v2.2 PAIR8K a 2,6000 bpw, la espina dorsal no-MoE reentrenada, un banco de borradores especulativos MTP-7 BVT v3.2 pre-codificado y un bypass post-FFN de etapa 3. El mecanismo DCP=2 gestiona la KV cache íntegramente en VRAM.

En cuanto al entrenamiento, la model card no detalla la composición del dataset, el número de tokens ni si hubo RLHF o DPO sobre el modelo base. Lo que sí se documenta es el proceso de cuantización: los números de KL de la cuantización de origen se atribuyen a la ejecución QAD v2.2 de Festr, con un KL OOD15 de 0,02582. La decodificación especulativa MTP-7 cubre anchos de 1 a 8 borradores y un presupuesto de especulación de 48. El runtime FLARE se encarga de la dirección inline por petición mediante el parámetro steering_scale, sin recargar el modelo en memoria.

## Capacidades

- Generación de texto y razonamiento: la model card reporta un 91,92% en GPQA con los pesos cuantizados.
- Capacidad multimodal de imagen a texto: visión nativa de cuatro vías y concurrencia de imagen de 4.
- Contexto extenso: ventana de hasta 1.048.576 tokens con KV en VRAM de 4,49 millones de tokens, y pruebas NIAH de 60/60 según la model card.
- Decodificación especulativa: banco MTP-7 BVT v3.2 pre-codificado para reducir latencia.
- Dirección por petición (DUO steering): permite ajustar el comportamiento del modelo en línea mediante steering_scale sin recargar pesos.
- Razonamiento de varios pasos y modos de «thinking»: la model card del repositorio no documenta etiquetas think explícitas; no disponible como capacidad verificada.
- Tool calling / function calling: no documentado en la información disponible.
- Capacidades de agentes: no documentadas explícitamente; el modelo base es un MoE de razonamiento, pero no hay datos de evaluación de agentes en la ficha.
- Idiomas: el repositorio no declara idiomas soportados.

## Casos de uso

- Atención al cliente con contexto masivo: los 1.048.576 tokens de ventana y 4,49 millones de tokens de KV en VRAM permiten mantener conversaciones de larga duración con historiales e imágenes adjuntas sin truncar el contexto.
- Generación de código en producción sobre hardware local: la model card reporta 355,1 tok/s en flujo único de codificación en vivo; el despliegue TP=2 sobre dos GPU Blackwell puede servir peticiones de autocompletado con baja latencia.
- Análisis de documentos extensos con imagen: el pipeline image-text-to-text permite procesar informes, documentación técnica y capturas en un mismo flujo, con concurrencia de imagen de 4.
- Servicio batch de alta concurrencia: con C=16 y 1.376,5 tok/s agregados en decodificación, es adecuado para colas de peticiones en entornos internos con varias decenas de usuarios simultáneos.
- Investigación con ajuste de comportamiento por petición: el DUO steering permite evaluar variantes de tono o restricciones por petición sin desplegar instancias separadas del modelo.
- Prototipado de agentes de visión y lenguaje: la combinación de visión nativa y contexto de un millón de tokens encaja en tareas de inspección de documentos, capturas de pantalla y razonamiento multimodal exploratorio.
- Despliegue on-premise con requisitos de privacidad: al ejecutarse en GPU locales con licencia MIT, encaja en organizaciones que no pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

Datos tomados de la model card (mediciones realizadas sobre 2x 96 GB SM120, gb202-tp2-dcp2, VRAM pura):

| Métrica | WARMIND-1214 v4.0 | Stock PAIR8K 2.600 (Festr) | BVT v3.2 2.500 QAD (Festr) | TrellisMX v8 2.500 QAD (Festr) | WARMIND-1214 v3.5.1 |
|---|---:|---:|---:|---:|---:|
| KL OOD15 (origen) | 0,02582 | 0,02582 | 0,03536 | 0,03321 | PTQ |
| GPQA | 91,92% | no disponible | no disponible | no disponible | 93,94% |
| Prefill en frío 128K | 34.371 tok/s (3,813 s) | 31.805 tok/s (4,14 s) | 32.300 tok/s | 30.700 tok/s | 33.689 tok/s (3,89 s) |
| Decode C=1 (0K/128K) | 270,4 / 274,2 | 269,8 / 252,5 (32K) | N/R | 251,1 (0K) | 274,7 / 272,5 |
| Decode C=8 (0K/128K) | 930,1 / 934,5 | 975,5 / 992,2 (32K) | N/R | 839,6 (0K) | 996,9 / 983,4 |
| Decode C=16 (0K/128K) | 1.376,5 / 1.375,0 | 1.428,5 / 1.439,7 (32K) | 1.531 / 1.505 (32K) | 992,0 / 1.036 (32K) | 1.483,4 / 1.441,9 |
| KV en GPU (tokens) | 4,49M | 4,31M | 10,98M | 6,84M | 16,63M |
| Soak (Est/Hot/LAVD/Vis) | 30/30 · 30/30 · 10/10 · 12/12 + 60/60 NIAH | 30/30 · 30/30 · 10/10 · 12/12 | 30/30 · 30/30 · 10/10 · 12/12 | 29/30 · 30/30 · 10/10 · 12/12 | 0 loops (93,5K), 12/12 Vis |
| DUO inline | 8/8 (89->0/100, 100% XSTest safe) | no | no | no | 8/8 (90->1/100) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware verificado: 2x RTX PRO 6000 Blackwell de 96 GB (SM120) en configuración TP=2 y DCP=2, más 188,8 GiB de nivel Engram en RAM de host o caché en disco.
- VRAM estimada: el paquete está diseñado para 192 GB totales en dos GPU; no se documentan perfiles para menos memoria.
- No cabe en GPU de consumo: no hay configuración probada para RTX 4090 u otras tarjetas domésticas; el tamaño del repositorio (402,5 GB) y la exigencia de SM120 lo descartan.
- GPUs recomendadas: RTX PRO 6000 Blackwell (96 GB) en par; la model card menciona también configuraciones de 3x o 4x 96 GB para la variante CSF v3.5.
- Opciones de despliegue: runtime flare >= v0.7.9 con perfil gb202-tp2-dcp2; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 34.371 tok/s de prefill en frío con 128K (TTFT de 3,813 s), 270,4 tok/s en C=1, 930,1 tok/s en C=8 y 1.376,5 tok/s en C=16; 355,1 tok/s declarados en codificación de flujo único.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 v4.0 (este) | 543,6B MoE (declarado) | 1.048.576 | KL 0,02582; 34.371 tok/s prefill 128K; 1.376,5 tok/s C=16 | MIT | Hugging Face (jcartu) |
| WARMIND-1214 v3.5.1 (Eidonix BVT v3.1) | mismo modelo base | 1.048.576 | 93,94% GPQA; KV 16,63M; C=32 | no disponible en la ficha | Hugging Face (jcartu) |
| Stock PAIR8K 2.600 (Festr) | 543,6B MoE | 1.048.576 | KL 0,02582; 1.428,5 tok/s C=16; KV 4,31M | no disponible | Hugging Face (local-inference-lab) |
| BVT v3.2 2.500 QAD (Festr) | 543,6B MoE | 1.048.576 | KL 0,03536; 1.531 tok/s C=16; KV 10,98M | no disponible | Hugging Face (local-inference-lab) |
| TrellisMX v8 2.500 QAD (Festr) | 543,6B MoE | 1.048.576 | KL 0,03321; 992,0 tok/s C=16 | no disponible | Hugging Face (local-inference-lab) |

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por Hugging Face; las cifras de tamaño proceden de la model card del autor.
- El modelo está atado a un runtime y hardware muy concretos: flare >= v0.7.9, GPUs Blackwell SM120 (RTX PRO 6000 de 96 GB) y un nivel Engram de 188,8 GiB en RAM o disco. Fuera de ese entorno no hay garantía de funcionamiento.
- La cuantización a 2,6000 bpw introduce pérdida de precisión; la model card reporta un KL OOD15 de 0,02582, pero no compara con el modelo en precisión completa.
- No se documentan idiomas soportados, por lo que el rendimiento multilingüe no puede evaluarse con la información disponible.
- No hay datos sobre sesgos, alucinación ni evaluaciones de seguridad más allá de la referencia a XSTest en el informe de DUO steering.
- La licencia MIT se declara en el repositorio, pero la model card no aclara si las restricciones del modelo base DeepSeek-V4.1-Flash-1214 se heredan en la práctica para uso comercial; conviene verificar la licencia del modelo base antes de producción.
- El tamaño del repositorio (402,5 GB) y los requisitos de hardware hacen inviable el despliegue en entornos fuera de centros de datos con GPU de gama profesional Blackwell.
- No se documenta soporte de tool calling, agentes ni etiquetas think, por lo que estos casos de uso no están verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio WARMIND Hub: https://github.com/jcartu/WARMIND
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Registro de benchmark lil-bench (standard/1): https://docker.local-inference-lab.ai/bench/runs/XYL96f-hF5pD
- Variante relacionada WARMIND-1214 v3.5.1: https://huggingface.co/jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202
