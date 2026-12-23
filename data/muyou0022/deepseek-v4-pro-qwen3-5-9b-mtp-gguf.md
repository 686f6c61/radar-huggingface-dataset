# muyou0022/DeepSeek-V4-Pro-Qwen3.5-9B-MTP-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B es un ajuste fino (fine-tune) orientado a razonamiento del modelo base Qwen3.5-9B, publicado por el usuario muyou0022 en Hugging Face y destilado a partir de respuestas generadas por DeepSeek-V4-Pro en modo Max Effect. El entrenamiento se concentra en matemáticas y resolución de problemas STEM, con aproximadamente 250.000 muestras de señal supervisada, y preserva la eficiencia y la facilidad de despliegue de la clase de 9.000 millones de parámetros.

La relevancia de esta ficha radica en que se publica como un repositorio GGUF cuantizado (48,9 GB en total) con soporte declarado para transformers, text-generation-inference y llama.cpp, e incluye rutas de despliegue evaluadas mediante vLLM con NVFP4 y llama.cpp con MTP-Q8_0. Es un modelo conversacional multilingüe (inglés, chino, coreano, japonés, español y ruso) bajo licencia Apache 2.0, pensado para casos donde se necesita razonamiento estructurado en un tamaño manejable.

Conviene señalar que el repositorio no incluye resultados de benchmarks publicados en la información disponible, que el recuento de parámetros no está verificado y que el modelo no registra descargas ni valoraciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen3.5-9B); soporte de MTP (multi-token prediction) en las rutas de despliegue evaluadas |
| Parametros totales | ~9B (según la model card; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (incluye MTP-Q8_0); NVFP4 evaluado en vLLM |
| Idiomas soportados | Inglés (en), chino (zh), coreano (ko), japonés (ja), español (es), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio GGUF); librería transformers |
| Modelo base | unsloth/Qwen3.5-9B |
| Tamaño del repositorio | 48,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, que hereda una arquitectura transformer estándar con soporte para decodificación especulativa mediante MTP (multi-token prediction), tal como reflejan las rutas de despliegue evaluadas (llama.cpp MTP-Q8_0 y vLLM NVFP4). El proceso de entrenamiento combina destilación a partir de DeepSeek-V4-Pro en modo Max Effect con supervisión fina (SFT) y refuerzo (RL) usando GSPO, según las etiquetas de la model card.

La señal de entrenamiento se centra en aproximadamente 250.000 muestras de matemáticas y STEM, orientadas a enseñar descomposición rigurosa de problemas y patrones de solución en varios pasos. Aunque no se proporcionaron datos específicos de código en el SFT, la model card reporta pequeñas mejoras de transferencia en programación y uso de herramientas, lo que sugiere que el razonamiento matemático aprendido se generaliza parcialmente a otras tareas.

## Capacidades

- Generación de texto conversacional con razonamiento estructurado y descomposición en varios pasos.
- Razonamiento matemático y resolución de problemas STEM, foco principal del ajuste fino.
- Soporte de tool calling y function calling (etiquetas `tool-use` y `function-calling`).
- Capacidad de agente y razonamiento multi-paso, derivada del entrenamiento en cadenas de solución.
- Multilingüe en seis idiomas: inglés, chino, coreano, japonés, español y ruso.
- Modo de razonamiento con etiquetas think (el modelo base Qwen3.5 y las etiquetas `reasoning` así lo indican).
- Transferencia parcial a programación, aunque sin SFT específico de código.

## Casos de uso

