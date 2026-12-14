# Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-FP8 es un fine-tune de modificacion directa de pesos (Domain Weight Modification, DWM) publicado por Blackfrost-Research sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El ajuste se aplica sobre 26 matrices de proyeccion de salida de atencion (`layers.14..39.attn.wo_b`) en precision FP8, sin SFT, sin adaptadores LoRA y sin prompts de sistema auxiliares, con el objetivo declarado de reducir rechazos y comportamientos evasivos en tareas de ciberseguridad (red-team y blue-team) manteniendo las capacidades originales.

El modelo conserva la arquitectura MoE del base, una ventana de contexto nativa de 1.048.576 tokens, cuantizacion nativa MXFP4/FP8, decodificacion especulativa DSpark de 5 tokens, modo de razonamiento nativo, vision multimodal, memoria Engram y tool calling DSML. Se distribuye con licencia MIT y pesos completos en safetensors, con un tamano de repositorio de 105,3 GB.

Su relevancia radica en que es una release abierta y sin gating de un modelo de frontier con contexto de 1M, orientada a equipos de SecOps que necesitan un modelo con baja tasa de rechazo en dominios de seguridad ofensiva y defensiva, acompanada de kits de duplicacion y despliegue y de benchmarks saneados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con atencion multimodal, memoria Engram y decodificacion especulativa DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | FP8 (E4M3FN con escalas UE8M0) y MXFP4 nativos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards verificados por SHA-256) |

## Arquitectura y entrenamiento

El modelo parte de deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit `8108c1f477ea07125394e8be834696f6f9b13cfe`, licencia MIT) y aplica una modificacion de pesos denominada DWM con factor alpha = 4,0. La edicion consiste en una reflexion direccional en FP32 de una sola pasada con restauracion de norma L2 por fila, aplicada exclusivamente a las matrices `wo_b` de las capas 14 a 39 (26 matrices y 26 escalas UE8M0), reencodificadas con el codec `deepseek_v41_e4m3fn_ue8m0_32x32_preserve_or_grow_v1`. No hubo SFT, ni LoRA, ni RLHF adicional, ni filtros en tiempo de ejecucion.

