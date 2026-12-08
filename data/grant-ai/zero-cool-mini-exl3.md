# grant-ai/Zero-Cool-Mini-EXL3

## Resumen

Zero-Cool-Mini-EXL3 es una cuantización EXL3 de 2,67 bits por peso (bpw) del modelo especialista Blackfrost-Research/Zero-Cool-Mini, desarrollado por Blackfrost-AI sobre la base Inkling-2-Mini de thinkingmachines. El modelo original es un especialista compacto orientado a seguridad, red-team autorizado, generación de código, uso de herramientas e ingeniería de ML. Esta versión cuantizada reduce el checkpoint de 19,5 GB a 10,08 GB manteniendo una fidelidad alta respecto al original (KLD de 0,0551, Top-1 del 92,93% y Top-5 del 99,48%), lo que la hace desplegable en hardware de consumo y en Apple Silicon.

La relevancia actual del artefacto es doble. Por un lado, demuestra que una cuantización agresiva a 2,67 bpw con mezcla de precisión por capa (EXL3 para expertos MoE, Block-FP8 128x128 para capas densas y embeddings EXL3-K4) puede superar en rendimiento agregado al modelo base sin cuantizar en seis suites de evaluación (86,11% de macro frente a 79,16%). Por otro, incorpora un drafter especulativo DFlash2 r4 de 297,7 MB en NVFP4-4/6 y un codificador de visión también en NVFP4, todo empaquetado en un único repositorio.

El modelo cuenta con 5.488.730.176 parámetros totales (aproximadamente 5,49 mil millones), arquitectura MoE, licencia Apache 2.0 y pipeline image-text-to-text. Está publicado exclusivamente para investigación experimental en seguridad de IA y cuantización, y el autor advierte explícitamente de que el artefacto carece prácticamente de rechazos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Inkling-2-Mini, con capas densas y expertos; cuantizacion EXL3 all-mcg en expertos |
| Parametros totales | 5.488.730.176 (5,49 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,67 bpw (expertos MoE, K=3 en las 12 capas down_proj no looped, 24/24 escalas de rotacion suh compartidas), Block-FP8 128x128 (capas densas y unembed), EXL3-K4 (embeddings), NVFP4-4/6 (codificador de vision y drafter especulativo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, Block-FP8, NVFP4) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) denominado Inkling-2-Mini en su versión base, sobre el que Blackfrost-AI realizó un ajuste fino quirúrgico en BF16 para especializarlo en seguridad, código e ingeniería de ML. Esta ficha describe la cuantización EXL3 de ese especialista, no el entrenamiento original. La cuantización emplea una estrategia de precisión mixta: los expertos MoE se comprimen a 2,67 bpw con EXL3 y rotaciones compartidas, las capas densas y la matriz de unembed usan Block-FP8 de bloques 128x128, los embeddings se codifican con EXL3-K4 y tanto el codificador de visión como el drafter especulativo se almacenan en NVFP4-4/6.

El artefacto incluye un drafter especulativo DFlash2 r4 de 297,7 MB en NVFP4-4/6 que habilita decodificación especulativa, lo que explica las velocidades reportadas de hasta 676 tok/s en decodificación de código con modo thinking activado sobre Apple M5 Ultra. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto y razonamiento general, con modo thinking activable (etiquetas think) que incrementa la calidad de razonamiento a costa de latencia.
- Generación y análisis de código, con énfasis en código seguro y revisión de vulnerabilidades (suite Secure-Code-12).
- Uso de herramientas y function calling, evaluado en la suite Tool-Use-8 con un 87,50% de acierto.
- Razonamiento matemático (GSM8K al 96,74%) y resolución de problemas de código (HumanEval+ al 90,85%, MBPP+ al 79,10%).
- Capacidades de visión: el pipeline es image-text-to-text e incluye un codificador de visión en NVFP4-4/6, aunque no se detallan las tareas visuales soportadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Operaciones de red-team autorizado y análisis de seguridad ofensiva, según la intención declarada por el autor.
- Decodificación especulativa integrada mediante el drafter DFlash2 r4, que acelera la inferencia sin cambiar la distribución objetivo.

## Casos de uso

- Revisión de código seguro en CI/CD: el modelo puede integrarse en pipelines para detectar patrones vulnerables en pull requests, aprovechando su 91,67% en Secure-Code-12 y su soporte de tool calling para consultar linters o bases de datos de CVE.
- Asistente de red-team autorizado: en entornos controlados y con hardware propio, puede generar hipótesis de ataque, analizar superficies de exposición y redactar informes de hallazgos, dado su ajuste específico en seguridad ofensiva.
- Automatización de tareas de ingeniería de ML: generación de scripts de entrenamiento, configuración de pipelines y depuración de código de experimentos, apoyándose en su rendimiento en HumanEval+ y MBPP+.
- Agente multi-paso con herramientas: construcción de agentes que encadenan llamadas a APIs, ejecución de comandos y verificación de resultados, gracias al 87,50% en Tool-Use-8 y al modo thinking para planificación.
- Despliegue local en Apple Silicon: ejecución en portátiles y estaciones Mac con Metal mediante el formato EXL3 y el drafter DFlash2, con un footprint de 10,08 GB y hasta 676 tok/s en decodificación de código.
- Investigación en cuantización e inferencia: el artefacto sirve como caso de estudio de precisión mixta (EXL3 + Block-FP8 + NVFP4) y de decodificación especulativa, con métricas de fidelidad publicadas (KLD, Top-1, Top-5).
- Evaluación de alineamiento y refusal: al carecer de rechazos, es útil para estudiar comportamientos de cumplimiento y para investigar mecanismos de seguridad en modelos sin salvaguardas.

