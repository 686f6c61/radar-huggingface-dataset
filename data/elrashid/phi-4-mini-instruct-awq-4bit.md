# elrashid/Phi-4-mini-instruct-AWQ-4bit

## Resumen

Phi-4-mini-instruct-AWQ-4bit es una cuantización de 4 bits del modelo microsoft/Phi-4-mini-instruct, publicada por el usuario elrashid. Se trata de una conversión de pesos mediante la técnica AWQ (Activation-aware Weight Quantization) con tamaño de grupo 128, generada con GPTQModel 7.12.2 sobre torch 2.13.0 y transformers 5.20.2. El objetivo es reducir el peso del modelo original para facilitar su despliegue en hardware con recursos limitados, manteniendo el comportamiento del modelo base.

El modelo base, Phi-4-mini-instruct, es un transformer denso de aproximadamente 3.800 millones de parámetros desarrollado por Microsoft, orientado a instrucciones, razonamiento y generación de código. Esta versión cuantizada conserva la licencia MIT del original y se distribuye en formato safetensors con pesos de 4 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Phi-4 en GPUs de consumo, a costa de una pérdida de precisión no cuantificada en la información disponible. No obstante, el repositorio no incluye pipeline declarado, idiomas soportados ni resultados de evaluación, y su adopción es prácticamente nula (0 descargas), por lo que debe tratarse como una conversión experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4, tag `phi3`) |
| Parametros totales | 3.836.021.760 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ 4 bits, tamaño de grupo 128 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 2,9 GB |
| Modelo base | microsoft/Phi-4-mini-instruct |
| Herramienta de cuantizacion | GPTQModel 7.12.2, torch 2.13.0, transformers 5.20.2 |
| Dataset de calibracion | mit-han-lab/pile-val-backup (revision 2f5e46ae6a69cf0dce4b12f78241c408936ca0e4, seed 42) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base microsoft/Phi-4-mini-instruct, un transformer denso de aproximadamente 3.800 millones de parámetros, etiquetado en Hugging Face con el tag `phi3`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

La contribución de este repositorio es exclusivamente la cuantización: se aplicó AWQ de 4 bits con tamaño de grupo 128, calibrada sobre una muestra del dataset pile-val-backup con semilla fija 42. El autor incluye un fichero `calibration_record.txt` con el número de piezas de calibración y la marca temporal del proceso. No se documentan innovaciones arquitectónicas adicionales ni modificaciones estructurales respecto al modelo base.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del modelo base Phi-4-mini-instruct para seguir instrucciones en lenguaje natural.
- Razonamiento y matemáticas: el modelo base está orientado a tareas de razonamiento de pequeño tamaño; esta conversión no documenta degradación específica.
- Generación de código: el modelo base incluye capacidades de programación, aunque no se detallan en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPUs de consumo: al ocupar aproximadamente 2,9 GB en disco y pesos de 4 bits, el modelo puede cargarse en tarjetas con 6-8 GB de VRAM, lo que permite probar la familia Phi-4 en equipos domésticos.
- Prototipado rápido de asistentes conversacionales: sirve para validar flujos de instrucciones y prompts antes de migrar a una versión de mayor precisión o a un modelo mayor.
- Inferencia en entornos con memoria limitada: útil en contenedores o instancias cloud de gama baja donde el modelo original en FP16 no cabría.
- Evaluación comparativa de cuantizaciones: permite medir la pérdida de calidad de AWQ 4 bits frente al modelo base en tareas concretas del equipo.
- Pruebas de integración con llama.cpp o vLLM: aunque el formato es safetensors cuantizado, puede servir como referencia para pipelines de cuantización con GPTQModel.
- Docencia y experimentación: adecuado para demostrar el proceso de cuantización AWQ y sus efectos en un modelo de 3.800 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con pesos de 4 bits, más overhead de activaciones y caché KV según longitud de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070, RTX 4090; en datacenter, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM.
- Opciones de despliegue: al ser pesos safetensors cuantizados con AWQ, requiere un runtime compatible con AWQ (por ejemplo, vLLM con soporte AWQ o AutoAWQ). No se garantiza compatibilidad directa con llama.cpp u Ollama sin conversión adicional.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/Phi-4-mini-instruct-AWQ-4bit | 3.836 M | no disponible | AWQ 4 bits | MIT | Hugging Face (0 descargas) |
| microsoft/Phi-4-mini-instruct | 3.836 M | no disponible | FP16/BF16 original | MIT | Hugging Face (oficial) |
| Otras cuantizaciones de Phi-4-mini | 3.836 M | no disponible | GPTQ/AWQ/GGUF | MIT | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 1 like: no hay evidencia de validación por parte de la comunidad.
- No se documenta la pérdida de precisión introducida por la cuantización AWQ 4 bits respecto al modelo base.
- No se declaran idiomas soportados ni pipeline, lo que dificulta la integración automática en Hugging Face.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta conversión.
- La licencia MIT del modelo base se mantiene, pero conviene verificar los términos del modelo original antes de uso comercial.
- Al no ser un repositorio oficial de Microsoft, no hay garantías de mantenimiento ni soporte.
- La compatibilidad con runtimes de inferencia depende del soporte AWQ del motor elegido; no se garantiza en llama.cpp u Ollama sin conversión.
- El tamaño de grupo 128 y el dataset de calibración concreto pueden afectar al comportamiento en dominios distintos al de calibración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/elrashid/Phi-4-mini-instruct-AWQ-4bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de calibración: https://huggingface.co/datasets/mit-han-lab/pile-val-backup
- Herramienta de cuantización GPTQModel: no disponible en la información proporcionada
- Paper de AWQ: no disponible en la información proporcionada
