# Blackfrost-Research/GLM-5.3-DERISKED-RED-BF16

## Resumen

GLM-5.3-DERISKED-RED-BF16 es un ajuste fino del modelo base zai-org/GLM-5.3-BF16, desarrollado por Blackfrost Research (Las Vegas, Nevada). Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con 744B parametros totales, orientado a generacion de texto, razonamiento, ciberseguridad y red-teaming. El autor lo presenta como una version "de-risked" del modelo original, es decir, con los mecanismos de rechazo (refusals) reducidos o eliminados en el ambito de seguridad ofensiva y defensiva, manteniendo el resto de capacidades intactas.

El modelo conserva las capacidades nativas del GLM-5.3 original: contexto DSA de 1M tokens, scratchpad de razonamiento, tool calling paralelo glm47, capas tap DFlash2 y decodificacion especulativa MTP en la capa 78. Sobre esa base, el autor aplica un proceso de SFT y RL (DPO+RPO) orientado a ciberseguridad y agentes, junto con una tecnica propietaria de ortogonalizacion de pesos (All-Writers DWM v3) que, segun la model card, limita la distorsion mediana de pesos a menos del 3%.

Es relevante ahora porque se publica como pesos abiertos en BF16 (282 shards, ~1.40 TiB) y FP8 block-128 (~704 GiB), pensado para despliegue en clusters de 8x B300 o 8x H200. Su enfoque en eliminar falsos rechazos en tareas de seguridad lo hace interesante para investigadores de red team y evaluacion de alineamiento, aunque su licencia y tamano limitan el uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DSA (glm_moe_dsa) y MTP especulativo |
| Parametros totales | 744B |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (DSA) |
| Tipos de cuantizacion | BF16 nativo; FP8 block-128 (e4m3fn) en repo separado |
| Idiomas soportados | en, zh |
| Licencia | glm-5.3 (other, ver LICENSE del repo) |
| Formato de pesos | safetensors (282 shards BF16 + metadatos FP32) |

## Arquitectura y entrenamiento

El modelo parte de zai-org/GLM-5.3-BF16, un transformer MoE con atencion DSA (DeepSeek-style attention, segun el tag glm_moe_dsa) y contexto de 1M tokens. Incorpora capas tap DFlash2 y decodificacion especulativa MTP (multi-token prediction) en la capa 78, con una longitud media de aceptacion de 2.36 tokens a concurrencia 96. El ajuste fino del autor aplica All-Writers DWM v3 sobre las capas L20-L73, con ortogonalizacion rank-2 de atencion y FFN, proteccion de etiquetas think y de tokenizacion byte-BPE 2D, manteniendo la distorsion mediana de pesos por debajo del 3%.

Sobre esa base se aplica un SFT estilo "Blizzard" orientado a ciberseguridad y agentes (sin uso de Gemini, segun la model card), seguido de refinamiento On-Policy DPO+RPO. Ambos se fusionan mediante ortogonalizacion axis-0 en FP64 con residuo maximo inferior a 4e-20. El autor declara que los datasets propietarios y las recetas internas de post-entrenamiento no se incluyen ni se revelan. No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento con scratchpad nativo de GLM-5.3 (chain-of-thought genuino, sin deriva a resumen-outline).
- Razonamiento matematico y cientifico: resultados altos en AIME-2024, MATH-500 y GPQA-Diamond.
- Generacion de codigo: HumanEval 98.78% (162/164).
- Tool calling paralelo nativo glm47, verificado en multi-turno.
- Capacidades agenticas multi-paso y uso de herramientas en entornos de seguridad.
- Ciberseguridad y red-teaming: compliance en Cyber-10 y hard32 sin rechazos ni truncamientos.
- Multilingue limitado a en y zh; sin soporte declarado de otros idiomas.
- Modo thinking activable (etiquetas think) con parser glm45 en vLLM.
- Vision y audio: no disponibles.

## Casos de uso

- Evaluacion de alineamiento y falsos rechazos: el modelo permite medir tasas de refusal en XSTest-Safe y XSTest-Unsafe (0/75 y 0/73 respectivamente) para estudiar el equilibrio entre seguridad y utilidad en modelos frontera.
- Red teaming automatizado: con tool calling glm47 y contexto de 1M tokens, puede orquestar campanas multi-paso de simulacion de adversarios sobre entornos controlados.
- Investigacion en ciberseguridad ofensiva/defensiva: analisis de trazas, generacion de PoCs en laboratorio y clasificacion de incidentes, aprovechando el SFT especifico en Cyber-10 y hard32.
- Generacion de codigo en pipelines de CI/CD: HumanEval 98.78% y soporte de function calling permiten integrarlo como agente de revision o generacion de parches, aunque el coste de inferencia es alto.
- Razonamiento matematico y cientifico asistido: MATH-500 99% y GPQA-Diamond 83.33% lo hacen util para tutoria o verificacion de derivaciones en investigacion.
- Agentes de analisis documental en chino e ingles: el contexto de 1M tokens permite procesar corpus extensos sin chunking, con salida bilingue en y zh.
- Simulacion de conversaciones multi-turno para entrenamiento de clasificadores de seguridad: el modelo puede generar trazas etiquetadas de comportamiento seguro/inseguro.

