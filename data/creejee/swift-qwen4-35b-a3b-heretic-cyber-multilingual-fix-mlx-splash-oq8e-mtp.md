# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic Cyber Multilingual-Fix es un checkpoint derivado de la familia Qwen4-35B-A3B, publicado por CreeJee sobre una base de ukisai, que combina un ajuste fino de ciberseguridad ofensiva y defensiva con una reducción de rechazos (abliteration) y una corrección multilingüe anti-fuga para coreano. El modelo se distribuye en formato MLX de 8 bits optimizado para Apple Silicon, con un total de 56.823.261.843 parámetros y una arquitectura Mixture-of-Experts (MoE) con etiqueta `qwen4_moe`.

El checkpoint integra cinco linajes mediante un merge ortogonal documentado: el tronco de razonamiento conciso de Swift, la eliminación de rechazos de Heretic, el conocimiento dual de ciberseguridad de Cyber-Frost y rezraf Cyber v2, y las correcciones de fuga de idioma de Baguvics y LPFchan. La propuesta es un modelo local sin filtros para investigación autorizada en seguridad, análisis de vulnerabilidades, reglas YARA y laboratorios de red-team y blue-team.

Su relevancia es doble: por un lado, demuestra técnicas de merge por subespacios ortogonales con protección en FP64 de las direcciones ablacionadas y de las proyecciones de idioma; por otro, ofrece una ventana de contexto de hasta 1M tokens gracias a las capas recurrentes Gated DeltaNet congeladas. Es un artefacto de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para ejecución local en hardware Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con Gated DeltaNet recurrente y QSA (Qwen4 MoE) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 35B (denominación A3B del linaje base; no disponible el desglose exacto de activos) |
| Longitud de contexto | Hasta 1M tokens (recurrencia zero-loop documentada) |
| Tipos de cuantizacion | 8 bits (build `oQ8e-mtp`); prototipo de 4 bits citado en la verificación |
| Idiomas soportados | Multilingüe con corrección específica para coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 13 shards, 62,1 GB de repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido de la familia Qwen4, con 150 módulos recurrentes `linear_attn` de tipo Gated DeltaNet y 160 módulos no recurrentes QSA y de expertos compartidos. El merge se realizó en una sola pasada FP32 sobre 176 módulos parcheados (528 arrays del tronco), manteniendo congeladas las 30 capas recurrentes Gated DeltaNet frente a las ediciones de ciberseguridad. Los pesos de los expertos enrutados no se recuantizaron (0% de recuantización), y la fidelidad del parcheado en 8 bits se midió con coseno de pesos mínimo de 0,999885 y medio de 0,999944.

El entrenamiento subyacente combina varios linajes: un ajuste GRPO anti-bucle de rezraf Cyber v2 (escala 0,80, ancla principal de zero-loop), el fine-tune Cyber-Frost con SVD de rango 32 tras sustracción Arm-1 (ratio mediano 0,28852), la ablación Heretic sobre 44 escritores 2D en BF16 (capas 18 a 39) y las correcciones de fuga de idioma de Baguvics y LPFchan v3.2 sobre 190 módulos de atención y el `lm_head` en 8 bits. La ortogonalidad medida entre Cyber-Frost y rezraf v2 es de coseno delta medio 0,007137 (más del 99,2% de subespacios ortogonales), y la envolvente de norma rel_L2 combinada se sitúa entre 0,091% y 0,721%. La protección de subespacios en FP64 sobre 50 escritores no recurrentes deja un residuo máximo de proyección de 1,63e-16.

## Capacidades

- Generación de texto y razonamiento conciso con trazas think más cortas que el linaje base.
- Razonamiento multi-paso y modo de pensamiento (thinking mode) con etiquetas think.
- Capacidades de visión: el pipeline declarado es `image-text-to-text`, con soporte de entrada de imagen y texto.
- Ciberseguridad ofensiva: reversing, explotación en laboratorio, análisis de binarios y bug hunting.
- Ciberseguridad defensiva: reglas YARA, AppSec, auditoría de código y detección blue-team.
- Tool calling y function calling, validado en la evaluación en vivo del autor.
- Capacidades multilingües con corrección anti-fuga específica para coreano (fuga de contenido Han documentada como 0).
- Ejecución local en Apple Silicon mediante MLX con formato KV int8.

## Casos de uso

