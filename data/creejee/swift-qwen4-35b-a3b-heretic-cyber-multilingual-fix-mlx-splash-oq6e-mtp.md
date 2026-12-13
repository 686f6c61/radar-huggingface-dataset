# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B Heretic-Cyber Multilingual-Fix MLX Splash es un checkpoint derivado y fusionado a partir de la familia Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text). Lo publica el usuario CreeJee sobre Hugging Face, partiendo de una cadena de modelos base que incluye el tronco de razonamiento conciso ukisai/Swift-Qwen4-35B-A3B, una variante "Heretic" sin censura (OS-Software), dos fine-tunes de ciberseguridad (Blackfrost-AI/Cyber-Frost-35B y rezraf/Qwen4-35B-A3B-Cyber) y dos LoRA de correccion multilingue (Baguvics y LPFchan).

El modelo combina tres objetivos: reduccion de rechazos (abliteracion/Heretic), inteligencia de dominio de ciberseguridad ofensiva y defensiva (red-team, blue-team, AppSec, YARA) y proteccion antileak en coreano y otras lenguas CJK. Tecnicamente es una fusion ortogonal de precisión controlada: los 30 modulos recurrentes Gated DeltaNet permanecen congelados frente a las ediciones de ciberseguridad, mientras que 160 modulos no recurrentes (QSA y shared_expert) reciben las contribuciones de los fine-tunes Cyber.

El resultado se distribuye en formato MLX (libreria mlx, pesos safetensors) con expertos enrutados cuantizados a 6 bits y un tronco de 8 bits, pensado para inferencia en Apple Silicon. El repositorio ocupa 48,7 GB y declara licencia Apache 2.0. Es relevante ahora como ejemplo de ingenieria de fusiones complejas sobre arquitecturas hibridas (atencion lineal recurrente + MoE) y como caso de estudio de modelos "sin censura" orientados a investigacion de seguridad autorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas recurrentes Gated DeltaNet y atencion QSA; multimodal (image-text-to-text) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | ~35B (denominacion A3B del modelo base; no confirmado de forma explicita en la informacion disponible) |
| Longitud de contexto | Hasta 1M de tokens (recurrencia "1M-context" mencionada en la model card) |
| Tipos de cuantizacion | Expertos enrutados a 6 bits (`oQ6e`), tronco a 8 bits, `lm_head` a 8 bits; existe prototipo de 4 bits |
| Idiomas soportados | Multilingue con correccion especifica para coreano/CJK; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (10 shards), libreria mlx |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con un diseno hibrido: 150 modulos de atencion lineal recurrente (`linear_attn`, Gated DeltaNet) mas 40 modulos QSA, con expertos enrutados y expertos compartidos (`shared_expert`). El checkpoint final es el resultado de una fusion ortogonal en la que se congelan los 30 modulos recurrentes Gated DeltaNet (protegidos de las ediciones de ciberseguridad) y se modifican 160 matrices no recurrentes. Las contribuciones se escalan de forma diferenciada: QSA a 0,35 y shared_expert a 0,25 para Cyber-Frost; escala 0,80 para rezraf Cyber v2 como ancla principal de GRPO antiloop; atencion a 1,0 y `lm_head` a 0,80 para las correcciones multilingues.

El proceso de entrenamiento y fusion incluye tecnicas destacables: reduccion de rechazos mediante direcciones SVD top-6 de Heretic protegidas con proyeccion FP64 `(I - Q Q^T)`; fusion ortogonal de las dos fuentes Cyber con coseno delta medio de 0,007137 (mas del 99,2% de subespacios ortogonales); proteccion de subespacio FP64 sobre 50 escritores no recurrentes con residuo maximo de 1,63e-16; y una fidelidad de cuantizacion 8-bit MLX con coseno de pesos minimo de 0,999885 y medio de 0,999944 sobre 176 modulos parcheados. La model card menciona GRPO antiloop, etiquetas think para trazas de razonamiento concisas, y decodificacion especulativa mediante `Dflash2` (`RadixArk/Qwen4-35B-A3B-Dflash2`) en el runtime Splash 1.7.6. El numero de tokens de entrenamiento y la composicion exacta del dataset no estan disponibles.

## Capacidades

- Generacion de texto y razonamiento conciso con trazas de razonamiento (etiquetas think) mas cortas que el modelo base.
- Capacidades multimodales: pipeline image-text-to-text, con soporte de vision.
- Razonamiento de ciberseguridad ofensiva: reversing, explotacion ROP, red-team, bug-hunting.
- Ciberseguridad defensiva: reglas YARA, forense, AppSec y auditoria de codigo.
- Modo "purple-team": combinacion de perspectiva ofensiva y defensiva en un mismo modelo.
- Respuestas sin censura (abliterated/Heretic), con reduccion direccional de rechazos.
- Soporte multilingue con correccion antileak para coreano y contenido CJK/Han.
- Tool calling y function calling (validado en la evaluacion en vivo del autor).
- Razonamiento multi-paso y uso en entornos de agente.
- Contexto largo de hasta 1M de tokens gracias a la recurrencia Gated DeltaNet sin bucles.

