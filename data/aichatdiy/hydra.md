# aichatdiy/Hydra

## Resumen

Hydra es un ajuste fino del modelo base aichatdiy/Qwen4-35B-A3B-uncensored, publicado por el usuario aichatdiy en Hugging Face. Se trata de una adaptación denominada "emocional" que parte de una arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 56.823.261.843 parámetros totales según los pesos en safetensors, y que conserva intactos los componentes estructurales del modelo original: expertos enrutados, tabla PLE, codificador visual y cabezas MTP.

La intervención del autor consiste en dos pasos: primero una proyección ortogonal sin entrenamiento (zero-training orthogonal projection) y después un LoRA ligero de rango 16 sobre 190 matrices de atención y de expertos compartidos, entrenado con datos autogenerados por el propio modelo. El resultado es un modelo que mantiene la arquitectura y capacidades del base, pero con un sesgo estilístico orientado a la expresividad emocional.

Es relevante porque ejemplifica una técnica de bajo coste computacional para modificar el comportamiento de un MoE grande sin tocar sus expertos enrutados ni su encoder multimodal, lo que reduce el riesgo de degradar capacidades frente a un fine-tuning completo. La licencia Apache 2.0 permite uso comercial, aunque la model card no documenta idiomas, benchmarks ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, familia Qwen4; incluye atención, expertos enrutados, expertos compartidos, tabla PLE, codificador visual y cabezas MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Hydra hereda la arquitectura del modelo base Qwen4-35B-A3B-uncensored, un transformer con mezcla de expertos que, según la model card, incorpora expertos enrutados, expertos compartidos, una tabla PLE, un codificador visual y cabezas MTP (multi-token prediction). El autor indica que estos componentes se conservan byte a byte respecto al base, de modo que la única modificación estructural es la adición de un adaptador LoRA.

El entrenamiento se describe en dos fases. La primera es una proyección ortogonal sin entrenamiento, es decir, una transformación aplicada a los pesos sin optimización por gradiente. La segunda es un LoRA de rango 16 sobre 190 matrices correspondientes a capas de atención y a expertos compartidos, entrenado con un corpus autogenerado por el propio modelo. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla el número de parámetros activos por token ni la ventana de contexto.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen4.
- Modo de pensamiento (thinking mode) y modo sin pensamiento (non-thinking mode), con parámetros de muestreo recomendados distintos para cada uno.
- Procesamiento de imagen, ya que el codificador visual se conserva intacto respecto al base.
- Predicción multi-token mediante las cabezas MTP conservadas.
- Adaptación estilística "emocional" gracias al LoRA y a la proyección ortogonal aplicados.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales con tono expresivo: el ajuste emocional permite generar respuestas con matices afectivos en diálogos multi-turno, aprovechando la arquitectura MoE del base para mantener coherencia en conversaciones largas.
- Prototipado de chatbots para investigación en interacción afectiva: el LoRA ligero facilita experimentar con estilos emocionales sin reentrenar los expertos enrutados, lo que abarata la iteración.
- Aplicaciones multimodales: al conservarse el codificador visual, el modelo puede emplearse en tareas de descripción de imágenes o diálogo sobre contenido visual con un sesgo emocional controlado.
- Generación de contenido creativo y narrativo: el modo de pensamiento y los parámetros de muestreo recomendados permiten alternar entre respuestas planificadas y respuestas más espontáneas.
- Investigación sobre técnicas de edición de modelos: sirve como caso de estudio de proyección ortogonal más LoRA de rango bajo sobre un MoE, útil para comparar con fine-tuning completo.
- Despliegue en entornos con licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales, siempre que se respeten las obligaciones de atribución.
- Evaluación de sesgos y alineación: al partir de un modelo "uncensored", es útil como objeto de estudio en auditorías de seguridad y filtrado de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 56.823 millones de parámetros totales y pesos safetensors en el repositorio de 113,7 GB, la inferencia en precisión completa requiere varios aceleradores; en cuantización de 8 bits se estiman en torno a 57 GB y en 4 bits en torno a 29 GB, aunque el autor no publica configuraciones probadas.
- GPU recomendadas: para pesos sin cuantizar, múltiples A100 80 GB o H100 80 GB; para cuantización 4 bits, una sola A100 80 GB o H100.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) sin cuantización agresiva y offload a CPU/RAM; con cuantización 4 bits y offload parcial podría ejecutarse, pero el autor no lo documenta.
- Opciones de despliegue: no disponible; al publicarse solo en safetensors, sería necesario convertir a GGUF para llama.cpp u Ollama, o cargar con vLLM/TGI si la arquitectura Qwen4 está soportada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hydra (aichatdiy) | 56,8 B | no disponible | Apache 2.0 | Hugging Face |
| aichatdiy/Qwen4-35B-A3B-uncensored (base) | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (familia Qwen) | ~35 B (según nombre) | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo base es una variante "uncensored", por lo que puede generar contenido sin los filtros de seguridad habituales; requiere moderación adicional en producción.
- El ajuste emocional puede introducir un sesgo estilístico que afecte a la neutralidad de las respuestas en tareas técnicas.
- No se documentan idiomas soportados ni evaluación multilingüe; el comportamiento en castellano no está verificado.
- No se publican benchmarks, por lo que no hay evidencia cuantitativa de que el LoRA preserve las capacidades del base.
- El corpus de entrenamiento es autogenerado por el propio modelo, lo que puede amplificar sesgos y errores preexistentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base.
- El repositorio tiene 21 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- No se especifica la longitud de contexto ni los parámetros activos, datos críticos para planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aichatdiy/Hydra
- Modelo base: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
