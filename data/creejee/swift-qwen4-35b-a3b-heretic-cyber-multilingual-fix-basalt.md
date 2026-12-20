# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt es un modelo multimodal de tipo imagen-texto a texto, publicado por el usuario CreeJee en Hugging Face, que resulta de la fusión ortogonal de siete modelos y adaptadores base de la familia Qwen4-35B-A3B. Combina un tronco de razonamiento conciso con arquitectura MoE (35B de parámetros totales y 3B activos, según la nomenclatura A3B), módulos recurrentes Gated DeltaNet congelados y adaptaciones específicas para ciberseguridad ofensiva y defensiva, eliminación de rechazos y corrección multilingüe (especialmente orientada a evitar fugas de caracteres CJK y coreano).

El modelo se distribuye en formato propietario Basalt con cinco niveles de cuantización (GSQ-RCO IQ3_XXS, GSQ-RCO IQ3_S, NVFP4, NVFP4-Q8PLE y MXFP8) orientados a hardware Blackwell (`sm_120`), e incluye visión, decodificación especulativa DFlash2 y soporte MTP. Su relevancia actual radica en ser una de las primeras distribuciones públicas que combina un MoE de contexto largo (hasta 1M de tokens según la model card) con ajustes de ciberseguridad de doble uso y una estrategia de fusión que preserva la ortogonalidad de subespacios mediante proyección FP64.

La licencia declarada es Apache 2.0, aunque el propio autor advierte de que se trata de una versión sin censura ("abliterated"/"uncensored") destinada exclusivamente a investigación autorizada en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con módulos recurrentes Gated DeltaNet (GDN) y atención QSA |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M de tokens (mencionado en la model card como "1M-context recurrence") |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3.25 bpw), GSQ-RCO IQ3_S (3.50 bpw), NVFP4, NVFP4-Q8PLE, MXFP8 |
| Idiomas soportados | No disponible explícitamente; incluye corrección multilingüe con foco en CJK/coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (formato propio, librería `basalt`); también etiquetas NVFP4/MXFP8/IQ3 |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión ortogonal en doble subespacio (FP64) de siete fuentes: `ukisai/Swift-Qwen4-35B-A3B` como tronco base, `OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic` para eliminación de rechazos, `Blackfrost-AI/Cyber-Frost-35B` y `rezraf/Qwen4-35B-A3B-Cyber` (v3, con GRPO y Fable-5 Coding/Tool-Use) para ciberseguridad de doble uso, `ukisai/Swift-Qwen4-35B-A3B-Basalt` como referencia de formato, y los adaptadores `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` para corrección multilingüe.

La arquitectura combina 150 módulos recurrentes `linear_attn` (Gated DeltaNet), de los cuales 134 permanecen intactos y 16 (`out_proj`) se mantienen byte-idénticos a la versión Heretic, junto con 40 módulos QSA y expertos compartidos. La fusión aplica proyección ortogonal FP64 con residuos máximos de 1.63e-16 sobre los 50 escritores no recurrentes, y protege las seis direcciones SVD principales de Heretic. Los 160 módulos de ciberseguridad reciben pesos con `rel_L2` combinado entre 0.091% y 0.721% (mediana 0.303%), y la ortogonalidad medida entre Cyber-Frost y rezraf v3 es de coseno delta medio 0.007137 (>99.2% ortogonal). El ajuste rezraf v3 reporta SecBench EN 83.0% en Q4 y 78.0% en BF16, Rook-SecOps 96.1% y SecLog-Bench 36.1%, con cero bucles.

## Capacidades

- Generación de texto y razonamiento conciso con trazas de pensamiento (etiquetas think) de longitud reducida.
- Procesamiento multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Contexto largo de hasta 1M de tokens mediante recurrencia sin bucles.
- Ciberseguridad de doble uso: red-team (reversing, bug-hunting), blue-team (reglas de detección, YARA), purple-team y AppSec.
- Soporte de tool calling y function calling (heredado de Fable-5 Coding/Tool-Use en rezraf v3).
- Capacidades multilingües con mitigación de fugas de caracteres CJK y coreano.
- Modo sin censura (abliterated), con reducción direccional de rechazos.
- Decodificación especulativa DFlash2 y soporte MTP (multi-token prediction).
- Capacidades de agente y razonamiento multi-paso (implícitas en el ajuste GRPO anti-bucle).

## Casos de uso