- Auditoría de código AppSec: el modelo puede revisar repositorios y señalar patrones inseguros gracias a su ajuste blue-team y su ventana de contexto larga, que permite cargar módulos completos sin truncar.
- Generación de reglas YARA: a partir de muestras y descripciones de malware, el modelo redacta reglas de detección, un caso validado explícitamente en la verificación del autor con semillas forenses.
- Laboratorios de red-team y CTF: análisis de binarios, desarrollo de cadenas ROP y razonamiento sobre exploits en entornos autorizados, aprovechando el ajuste Cyber-Frost y la reducción de rechazos.
- Análisis de vulnerabilidades en pipelines CI/CD: integrado mediante tool calling, puede inspeccionar diffs y dependencias y emitir informes de riesgo dentro de un flujo automatizado.
- Investigación lingüística multilingüe: la corrección anti-fuga y el ajuste coreano lo hacen útil para estudiar mezcla de idiomas y fugas de contenido en modelos MoE.
- Evaluación de alineación y seguridad: al ser un checkpoint ablacionado, sirve como referencia para estudiar qué rechazos se eliminan y cómo afecta al comportamiento en dominios sensibles.
- Asistente local sin conexión en Mac: el formato MLX de 8 bits con offload PLE a SSD permite ejecutarlo en un Apple Silicon con aproximadamente 36,3 GiB residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye métricas internas de verificación del merge y de la evaluación en vivo:

| Metrica | Valor |
|---|---|
| Coseno de pesos tras parcheado 8-bit (176 modulos) | min 0,999885 / medio 0,999944 |
| Envolvente rel_L2 combinada (160 modulos dual-cyber) | min 0,091% / mediana 0,303% / max 0,721% |
| Coseno delta medio Cyber-Frost vs rezraf v2 | 0,007137 |
| Residuo maximo de proyeccion FP64 (50 escritores) | 1,63e-16 |
| Fuga de contenido Han | 0 |
| Tamano del payload de tensores | 62.090.498.682 bytes (3.260 claves, 13 shards) |

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 36,3 GiB residentes con offload PLE a SSD; el repo completo ocupa 62,1 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (familias M2/M3/M4 Max o Ultra); el formato MLX no está pensado para GPU NVIDIA.
- GPU NVIDIA: no es la plataforma soportada por este build; para A100 u H100 habría que convertir los pesos a otro formato, no disponible en el repo.
- Cabe en GPU de consumo solo mediante el prototipo de 4 bits citado; el build de 8 bits exige memoria unificada de gama alta.
- Despliegue: MLX con Splash 1.7.6 y el modelo Dflash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`); no se documentan opciones vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles; la model card solo menciona pruebas en vivo con `--kv-format int8`, temperature 0,7, top_p 0,9, top_k 20, repetition_penalty 1,05 y presence_penalty 0,5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (CreeJee) | 56,8B totales (MoE 35B-A3B) | Hasta 1M | Ciberseguridad dual + abliterado + MLX 8-bit | Apache 2.0 | MLX en Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | 35B-A3B | No disponible | Razonamiento conciso base | No disponible | Hugging Face |
| Blackfrost-AI/Cyber-Frost-35B | 35B-A3B | No disponible | Ciberseguridad ofensiva | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B-A3B | No disponible | Ciberseguridad con GRPO anti-bucle | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo ablacionado y sin filtros: puede generar contenido ofensivo o peligroso; el autor advierte de no exponerlo a usuarios finales no confiables.
- Uso previsto restringido a investigación en seguridad autorizada, laboratorios y CTF; el uso comercial no está prohibido por la licencia Apache 2.0, pero la responsabilidad legal recae en el desplegador.
- Riesgo de alucinación en dominios técnicos especializados, especialmente en análisis de exploits y reglas de detección, donde los errores pueden tener consecuencias operativas.
- La evaluación en vivo se realizó sobre el prototipo de 4 bits, no sobre este build de 8 bits, según reconoce la propia model card.
- Plataforma limitada: solo MLX y Apple Silicon; no hay pesos GGUF, vLLM ni TGI publicados.
- Cobertura de idiomas no documentada más allá de la corrección para coreano; el comportamiento en castellano no está verificado.
- El modelo tiene cero descargas y cero likes, sin validación externa independiente.
- La cadena de linajes base incluye múltiples merges y LoRAs, lo que dificulta trazar el origen de comportamientos concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Base directa: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Linaje Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Linaje Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Linaje Cyber-Frost: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Linaje rezraf Cyber: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA anti-fuga de idioma: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo Dflash2 para Splash: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
