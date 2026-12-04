# anugrah55/spatialgym-qwen3.5-4b-grpo-v5a

## Resumen

spatialgym-qwen3.5-4b-grpo-v5a es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario anugrah55 en Hugging Face. Se ha entrenado mediante GRPO (Group Relative Policy Optimization), la técnica de aprendizaje por refuerzo introducida en DeepSeekMath, utilizando la librería TRL de Hugging Face. El nombre del repositorio sugiere un entrenamiento orientado a tareas de razonamiento espacial dentro de un entorno denominado SpatialGym, aunque la model card no documenta la composición del dataset ni la recompensa utilizada.

El modelo hereda la arquitectura y el tamaño del Qwen3.5-4B original (aproximadamente 4.000 millones de parámetros), pero se distribuye como un checkpoint de ajuste fino en formato safetensors con un tamaño de repositorio de 1,5 GB, lo que corresponde a pesos en precisión reducida (probablemente bf16 o fp16 parcial). No se especifican la longitud de contexto efectiva, los idiomas soportados ni resultados de evaluación.

La relevancia de esta ficha es limitada: se trata de un experimento de investigación sin descargas ni validación pública, con una licencia restrictiva de "todos los derechos reservados" que impide su reutilización. Resulta útil únicamente como referencia de un pipeline GRPO aplicado a un modelo Qwen3.5 de 4B, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | ~4.000 millones (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; no se publican GGUF ni AWQ) |
| Idiomas soportados | no disponible |
| Licencia | other / all-rights-reserved (todos los derechos reservados); modelo base Qwen3.5-4B bajo Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5. No se documentan en la model card los detalles de atención, las capas, la dimensionalidad oculta ni el tokenizador; únicamente se confirma que se carga mediante `transformers` y que es compatible con `pipeline("text-generation")`. El checkpoint se ha generado con `generated_from_trainer`, lo que implica que se guardó el modelo completo tras el entrenamiento y no solo adaptadores LoRA.

El entrenamiento utiliza GRPO, un algoritmo de optimización de política que estima la ventaja relativa dentro de grupos de respuestas muestreadas, eliminando la necesidad de un modelo crítico separado. Según la model card, se emplearon TRL 1.19.0, Transformers 5.22.2, PyTorch 2.14.0, Datasets 5.2.0 y Tokenizers 0.23.3. No se especifican el número de pasos, el tamaño del dataset, la función de recompensa, la composición de datos ni si hubo fases previas de SFT o DPO. Tampoco se detalla ninguna innovación técnica adicional más allá del propio uso de GRPO.

## Capacidades

- Generación de texto autoregresiva mediante `transformers` y `pipeline`.
- Razonamiento y resolución de problemas, presumiblemente reforzado por el entrenamiento GRPO, aunque no se aportan evidencias.
- Posible especialización en razonamiento espacial o tareas de tipo SpatialGym, inferida únicamente del nombre del repositorio.
- Soporte de conversaciones multi-turno mediante el formato de mensajes `[{"role": "user", "content": ...}]` que aparece en el ejemplo de la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre GRPO: el checkpoint sirve como referencia reproducible de un pipeline TRL + GRPO aplicado a un modelo de 4B, útil para comparar hiperparámetros y funciones de recompensa en entornos académicos.
- Experimentos de razonamiento espacial: si el entrenamiento se orientó a tareas SpatialGym, podría evaluarse en benchmarks de navegación, geometría o razonamiento sobre mapas, siempre que el investigador tenga permiso de uso.
- Generación de texto controlada en laboratorio: con `device_map="auto"` y `max_new_tokens` limitado, puede usarse para pruebas de generación en entornos aislados sin exposición a producción.
- Estudio de degradación por ajuste fino: comparar sus respuestas con las del Qwen3.5-4B original permite medir el efecto del RL sobre estilo, longitud y coherencia.
- Reproducción de experimentos docentes: útil en cursos sobre RLHF/GRPO para ilustrar el ciclo completo de entrenamiento y evaluación con TRL.
- Base para nuevas iteraciones: un equipo con permiso escrito podría continuar el ajuste con SFT o DPO sobre este checkpoint, aunque la licencia lo restringe fuertemente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 8-9 GB para los pesos (~4B parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: ~5 GB; en 4 bits: ~3 GB, aunque no se distribuyen pesos cuantizados oficiales y habría que generarlos con herramientas externas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización a 4 bits, en GPUs de 8-12 GB como RTX 3060 12 GB o RTX 4060 Ti 16 GB.
- Opciones de despliegue: `transformers` con `device_map="auto"` es la vía documentada; vLLM, TGI, llama.cpp u Ollama requerirían conversión y no están soportados oficialmente por el autor.
- Latencia y throughput: no disponibles; sin datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| spatialgym-qwen3.5-4b-grpo-v5a | ~4B | no disponible | all-rights-reserved | Hugging Face, 0 descargas | Ajuste GRPO sin evaluación pública |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Apache-2.0 | Hugging Face | Modelo original, uso comercial permitido |
| DeepSeekMath-7B | ~7B | no disponible | licencia propia | Hugging Face | Referencia de GRPO, orientado a matemáticas |
| Modelos Qwen2.5-3B/7B | 3B / 7B | hasta 32K en algunas variantes | Apache-2.0 | Hugging Face | Alternativas abiertas de tamaño similar con contexto documentado |

## Limitaciones y advertencias

- Licencia "all-rights-reserved": prohíbe copia, reutilización, redistribución y entrenamiento sobre los pesos sin permiso escrito, según el enlace de licencia del autor. No es apta para uso comercial ni para investigación sin autorización expresa.
- Ausencia total de evaluación: sin benchmarks, sin métricas de pérdida, sin comparación con el modelo base; no hay evidencia de que el ajuste GRPO mejore ninguna capacidad.
- Riesgo elevado de alucinación y de degradación respecto al modelo base, habitual en ajustes RL con recompensas mal calibradas y sin datos de validación.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no se pueden evaluar sesgos de género, idioma, cultura o dominio.
- Idiomas no especificados: no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Contexto no documentado: se desconoce la ventana efectiva; el ejemplo de la model card usa `max_new_tokens=128`, lo que sugiere un uso conservador.
- Sin soporte de tool calling ni de agentes documentado: no debe asumirse compatibilidad con frameworks de agentes.
- Repositorio sin descargas ni likes y con fechas de creación futuras respecto a la fecha actual de consulta, lo que indica un artefacto de investigación sin validación comunitaria.
- Dependencia de versiones muy recientes (Transformers 5.22.2, PyTorch 2.14.0, TRL 1.19.0): puede requerir entornos específicos y no funcionar con stacks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anugrah55/spatialgym-qwen3.5-4b-grpo-v5a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del autor: https://github.com/anugrah55/spatialgym/blob/main/LICENSE
- Repositorio SpatialGym: https://github.com/anugrah55/spatialgym
- Paper de GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
