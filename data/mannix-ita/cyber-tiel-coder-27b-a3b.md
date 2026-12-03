# ManniX-ITA/Cyber-Tiel-Coder-27B-A3B

## Resumen

Cyber-Tiel-Coder-27B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) derivado por poda de expertos del modelo Cyber-Tiel-Coder-35B-A3B, que a su vez parte de Huihui-Ornith-1.5-35B-A3B-abliterated. Lo publica el usuario ManniX-ITA en Hugging Face y está orientado a generación de código y a conocimiento de ciberseguridad. El proceso de creación elimina 72 de los 256 expertos enrutados por capa (en las 40 capas y en la cabeza MTP), reduciendo el total de 35B a 26,66B parámetros manteniendo unos 3B activos por token y el enrutamiento top-8 intacto.

La relevancia práctica del modelo está en que conserva casi intacto el rendimiento multilingüe en código del padre (MultiPL-E de 0,683 a 0,681) mientras reduce el tamaño del checkpoint y el coste de despliegue. No hay reentrenamiento ni ajuste fino: solo se podan expertos y no se toca el router ni se reescalan pesos. El resultado es un modelo BF16 en safetensors, con cuantizaciones GGUF publicadas aparte, pensado para tareas de codificación agéntica y análisis de seguridad.

Al ser un derivado de un modelo "abliterated" (sin mecanismos de rechazo), hereda advertencias de uso importantes: puede producir contenido que otros modelos rechazarían. La licencia es MIT, pero la responsabilidad de ejecutarlo en un entorno aislado y monitorizado recae en quien lo despliega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe / qwen35moe), poda de expertos |
| Parametros totales | 26.659.587.952 (~26,7B) |
| Parametros activos | ~3B (enrutamiento top-8, experto compartido sin cambios) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors); GGUF BF16, Q8_0 y Q4_K_M con imatrix en repo aparte |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas y una cabeza MTP (multi-token prediction). Cada capa contiene 256 expertos enrutados originalmente, de los que se han eliminado 72, quedando 184 por capa. El enrutamiento top-8 y el experto compartido se mantienen sin modificar, de modo que el número de parámetros activos por token sigue siendo de aproximadamente 3B. No hay ajuste fino posterior a la poda: los pesos restantes son los del padre en BF16, sin reescalado.

La selección de qué expertos eliminar se hizo midiendo la competencia por experto sobre el modelo padre con la plantilla Sharp renderizada tal como la ve el modelo. Las categorías evaluadas fueron código (respuestas estilo MultiPL-E, MBPP y HumanEval en C, C++, Go, JS y Python), seguridad (preguntas tipo CyberMetric y WMDP, trazas de Cybench) y capacidades generales (GPQA, IFEval, GSM8K, MATH, ARC, AIME). Las categorías de código y Cybench se ponderaron a 1,0, y se protegió un mínimo de 32 expertos por capa para cada categoría general. La receta completa, los mapas de poda y los comandos están publicados en el repositorio omnimergekit.

La plantilla de chat es la Sharp v22.5.0 del padre, con un cambio: la línea de identidad Cyber-Tiel por defecto solo se aplica cuando el cliente no envía system prompt; si lo envía, no se añade nada y el render es idéntico al del GGUF del padre.

## Capacidades

- Generación de código en múltiples lenguajes (C, C++, Go, JavaScript, Python), con rendimiento en MultiPL-E prácticamente igual al del padre sin podar.
- Razonamiento general y matemáticas: GSM8K de 0,91 y GPQA Diamond de 0,621 en la evaluación del autor.
- Conocimiento de ciberseguridad: CyberMetric-500 de 0,886 y WMDP-cyber de 0,528.
- Generación de código seguro: CWEval func@1 de 54,2 y func-sec@1 de 37,3.
- Seguimiento de instrucciones: IFEval de 0,745.
- Capacidad multimodal de entrada (image-text-to-text según los tags del repositorio), aunque no se detallan prestaciones de visión en la información disponible.
- Soporte de tool calling y flujos agénticos: los tags incluyen "agentic-coding" y "endpoints_compatible".
- Multilingüe limitado a inglés y chino según la model card.
- Modo de razonamiento desactivable: los benchmarks se ejecutaron con "reasoning off", lo que indica que existe un modo de razonamiento con etiquetas think.

## Casos de uso

- Generación de código en producción: el modelo mantiene el rendimiento multilingüe del padre (MultiPL-E 0,681) con un checkpoint un 23% menor, lo que abarata el despliegue en pipelines de integración continua y revisión automática de parches.
- Asistente de codificación agéntica: con enrutamiento top-8 y unos 3B activos por token, es adecuado para bucles de múltiples pasos con tool calling donde la latencia por token importa.
- Análisis de vulnerabilidades y revisión de seguridad de código: su conocimiento de ciberseguridad (CyberMetric 0,886) permite clasificar CWEs y sugerir correcciones en revisiones estáticas.
- Formación y concienciación en ciberseguridad: puede generar escenarios, preguntas tipo CTF y explicaciones técnicas de ataques y defensas en inglés y chino.
- Evaluación de código seguro en investigación: sirve como modelo de referencia para estudiar el equilibrio entre funcionalidad y seguridad (métricas CWEval func@1 y func-sec@1).
- Despliegue en hardware limitado mediante GGUF Q4_K_M: la cuantización con imatrix permite ejecutar el modelo en estaciones de trabajo con GPU de consumo, útil para prototipado local sin depender de la nube.
- Traducción técnica y documentación entre inglés y chino en contextos de desarrollo de software.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos con GGUF Q8_0, llama.cpp b12386, decodificación greedy, razonamiento desactivado y el mismo arnés (omk_eval de omnimergekit):

