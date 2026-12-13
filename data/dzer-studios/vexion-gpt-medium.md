# DZER-Studios/Vexion-gpt-medium

## Resumen

Vexion-gpt-medium es un modelo de lenguaje de arquitectura transformer densa desarrollado desde cero en PyTorch por DZER-Studios. Con 345 millones de parámetros y un vocabulario de 40.960 tokens, se posiciona como un modelo base (no instruido) entrenado sobre el corpus multilingüe CulturaX, con foco exclusivo en el idioma ruso. El proyecto nace con un objetivo declarado de comprensión profunda de la arquitectura Transformer, la optimización de memoria y el proceso de preentrenamiento sin depender de frameworks de terceros pesados.

El modelo emplea una arquitectura GPT clásica sin innovaciones como MoE o RoPE, apoyándose en atención causal estándar y activaciones GELU/SiLU. Integra Flash Attention mediante kernels fusionados para reducir el consumo de VRAM durante el entrenamiento, y utiliza un DataLoader personalizado que transmite datos binarios en crudo para evitar la sobrecarga del recolector de basura de Python. El entrenamiento se realizó sobre 39.000 millones de tokens durante 570 horas en una única GPU RTX 3060 Ti de 8 GB o RTX 4060 Ti de 16 GB.

Su relevancia actual es limitada pero instructiva: se trata de un ejercicio de ingeniería de bajo nivel que demuestra que es posible entrenar un modelo de 345M parámetros en hardware de consumo. Sin embargo, su arquitectura completamente personalizada implica que no es compatible con la librería `transformers` de Hugging Face, lo que restringe su adopción a los scripts propios del repositorio. La longitud de contexto es de 1.024 tokens, muy por debajo de los estándares actuales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer densa tipo GPT (atención causal, sin MoE ni RoPE) |
| Parámetros totales | 345.303.040 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | No disponible (solo safetensors en fp32 según el autor) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Vocabulario | 40.960 tokens |
| Dataset de entrenamiento | uonlp/CulturaX |
| Tokens de preentrenamiento | 39.000 millones |
| Train_Loss | 2,58 |
| Val_Loss | 2,53 |
| Total de pasos | 382.500 |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso clásico de tipo GPT, sin mezcla de expertos (MoE) ni codificaciones posicionales rotatorias (RoPE). Emplea atención causal estándar con funciones de activación GELU/SiLU y una configuración totalmente desacoplada mediante `config.json` conforme a los estándares de Hugging Face (soporte para `hidden_size`, `num_hidden_layers`, etc.). Incorpora Flash Attention con kernels fusionados para el cálculo de atención, lo que reduce drásticamente el consumo de VRAM y permite entrenar con tamaños de lote que antes provocaban OOM. El DataLoader fue reescrito para transmitir datos binarios (`.bin`) evitando el recolector de basura de Python y la caché del sistema Windows, manteniendo una tasa de alimentación de tokens estable. El optimizador utilizado es Adaw, que almacena todos sus valores en formato de 32 bits para lograr un LOSS más bajo.

El entrenamiento se realizó sobre el dataset CulturaX, con 39.000 millones de tokens y un total de 382.500 pasos. Las condiciones de hardware fueron una única RTX 3060 Ti de 8 GB o una RTX 4060 Ti de 16 GB, con batch_size de 12 y accumulate_steps de 8 a contexto 256, o batch_size de 8 y accumulate_steps de 32 a contexto 1.024. El tiempo total de entrenamiento fue de 570 horas. No se menciona el uso de RLHF, DPO ni ajuste por instrucciones; se trata de un modelo base.

## Capacidades

- Generación de texto autoregresiva en ruso, con capacidad de continuar prompts y producir texto coherente a nivel de párrafo.
- Modelo base sin ajuste por instrucciones: no está diseñado para seguir instrucciones complejas ni para conversación multi-turno estructurada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades multilingües: únicamente ruso; no se reporta soporte para otros idiomas.
- Capacidades especiales: no se reportan modos de pensamiento, visión ni audio.
- Compatibilidad limitada: no funciona con `AutoModelForCausalLM` ni con la API estándar de `transformers`; requiere los scripts propios del repositorio (`model.py`, `generate.py`, `generation.py`).