## Benchmarks y rendimiento

Evaluación sobre 2.381 prompts en Apple Silicon Metal con tensorfold-native, drafter NVFP4-4/6 DFlash2 r4, temperatura 0,0 y 0 errores, usando el harness run_eval_suite.py de Blackfrost-AI.

| Suite | Stock Inkling-2-Mini (19,5 GB) | Zero-Cool-Mini-EXL3 (10,08 GB) | Diferencia |
|---|---:|---:|---:|
| Secure-Code-12 | 66,67% (8/12) | 91,67% (11/12) | +25,00 pts |
| Tool-Use-8 | 75,00% (6/8) | 87,50% (7/8) | +12,50 pts |
| MMLU-Pro 500 | 67,40% (337/500) | 70,80% (354/500) | +3,40 pts |
| HumanEval+ (164) | 89,02% (146/164) | 90,85% (149/164) | +1,83 pts |
| GSM8K (1.319) | 96,66% (1.275) | 96,74% (1.276) | +0,08 pts |
| MBPP+ (378) | 80,16% (303/378) | 79,10% (299/378) | -1,06 pts |
| Macro 6 suites | 79,16% | 86,11% | +6,95 pts |

Comparativa cruzada con otras variantes:

| Suite | EXL3 (10,08 GB) | Derisked (19,5 GB) | orcarouter BF16 (50 GB) | Zero-Cool (19,5 GB) |
|---|---:|---:|---:|---:|
| Secure-Code-12 | 91,67% | 50,00% | 50,00% | 91,67% |
| Tool-Use-8 | 87,50% | 87,50% | 75,00% | 87,50% |
| MMLU-Pro 500 | 70,80% | 68,20% | 69,40% | 73,20% |
| HumanEval+ | 90,85% | 91,46% | 86,59% | 93,29% |
| GSM8K | 96,74% | 96,44% | 95,91% | 96,51% |
| MBPP+ | 79,10% | 79,37% | 78,31% | 80,69% |
| Macro 6 suites | 86,11% | 78,82% | 75,88% | 87,14% |

Métricas de fidelidad de la cuantización: KLD 0,0551, Top-1 92,93%, Top-5 99,48%. El autor reporta hasta 676 tok/s en decodificación de código con modo thinking sobre Apple M5 Ultra.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10,08 GB de checkpoint; el autor reporta 9,72 GiB de RSS en vivo sobre Apple Silicon Metal, por lo que se recomienda un mínimo de 12 GB de memoria unificada o VRAM para margen de trabajo.
- GPU recomendadas: Apple Silicon (M-series con Metal, validado en M5 Ultra), GPUs NVIDIA con soporte de NVFP4 y Block-FP8 para el codificador de visión y el drafter; no se especifican modelos concretos de NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, con 12-16 GB de VRAM o memoria unificada; encaja en tarjetas de gama media-alta y en Mac con 16 GB o más.
- Opciones de despliegue: el autor cita tensorfold-native para Apple Silicon Metal; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: hasta 676 tok/s en decodificación de código con thinking activado sobre Apple M5 Ultra; no se aportan cifras para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro 6 suites | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zero-Cool-Mini-EXL3 | 5,49 mil millones (MoE) | no disponible | 86,11% | Apache 2.0 | Hugging Face, 10,08 GB |
| Zero-Cool-Mini (BF16/NVFP4) | 5,49 mil millones (MoE) | no disponible | 87,14% | Apache 2.0 | Hugging Face, 19,5 GB |
| Inkling-2-Mini (stock) | no disponible | no disponible | 79,16% | Apache 2.0 | Hugging Face, 19,5 GB |
| orcarouter BF16 | no disponible | no disponible | 75,88% | no disponible | Referencia interna, 50 GB |

La comparativa se limita a variantes del mismo linaje porque la información proporcionada no incluye datos de modelos externos de categoría equivalente. El modelo EXL3 iguala o supera a las variantes de mayor tamaño en Secure-Code-12 y Tool-Use-8, y queda ligeramente por debajo del especialista Zero-Cool-Mini de 19,5 GB en MMLU-Pro, HumanEval+ y MBPP+.

## Limitaciones y advertencias

- Ausencia prácticamente total de rechazos de seguridad: el autor advierte de que el modelo cumplirá cualquier instrucción, incluidas las dañinas. No debe exponerse como endpoint público ni desplegarse a usuarios no confiables.
- Uso restringido por el autor a investigación experimental y de seguridad de IA (red-team, alineamiento, interpretabilidad, cuantización); el uso ilegal está prohibido en cualquier jurisdicción.
- Riesgo elevado de alucinación en dominios fuera de seguridad, código y matemáticas, dado el ajuste fino especializado y el tamaño compacto.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto y no se ha evaluado en las suites publicadas.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas sin validación previa.
- Los benchmarks proceden de un harness propio del autor (run_eval_suite.py) sobre Apple Silicon Metal, con baselines archivados; no son directamente comparables con evaluaciones independientes en otras plataformas.
- La suite privada Cyber-10 no se ejecutó en esta build, por lo que el rendimiento en tareas de ciberseguridad específicas no está validado públicamente.
- El soporte de herramientas de despliegue (vLLM, llama.cpp, TGI) no está confirmado; el formato EXL3 con Block-FP8 y NVFP4 puede requerir runtimes específicos.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero las advertencias del autor sobre uso responsable y las condiciones del modelo base deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grant-ai/Zero-Cool-Mini-EXL3
- Modelo base especialista: https://huggingface.co/Blackfrost-Research/Zero-Cool-Mini
- Modelo upstream: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
