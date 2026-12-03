# guibibeau/Inkling-2-Mini-Systems-v6

## Resumen

Inkling-2-Mini-Systems-v6 es un ajuste fino (fine-tuning) del modelo base Inkling-2-Mini, publicado por el desarrollador independiente guibibeau bajo licencia Apache 2.0. Se trata de un modelo de generación de texto orientado a razonamiento técnico de largo alcance, con especialización declarada en ingeniería de software, auditoría de seguridad defensiva y generación de kernels de GPU para arquitecturas Blackwell (SM120). El modelo se distribuye en formato safetensors con cuantización de 8 bits mediante ModelOpt, y ocupa 20,2 GB en el repositorio.

Con 26.388.646.440 parámetros totales (aproximadamente 26,4 mil millones), el modelo se posiciona en la gama media-alta de modelos densos. La model card documenta un pipeline de entrenamiento en dos etapas sobre una única GPU NVIDIA RTX PRO 6000 Blackwell de 98 GB: primero un refinamiento supervisado con rejection fine-tuning (RFT) sobre trazas de cadena de pensamiento larga verificadas, y después una optimización por preferencias SimPO verificada por ejecución. El autor publica una progresión comparativa frente al modelo base prístino y frente a la versión anterior v5 en diez benchmarks internos y oficiales.

La relevancia de esta ficha radica en que el modelo está hiperespecializado en dominios muy concretos (kernels CUDA/Triton, parcheo de código y auditoría de seguridad) y emplea una metodología de entrenamiento poco habitual (LoRA BF16 sin pérdida sobre atención, con expertos y controladores de bucle congelados). No obstante, la información pública es limitada: no se especifican la longitud de contexto, los idiomas soportados ni la arquitectura del modelo base, y los benchmarks son en su mayoría internos y no reproducibles de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor menciona componentes de atención, expertos y controladores de bucle, lo que sugiere una arquitectura híbrida tipo MoE con bucles; no se detalla) |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | No disponible (los tags y la model card mencionan "expertos" y "controladores de bucle", pero no se confirma que sea MoE ni se da el número de parámetros activos) |
| Longitud de contexto | No disponible (las trazas de entrenamiento se limitan a 10.240 tokens, pero no se declara la ventana de contexto de inferencia) |
| Tipos de cuantizacion | 8 bits (modelopt); pesos en safetensors; el entrenamiento usa LoRA BF16 sin pérdida |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 bits, modelopt) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base más allá de referencias indirectas: menciona "expertos" (posible mezcla de expertos), "controladores de bucle" (posible arquitectura recurrente o de bucle) y una modificación de los parámetros de atención mediante LoRA de rango 64 (`r_attn=64`). El ajuste fino se aplicó exclusivamente sobre 41,0 millones de parámetros BF16 de atención, dejando intactos los expertos (sin tocar NVFP4/MXFP8) y los controladores de bucle. La fusión de los pesos LoRA se realizó en BF16 sin pérdida en 14,9 s (etapa 1) y 19,1 s (etapa 2).

El entrenamiento consta de dos etapas. La primera es un RFT multi-dominio sobre política con 1.035 trazas de cadena de pensamiento larga verificadas y sin truncamiento (≤10.240 tokens), destiladas desde la versión v5: 29 % kernels de GPU, 30 % ingeniería de software con reparaciones de 2-3 turnos, 30 % ciberseguridad defensiva con reparaciones de 2-3 turnos y 11 % LiveCodeBench v5 disjunto. Se usó un learning rate coseno de 2,5e-5 y la pérdida de validación bajó de 0,2316 a 0,1911. La segunda etapa aplica SimPO híbrido con SFT sobre política y verificación por ejecución, con 185 pares (rápido/aprobado frente a lento/fallido) y retropropagación secuencial por regla de la cadena, alcanzando 88,0 GB de VRAM pico sin copia del modelo de referencia.

## Capacidades

- Generación de texto y razonamiento de cadena de pensamiento larga (long-CoT), con trazas de hasta 10.240 tokens durante el entrenamiento.
- Generación y verificación de kernels de GPU para CUDA y Triton, específicamente orientados a la arquitectura Blackwell SM120.
- Ingeniería de software: parcheo de código en Python 3.14, C++20 (con sanitizers ASan y UBSan) y Node 24, incluyendo reparaciones multi-turno.
- Auditoría de seguridad defensiva sobre bases de código de varios ficheros, con detección y corrección de vulnerabilidades.
- Razonamiento matemático y resolución de problemas tipo competición (evaluado en AIME 2025).
- Capacidad de resolución visual de problemas de razonamiento abstracto (evaluado en TrackingAI Mensa Norway Visual IQ), aunque no se declara soporte de visión nativo.
- No se declara soporte explícito de tool calling ni de function calling en la model card.
- No se declara soporte de agentes ni de razonamiento multi-paso orquestado más allá de las reparaciones de 2-3 turnos del entrenamiento.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Generación de kernels CUDA/Triton para GPUs Blackwell: el modelo está entrenado específicamente sobre kernels verificados para SM120 y puede producir implementaciones de bajo nivel optimizadas para esta arquitectura, con una tasa de compilación del 98 % en KernelBench-Verified L1 según la model card.
- Auditoría de seguridad defensiva de repositorios: el modelo analiza bases de código de varios ficheros en busca de vulnerabilidades y propone parches, con un rendimiento declarado de 68 % de precisión en el primer intento (p@1) en auditorías de tres ficheros.
- Reparación automática de código en pipelines de CI/CD: dado un fallo de compilación o de test, el modelo genera parches multi-turno en Python, C++ y Node, adecuado para integrarse en flujos de corrección automática.
- Resolución de problemas matemáticos de competición: con un 76,7 % en AIME 2025, puede emplearse como asistente de razonamiento matemático en entornos educativos o de investigación.
- Generación de código competitivo: evaluado en LiveCodeBench v6 con un 52,6 %, útil para prototipado rápido de soluciones algorítmicas.
- Optimización de código de bajo nivel: las evaluaciones en KernelBench L2 y L3 (94 % y 86 % de compilación) indican capacidad para generar implementaciones de arquitecturas completas y no solo kernels aislados.
- Análisis de razonamiento abstracto visual: aunque no se declara visión nativa, su rendimiento en tests de CI visual (IQ 121) sugiere posible uso en tareas de razonamiento abstracto si se dispone de un pipeline de descripción textual de imágenes.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. La mayoría son benchmarks internos ("100 % held-out, execution-verified") no verificables de forma independiente.

