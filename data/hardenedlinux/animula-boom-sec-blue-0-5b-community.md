# HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community

## Resumen

Animula-Boom-Sec-Blue-0.5B-Community es un modelo de lenguaje especializado en ciberseguridad defensiva para el kernel de Linux, desarrollado por HardenedLinux (donado por HardenedVault Zero Lab). Parte del modelo base Qwen/Qwen2.5-0.5B-Instruct, al que se le ha aplicado un ajuste fino con LoRA para convertir ventanas de eventos del kernel de Linux (LSM/VED) en veredictos estructurados en formato S-expression, con estado (benign/attack), confianza, categoria de amenaza e inclinacion.

El modelo resuelve un problema concreto: la clasificacion automatica de eventos de seguridad del kernel Linux en un esquema de diez clases (benign, anomaly, credential-access, defense-evasion, discovery, execution, exfiltration, lateral-movement, persistence, privilege-escalation) con una salida parseable y composable. Es relevante porque demuestra un flujo de entrenamiento e inferencia completamente ajeno a Python y PyTorch, usando la libreria SonicBoom (libsonicboom.so) y un vocabulario BPE reducido a 4.096 tokens.

La arquitectura es un transformer decoder-only Qwen2 con 361.568.128 parametros reales (tras poda de vocabulario desde 151.936 a 4.096 ids) y un contexto de entrenamiento de 576 tokens. Se distribuye en BF16 (723 MB) y en dos cuantizaciones GGUF (Q4_K_M de 269 MB y Q4_0 de 206 MB), lo que permite ejecutarlo en hardware muy modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino LoRA sobre base congelada |
| Parametros totales | 361.568.128 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 576 tokens (longitud de secuencia de entrenamiento; contexto nativo del base no confirmado en la informacion) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M (mixta Q4_K/Q6_K/Q8_0), GGUF Q4_0 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF v3 (Q4_K_M, Q4_0) |

## Arquitectura y entrenamiento

El modelo es un Qwen2 decoder-only de 0.5B parametros con el vocabulario podado de 151.936 a 4.096 ids mediante un mapeo `vocab_remap.json`. El ajuste fino se realizo con LoRA (`r=16`, `alpha=32`, 7 proyecciones lineales, base congelada), GEMM determinista en tf32, checkpointing de activaciones por bloque y entropia cruzada enmascarada (solo tokens del asistente). El entrenamiento se ejecuto integramente en SonicBoom `v0.1.3` (`libsonicboom.so`), sin Python ni PyTorch, sobre una NVIDIA RTX 3050 de 8 GB con un pico de 5.505 MiB de VRAM.

La programacion fue de 3 epocas, `grad_accum=8`, `lr=2e-4 -> 1e-5` (warmup lineal del 5 % + cosine), `wd=0.01`. El corpus consta de 3.427 ventanas de entrenamiento LSM/VED y 1.017 ventanas de validacion aisladas por entidad. La innovacion principal es la reproducibilidad byte a byte (resume identico con `seed 20261209`, cero deriva de salida) y la ausencia total de artefactos de Windows: 22 primitivas canonicas de eventos del kernel Linux. El modelo produce salidas en S-expression que se validan sintacticamente (1.017/1.017 validas).

## Capacidades

- Generacion de veredictos estructurados en S-expression con esquema fijo: `(verdict (status ...) (confidence ...) (category ...) (inclination ...))`.
- Clasificacion de ventanas de eventos del kernel Linux en diez categorias de amenaza (benign, anomaly, credential-access, defense-evasion, discovery, execution, exfiltration, lateral-movement, persistence, privilege-escalation).
- Estimacion de confianza en rango 50..95 e inclinacion en escala none/low/medium/high/critical.
- Deteccion de comportamiento anomalo en trazas LSM/VED (Linux Security Modules / VED).
- Salida determinista con decodificacion greedy (`temperature 0`, 32 tokens nuevos), apta para pipelines automatizados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo esta disenado para una unica clasificacion por ventana).
- Capacidades multilingues: solo ingles.
- Capacidad especial: salida composable tipo alist que puede encadenarse con otras reglas o verificadores.

## Casos de uso

- Deteccion de intrusiones en el kernel Linux: el modelo recibe una ventana de eventos LSM/VED y emite un veredicto con categoria e inclinacion, integrándose en un IDS basado en SonicBoom (`boom serve`) o llama.cpp para clasificar flujos de auditoria en tiempo real.
- Defensa activa en servidores de produccion: gracias a su tamano (206 MB en Q4_0) puede desplegarse junto al kernel en hosts con recursos limitados y consumir ventanas de auditoria sin depender de servicios en la nube.
- Triaje automatizado de alertas de seguridad: la salida S-expression con `confidence` e `inclination` permite priorizar alertas en un SIEM, descartando las benignas (F1 0.9962 en LinuxNative, cero falsos positivos) y escalando las de mayor criticidad.
- Clasificacion de intentos de escalada de privilegios y persistencia: el modelo distingue categorias como `privilege-escalation` y `persistence`, util para generar tickets o disparar respuestas automaticas en sistemas de respuesta a incidentes.
- Analisis forense de trazas: procesar ventanas de eventos historicas para etiquetar sesiones sospechosas y construir lineas temporales de ataque con categorias homogeneas.
- Despliegue en entornos air-gapped: al no requerir Python ni PyTorch y caber en 206 MB, se puede ejecutar en sistemas aislados con llama.cpp o SonicBoom, algo relevante en infraestructura critica que no admite dependencias pesadas.
- Filtrado previo en pipelines de deteccion: usar el modelo como primera etapa de clasificacion (por su bajo coste) antes de modelos mayores o reglas expertas, reduciendo el volumen de eventos que llegan a analisis profundo.