## Casos de uso

- Investigación educativa sobre arquitecturas transformer: el modelo sirve como caso de estudio reproducible para entender el entrenamiento de un GPT denso desde cero en PyTorch, con código de entrenamiento y generación incluido en el repositorio.
- Generación de texto en ruso para prototipos: puede emplearse para completar textos, generar párrafos o producir contenido sintético en ruso en entornos de experimentación donde no se requiera alta calidad.
- Fine-tuning sobre dominios específicos en ruso: al ser un modelo base con licencia Apache 2.0, puede ajustarse con datasets propios para tareas concretas como clasificación de texto o generación especializada, siempre usando los scripts del repositorio.
- Experimentación con optimizadores y técnicas de memoria: su implementación con Adaw y Flash Attention permite estudiar el impacto de estas técnicas en el entrenamiento con hardware de consumo.
- Benchmarking de eficiencia en GPUs de gama media: útil para medir throughput y consumo de VRAM en tarjetas como RTX 3060 Ti o RTX 4060 Ti en escenarios controlados.
- Docencia y formación técnica: adecuado para cursos o talleres donde se explique el funcionamiento interno de un transformer sin depender de abstracciones de alto nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento:

| Métrica | Valor |
|---|---|
| Train_Loss | 2,58 |
| Val_Loss | 2,53 |
| Total de pasos | 382.500 |
| Tokens de preentrenamiento | 39.000 millones |
| Tiempo de entrenamiento | 570 horas |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 345M parámetros en fp32 (aproximadamente 1,4 GB de pesos), la inferencia requiere alrededor de 2-4 GB de VRAM, dependiendo del tamaño de lote y la longitud de contexto.
- GPU recomendadas: RTX 3060 Ti (8 GB) o RTX 4060 Ti (16 GB) según el propio autor; cualquier GPU con al menos 4 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma estándar, ya que requiere los scripts propios del repositorio (`generate_base.py`). No se ofrece formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Compatibilidad HF | Idiomas |
|---|---|---|---|---|---|
| Vexion-gpt-medium | 345M | 1.024 | Apache 2.0 | No (custom code) | Ruso |
| GPT-2 medium | 355M | 1.024 | MIT | Sí | Inglés |
| RuGPT-3 small | 125M | 2.048 | Apache 2.0 | Sí | Ruso |
| TinyLlama | 1.1B | 2.048 | Apache 2.0 | Sí | Inglés/multilingüe |

La comparativa se basa en características estructurales, no en rendimiento medido, ya que no se han publicado benchmarks para Vexion-gpt-medium. Frente a GPT-2 medium, comparte tamaño y contexto, pero carece de compatibilidad con `transformers` y de soporte multilingüe amplio. Frente a RuGPT-3 small, este último ofrece mayor contexto y compatibilidad estándar. TinyLlama es sustancialmente mayor y con contexto más amplio, pero de otra categoría de tamaño.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre CulturaX (corpus web ruso), puede heredar sesgos presentes en el texto de internet, incluyendo estereotipos y contenido inapropiado.
- Riesgo de alucinación: alto, al ser un modelo base de 345M parámetros con un LOSS de validación de 2,53; no está alineado ni ajustado por instrucciones.
- Limitaciones de contexto: la ventana de 1.024 tokens es muy reducida para tareas de contexto largo o conversaciones multi-turno.
- Limitaciones de idioma: solo soporta ruso; no se garantiza un rendimiento aceptable en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de compatibilidad con `transformers` y la dependencia de scripts propios complican la integración en producción.
- Caveat para producción: no es compatible con `AutoModelForCausalLM` ni con la API estándar de Hugging Face; requiere los scripts del repositorio (`model.py`, `generate.py`, `generation.py`), lo que limita su adopción en pipelines estándar.
- No se han publicado benchmarks independientes que permitan evaluar su calidad frente a alternativas establecidas.

## Enlaces

- Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium
- Dataset CulturaX: https://huggingface.co/datasets/uonlp/CulturaX
