# gsoulja/Llama-3.2-1B-OpenTSLM-wind-running-low

## Resumen

`gsoulja/Llama-3.2-1B-OpenTSLM-wind-running-low` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-1B` de Meta, publicado por el usuario `gsoulja` en Hugging Face. El modelo está especializado en series temporales aplicadas al sector eólico: la nomenclatura del repositorio ("wind-running-low") y las etiquetas (`time-series-classification`, `wind-energy`, `scada`) indican que se ha entrenado para tareas de clasificación y question-answering sobre datos SCADA de aerogeneradores, presumiblemente en el estado operativo "running-low".

El modelo se enmarca en la familia OpenTSLM, un enfoque que adapta modelos de lenguaje a la modalidad de series temporales. Al partir de Llama 3.2 1B, hereda una arquitectura transformer densa de 1.230 millones de parámetros con una ventana de contexto de 128.000 tokens, lo que permite procesar secuencias largas de lecturas de sensores. Es relevante ahora porque demuestra la viabilidad de reutilizar LLMs pequeños y abiertos para tareas industriales verticales (mantenimiento predictivo, monitorización de parques eólicos) sin necesidad de entrenar modelos desde cero.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamaño del repo figura como 0.0 GB y el acceso está restringido (gated): requiere aceptar las condiciones de la licencia Llama 3.2 en Hugging Face. No se dispone de model card detallada ni de resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 1B), ajustado para series temporales (OpenTSLM) |
| Parametros totales | 1.230 millones (heredados del modelo base Llama-3.2-1B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (según el modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B`, un transformer decoder-only denso con 1.230 millones de parámetros, normalización RMSNorm, activación SwiGLU y atención con RoPE. Llama 3.2 1B fue entrenado por Meta con destilación a partir de modelos mayores y con datos de hasta 9 billones de tokens, e incluye una ventana de contexto de 128.000 tokens.

Sobre esa base, el autor ha realizado un ajuste fino específico para series temporales y datos SCADA de energía eólica, siguiendo el paradigma OpenTSLM (adaptación de LLMs a series temporales). Los detalles concretos del proceso de entrenamiento —número de tokens, composición del dataset, uso de RLHF/DPO, hiperparámetros o si se aplicó algún mecanismo de proyección de series temporales a tokens— no están disponibles en la información proporcionada. Tampoco se documenta ninguna innovación técnica adicional más allá de la adaptación de modalidad.

## Capacidades

- Clasificación de series temporales: etiquetado de segmentos de datos SCADA (por ejemplo, identificación del estado operativo "running-low" de un aerogenerador).
- Question-answering sobre series temporales: responder preguntas en lenguaje natural acerca de lecturas de sensores y comportamiento del parque eólico.
- Generación de texto en inglés, heredada del modelo base Llama 3.2 1B.
- Razonamiento y comprensión de contexto largo (hasta 128.000 tokens), útil para secuencias extensas de telemetría.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Mantenimiento predictivo en parques eólicos: el modelo puede clasificar secuencias SCADA de un aerogenerador para detectar el estado "running-low" o anomalías operativas, aprovechando su contexto de 128.000 tokens para analizar ventanas largas de telemetría.
- Monitorización en tiempo real de activos industriales: integrado en un pipeline que alimenta lecturas de sensores (temperatura, vibración, potencia), el modelo responde preguntas como "¿en qué franja horaria el aerogenerador operó en régimen bajo?".
- Asistente de operaciones para técnicos: interfaz de question-answering en inglés donde el operador consulta el histórico de un aerogenerador en lenguaje natural y obtiene respuestas basadas en las series temporales.
- Análisis post-mortem de incidentes: dado un registro SCADA completo de un evento, el modelo ayuda a etiquetar y resumir el estado operativo a lo largo del tiempo.
- Etiquetado automático de datasets SCADA: uso del modelo para pre-anotar grandes volúmenes de telemetría y acelerar la creación de conjuntos de entrenamiento supervisados.
- Investigación en OpenTSLM: el modelo sirve como punto de partida (baseline) para experimentos de adaptación de LLMs a series temporales en dominios industriales, dado su tamaño reducido (1B) y su licencia abierta con condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP16/BF16 para los 1.230 millones de parámetros; alrededor de 0,7-1 GB en cuantización de 4 bits (estimación basada en el tamaño del modelo base, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe holgadamente en GPU de consumo.
- Cabe en consumer GPU: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama y Transformers. No se documenta compatibilidad específica con frameworks de series temporales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsoulja/Llama-3.2-1B-OpenTSLM-wind-running-low | 1,23B | 128.000 tokens | Series temporales / SCADA eólico | Llama 3.2 | Gated en HF |
| meta-llama/Llama-3.2-1B | 1,23B | 128.000 tokens | Propósito general | Llama 3.2 | Gated en HF |
| Llama-3.2-3B | 3,21B | 128.000 tokens | Propósito general | Llama 3.2 | Gated en HF |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens | Propósito general multilingüe | Apache 2.0 | Abierto |

El modelo ajustado comparte arquitectura y tamaño con Llama-3.2-1B, pero se especializa en una tarea vertical (clasificación de estados operativos en energía eólica) que el modelo base no cubre de forma nativa. Frente a alternativas de propósito general como Qwen2.5-1.5B, la ventaja es la especialización; la desventaja es la falta de benchmarks publicados y el acceso restringido.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Llama 3.2 1B, arrastra los sesgos del modelo base y de los datos de entrenamiento originales.
- Riesgo de alucinación: presente, como en cualquier LLM; en tareas de series temporales puede generar respuestas plausibles pero incorrectas si la telemetría no está bien representada en el formato esperado.
- Limitaciones de contexto o idioma: solo inglés; el contexto de 128.000 tokens es amplio, pero el ajuste fino puede degradar capacidades generales del modelo base (olvido catastrófico).
- Restricciones de licencia: Llama 3.2 Community License, con condiciones para uso comercial (requiere cumplir la política de uso aceptable de Meta y, en algunos casos, atribución). El acceso está restringido (gated) en Hugging Face.
- Caveats para producción: no hay model card detallada, ni benchmarks, ni documentación del dataset de entrenamiento; el repositorio tiene 0 descargas y 0 likes, y el tamaño figura como 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo está incompleto. No se recomienda su uso en producción sin validación propia y sin confirmar la integridad de los artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/gsoulja/Llama-3.2-1B-OpenTSLM-wind-running-low
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