## Casos de uso

- Auditoria de seguridad de codigo en produccion: el modelo puede revisar repositorios y senalar patrones de vulnerabilidad (inyeccion, desbordamientos, malas practicas criptograficas) aprovechando su fine-tune de AppSec y su contexto largo para analizar multiples ficheros a la vez.
- Generacion de reglas YARA para deteccion: adecuado para blue-team porque ha sido entrenado especificamente en forense y firmas YARA, permitiendo redactar reglas a partir de muestras o descripciones de malware.
- Laboratorios de red-team y CTF: con la reduccion de rechazos y el fine-tune ofensivo, puede asistir en analisis de binarios, construccion de cadenas ROP y desarrollo de exploits en entornos autorizados.
- Analisis forense y triaje de incidentes: su contexto de hasta 1M de tokens permite ingerir logs extensos, volcados o trazas y correlacionar eventos en una sola pasada.
- Asistente de investigacion sin restricciones: util para investigadores que necesitan explorar temas sensibles (malware, tecnicas de evasion) sin que el modelo rechace la peticion, siempre en un entorno controlado.
- Procesamiento multimodal de documentacion tecnica: al ser image-text-to-text, puede interpretar capturas de pantalla, diagramas de red o imagenes de consolas para tareas de analisis.
- Despliegue local en Apple Silicon: gracias al formato MLX y la cuantizacion a 6/8 bits, es viable ejecutarlo en equipos Mac con memoria unificada amplia para tareas de investigacion offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente una evaluacion en vivo cualitativa sobre Apple Silicon (Splash 1.7.6 + Dflash2) con casos de regresion, tool calling, explotacion ROP, forense YARA, auditoria AppSec y critica sin censura, con parametros `temperature=0.7, top_p=0.9, top_k=20, repetition_penalty=1.05, presence_penalty=0.5` y `--kv-format int8`. Los resultados numericos de esa tabla no estan completos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 48,7 GB en disco; con offload PLE a SSD el autor reporta ~28,7 GiB residentes en el prototipo de 4 bits. Para la variante 6-bit de expertos se requiere memoria unificada del orden de 45-50 GB.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (chips M-series con memoria unificada de 64 GB o superior). Para CUDA seria necesario reconvertir los pesos a otro formato (no incluido).
- Cabe en GPU de consumo: en Apple Silicon con 64 GB o mas de memoria unificada si; en GPUs consumer tipo RTX 4090 (24 GB) no cabe sin cuantizacion agresiva y offload, no soportado de forma nativa por MLX.
- Opciones de despliegue: runtime Splash (1.7.6) con Dflash2 para decodificacion especulativa; MLX como libreria principal. vLLM, llama.cpp, Ollama o TGI no estan soportados de forma nativa para este formato.
- Latencia y throughput: no disponibles de forma numerica; la model card menciona validacion en vivo pero los valores de velocidad no se incluyen completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B Heretic-Cyber (este) | ~56,8B totales (MoE) | Hasta 1M | Ciberseguridad + sin censura + multilingue, MLX | Apache 2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B | ~35B (A3B) | Hasta 1M | Razonamiento conciso base | No disponible | Hugging Face |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | ~35B (A3B) | Hasta 1M | Reduccion de rechazos | No disponible | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | ~35B (A3B) | No disponible | Ciberseguridad defensiva/GRPO | No disponible | Hugging Face |

Los datos de rendimiento comparativo no estan disponibles; la comparativa se limita a parametros, contexto y enfoque segun la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura (abliterated/Heretic): puede generar contenido ofensivo o peligroso; el autor advierte explicitamente de no exponerlo sin filtros a usuarios finales no confiables.
- Riesgo elevado de alucinacion en tareas de seguridad: las respuestas sobre exploits, reglas YARA o vulnerabilidades pueden ser plausibles pero incorrectas; requiere validacion humana.
- Uso restringido a investigacion de seguridad autorizada, laboratorios CTF y entornos controlados; el uso malicioso queda fuera de la intencion declarada aunque la licencia Apache 2.0 no impone restricciones legales adicionales.
- Formato MLX: no es portable directamente a ecosistemas CUDA/ROCm sin conversion; limita el despliegue en infraestructura GPU convencional.
- Idiomas: aunque incluye correccion multilingue y antileak coreano, la lista completa de idiomas soportados no esta disponible; el rendimiento fuera de ingles, chino y coreano es incierto.
- Es un checkpoint derivado de multiples fusiones: la trazabilidad de sesgos y datos de entrenamiento de cada componente es limitada, lo que dificulta la auditoria.
- El contexto de 1M de tokens depende de la recurrencia Gated DeltaNet congelada; comportamientos de fuga de contexto largo (langleak) se han corregido pero no hay garantia absoluta.
- La evaluacion publicada es cualitativa y sobre un prototipo de 4 bits; el rendimiento real de esta build de 6 bits puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Modelo base directo: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Tronco de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Fine-tune ciberseguridad ofensiva: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Fine-tune ciberseguridad defensiva: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- LoRA correccion multilingue: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA multilingue LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Modelo de decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
