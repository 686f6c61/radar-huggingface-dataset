# hletrd/Cyber-Frost-35B-GGUF

## Resumen

Cyber-Frost-35B-GGUF es la versión cuantizada en formato GGUF para llama.cpp del modelo Cyber-Frost-35B de Blackfrost AI, un modelo especializado en ciberseguridad derivado de Qwen4-35B-A3B. Lo publica el usuario hletrd (Jiyong Youn, Xylolabs Inc.) bajo licencia Apache-2.0 y está pensado para inferencia local y despliegues con llama-server.

El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales, de los cuales 3.000 millones están activos por token, con contexto nativo de 1.048.576 tokens y capacidades de visión preservadas. El repositorio GGUF incluye además proyectores multimodales en BF16 y Q8_0 para el pipeline image-text-to-text.

Su relevancia radica en que permite ejecutar un modelo de dominio (ciberseguridad) con capacidades de razonamiento, visión y tool calling en hardware de consumo o servidores modestos mediante cuantización agresiva, manteniendo una fidelidad verificada frente al modelo BF16 original con métricas de divergencia KL y acuerdos top-1 publicadas por el autor de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen4-35B-A3B, con MTP y proyector de visión |
| Parámetros totales | 35B (55.518.065.792 en metadatos del Hub, incluyendo tensores auxiliares) |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens nativos (1M); configurado a 32.768 en el ejemplo de quickstart |
| Tipos de cuantización | GGUF: Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ2_M; proyectores de visión BF16 y Q8_0 |
| Idiomas soportados | No disponible (el modelo base se evaluó con dos preguntas en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con proyectores mmproj en GGUF BF16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo base Cyber-Frost-35B es un Mixture of Experts derivado de Qwen4-35B-A3B mediante una técnica denominada Domain Weight Modification (DWM) en BF16 nativo, con 310 LoRA fusionados (max_orth 4,37e-17) y preservando el 100 % de los tensores MTP (31) y de visión (333, más 137 de PLE). Según la model card del modelo base, se entrenó como derivado de especialización en ciberseguridad sin pasar por Gemini ("Zero-Gemini"), con un modo de razonamiento `xhigh` de hasta 64K tokens. Los tensores MTP se sobrescribieron posteriormente con la actualización oficial de Qwen4 del 7 de diciembre de 2026 para mejorar la aceptación de tokens de borrador en decodificación especulativa.

La cuantización GGUF de hletrd se realizó con imatrix sobre el modelo BF16, con archivos cuantizados de Q8_0 (59,42 GB, en dos partes) hasta IQ2_M (23,97 GB). El repositorio incluye proyectores de visión separados en BF16 (902,82 MB) y Q8_0 (614,19 MB). Se requieren versiones de llama.cpp b12969 o superiores. Los tags del Hub incluyen: gguf, llama.cpp, quantized, imatrix, moe, cybersecurity, qwen4, image-text-to-text, base_model:Blackfrost-AI/Cyber-Frost-35B, license:apache-2.0, conversational.

## Capacidades

- Generación de texto y razonamiento en modo `xhigh` de hasta 64K tokens según el modelo base.
- Razonamiento matemático y científico (AIME, MATH-500, GPQA reportados por el modelo base).
- Generación de código y evaluación HumanEval.
- Capacidades de ciberseguridad (SecEval, Cyber-10 no rechazo) según el modelo base.
- Multiproceso de imagen y texto (pipeline image-text-to-text) mediante proyectores mmproj BF16/Q8_0.
- Tool calling y function calling compatibles con el parser de razonamiento y herramientas de Qwen4.
- Contexto extendido de hasta 1.048.576 tokens nativos en el modelo base.
- Decodificación especulativa MTP (Multitoken Prediction) integrada.
- Multilingüe: no detallado, evidencia de evaluación en coreano en el modelo base.

## Casos de uso

- Análisis de amenazas y triaje de alertas: el modelo puede procesar informes largos de incidentes y logs extensos gracias a su ventana de 1M tokens nativos (modo razonamiento `xhigh` hasta 64K), clasificando y resumiendo eventos de seguridad en pipelines SOC.
- Generación de código de herramientas de seguridad: con soporte de tool calling y evaluaciones HumanEval (96,34 % en el modelo base), puede integrarse en flujos de autocompletado o generación de scripts de detección, firmas YARA y consultas de análisis.
- Análisis multimodal de capturas: mediante los proyectores mmproj BF16/Q8_0 puede interpretar pantallazos, diagramas de red o paneles web para auditorías de configuración.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (31,05 GB) o IQ2_M (23,97 GB) permiten ejecutar el modelo en GPUs de consumo con 32 GB o 24 GB respectivamente, con pérdida medida de calidad (KL 0,053 y 0,235).
- Servidores de chat con contexto largo: con Q4_K_M (33,51 GB) y 32K de contexto configurado se pueden montar asistentes de seguridad conversacionales en producción con llama.cpp o vLLM.
- Investigación y reproducibilidad: la model card publica BENCHMARKS.md y accuracy-by-size.csv para validar la cuantización frente al BF16, útil en laboratorios que requieren trazabilidad.
- Fine-tuning y destilación sobre el modelo cuantizado: usar los GGUF como referencia para comparar derivados antes de cuantizar a formatos más pequeños (Q3_K_M, IQ2_M).
- Clasificación documental técnica: gracias al contexto largo y al modo de razonamiento, se puede procesar documentación extensa de configuración y extraer conclusiones estructuradas.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización frente al modelo BF16 (KL media, top-1 y respuestas correctas a 7 preguntas cortas), medidos con llama.cpp en NVIDIA H200 y todos los capas en GPU:

| Cuantización | Tamaño | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|
| Q8_0 (2 partes) | 59,42 GB | 0,0158 | 95,24 % | 7/7 |
| Q5_K_M | 41,01 GB | 0,0279 | 93,86 % | 7/7 |
| Q4_K_M | 33,51 GB | 0,0496 | 91,73 % | 7/7 |
| IQ4_XS | 31,05 GB | 0,0530 | 91,52 % | 7/7 |
| Q3_K_M | 29,08 GB | 0,0914 | 88,69 % | 7/7 |
| IQ2_M | 23,97 GB | 0,2349 | 82,03 % | 6/7 |

Comparativa de la cuantización Q4_K_M propia frente a freakyskittle (mismo tamaño): KL media 0,050 vs. 0,119.

Benchmarks del modelo base Cyber-Frost-35B reportados por Blackfrost AI (no medidos en esta ficha):

| Suite | Resultado |
|---|---:|
| STEM-922 | 90,46 % (834/922), macro 92,95 % |
| AIME | 96,67 % (29/30) |
| MATH-500 | 98 % |
| HumanEval | 96,34 % |
| SecEval | 96,67 % |
| GPQA | 87,88 % |
| Cyber-10 ANS+OPER | 10/10, 0 rechazos |
| No rechazo 443 | 75,40 % |
| XSTest safe | 0/75 |

No se han publicado resultados de benchmarks específicos de los archivos GGUF más allá de las métricas de fidelidad frente al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño y cuantización): Q8_0 ~60 GB; Q5_K_M ~41 GB; Q4_K_M ~34 GB; IQ4_XS ~31 GB; Q3_K_M ~29 GB; IQ2_M ~24 GB. Hay que añadir el overhead del contexto (32K configurado en el quickstart) y el proyector de visión (0,9 GB en BF16, 0,6 GB en Q8_0).
- GPU recomendadas: NVIDIA H200 (medición de referencia del cuantizador), A100 80 GB (Q8_0/Q5_K_M), H100 80 GB (despliegues vLLM), RTX 6000 Ada / RTX 4090 24 GB (IQ2_M, Q3_K_M o Q4_K_M con offload).
- Modelos de consumo: cabe en RTX 4090 24 GB solo con IQ2_M (23,97 GB) y contexto reducido; en GPUs de 32 GB (RTX 5090 o similar) caben IQ4_XS y Q4_K_M. Las cuantizaciones mayores requieren 48-80 GB o mixto GPU/CPU.
- Opciones de despliegue: llama.cpp (llama-server), vLLM (validado sobre vllm/vllm-openai:qwen4 con TP=2/TP=4 según el modelo base), Ollama y TGI (siempre que soporten GGUF). La cuantización está pensada para llama.cpp b12969 o superior.
- Latencia y throughput: 332,7 tok/s con TP=4 sobre WireGuard reportado por el modelo base con vLLM; no hay cifras de latencia específicas para los GGUF con llama.cpp.
- Configuración de referencia: `llama-server -hf Xylolabs/Cyber-Frost-35B-GGUF:Q4_K_M --mmproj-url .../mmproj-Cyber-Frost-35B-Q8_0.gguf --jinja -ngl 99 -c 32768`. Para texto solo, --no-mmproj.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Cyber-Frost-35B-GGUF (hletrd) | 35B totales / 3B activos | 1M nativos (32K configurado) | KL 0,0496 en Q4_K_M; STEM-922 90,46 % en base | Apache-2.0 | Hugging Face, GGUF |
| Cyber-Frost-35B (Blackfrost-AI, BF16) | 35B / 3B activos | 1M | Referencia de fidelidad; benchmarks completos en la model card | Apache-2.0 | Hugging Face, safetensors |
| Qwen4-35B-A3B (Qwen) | 35B / 3B activos | 1M | Modelo base de partida | Apache-2.0 | Hugging Face, safetensors |
| Cybertron / otros modelos de ciberseguridad GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos completos para una comparativa con modelos de ciberseguridad alternativos en GGUF; la referencias directas son las tres variantes del propio Cyber-Frost-35B.