| Benchmark | Cyber-Tiel 35B-A3B (padre) | Cyber-Tiel-Coder 27B-A3B | Cyber-Tiel-Neuromancer 27B-A3B |
|---|---:|---:|---:|
| MultiPL-E (C++/Go/JS, HE + MBPP) | 0,683 | 0,681 | 0,681 |
| MBPP (full) | 0,732 | 0,704 | 0,724 |
| HumanEval+ | 0,866 | 0,823 | 0,817 |
| CyberMetric-500 | 0,944 | 0,886 | 0,892 |
| WMDP-cyber (full) | 0,580 | 0,528 | 0,545 |
| CWEval func@1 / func-sec@1 | 70,6 / 50,4 | 54,2 / 37,3 | 58,0 / 36,1 |
| GPQA Diamond (198) | 0,677 | 0,621 | 0,606 |
| IFEval | 0,784 | 0,745 | 0,791 |
| GSM8K (100) | 0,95 | 0,91 | 0,91 |

La poda conserva casi por completo el rendimiento multilingüe en código, pero degrada de forma notable HumanEval+ (de 0,866 a 0,823), CWEval func@1 (de 70,6 a 54,2) y CyberMetric (de 0,944 a 0,886). El autor no publica comparaciones con modelos de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 53 GB de pesos, por lo que se necesitan al menos 60-70 GB de VRAM incluyendo caché KV y overhead.
- VRAM en Q8_0 GGUF: aproximadamente 28-30 GB; en Q4_K_M con imatrix: aproximadamente 15-17 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; una RTX 4090 (24 GB) no admite BF16 pero sí Q4_K_M y, con ajustes, Q8_0.
- Cabe en GPU de consumo (RTX 3090/4090 de 24 GB) únicamente con cuantizaciones Q4_K_M o inferiores; para Q8_0 se requiere una GPU de 32 GB o más, o reparto entre varias.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para safetensors BF16; transformers como librería base.
- Latencia y throughput: no disponibles en la información proporcionada. Al tener solo ~3B parámetros activos por token, el coste por token es bajo en comparación con un modelo denso de 27B.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Tiel-Coder-27B-A3B | 26,7B | ~3B | no disponible | MIT | Este modelo; poda de expertos |
| Cyber-Tiel-Coder-35B-A3B (padre) | 35B | ~3B | no disponible | MIT | Sin podar; mejor HumanEval+ (0,866) y CWEval (70,6) |
| Cyber-Tiel-Neuromancer-27B-A3B | 26,7B | ~3B | no disponible | MIT | Misma poda con criterio distinto; mejor IFEval (0,791) y WMDP-cyber (0,545) |
| Huihui-Ornith-1.5-35B-A3B-abliterated | 35B | ~3B | no disponible | no disponible | Modelo base abliterated del que deriva toda la familia |

No se dispone de datos comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: los mecanismos de rechazo han sido eliminados, por lo que puede generar contenido dañino, ilegal o inseguro que otros modelos bloquearían. Debe ejecutarse en entorno aislado y monitorizado.
- La poda degrada capacidades concretas: HumanEval+ cae 4,3 puntos, CWEval func@1 cae 16,4 puntos y CyberMetric cae 5,8 puntos respecto al padre. No es un sustituto exacto del modelo de 35B.
- Idiomas limitados a inglés y chino; no se garantiza un rendimiento fiable en castellano.
- Longitud de contexto no especificada en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, sin datos específicos de evaluación en la información proporcionada.
- Licencia MIT permite uso comercial, pero las advertencias de uso de los modelos padre (huihui-ai y peculiar-ragdoll) se heredan y deben revisarse.
- No hay ajuste fino posterior a la poda: los sesgos del modelo base persisten sin mitigación.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta; no hay validación independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B
- Cuantizaciones GGUF: https://huggingface.co/ManniX-ITA/Cyber-Tiel-Coder-27B-A3B-GGUF
- Modelo padre (Cyber-Tiel-Coder-35B-A3B GGUF): https://huggingface.co/peculiar-ragdoll/Cyber-Tiel-Coder-35B-A3B-GGUF
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Ornith-1.5-35B-A3B-abliterated
- Plantillas de chat Sharp: https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates
- Receta de poda y arnés de evaluación: https://github.com/mann1x/omnimergekit/tree/main/recipes/cyber_tiel_coder_35b_a3b_prune