## Benchmarks y rendimiento

Evaluacion sobre 1.017 ventanas de validacion aisladas por entidad, decodificacion greedy (`temperature 0`, 32 tokens nuevos):

| Variante | Tamano | Validas | F1 global | LinuxNative F1 / FPR | OpTC F1 | CMSCSE F1 | Acc. categoria | Acc. inclinacion | MAE conf. |
|---|---|---|---|---|---|---|---|---|---|
| Unpruned FP32 | 1.9 GB | 1017/1017 | 0.7406 | 0.9962 / Cero | 0.8482 | 0.2687 | 77.97 % | 73.35 % | 6.79 |
| Pruned BF16 | 723 MB | 1017/1017 | 0.7389 | 0.9962 / Cero | 0.8438 | 0.2687 | 77.88 % | 73.25 % | 6.79 |
| Pruned Q4_K_M GGUF | 269 MB | 1017/1017 | 0.7414 | 0.9962 / Cero | 0.8494 | 0.2687 | 77.68 % | 73.16 % | 6.86 |
| Pruned Q4_0 GGUF | 206 MB | 1017/1017 | 0.7414 | 0.9962 / Cero | 0.8494 | 0.2687 | 77.68 % | 73.16 % | 6.86 |

Desglose por dataset:

| Dataset | Filas | Variante | P | R | F1 | FPR |
|---|---|---|---|---|---|---|
| boom-LinuxNative | 296 | Unpruned FP32 | 100.00 % | 99.24 % | 0.9962 | Cero |
| boom-LinuxNative | 296 | Pruned BF16 | 100.00 % | 99.24 % | 0.9962 | Cero |
| boom-LinuxNative | 296 | Pruned Q4_K_M / Q4_0 | 100.00 % | 99.24 % | 0.9962 | Cero |
| boom-OpTCNCR-red | 166 | Unpruned FP32 | 99.09 % | 74.15 % | 0.8482 | 5.26 % |
| boom-OpTCNCR-red | 166 | Pruned BF16 | 99.08 % | 73.47 % | 0.8438 | 5.26 % |
| boom-OpTCNCR-red | 166 | Pruned Q4_K_M / Q4_0 | 98.21 % | 74.83 % | 0.8494 | 10.53 % |
| boom-CMSCSE-red | 555 | Unpruned FP32 | 15.70 % | 93.10 % | 0.2687 | 27.57 % |
| boom-CMSCSE-red | 555 | Pruned BF16 | 15.70 % | 93.10 % | 0.2687 | 27.57 % |
| boom-CMSCSE-red | 555 | Pruned Q4_K_M / Q4_0 | 15.70 % | 93.10 % | 0.2687 | 27.57 % |

Las variantes Q4_K_M y Q4_0 producen flujos de tokens identicos en las 1.017 filas. BF16 reproduce el texto del baseline sin podar en 1.014 filas; el F1 se mantiene dentro de 0.0017 del baseline en todas las variantes. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. Q4_0 (206 MB) y Q4_K_M (269 MB) caben holgadamente en cualquier GPU consumer; BF16 (723 MB) tambien.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 1-2 GB libres; el entrenamiento se realizo en una RTX 3050 de 8 GB (pico de 5.505 MiB con `seq 576`). A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas (RTX 3050, RTX 4090, GTX 16xx, etc.).
- Opciones de despliegue: SonicBoom (`boom chat`, `boom serve`), llama.cpp (`llama-cli`), y por extension cualquier runtime compatible con GGUF. El repo incluye `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animula-Boom-Sec-Blue-0.5B-Community | 361.568.128 | 576 (entrenamiento) | Clasificacion de eventos kernel Linux en S-expression | Apache-2.0 | Hugging Face, GGUF + safetensors |
| Qwen/Qwen2.5-0.5B-Instruct (base) | ~494M (vocab completo) | 32.768 (nativo Qwen2.5) | Asistente generalista | Apache-2.0 | Hugging Face |
| Modelos IDS especializados en Linux | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad para Linux en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del dominio de eventos LSM/VED del kernel Linux su utilidad es practicamente nula; no es un asistente generalista.
- Solo idioma ingles.
- Contexto de entrenamiento de 576 tokens; ventanas de eventos mas largas pueden degradar la calidad o truncarse.
- Rendimiento desigual por dataset: F1 de 0.2687 y FPR de 27.57 % en CMSCSE-red, con recall alto (93.10 %) pero precision muy baja (15.70 %); no es fiable para esa categoria sin filtros adicionales.
- La cuantizacion Q4_K_M/Q4_0 sube el FPR de OpTCNCR-red de 5.26 % a 10.53 % respecto a FP32/BF16, aunque el F1 global mejora ligeramente.
- Riesgo de alucinacion: aunque la salida se valida sintacticamente (1.017/1.017 S-expressions validas), el contenido del veredicto puede ser incorrecto; no debe usarse como unica linea de defensa.
- Sesgos conocidos: no documentados en la informacion disponible; el corpus de entrenamiento (3.427 ventanas) es pequeno y puede no representar todos los entornos.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-0.5B-Instruct.
- Requiere un preprocesado especifico (ventanas de eventos LSM/VED y system prompt concreto: "Linux IDS: classify event window into a composable alist verdict S-expression.") para obtener resultados correctos.
- Cero descargas y cero likes en el momento de la consulta; ecosistema y validacion externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HardenedLinux/Animula-Boom-Sec-Blue-0.5B-Community
- Repositorio SonicBoom: https://github.com/hardenedlinux/SonicBoom
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Organizacion HardenedLinux: https://huggingface.co/HardenedLinux