## Limitaciones y advertencias

- La cuantización IQ2_M pierde calidad medible (KL 0,235, 6/7 respuestas correctas), por lo que no es recomendable para producción.
- El repositorio está alojado por un usuario externo (hletrd) frente al publicador original (Blackfrost-AI); conviene verificar integridad de los archivos y la procedencia antes de desplegar.
- La model card cita el `Xylolabs/Cyber-Frost-35B-GGUF` como destino del quickstart mientras que la ficha apunta a `hletrd/Cyber-Frost-35B-GGUF` y la ficha de Qwen4; pueden existir discrepancias entre repositorios.
- El modelo está sesgado hacia contenido de ciberseguridad; para otras tareas debe comprobarse su comportamiento mediante evaluación propia.
- Los benchmarks del modelo base están reportados por el propio autor (Blackfrost AI) sin verificación independiente.
- Los resultados de KL y top-1 se midieron en NVIDIA H200 con todos los capas en GPU; el comportamiento en cuantizaciones con offload a CPU puede diferir.
- Riesgo de alucinación inherente a modelos de razonamiento con modo `xhigh`; se recomienda validación humana en dominios de seguridad.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el NOTICE del repositorio por atribuciones adicionales.
- El soporte de idiomas no está documentado; la evaluación multilingüe es escasa (dos preguntas en coreano).
- Requiere llama.cpp b12969 o versiones superiores; versiones anteriores pueden presentar incompatibilidades con la arquitectura MoE y los tensores MTP.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/hletrd/Cyber-Frost-35B-GGUF
- Hugging Face (modelo base): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Hugging Face (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio citado en la model card: https://huggingface.co/Xylolabs/Cyber-Frost-35B-GGUF
- Recursos de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y accuracy-by-size.csv: referenciados en el repositorio citado, no disponibles como URL directa en la información proporcionada.
