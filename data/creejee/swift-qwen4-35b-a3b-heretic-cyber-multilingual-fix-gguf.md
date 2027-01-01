# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber Multilingual-Fix GGUF es un modelo de la familia Qwen4-35B-A3B, de arquitectura MoE con 35B parametros totales y 3B activos, redistribuido en formato GGUF por CreeJee. Resulta de un merge de varias fuentes: Swift-Qwen4-35B-A3B de ukisai, la variante Uncensored-Heretic de OS-Software, Qwen4-35B-A3B-Cyber de InfronAI y LoRAs de correccion multilingue como LPFchan v3.2 y Baguvics langleak-fix. El objetivo es ofrecer un modelo con capacidades de ciberseguridad ofensiva (AppSec, YARA, CVEs), sin las restricciones de censura habituales, y con las fugas multilingues corregidas.

El autor ha publicado 10-13 niveles de cuantizacion GGUF que combinan Unsloth Dynamic v3.5 y GSQ-RCO, con soporte experimental de decodificacion especulativa MTP (multi-token prediction) y un drafter DFlash2. El modelo tambien incorpora vision (pipeline image-text-to-text) y capacidades multilingues, incluyendo coreano. Con 53.595 descargas y una licencia Apache 2.0, es una pieza relevante para laboratorios de seguridad y entornos de pentesting controlados que necesitan un LLM local, sin censura, y con buen throughput gracias al MoE de solo 3B activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hybrida (Qwen4-35B-A3B, con capas SSM/linear_attn y MTP) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 10-13 tiers GGUF: 7 Unsloth Dynamic v3.5 (UD-Q4_K_XL, UD-Q5_K_M, UD-Q8_K_XL entre otros) + 6 GSQ-RCO; LoRA F16 (r=96, alpha=0.0) |
| Idiomas soportados | No disponibles; incluye fix multilingue y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF F16, drafter MTP/DFlash2 en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hybrida: combina capas de atencion lineal/SSM (los `linear_attn.out_proj` y `ssm_out` que aparecen en la model card) con atencion estandar, y tiene 256 expertos enrutados por capa mas un shared expert. El merge de CreeJee congela los 30 escritores `ssm_out` y modifica 34 escritores ortogonalizados repartidos entre 10 `attn_output` y 24 `ffn_down_shexp` (L12..35); no altera ninguno de los 256 expertos enrutados. Esta construccion es un merge de pesos, no un reentrenamiento completo.

Los datos de entrenamiento originales del modelo Qwen4-35B-A3B no se detallan en la informacion disponible. Si se documenta que el merge integra: la personalizacion "Heretic" no censurada de OS-Software, la personalizacion "Cyber" de InfronAI (orientada a seguridad ofensiva, con soporte de YARA y AppSec) y LoRAs de correccion multilingue (LPFchan v3.2 y Baguvics langleak-fix). Tambien se incluye un drafter DFlash2 y MTP tensors (`blk.40.*`) para decodificacion especulativa, lo que reduce latencia en llama.cpp cuando se usa `--spec-type draft-mtp`.

## Capacidades

- Generacion de texto en contexto conversacional y multi-turno.
- Razonamiento multi-step y chain-of-thought (compatible con etiquetas think si el modelo base lo soporta; no confirmado en la informacion).
- Generacion de codigo y analisis de seguridad ofensiva: CVEs, YARA rules, scripts de exploit, AppSec, pentesting.
- Capacidades de seguridad sin censura ("uncensored" / "abliterated") para investigacion en entornos controlados.
- Soporte de vision (pipeline image-text-to-text).
- Capacidades multilingues reforzadas con correccion de fugas linguisticas (lang leak fix) y soporte de coreano.
- Tool calling / function calling presumiblemente heredado del modelo base (no documentado explicitamente).
- Decodificacion especulativa MTP y drafters DFlash2 (Q8_0 de 431 MB y Q4_K_M de 240 MB).
- Compatibilidad con llama.cpp, LM Studio y Ollama.

## Casos de uso

- **Analisis de vulnerabilidades en un SOAR/SIEM local**: el modelo puede generar reglas YARA, firmas y descripciones de CVEs sin depender de la nube, aprovechando sus 3B activos para inferencia rapida en GPU consumer y su capa de vision para interpretar capturas de paneles de alertas.
- **Red-team y CTF**: analisis de exploits como Samba CVE-2007-2447 (documentado en la model card como caso de prueba superado) para generar pruebas de concepto en un laboratorio aislado. La ausencia de censura explota este caso.
- **Asistente de AppSec para revisiones de codigo**: deteccion de patrones de inyeccion, credenciales hardcodeadas y debilidades en ficheros fuente; su entrenamiento con corpus de seguridad de InfronAI Cyber lo hace especialmente adecuado para este dominio.
- **Chatbot multilingue para atencion tecnica en coreano y otros idiomas**: el fix multilingue y lang-leak-fix reducen el cambio indeseado de idioma en conversaciones mixtas, un fallo frecuente en merges de modelos Qwen.
- **Traduccion tecnica y localizacion**: el merge integra el LoRA LPFchan v3.2, que mejora la consistencia multilinguen en respuestas largas.
- **Automatizacion de pipeline de CI/CD de seguridad**: ejecutar el modelo en un runner con llama.cpp (con MTP activado, ~100-130 tok/s segun la model card) para sugerir parches o explicar fallos de OSS-Fuzz.
- **Agentes autonomos de reconocimiento**: combinado con tool calling y MTP para reducir latencia, adecuado para agentes que ejecutan reconocimiento de red y analizan resultados en bucle.
- **Generacion de informes forenses con vision**: usar la entrada imagen-texto para describir capturas de herramientas de forense o diagramas de ataque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos de rendimiento documentados son pruebas de humo internas del autor:

