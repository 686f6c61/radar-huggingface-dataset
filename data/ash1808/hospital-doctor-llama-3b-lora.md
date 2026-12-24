# ash1808/hospital-doctor-llama-3b-lora

## Resumen

`ash1808/hospital-doctor-llama-3b-lora` es un ajuste fino (LoRA) del modelo `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`, publicado en Hugging Face por el usuario ash1808 el 23 de diciembre de 2026. La model card lo describe únicamente como un "Uploaded finetuned model" entrenado con Unsloth, sin detallar el conjunto de datos, el procedimiento de ajuste ni los hiperparámetros empleados. Por el nombre del repositorio, el ajuste parece orientado a un dominio sanitario o de "doctor de hospital", aunque no hay documentación que lo confirme.

Se trata de un derivado de Llama 3.2 3B Instruct, un transformer decoder-only de 3.210 millones de parámetros con una ventana de contexto de 128.000 tokens en la versión original de Meta. El modelo base usado para el ajuste está cuantizado en 4 bits (bnb-4bit), lo que indica un entrenamiento QLoRA o similar sobre Unsloth.

Su relevancia es limitada: se publica sin métricas, sin detalles de entrenamiento y con cero descargas y cero "likes" en el momento de la consulta. Debe tratarse como un experimento personal de ajuste fino y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) derivada de Llama-3.2-3B-Instruct con ajuste LoRA |
| Parámetros totales | 3,21 mil millones (heredados del modelo base; no se especifica si el adaptador está fusionado) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | heredada del modelo base: 128.000 tokens (no verificada en el checkpoint publicado) |
| Tipos de cuantización | no disponible en el repo; el modelo base de entrenamiento es bnb-4bit |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.2 3B Instruct: un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención agrupada por consultas (GQA), con 3.210 millones de parámetros y un vocabulario de 128.256 tokens. El modelo base fue publicado por Meta en septiembre de 2024 como parte de la familia Llama 3.2 y está optimizado para instrucciones mediante RLHF y ajuste supervisado.

Sobre ese modelo, el autor aplicó un ajuste fino mediante LoRA con el framework Unsloth, partiendo de una versión cuantizada en 4 bits (`unsloth-bnb-4bit`), lo que apunta a un entrenamiento QLoRA ejecutable en una GPU de consumo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, la duración del ajuste, el rango del adaptador, la tasa de aprendizaje ni si se fusionaron los pesos del LoRA con los del modelo base. El tamaño del repositorio (0,1 GB) sugiere pesos cuantizados o un adaptador, pero no permite distinguirlos con certeza.

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del modelo base Llama 3.2 3B Instruct.
- Razonamiento de nivel medio y resolución de tareas multietapa, limitado al tamaño de 3B parámetros.
- Generación y completado de código de menor complejidad, siempre que el ajuste LoRA no haya degradado esta capacidad (no hay evaluación que lo confirme).
- Multilingüe limitado: aunque el modelo base de Meta soporta varios idiomas, la model card declara únicamente inglés.
- Soporte de conversaciones multi-turno con etiquetas de chat propias de Llama 3.
- Especialización presunta en dominio sanitario por el nombre del repositorio; no documentada ni evaluada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Prototipos de asistentes conversacionales en entornos sanitarios simulados: el modelo puede servir como base para pruebas internas de flujos de preguntas y respuestas clínicas, siempre que se valide antes frente a un modelo general.
- Experimentos académicos de ajuste fino: sirve como ejemplo reproducible de LoRA con Unsloth sobre Llama 3.2 3B, útil para comparar configuraciones de entrenamiento.
- Evaluación de riesgos de modelos especializados: puede emplearse para estudiar alucinaciones y sesgos al aplicar adaptaciones de dominio pequeño sobre un modelo general.
- Despliegue en GPU de consumo para demostraciones: con cuantización GGUF en 4 bits, puede ejecutarse en un portátil con 8-12 GB de VRAM mediante llama.cpp u Ollama.
- Generación de texto en inglés para tareas internas de baja criticidad (resúmenes breves, extracción de entidades), como banco de pruebas frente a modelos más grandes.
- Investigación en seguridad de modelos médicos: al carecer de evaluación y de datos de entrenamiento públicos, es un caso de estudio de las precauciones necesarias antes de desplegar modelos de dominio sanitario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Tampoco se proporcionan métricas de pérdida de entrenamiento ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,4 GB para los pesos, más ~1-2 GB de caché KV con contexto largo, es decir, unos 8-12 GB en función de la longitud de la secuencia.
- En cuantización de 4 bits (GGUF Q4_K_M): entorno a 2 GB de pesos, ejecutable en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o superiores para FP16 en contextos moderados; RTX 4090, A10G, L4 o A100 para mayor throughput y contextos extensos.
- Cabe en GPUs consumer actuales (RTX 3060, RTX 4060 Ti, RTX 4070, RTX 4090) en 4 bits; en FP16 requiere al menos 12 GB de VRAM para seguridad.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference`), llama.cpp, Ollama (solamente si se convierte a GGUF), y vLLM para entornos con GPU dedicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark público | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ash1808/hospital-doctor-llama-3b-lora | 3,21B (base) + LoRA | 128k (heredado) | No disponible | Apache 2.0 | HF (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Evaluaciones publicadas por Meta | Llama 3.2 Community License | HF |
| Qwen2.5-3B-Instruct | 3,1B | 32k (versión base) | Evaluaciones publicadas | Apache 2.0 | HF |
| Phi-3.5-mini-instruct | 3,8B | 128k | Evaluaciones publicadas | MIT | HF |

No existen datos comparativos de rendimiento para el modelo ajustado, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- No existe evaluación objetiva del modelo ajustado: se desconoce si mejora o degrada las capacidades del modelo base.
- El dominio "hospital/doctor" no está documentado; el nombre sugiere un uso sanitario, pero no hay información sobre el dataset ni sobre su calidad.
- Riesgo alto de alucinación, agravado por el tamaño reducido (3B) del modelo base y por un ajuste fino sin verificación.
- No apto para uso clínico ni para dar recomendaciones médicas reales sin validación humana exhaustiva.
- Entrenado sobre un modelo base cuantizado en 4 bits, lo que puede haber introducido pérdidas de precisión respecto al modelo original en FP16.
- Idiomas: la model card declara únicamente inglés; el comportamiento en castellano no está evaluado y probablemente sea deficiente.
- La ventana efectiva de 128k tokens del modelo base no está verificada tras el ajuste; los LoRA sobre contextos largos suelen degradar el rendimiento en secuencias muy largas.
- Licencia Apache 2.0: uso comercial permitido en principio, pero los términos del modelo base Llama 3.2 (Llama 3.2 Community License) también se aplican a los derivados y deben respetarse.
- Repositorio con 0 descargas y 0 likes: sin evidencia de comunidad ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash1808/hospital-doctor-llama-3b-lora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
