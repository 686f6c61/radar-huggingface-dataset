# arzaan789/smollm2-1.7b-data-analyst

## Resumen

SmolLM2 1.7B Data Analyst es un ajuste fino (fine-tune) del modelo base SmolLM2-1.7B de HuggingFaceTB, desarrollado por el usuario arzaan789. El modelo está especializado en tareas de análisis de datos: generación de consultas SQL, código de Pandas e interpretaciones breves de resultados tabulares. Se distribuye bajo licencia Apache 2.0 y está pensado para ejecución local en equipos con recursos limitados, incluyendo Apple Silicon.

El ajuste se realizó mediante LoRA SFT (rank 16) sobre un conjunto de datos sintético generado a partir de plantillas, y los pesos resultantes se fusionaron con los del modelo base. El repositorio incluye cuantizaciones GGUF (Q4_K_M) para su uso con llama.cpp y Ollama. Con 1.711.376.384 parámetros, es un modelo compacto orientado a despliegue en consumer hardware.

Es relevante como ejemplo de fine-tuning ligero de bajo coste: el propio autor indica que fue entrenado en un Apple M2 con 8 GB de memoria unificada. No obstante, el autor advierte explícitamente de que se trata de un ajuste piloto, con datos pequeños y sintéticos, y no se publican resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM2-1.7B; detalles de atención no disponibles) |
| Parametros totales | 1.711.376.384 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M incluida en el repo; safetensors en precisión completa |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de SmolLM2-1.7B, un transformer denso de 1.700 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA de rango 16, entrenado sobre un conjunto de datos sintético generado mediante plantillas que cubre consultas SQL, código Pandas e interpretación de resultados tabulares. Posteriormente, los adaptadores LoRA se fusionaron en los pesos originales, produciendo un modelo único listo para inferencia.

El entrenamiento se realizó en un Apple M2 con 8 GB de memoria unificada, lo que da una idea del bajo coste computacional del proceso. El autor describe los datos como pequeños, sintéticos y generados por plantillas, y califica el resultado como un ajuste piloto más que como un modelo optimizado para benchmarks. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación, ni se detalla el número de tokens de entrenamiento.

## Capacidades

- Generación de consultas SQL a partir de descripciones en lenguaje natural.
- Generación de código de Pandas para manipulación y análisis de datos tabulares.
- Interpretación breve por escrito de resultados tabulares.
- Generación de texto general, heredada del modelo base SmolLM2-1.7B.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingües: no disponibles (no se documenta).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente de consultas SQL en herramientas internas: el modelo puede traducir preguntas en lenguaje natural sobre un esquema de base de datos a consultas SQL, integrándose en un chat de análisis para usuarios no técnicos.
- Generación de código Pandas en notebooks: útil para autocompletar o redactar fragmentos de análisis exploratorio (filtrado, agrupación, agregaciones) dentro de entornos como Jupyter.
- Resumen automático de resultados tabulares: tras ejecutar una consulta o un script, el modelo puede producir una interpretación breve de las cifras obtenidas para incluirlas en informes.
- Prototipado local en Apple Silicon: gracias a las cuantizaciones GGUF y al soporte de Ollama y llama.cpp, permite experimentar con un asistente de datos en un Mac sin GPU dedicada.
- Educación y formación en análisis de datos: sirve como ejemplo práctico de fine-tuning LoRA de bajo coste y como herramienta de apoyo para aprender SQL y Pandas en local.
- Preprocesado en pipelines de datos: puede generar plantillas de transformación o validación de columnas antes de pasarlas a un motor de datos, siempre con revisión humana.
- Base para nuevos fine-tunes: al ser un derivado Apache 2.0 de SmolLM2, puede reutilizarse como punto de partida para ajustes adicionales en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hacen afirmaciones sobre benchmarks y que el modelo es un ajuste piloto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4 GB en FP16/BF16; en torno a 1,0-1,3 GB con cuantización GGUF Q4_K_M.
- GPU recomendadas: cualquier GPU consumer con 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en consumer GPU: sí, en la mayoría de GPU modernas de gama media y en Apple Silicon con memoria unificada (el autor entrenó en un M2 con 8 GB).
- Opciones de despliegue: Ollama (`ollama run hf.co/arzaan789/smollm2-1.7b-data-analyst`), llama.cpp (`llama-cli` con el GGUF Q4_K_M), y cualquier runtime compatible con safetensors (por ejemplo, transformers).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| smollm2-1.7b-data-analyst | 1,71 B | No disponible | Apache 2.0 | Fine-tune LoRA de SmolLM2-1.7B para SQL/Pandas; sin benchmarks |
| SmolLM2-1.7B (base) | 1,71 B | No disponible en esta ficha | Apache 2.0 | Modelo base generalista del que deriva; capacidades de análisis de datos no especializadas |
| Qwen2.5-Coder-1.5B | 1,5 B | No disponible en esta ficha | Apache 2.0 | Alternativa orientada a código, con soporte de SQL y lenguajes de programación |

## Limitaciones y advertencias

- El autor advierte de que el entrenamiento usa datos pequeños, sintéticos y generados por plantillas, por lo que la calidad y generalización del ajuste son limitadas.
- Es un ajuste piloto, no un modelo optimizado para benchmarks; no hay métricas publicadas que respalden su rendimiento.
- Riesgo de alucinación en consultas SQL y código Pandas: al no estar validado con benchmarks, conviene revisar las salidas antes de ejecutarlas en producción.
- Sesgos conocidos: no disponibles (no se documentan).
- Limitaciones de contexto e idioma: no disponibles; el modelo base SmolLM2 tiene una ventana de contexto limitada, pero no se especifica en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un derivado conviene conservar los avisos de licencia y atribución del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Para producción se recomienda evaluar el modelo con un conjunto propio de consultas SQL y Pandas antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arzaan789/smollm2-1.7b-data-analyst
- Modelo base SmolLM2-1.7B: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
