# EnCurryAge/OPD-MIA-xLAM-Olmo2-1B

## Resumen

OPD-MIA-xLAM-Olmo2-1B es un modelo de lenguaje de 1.484.916.736 parámetros publicado por el usuario EnCurryAge en Hugging Face. Se construye sobre la arquitectura Olmo2 de AI2 (Allen Institute for AI) y se presenta como un modelo afinado mediante aprendizaje por refuerzo (pipeline `reinforcement-learning`) sobre el conjunto de datos Salesforce/xlam-function-calling-60k, un corpus orientado a la llamada de funciones (function calling). El nombre del repositorio sugiere un ajuste orientado a tareas de llamada de herramientas sobre la base Olmo2 de 1B.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors y con un tamaño de repositorio de 3,0 GB. La información pública disponible es muy limitada: la model card apenas contiene metadatos YAML (licencia, dataset, idioma y etiqueta de pipeline) y no incluye descripción técnica, datos de entrenamiento, resultados de evaluación ni instrucciones de uso. El idioma declarado es inglés.

Dado el escenario, la ficha se redacta con los datos verificables del repositorio y de la familia Olmo2, marcando explícitamente como "no disponible" todo aquello que el autor no documenta. No debe interpretarse como una evaluación validada del modelo: se trata de un artefacto con 27 descargas y sin validación comunitaria (0 likes) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Olmo2 de AI2) |
| Parametros totales | 1.484.916.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dataset de ajuste | Salesforce/xlam-function-calling-60k |
| Metodo de ajuste | Aprendizaje por refuerzo (etiqueta de pipeline) |
| Tamano del repositorio | 3,0 GB |
| Descargas / likes | 27 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Olmo2 de AI2, un transformer decoder-only con atención causal estándar. El recuento real de parámetros en safetensors es de 1.484.916.736, coherente con la variante de 1B de la familia Olmo2. No se documenta en la model card la longitud de contexto nativa, la composición del corpus de preentrenamiento ni el número de tokens vistos.

El ajuste declarado es de aprendizaje por refuerzo sobre Salesforce/xlam-function-calling-60k, un dataset de 60.000 ejemplos orientado a la generación de llamadas a funciones y a la selección de herramientas. No se especifica el algoritmo de RL empleado (PPO, GRPO, DPO u otro), ni la existencia de una fase previa de supervisión (SFT), ni hiperparámetros, recompensas o número de pasos. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés sobre una base Olmo2 de 1B.
- Llamada de funciones y herramientas (function calling), presumiblemente reforzada por el dataset xLAM.
- Formateo de salidas estructuradas tipo JSON para invocación de APIs, si el ajuste RL ha preservado el formato del corpus xLAM.
- Razonamiento de un solo paso orientado a la selección de herramienta y extracción de argumentos.
- No se documenta soporte de visión, audio, modo thinking explícito ni capacidades multimodales.
- No se documenta soporte multilingüe más allá del inglés.
- No se documenta comportamiento agéntico multi-paso verificado.

## Casos de uso

- Enrutado de herramientas en asistentes: el modelo puede recibir la consulta del usuario y una lista de funciones disponibles y emitir la llamada correspondiente en JSON, aprovechando el ajuste sobre xLAM. Adecuado por su tamaño reducido para despliegues de baja latencia.
- Extracción de argumentos estructurados: convertir texto libre en parámetros tipados para APIs internas (reservas, consultas a bases de datos, formularios), usando el modelo como capa de parsing.
- Automatización de pipelines RPA: invocar acciones concretas (crear ticket, enviar correo, consultar stock) a partir de instrucciones en lenguaje natural en inglés.
- Prototipado rápido de agentes: servir el modelo en una GPU de consumo para iterar sobre esquemas de herramientas antes de escalar a un modelo mayor.
- Filtrado y clasificación de intenciones: usar la salida de function calling como señal de intención para enrutar peticiones a distintos microservicios.
- Evaluación comparativa de ajustes RL: servir como línea base de 1B para medir el efecto del RL sobre function calling frente a la base Olmo2 sin ajustar.
- Docencia y experimentación: reproducir el flujo de ajuste RL sobre xLAM en entornos con recursos limitados gracias a los 1,48B de parámetros y los 3 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 6-8 GB para inferencia cómoda con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,5-2 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1 GB de pesos; cabe en GPUs de consumo con 4-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores con cuantización o fp16.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPD-MIA-xLAM-Olmo2-1B | 1,48B | No disponible | Function calling (RL sobre xLAM) | Apache 2.0 | Hugging Face, 27 descargas |
| Olmo2-1B (AI2) | ~1B | No disponible en esta ficha | Base generalista | Apache 2.0 | Hugging Face, ampliamente distribuido |
| xLAM-1B (Salesforce) | ~1B | No disponible en esta ficha | Function calling | No disponible en esta ficha | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación pública de Qwen) | Instrucción general + tool use | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento no es posible: el autor no publica evaluaciones y no hay benchmarks verificables para este checkpoint concreto.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card descriptiva, ni datos de entrenamiento, ni evaluación, lo que impide validar su calidad en producción.
- Riesgo elevado de alucinación en la generación de argumentos y nombres de funciones, especialmente fuera del dominio de xLAM.
- El ajuste RL sobre un único dataset puede provocar sobreajuste al formato y a la distribución de xLAM, degradando el rendimiento en esquemas de herramientas distintos.
- Idioma limitado al inglés declarado; no se garantiza comportamiento correcto en castellano.
- Longitud de contexto desconocida: no se debe asumir una ventana amplia para conversaciones multi-turno.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.
- El modelo no ha sido validado por la comunidad (0 likes, 27 descargas) y no se ha sometido a auditorías de sesgo o seguridad conocidas.
- No se publican cuantizaciones GGUF ni artefactos para llama.cpp/Ollama; habría que generarlas a partir de los safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EnCurryAge/OPD-MIA-xLAM-Olmo2-1B
- Dataset de ajuste: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Familia Olmo2 de AI2 (base arquitectónica): https://huggingface.co/allenai/OLMo2-1B
- Repositorio Olmo de AI2: https://github.com/allenai/OLMo