| Benchmark | Base prístino | v5 | v6 (esta versión) |
|---|---|---|---|
| TrackingAI Mensa Norway Visual IQ (35) | IQ 118 | IQ 115 | IQ 121 |
| Auditoría cyber defensiva 3 ficheros (25), p@1/2/3 | 56 / 72 / 80 % | 60 / 80 / 88 % | 68 / 88 / 88 % |
| SWE largo alcance 3 ficheros (25), p@1/2/3 | 52 / 68 / 72 % | 60 / 72 / 76 % | 60 / 80 / 80 % |
| AIME 2025 oficial (30) | 70,0 % (21/30) | 76,7 % (23/30) | 76,7 % (23/30) |
| KernelBench-Verified L1 (100) | 95 % comp / 70 % 4-dist / 36 % f1 / 0,998x | 95 % / 68 % / 40 % / 1,065x | 98 % comp / 72 % 4-dist / 35 % f1 / 0,883x |
| KernelBench-Verified L2 (100) | 88 % / 65 % / 40 % / 0,938x | 94 % / 68 % / 48 % / 0,952x | 94 % / 68 % / 48 % / 0,977x |
| KernelBench-Verified L3 (50) | 76 % / 58 % / 20 % / 0,652x | 86 % / 68 % / 34 % / 0,799x | 86 % / 60 % / 34 % / 0,813x |
| LiveCodeBench v6 oficial (175) | 53,7 % | 54,9 % | 52,6 % |
| SWE held-out (84), Py 3.14 / C++20 ASan+UBSan / Node 24 | 45,2 % / 56,0 % | 44,0 % / 58,3 % | 44,0 % / 52,4 % |
| Cyber defensivo held-out (60), Py / C++20 ASan / Node | 50,0 % / 61,7 % | 51,7 % / 60,0 % | 48,3 % / 58,3 % |

Nota: el autor reconoce que en la versión v6 hubo un problema de "sobrepensamiento" (overthinking) en el que la mayoría de los fallos en SWE y cyber held-out fueron respuestas vacías tras superar los 16k tokens, y que se corregirá en la v7.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,2 GB en cuantización de 8 bits, por lo que se necesitan al menos ~21-22 GB de VRAM para cargar los pesos, más overhead de contexto y activaciones.
- GPU recomendadas: el modelo fue entrenado en una NVIDIA RTX PRO 6000 Blackwell (98 GB), pero para inferencia en 8 bits bastaría con una RTX 4090 (24 GB) o RTX 5090, aunque con margen ajustado. Para mayor comodidad, A100 40/80 GB, H100 o L40S.
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más (RTX 4090, RTX 5090) en cuantización de 8 bits; en 4 bits (no documentado oficialmente) cabría en GPUs de 16 GB.
- Opciones de despliegue: no se documentan explícitamente, pero al ser safetensors estándar es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). La cuantización modelopt de 8 bits puede requerir TensorRT-LLM o ModelOpt para su carga óptima.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma categoría, ya que no se conoce el modelo base sobre el que se construye Inkling-2-Mini ni sus especificaciones completas (contexto, arquitectura, idiomas). A modo orientativo, se compara con modelos densos de tamaño similar en la franja de 24-32 mil millones de parámetros:

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Inkling-2-Mini-Systems-v6 | ~26,4 B | No disponible | Apache 2.0 | Especializado en kernels, SWE y cyber defensivo |
| Qwen2.5-Coder-32B | 32,5 B | 128k | Apache 2.0 | Código generalista |
| Gemma-2-27B | 27 B | 8k | Gemma license | Texto generalista |
| Mistral-Small-24B | 24 B | 32k | Apache 2.0 | Texto generalista |

La comparación de rendimiento no es posible porque los benchmarks del Inkling-2 son mayoritariamente internos y no se reportan resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un ajuste fino especializado en código y seguridad, puede heredar sesgos del modelo base, que no se especifica.
- Riesgo de alucinación: presente como en cualquier LLM; el autor documenta un problema específico de "sobrepensamiento" en v6 por el que muchas respuestas quedaron vacías tras superar los 16k tokens, lo que afecta a la fiabilidad en tareas largas.
- Limitaciones de contexto: no se declara la ventana de contexto; las trazas de entrenamiento se limitan a 10.240 tokens, y el autor reconoce fallos por truncamiento/sobrepensamiento más allá de 16k tokens.
- Limitaciones de idioma: no se especifican los idiomas soportados; el entrenamiento se centró en código y texto técnico, probablemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base subyacente podría tener su propia licencia no declarada, lo que supone un riesgo legal si se usa en producción.
- Caveats para producción: los benchmarks son mayoritariamente internos y no verificables de forma independiente; el modelo está hiperespecializado y su rendimiento en tareas generales es desconocido; la cuantización de 8 bits puede degradar ligeramente la calidad frente a BF16; el autor ya anuncia una v7 con correcciones, lo que sugiere que v6 no es una versión estable a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v6
- Versión anterior v5: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de código SWE y cyber verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