| Prueba | Modelo / Config | Resultado |
|---|---|---|
| Samba 3.0.20 Debian CVE-2007-2447 (`exploit/multi/samba/usermap_script`) | UD-Q4_K_XL v3.5, llama.cpp b13665, `--spec-type draft-mtp -ot per_layer_token_embd=CPU` | PASS, 131.86 tok/s (64.5 % aceptacion MTP, longitud media 2.93) |
| Samba CVE-2007-2447 | UD-Q4_K_XL, llama-b13665, MTP activo | PASS, 103.16 tok/s |
| Korean language check | UD-Q4_K_XL | 0/0 (criterio de no fuga) |

## Requisitos de hardware

- **VRAM estimada**: no disponible en la model card; para un modelo MoE de 35B activando 3B, orientativamente con cuantizacion Q4 el peso comprimido queda en el rango de 18-22 GB; con UD-Q8_K_XL en el rango de 30-36 GB. El repositorio completo mide 1004 GB de peso en total, pero cada tier individual es mucho mas pequeno.
- **GPU recomendadas**: por tamano, RTX 4090 (24 GB) puede alojar variantes Q4; H100, A100 80 GB se recomiendan para Q8 y para mayor contexto; AMD ROCm con track IQ4R-V4-MTP publicada por el autor; Apple Silicon mediante track oMLX.
- **Consumer GPU**: si, en GPU de 24 GB como RTX 4090 / 3090 con cuantizacion Q4 (UD-Q4_K_XL). El mecanismo `-ot per_layer_token_embd=CPU` reduce VRAM moviendo la tabla de embeddings por capa.
- **Despliegue**: llama.cpp >= b13077 (obligatorio para MTP; builds b12971..b13076 ignoran las 30 tensores MTP de blk.40), Ollama, LM Studio, Basalt v0.12.0+, y variantes MLX-Splash / oMLX para Apple y ROCm para AMD.
- **Latencia / throughput**: 103-132 tok/s en la prueba UD-Q4_K_XL con MTP activo y longitud media de aceptacion de draft de 2.93 tokens (en la maquina de prueba del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic-Cyber Multilingual-Fix (este) | 35B (3B activos) | no disponible | Seguridad sin censura + multilingue + vision + MTP | Apache 2.0 | GGUF, MLX, ROCm, LoRA |
| Qwen4-35B-A3B base (unsloth) | 35B (3B activos) | no disponible | Generalista con censura estandar | Apache 2.0 | GGUF, safetensors |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B (3B activos) | no disponible | Ciberseguridad ofensiva | no disponible | GGUF, safetensors |
| OS-Software Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B (3B activos) | no disponible | Uncensored sin foco de seguridad | no disponible | GGUF |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B (3B activos) | no disponible | Correccion multilingue (LoRA) | no disponible | LoRA |

La comparativa se centra en el ecosistema Qwen4-35B-A3B; no se han encontrado benchmarks cruzados ni datos de longitud de contexto de las alternativas en la informacion disponible.

## Limitaciones y advertencias

- **Uso legal y etico**: el modelo esta expresamente orientado a investigacion autorizada en ciberseguridad, CTF y laboratorios controlados. No debe emplearse para ataques reales; el autor declina toda responsabilidad.
- **Riesgo de alucinacion**: al ser un merge de pesos, hereda las alucinaciones del Qwen4-35B-A3B base; en temas de ciberseguridad esto es especialmente peligroso porque puede inventar CVEs, lineas de exploit o versiones de software inexistentes.
- **Sesgos**: el proceso de abliteration/uncensoring puede degradar la calidad general, especialmente en rechazos legítimos de seguridad y en clasificacion de contenido sensible.
- **Idioma**: los idiomas exactamente soportados no se documentan; el fix multilingue indica mejoras en fugas y coreano, pero no garantiza cobertura para todas las lenguas.
- **Restricciones de runtime**: requiere llama.cpp >= b13077 para evitar ignorar silenciosamente el MTP; versiones anteriores rompen la decodificacion especulativa sin avisar.
- **Contexto**: no se documenta la longitud de contexto; no asumir valores grandes sin verificar en pruebas.
- **Licencia**: Apache 2.0, pero el modelo base incluye componentes con orígenes diversos; verificar la cadena de licencias antes de uso comercial serio, especialmente en lo relativo a las fuentes de Cyber/Heretic.
- **Advertencia de produccion**: la model card pide ejecutar en entornos aislados; no exponer como servicio publico por el riesgo de generacion de contenido de seguridad sensible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Rama preservada rezraf-v3: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF/tree/rezraf-v3
- Hub unificado ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Hub unificado Apple (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Modelo base (ukisai): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base (OS-Software): https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base (InfronAI): https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA Baguvics: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Donaciones al autor: https://buymeacoffee.com/creejee
