# DZER-Studios/Vexion-gpt-medium

## Resumen

Vexion-gpt-medium es un modelo de lenguaje de arquitectura transformer densa desarrollado por DZER-Studios, entrenado desde cero en PyTorch puro sin depender de frameworks de terceros. Cuenta con 335.079.424 parámetros, un vocabulario de 32.000 tokens y una ventana de contexto nativa de 4096 tokens que puede ampliarse hasta 16384 mediante YaRN. El modelo está especializado exclusivamente en ruso y se entrenó sobre el dataset CulturaX.

El proyecto nace con un objetivo técnico y educativo: comprender a fondo la arquitectura transformer, optimizar el consumo de memoria y los procesos de preentrenamiento. Para ello incorpora Flash Attention, un DataLoader propio que transmite datos binarios evitando la sobrecarga de Python, y el optimizador Adafactor en lugar de AdamW para reducir el uso de VRAM. Su relevancia radica en ser un ejemplo reproducible de entrenamiento de un LLM de 335M en una única GPU de consumo (RTX 4060 Ti de 16 GB).

El modelo se publica como checkpoint base con una pérdida de validación de 2.92 y es relevante ahora porque demuestra que es viable entrenar modelos densos de cientos de millones de parámetros con infraestructura doméstica, aunque su ecosistema de uso es limitado al no ser compatible con la API estándar de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (GPT), sin MoE, con activaciones GELU/SiLU y Flash Attention |
| Parametros totales | 335.079.424 |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 4096 tokens nativa; 16384 con YaRN |
| Tipos de cuantizacion | No disponible (solo pesos safetensors en precisión completa) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código Python propio; no compatible con `AutoModelForCausalLM`) |

## Arquitectura y entrenamiento

Vexion-gpt-medium emplea una arquitectura GPT causal puramente densa, sin mezcla de expertos, con atención causal estándar y funciones de activación GELU/SiLU. La implementación integra Flash Attention mediante kernels fusionados para reducir el consumo de VRAM durante el entrenamiento. La configuración sigue el estándar de `config.json` de Hugging Face (con parámetros como `hidden_size` y `num_hidden_layers`), pero el modelo no es compatible con la API de `transformers`: requiere los scripts propios del repositorio (`model.py`, `generate.py`, `generation.py`).