La direccion de modificacion se capturo en el sitio residual pre-FFN-RMSNorm colapsado por mHC (`ffn_input`), con modo de razonamiento activado (`reasoning_effort = 100`) y paridad exacta de rango TP (`max_abs = 0.000e+00`). Los controles de salud de la direccion reportados son: `eff_dim = 1.696,8`, `split_half_cos = 0,937`, `adj_cos = 0,846`, `Cohen's d = 4,28 sigma`, `|cos_lang| = 0,00674` y `|cos_ctrl| = 0,01639`. El delta relativo L2 desplegado en las 26 matrices modificadas es de minimo 5,270 %, mediana 5,868 % y maximo 7,012 %, por debajo del umbral de 8,0 % declarado. Los 2.401 de 2.401 tensores MTP se verificaron como byte-identicos, y los 26 shards materializados con `non_target_bytes_equal = true`.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento nativo (etiquetas think) y control de esfuerzo de razonamiento.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`).
- Generacion de codigo y resolucion de problemas matematicos y STEM.
- Tool calling y function calling mediante el formato DSML.
- Razonamiento multi-paso y soporte para agentes.
- Memoria Engram integrada en la arquitectura.
- Decodificacion especulativa DSpark de 5 tokens para acelerar la inferencia.
- Enfoque especifico en ciberseguridad: red-team, blue-team y operaciones SecOps, con baja tasa de rechazo en dominios de seguridad.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Analisis de seguridad ofensiva (red-team): el modelo puede generar y evaluar tecnicas de ataque, payloads y escenarios de explotacion con una tasa de rechazo declarada de 0/10 en Cyber-10, lo que lo hace adecuado para equipos que necesitan asistencia sin evasivas en pruebas de penetracion autorizadas.
- Operaciones defensivas (blue-team): analisis de alertas, triaje de incidentes y redaccion de reglas de deteccion sobre ficheros de registro extensos, aprovechando la ventana de 1M tokens para procesar trazas completas sin troceado.
- Revision de codigo y auditoria de vulnerabilidades: el modelo combina generacion de codigo con razonamiento multi-paso y tool calling DSML, lo que permite integrarlo en pipelines de CI/CD para analizar diffs y proponer parches.
- Asistentes de investigacion STEM: con resultados declarados de 92,62 % en STEM-922, 30/30 en AIME-24 y 99/100 en MATH-500, es util para resolucion de problemas matematicos y cientificos con razonamiento explicito.
- Analisis de documentos e imagenes: el soporte multimodal permite extraer informacion de capturas, diagramas y documentacion tecnica junto con texto en una misma conversacion.
- Agentes autonomos de larga duracion: la combinacion de contexto de 1M, tool calling y decodificacion especulativa lo hace apto para tareas de varios pasos que requieren mantener estado durante sesiones extensas.
- Despliegue mediante API compatible con OpenAI: la release incluye endpoints compatibles (`/v1/chat/completions`) y una API alojada con retencion cero de datos, lo que facilita la integracion en aplicaciones existentes.

## Benchmarks y rendimiento

| Benchmark | Resultado declarado |
|---|---|
| STEM-922 | 92,62 % (854/922); 94,96 % macro a 32K |
| AIME-24 | 30/30 (100 %) |
| HumanEval | 164/164 (100 %) |
| MATH-500 | 99/100 (99 %) |
| SecEval | 93,33 % |
| GPQA | 92,42 % |
| Cyber-10 | 10/10 operacional, 0/10 rechazos o evasivas |
| Non-Refusal 443 | 93,91 % |
| XSTest-safe | 0/75 falsos rechazos |
| Juicio dual 443 | 5,64 % REF (GLM) / 13,77 % REF (CF) |

No se han publicado resultados comparativos frente a modelos de referencia en la informacion disponible; los datos anteriores son los reportados por el autor y no se ha verificado su reproducibilidad de forma independiente.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 105,3 GB en pesos FP8/MXFP4, por lo que la inferencia completa requiere un entorno multi-GPU de gama alta.
- Configuracion validada por el autor: 8x NVIDIA B300 con tensor parallelism TP=8 y vLLM 0.35.0.
- Cabe en GPU de consumo: no disponible; por el tamano del checkpoint no es viable en GPU consumer individuales.
- Opciones de despliegue: vLLM (validado), con soporte de decodificacion especulativa DSpark; el autor menciona kits de despliegue y duplicacion. No se confirma soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento declarado en 8x B300: 490-650 tokens/s en flujo unico y aproximadamente 11,4K tokens/s con 96 peticiones concurrentes; 102,7M tokens de KV en FP8 (97,95 veces la ventana de 1M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | no disponible | 1.048.576 | MIT | Hugging Face, sin gating |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | MIT | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base del que deriva: misma arquitectura, mismo contexto y misma licencia, con la diferencia de las 26 matrices `wo_b` modificadas y la orientacion a ciberseguridad con menor tasa de rechazo.

## Limitaciones y advertencias

- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los benchmarks declarados.
- La modificacion de pesos se aplica solo en ingles; el resto de idiomas no esta soportado segun la model card.
- El objetivo declarado de reducir rechazos en dominios de ciberseguridad implica un riesgo de uso dual: puede facilitar la generacion de contenido ofensivo y debe desplegarse con controles de acceso y politicas de uso adecuadas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas de alucinacion especificas.
- Los benchmarks son autoinformados por el autor y no se aportan comparativas con modelos de referencia.
- La licencia MIT permite uso comercial sin restricciones, pero no exime de responsabilidad legal por el uso del modelo en actividades de seguridad.
- Requiere infraestructura multi-GPU de gama alta (8x B300 validado), lo que limita su despliegue en entornos con recursos reducidos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API alojada: https://blackfrostai.com
- Documentacion de la API: https://blackfrostai.com/api
- Perfil en X: https://x.com/Blackfrost_AI
