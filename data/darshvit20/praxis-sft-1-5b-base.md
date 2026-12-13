# darshvit20/praxis-sft-1.5b-base

## Resumen

Praxis-sft-1.5b-base es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B, publicado por el usuario darshvit20 en Hugging Face. Se trata de un derivado de la familia Qwen2.5, concretamente de la variante base de 1.500 millones de parámetros, entrenado con la librería TRL (Transformers Reinforcement Learning) de Hugging Face. El modelo se distribuye en formato safetensors y es compatible con la librería transformers y con endpoints de inferencia estándar.

El modelo hereda la arquitectura transformer densa de Qwen2.5-1.5B, aunque la model card no detalla la composición del dataset de ajuste ni el número de tokens utilizados en el entrenamiento SFT. La información pública disponible es mínima: no se especifican idiomas soportados, licencia, ni resultados de evaluación. El repositorio ocupa 0,2 GB, lo que es coherente con los pesos en precisión de 16 bits de un modelo de 1.500 millones de parámetros.

La relevancia de este modelo es limitada en el momento de redactar esta ficha: cuenta con cero descargas y cero likes, y no se han publicado benchmarks ni documentación técnica detallada. Resulta adecuado como punto de partida para experimentación con ajuste fino sobre Qwen2.5-1.5B, pero no presenta evidencia pública de mejoras sobre el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B) |
| Parámetros totales | 1.500 millones (aproximado, según modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-1.5B soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |
| Framework de entrenamiento | TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130 |
| Modelo base | Qwen/Qwen2.5-1.5B |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Qwen2.5-1.5B, que emplea una arquitectura transformer densa con atención causal estándar. No se trata de un modelo MoE ni híbrido. La model card no proporciona detalles sobre la composición del dataset de entrenamiento, el número de tokens, la mezcla de datos ni si se aplicaron técnicas adicionales como RLHF o DPO. Únicamente se confirma que el entrenamiento se realizó con TRL en su modalidad SFT.

Las versiones de framework declaradas (TRL 1.20.0, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5, Tokenizers 0.23.3) corresponden a un entorno de entrenamiento moderno, pero no aportan información sobre innovaciones técnicas específicas. No se documentan técnicas como decodificación especulativa, atención lineal ni modos de razonamiento extendido.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento básico y respuesta a preguntas en formato conversacional de un turno (el ejemplo de la model card usa el pipeline de text-generation con un mensaje de rol user).
- Capacidad multilingüe potencialmente heredada del modelo base, aunque no confirmada ni documentada para este ajuste.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso

- Experimentación con ajuste fino SFT: el modelo sirve como referencia para comparar el efecto de un SFT sobre Qwen2.5-1.5B en tareas concretas, dado que se distribuye con los pesos resultantes y las versiones de framework utilizadas.
- Prototipado rápido de asistentes conversacionales de un solo turno: el ejemplo de la model card muestra su uso con el pipeline de transformers para responder preguntas abiertas, adecuado para demos de baja latencia en hardware modesto.
- Generación de texto en entornos con recursos limitados: con 1.500 millones de parámetros y 0,2 GB de pesos, puede ejecutarse en GPU de consumo y en CPU para pruebas puntuales.
- Base para posteriores ajustes (continued fine-tuning): al ser un checkpoint SFT sobre Qwen2.5-1.5B, puede emplearse como punto de partida para DPO, RLHF u otros ajustes específicos de dominio.
- Evaluación comparativa de técnicas de SFT: útil en investigación para medir la degradación o mejora respecto al modelo base en tareas de razonamiento y generación.
- Integración en pipelines de transformers: al ser compatible con la librería transformers y con endpoints, puede desplegarse en servicios de inferencia estándar para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3 GB para los pesos, más overhead de activaciones y caché KV (estimación típica de 4-5 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,5-2 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para FP16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). Cabe en GPU de consumo.
- Opciones de despliegue: transformers (pipeline de text-generation), vLLM, TGI, llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| praxis-sft-1.5b-base | 1.500 M | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-1.5B | 1.500 M | 32.768 tokens (según modelo base) | Apache 2.0 (según modelo base) | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (según modelo base) | Apache 2.0 (según modelo base) | Hugging Face, ampliamente utilizado |
| SmolLM2-1.7B-Instruct | 1.700 M | 8.192 tokens (según modelo base) | Apache 2.0 | Hugging Face |

La comparativa se basa en las especificaciones públicas de los modelos base y alternativas conocidas; no se dispone de datos de rendimiento específicos de praxis-sft-1.5b-base para comparar benchmarks.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el SFT.
- Riesgo de alucinación inherente a los modelos de 1.500 millones de parámetros, sin evaluación publicada que lo cuantifique.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. La model card indica "licence: license" sin detallar términos.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no confirmada para este ajuste, aunque el modelo base soporta 32.768 tokens.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de que el SFT mejore al modelo base.
- Cero descargas y cero likes: no existe validación por parte de la comunidad.
- No se documentan capacidades de tool calling, agentes ni modos de razonamiento extendido, por lo que no deben asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/darshvit20/praxis-sft-1.5b-base
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Repositorio de TRL: https://github.com/huggingface/trl