El entrenamiento se realizó sobre el dataset CulturaX, con un total de 20,97 mil millones de tokens procesados en 102.000 pasos (la tabla del autor indica 102.000 pasos y 102.500 en el texto). Se usó una única RTX 4060 Ti de 16 GB con `batch_size` de 2 y 30 pasos de acumulación, durante 677 horas. El optimizador fue Adafactor, que elimina la matriz de momento y factoriza la varianza para ahorrar varios gigabytes de VRAM. La pérdida de entrenamiento final fue de 2.91 y la de validación de 2.92. Se añadió una función YaRN para ampliar el contexto hasta 16384 tokens entrenando solo 2000 pasos adicionales con `pose_1.0`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto en ruso: único idioma soportado, entrenado sobre CulturaX.
- Modelo base sin ajuste de instrucciones: no se documenta entrenamiento supervisado de instrucciones ni chat.
- Razonamiento y generación de código: capacidades genéricas esperables en un modelo de 335M, pero no evaluadas ni documentadas por el autor.
- Ampliación de contexto mediante YaRN hasta 16384 tokens.
- Inferencia y reentrenamiento con los scripts propios del repositorio (`generate_base.py`, `train.py`), incluyendo reanudación desde checkpoints.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Experimentación educativa en arquitectura transformer: el modelo permite estudiar el entrenamiento completo de un LLM desde cero gracias a su código propio y a sus curvas de pérdida documentadas, sin depender de frameworks opacos.
- Generación de texto en ruso de baja latencia en entornos con recursos limitados: con 335M parámetros puede ejecutarse en una GPU de consumo o en CPU con scripts propios, adecuado para prototipos de autocompletado o generación de texto en ruso.
- Fine-tuning de dominio específico en ruso: al ser un modelo base entrenado con 20,97 mil millones de tokens, puede servir de punto de partida para ajustar tareas como clasificación, resumen o extracción de información en ruso con datasets propios.
- Investigación de técnicas de expansión de contexto: la integración de YaRN permite estudiar el impacto de ampliar el contexto de 4096 a 16384 tokens con un coste de entrenamiento reducido.
- Reproducción de estudios sobre optimización de memoria: el uso de Adafactor, Flash Attention y un DataLoader binario propio documenta un caso real de entrenamiento en una RTX 4060 Ti de 16 GB.
- Demostraciones técnicas de despliegue sin `transformers`: sirve como ejemplo de inferencia con pesos safetensors y código PyTorch mínimo para quienes quieren evitar dependencias pesadas.
- Prototipado de pipelines de generación en ruso con prompts controlados: los scripts aceptan temperatura, penalización de repetición y número máximo de tokens nuevos, útiles para experimentar con estrategias de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento documentado por el autor es la pérdida de validación (2.92) y la de entrenamiento (2.91) sobre CulturaX.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3-1,4 GB en FP16 para los 335M parámetros; para el modelo completo con pesos safetensors en FP32, en torno a 2,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar inferencia; el autor usó una RTX 4060 Ti de 16 GB para el entrenamiento.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 8 GB o más; también puede ejecutarse en CPU con los scripts propios.
- Opciones de despliegue: únicamente los scripts propios del repositorio (`generate_base.py`, `model.py`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI documentado, y no es compatible con `transformers`.
- Latencia y throughput estimados: no disponibles; el autor documenta 677 horas de entrenamiento con 20,97 mil millones de tokens, pero no mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Compatibilidad `transformers` |
|---|---|---|---|---|---|
| Vexion-gpt-medium | 335M | 4096 (16384 con YaRN) | Ruso | Apache 2.0 | No (código propio) |
| Qwen2.5-0.5B | 0,49B | 32768 | Multilingüe | Apache 2.0 | Sí |
| SmolLM2-360M | 0,36B | 8192 | Inglés | Apache 2.0 | Sí |
| GPT-2 small | 124M | 1024 | Inglés | MIT | Sí |

La comparativa se muestra con alternativas de tamaño comparable y licencia abierta. Los modelos de la tabla salvo Vexion-gpt-medium están integrados en `transformers` y tienen contexto y cobertura de idiomas documentados ampliamente; Vexion-gpt-medium destaca por ser un entrenamiento desde cero en ruso con código propio, pero su ecosistema de uso es significativamente más limitado. No se dispone de datos de benchmarks comparativos publicados por el autor.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no responde necesariamente de forma útil a órdenes directas sin un fine-tuning previo.
- Compatibilidad restringida: no es compatible con `AutoModelForCausalLM` ni con el ecosistema estándar de `transformers`; requiere scripts propios, lo que limita su despliegue en producción.
- Solo ruso: el vocabulario y los datos de entrenamiento están orientados al ruso, por lo que el rendimiento en otros idiomas será limitado.
- Contexto nativo de 4096 tokens; la extensión a 16384 mediante YaRN se entrenó solo 2000 pasos adicionales y el autor indica que la pérdida de validación es peor que la del modelo con WPE.
- Riesgo de alucinación: como modelo de 335M y pérdida de validación de 2.92, la coherencia y la fidelidad factual son limitadas; no se recomienda para tareas de alta precisión sin validación externa.
- Sesgos: entrenado sobre CulturaX, hereda los sesgos de su corpus de origen.
- Licencia Apache 2.0 permite uso comercial, pero la falta de integración con herramientas estándar complica el despliegue.
- El entrenamiento está temporalmente detenido según el autor, con posible reanudación en un plazo de 1,5 semanas; el estado del checkpoint puede ser subóptimo respecto a las versiones WPE.
- No se documentan evaluaciones de seguridad, filtros de contenido ni soporte de seguridad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DZER-Studios/Vexion-gpt-medium
- Dataset utilizado (CulturaX): https://huggingface.co/datasets/uonlp/CulturaX
- Autor: https://huggingface.co/DZER-Studios
- Imagen de portada de la model card: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/s_Ep0dECr1cpsfqOg8uR4.png
- Curvas de entrenamiento: https://cdn-uploads.huggingface.co/production/uploads/683cc817f3e4d66ed5c658db/3T0PSGXBXs3RHPR2xJ7SG.png