- Tutoría matemática automatizada: el modelo puede descomponer problemas de álgebra, cálculo o física paso a paso gracias a su entrenamiento en ~250.000 muestras STEM, ofreciendo explicaciones estructuradas adecuadas para plataformas educativas.
- Asistencia en investigación científica: para resúmenes y razonamiento sobre problemas de física, química o estadística, el modelo aplica patrones de solución aprendidos por destilación de un profesor más grande, útil en herramientas internas de laboratorio.
- Agentes con uso de herramientas: al soportar function calling y tool-use, puede integrarse en pipelines que consulten calculadoras, APIs o bases de datos y encadenen varias llamadas para resolver tareas compuestas.
- Atención al cliente técnica en varios idiomas: con soporte para español, inglés, chino, japonés, coreano y ruso, puede gestionar conversaciones multi-turno en soporte de productos técnicos, aunque la longitud de contexto no está documentada.
- Generación asistida de código en entornos de desarrollo: aunque el SFT no se centró en código, la transferencia reportada permite usarlo como asistente de completado y revisión en IDE para tareas algorítmicas, con menor fiabilidad que modelos especializados.
- Despliegue en hardware limitado: al estar disponible en GGUF y evaluado con llama.cpp MTP-Q8_0, es adecuado para inferencia local en estaciones de trabajo o servidores pequeños con GPU de gama media.
- Evaluación comparativa de destilación: investigadores pueden usar este modelo para estudiar cómo el razonamiento de un modelo grande (DeepSeek-V4-Pro) se transfiere a un modelo de 9B, con rutas de despliegue ya validadas en vLLM y llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona mejoras cualitativas en matemáticas, STEM, programación y uso de herramientas, pero no incluye cifras de MMLU, GSM8K, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~9B en GGUF Q8_0 se sitúa típicamente en torno a 10-12 GB, y en cuantizaciones menores (Q4) alrededor de 6-7 GB, aunque estos valores no están confirmados en la información proporcionada.
- GPU recomendadas: no disponible. La model card menciona evaluación en vLLM con NVFP4 (orientado a GPU NVIDIA Blackwell) y llama.cpp con MTP-Q8_0 (compatible con GPU consumer y CPU).
- Cabe en GPU consumer: previsiblemente sí en cuantizaciones GGUF de 4-8 bits en tarjetas con 8-16 GB de VRAM, si bien no hay confirmación oficial en la información disponible.
- Opciones de despliegue: transformers, text-generation-inference, vLLM (NVFP4), llama.cpp (MTP-Q8_0), GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B | ~9B (no verificado) | No disponible | Razonamiento matemático/STEM destilado | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3.5-9B (base) | ~9B | No disponible | Modelo generalista | Apache 2.0 (según modelo base) | Hugging Face (unsloth/Qwen3.5-9B) |
| DeepSeek-V4-Pro (profesor) | No disponible | No disponible | Modelo grande de razonamiento | No disponible | No disponible |

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados, por lo que el rendimiento real frente al modelo base o a alternativas no puede verificarse con datos.
- El recuento de parámetros no está verificado y el tamaño del repositorio (48,9 GB) corresponde al conjunto de cuantizaciones GGUF, no a un único archivo de pesos.
- La longitud de contexto no está documentada, lo que dificulta planificar casos de uso con ventanas largas.
- El SFT se centró en matemáticas y STEM; el rendimiento en código, redacción general o tareas creativas puede ser inferior al de modelos especializados en esas áreas.
- Riesgo de alucinación inherente a los modelos destilados de un profesor grande, especialmente fuera del dominio matemático.
- Sesgos conocidos: no se documentan en la model card; al ser un fine-tune de Qwen3.5-9B, hereda los sesgos del modelo base y de los datos de destilación.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (unsloth/Qwen3.5-9B) y de los datos de destilación de DeepSeek-V4-Pro.
- El repositorio no registra descargas ni valoraciones, lo que reduce la evidencia comunitaria sobre su fiabilidad en producción.
- Las rutas de despliegue evaluadas (NVFP4 en vLLM y MTP-Q8_0 en llama.cpp) pueden requerir versiones específicas de esas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/muyou0022/DeepSeek-V4-Pro-Qwen3.5-9B-MTP-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Perfil de X/Twitter del colaborador de hardware mencionado en la model card: https://x.com/KyleHessling1