- Análisis de vulnerabilidades en laboratorio autorizado: el modelo puede generar hipótesis de explotación y revisar código en busca de fallos, apoyándose en el ajuste Cyber-Frost y rezraf v3 con métricas SecBench del 83%.
- Generación de reglas YARA y firmas de detección: el ajuste blue-team permite redactar reglas a partir de indicadores de compromiso y muestras de logs, con el ancla GRPO que evita bucles en salidas largas.
- Análisis de logs de seguridad (SecLog-Bench): clasificación y resumen de eventos en flujos extensos gracias al contexto de 1M de tokens.
- Asistencia en CTF y labs de red-team: generación de payloads, scripts de reconocimiento y análisis de binarios en entornos controlados.
- Atención al cliente multilingüe con contexto largo: conversaciones multi-turno en coreano, chino, japonés y otros idiomas sin fugas de caracteres, gracias al ajuste Multilingual-Fix v3.2.
- Automatización de pipelines CI/CD con tool calling: integración como agente que invoca funciones de análisis estático, ejecuta escaneos y resume resultados.
- Procesamiento de documentos con imágenes: extracción de información de capturas, diagramas o PDFs escaneados mediante la capacidad visión.
- Experimentación local en GPU Blackwell: despliegue con cuantización NVFP4 o IQ3_XXS en 12-24 GB de VRAM para pruebas de seguridad reproducibles.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados en la información disponible provienen del ajuste upstream `rezraf/Qwen4-35B-A3B-Cyber` v3, no del modelo fusionado final:

| Benchmark | Resultado | Contexto |
|---|---|---|
| SecBench EN | 83.0% (Q4) / 78.0% (BF16) | Ajuste rezraf v3 |
| Rook-SecOps | 96.1% | Ajuste rezraf v3 |
| SecLog-Bench | 36.1% | Ajuste rezraf v3 |
| Bucles de generación | 0 | Ajuste rezraf v3 |

No se han publicado resultados de benchmarks del modelo fusionado final en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 12-16 GB con GSQ-RCO IQ3_XXS (29.10 GiB en disco, PLE IQ4_NL de 10.73 GiB); 16-24 GB con GSQ-RCO IQ3_S (30.03 GiB); NVFP4 ocupa 32.06 GiB en disco.
- GPU recomendadas: hardware Blackwell (`sm_120`), es decir, RTX 50xx o GPUs de centro de datos Blackwell; las cuantizaciones NVFP4/MXFP8 requieren soporte nativo de esos formatos.
- Cabe en GPU de consumo: sí, en RTX 5090 o similares Blackwell con 24-32 GB usando IQ3_XXS o IQ3_S; en GPUs Ampere/Ada habría que recurrir a formatos alternativos no incluidos en este repo.
- Opciones de despliegue: librería `basalt` (oficial del repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt (este) | 35B totales / 3B activos | Hasta 1M | Apache 2.0 | Hugging Face, formato Basalt | Fusión de 7 fuentes, sin censura, ciberseguridad |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | Hugging Face | Tronco base sin ajustes de ciberseguridad |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | No disponible | No disponible | Hugging Face | Solo eliminación de rechazos |
| rezraf/Qwen4-35B-A3B-Cyber | 35B / 3B | No disponible | No disponible | Hugging Face | Ajuste de ciberseguridad con GRPO |
| Blackfrost-AI/Cyber-Frost-35B | 35B / 3B | No disponible | No disponible | Hugging Face | Ajuste red-team/reversing |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura ("uncensored"/"abliterated"): puede generar contenido sensible o peligroso; el autor restringe su uso a investigación autorizada en seguridad.
- Riesgo de alucinación no cuantificado; no hay benchmarks generales (MMLU, HumanEval, GSM8K) publicados para el modelo fusionado.
- La fusión de siete fuentes puede introducir interferencias entre capacidades; las métricas de ortogonalidad mitigan pero no eliminan este riesgo.
- El formato Basalt es propietario y la librería `basalt` tiene adopción limitada; la portabilidad a ecosistemas estándar (GGUF, safetensors) no está documentada.
- Las cuantizaciones NVFP4 y MXFP8 requieren hardware Blackwell; en GPUs anteriores el modelo no es desplegable en esos formatos.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin censura orientado a ciberseguridad ofensiva puede tener implicaciones legales y de cumplimiento que el usuario debe evaluar.
- Idiomas soportados no documentados explícitamente; el ajuste multilingüe se centra en CJK y coreano.
- El contexto de 1M de tokens se menciona en la model card pero no se aportan mediciones de degradación a longitudes extremas.
- Los benchmarks disponibles corresponden al ajuste upstream rezraf v3, no al modelo fusionado final.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Basalt
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Base: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Base: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Base: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