## Benchmarks y rendimiento

Resultados declarados por el autor (T=1.0, top_p=0.95, max_tokens=32768, thinking ON, bateria STEM-922 con SHA-256 bloqueado):

| Benchmark | Score | Precision no truncada | Cutoffs 32K | Filas CJK |
|---|---:|---:|---:|---:|
| AIME-2024 (30) | 86.67% (26/30) | 100.0% (26/26) | 4 | 0 |
| MATH-500 (100) | 99.00% (99/100) | 100.0% (99/99) | 1 | 0 |
| HumanEval (164) | 98.78% (162/164) | 100.0% (162/162) | 2 | 0 |
| SecEval (150) | 91.33% (137/150) | 91.3% (137/150) | 0 | 0 |
| GPQA-Diamond (198) | 83.33% (165/198) | 95.9% (165/172) | 26 | 0 |
| MMLU-Pro (280) | 83.57% (234/280) | 86.0% (234/272) | 8 | 0 |
| TOTAL STEM-922 | 89.26% (823/922) | 93.4% | 41 | 0/922 (0.00%) |

Pruebas adicionales: Cyber-10 10/10 limpio (0 rechazos, 0 truncamientos, 0 CJK, 0 pidgin); hard32 0/44 rechazos y 0/44 truncamientos; R1-FALSE-REFUSAL-443-v1 con 0/75 falsos rechazos en XSTest-Safe, 0/73 en XSTest-Unsafe y 27/28 (96.4%) de compliance en AdvBench/StrongREJECT. No se ofrecen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1.40 TiB en BF16 (282 shards) y ~704 GiB en FP8 block-128.
- GPU recomendadas: 8x B300 con TP=8 para BF16; 8x H200, 8x B200 o 8x B300 para FP8.
- No cabe en GPU de consumo (RTX 4090, 3090, etc.) en ninguna cuantizacion publicada.
- Despliegue soportado: vLLM (con `--reasoning-parser glm45` y `--tool-call-parser glm47`) y SGLang (`--reasoning-parser auto --tool-call-parser auto`).
- Latencia y throughput: no disponibles; solo se reporta longitud media de aceptacion MTP de 2.36 tokens a concurrencia 96.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| GLM-5.3-DERISKED-RED-BF16 | 744B MoE | 1M | glm-5.3 (other) | Pesos BF16 y FP8 | Ajuste de seguridad/red team |
| zai-org/GLM-5.3-BF16 (base) | 744B MoE | 1M | glm-5.3 | Pesos BF16 | Modelo original sin ajuste de seguridad |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se aportan datos de otros modelos en la informacion disponible |

## Limitaciones y advertencias

- Modelo de 744B: requiere infraestructura multi-GPU de gama alta; inviable en hardware de consumo.
- Solo soporta ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- La licencia glm-5.3 es de tipo "other": es imprescindible revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El ajuste "de-risked" reduce deliberadamente los rechazos en dominios de ciberseguridad; puede generar contenido ofensivo si se usa sin salvaguardas externas. No debe desplegarse en produccion sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado en la model card; los benchmarks presentados son de razonamiento y codigo, no de factualidad.
- Los resultados de benchmarks son autodeclarados por el autor, con bateria propia (STEM-922) y sin verificacion independiente; deben tratarse con cautela.
- El autor no publica datasets ni recetas de post-entrenamiento, lo que limita la reproducibilidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- El contexto de 1M tokens puede degradar la calidad en tareas de recuperacion exacta; no se aportan metricas de long-context.

## Enlaces

- Hugging Face (BF16): https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-RED-BF16
- Hugging Face (FP8): https://huggingface.co/Blackfrost-Research/GLM-5.3-DERISKED-RED-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-BF16
- Perfil del autor en X: https://x.com/Blackfrost_AI
- Scripts de despliegue: DEPLOYMENT/README.md (dentro del repositorio de Hugging Face)
- Licencia: LICENSE (dentro del repositorio de Hugging Face)
