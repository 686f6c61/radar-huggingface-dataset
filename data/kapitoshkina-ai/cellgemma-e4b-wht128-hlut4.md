# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es una cuantización de precisión reducida del modelo google/cellgemma-e4b, un modelo de lenguaje especializado en biología de células individuales (single-cell) y predicción de perturbaciones transcriptómicas, construido sobre la arquitectura Gemma 4 E4B. Lo publica el usuario kapitoshkina-ai, que aplica una técnica propia de cuantización denominada WHT128-HLUT4 sobre los pesos maestros en BF16, con el objetivo declarado de preservar la estabilidad numérica y minimizar la divergencia respecto al modelo original.

El modelo hereda la tarea de cellgemma: razonar sobre datos de expresión génica de célula única, predecir el efecto de perturbaciones génicas (por ejemplo, sobre ERAP1) y responder a consultas de biología computacional. La model card es inusualmente extensa y está dominada por afirmaciones de conformidad normativa (ISO/IEC 27001, ISO/IEC 42001, IEC 62304, FIPS 205) y por detalles de un runtime propio en C++17 para hardware AMD gfx906, Tenstorrent Blackhole P150A y TPU v6e/v5e, más que por especificaciones convencionales del modelo.

La relevancia de esta ficha es doble: por un lado, documenta una variante cuantizada de un modelo científico de nicho; por otro, advierte de que gran parte de la información publicada no es verificable de forma independiente y de que no se han publicado resultados de benchmarks estándar. El repositorio ocupa 11,7 GB y acumula 550 descargas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (tag `gemma4_text`); detalles internos no disponibles |
| Parámetros totales | No disponible (la nomenclatura E4B sugiere un modelo eficiente de la familia Gemma 4, pero no se confirma el recuento) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (la model card menciona KV de 1M en el contexto de la cuantización, sin confirmar la ventana operativa) |
| Tipos de cuantización | WHT128-HLUT4 (esquema propio del autor); pesos en bf16 según tags; el modelo base se distribuye presumiblemente en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también se mencionan GGUF y oMLX como formatos de terceros en el texto de la model card) |

## Arquitectura y entrenamiento

El modelo base google/cellgemma-e4b es un modelo de la familia Gemma 4 adaptado al dominio de célula única y transcriptómica, con capacidades declaradas de predicción de perturbaciones. La variante aquí descrita no documenta el proceso de entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); esa información no está disponible en la model card.

La contribución del autor es la cuantización WHT128-HLUT4, descrita como una transformada de Walsh-Hadamard de 128 puntos (isométrica, con número de condición κ₂(Q)=1) combinada con una tabla de búsqueda de bajo rango, aplicada directamente sobre los pesos maestros en BF16. La model card afirma que se preserva un "spine" no experto en BF16/FP32, una KV en BF16 y un indexador DSA de 8/8 cabezas en 16/32 bits, y cita cotas de error backward de Wilkinson y criterios de rango numérico de Mirsky/Eckart-Young. No hay evidencia independiente publicada de estas afirmaciones.

## Capacidades

- Generación de texto y razonamiento sobre consultas de biología computacional y transcriptómica.
- Predicción de perturbaciones génicas (perturbation prediction), incluyendo el gen ERAP1 citado en los tags.
- Análisis de datos de célula única (single-cell) y expresión génica.
- Capacidades de "science skills" declaradas en los tags del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Despliegue en hardware específico: AMD gfx906 (ROCm/HIP), Tenstorrent Blackhole P150A, Google Cloud TPU v6e/v5e (Pallas), según la model card.

## Casos de uso

- Predicción del efecto de perturbaciones génicas: el modelo puede estimar cambios en el perfil transcriptómico ante la alteración de un gen concreto, útil en cribados funcionales in silico previos a experimentos de laboratorio.
- Análisis exploratorio de datos single-cell: interpretación y resumen de matrices de expresión génica por célula, apoyando la anotación de tipos celulares o la detección de estados transcripcionales.
- Priorización de dianas terapéuticas: uso del modelo para generar hipótesis sobre genes candidatos y sus interacciones, que luego se validan experimentalmente.
- Asistencia en pipelines de biología computacional: integración del modelo en flujos que requieran generación de texto técnico sobre resultados de secuenciación, siempre con validación humana.
- Despliegue en entornos regulados con requisitos de auditoría: la model card promete un paquete `iso-audit-pack/` y un runtime C++17 sin dependencias de red, lo que podría encajar en infraestructuras con restricciones de egress y trazabilidad de SOUP.
- Investigación en cuantización de modelos científicos: la variante WHT128-HLUT4 sirve como caso de estudio para evaluar la degradación de un modelo de dominio biológico bajo cuantización agresiva.
- Ejecución en hardware no convencional: los tags indican soporte para AMD gfx906, Tenstorrent Blackhole y TPU, lo que permite experimentar en aceleradores alternativos a NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card cita una divergencia KLD de 0,012301 nats respecto al modelo original y menciona cifras de KLD de hasta 0,6230 nats para cuantizaciones de terceros, pero no se aportan resultados de MMLU, HumanEval, GSM8K ni de tareas específicas de transcriptómica, ni comparaciones verificables con el modelo base.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 11,7 GB, lo que sugiere que los pesos cuantizados caben en GPUs con 16-24 GB, pero no se confirma.
- GPU recomendadas: la model card menciona AMD Instinct MI50 (gfx906) con ROCm/HIP, Tenstorrent Blackhole P150A y Google Cloud TPU v6e/v5e. No se citan GPU NVIDIA concretas.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de repositorio podría caber en tarjetas de 16 GB o más, pero no hay datos oficiales.
- Opciones de despliegue: runtime propio en C++17 del autor (repositorios bespokeontology), además de formatos GGUF y oMLX mencionados en el texto. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | No disponible | No disponible | Apache 2.0 | Hugging Face (550 descargas) | Cuantización comunitaria de cellgemma-e4b |
| google/cellgemma-e4b | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) | Modelo original de Google para single-cell |
| google/gemma-4-E4B-it | No disponible | No disponible | No disponible en esta ficha | Hugging Face (modelo base) | Modelo generalista de la familia Gemma 4 |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La model card contiene un volumen elevado de afirmaciones de conformidad normativa (ISO, IEC, FIPS) que no van acompañadas de certificados ni auditorías independientes verificables; deben tratarse como declaraciones del autor, no como certificaciones.
- No se han publicado benchmarks estándar ni evaluaciones en tareas de transcriptómica, por lo que el rendimiento real frente al modelo base es desconocido.
- La cuantización WHT128-HLUT4 es un esquema propio sin validación externa; el riesgo de degradación en tareas científicas sensibles es real.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominios biomédicos donde una predicción errónea puede orientar mal un experimento.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se confirma el soporte de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/cellgemma-e4b puede tener condiciones adicionales que deben revisarse antes de producción.
- El despliegue depende de runtimes propios del autor (C++17, hardware específico), lo que reduce la portabilidad y aumenta el coste de mantenimiento.
- La información sobre tool calling, agentes y contexto largo no está confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- Modelo base alternativo: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio relacionado (ERNIE 5.5 Flash Preview, WHT128-HLUT4): https://huggingface.co/kapitoshkina-ai/ERNIE-5.5-Flash-Preview-WHT128-HLUT4
- Runtime AMD/Tenstorrent: https://github.com/bespokeontology/ernie55-flash-preview-wht128-hlut4
- Runtime TPU: https://github.com/bespokeontology/ernie55-flash-preview-tpu
- Runtime NVIDIA: https://github.com/bespokeontology/ernie55-flash-preview-cuda-spark
