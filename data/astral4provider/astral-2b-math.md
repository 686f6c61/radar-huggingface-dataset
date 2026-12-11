# Astral4Provider/Astral-2B-Math

## Resumen

Astral-2B-Math es un modelo de lenguaje de aproximadamente 1.940 millones de parámetros (1.942.653.248 según los pesos en safetensors) publicado por el usuario Astral4Provider en Hugging Face. Se distribuye principalmente como artefacto GGUF convertido con Unsloth, pensado para su ejecución con llama.cpp y llama-cpp, e incluye un proyector multimodal (`mmproj`) que sugiere capacidades de visión-lenguaje, coherente con la etiqueta `vision-language-model` de la model card.

El modelo se etiqueta internamente como `qwen3_5`, lo que indica que deriva de la familia Qwen 3.5 de 2B, aunque el autor no documenta el proceso de ajuste fino matemático que justifica el sufijo "Math". El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es mínima: solo describe la conversión a GGUF y los comandos de uso, sin especificar arquitectura detallada, datos de entrenamiento, benchmarks ni licencia.

Por su tamaño y su formato de distribución, el modelo es relevante para quienes necesitan ejecutar localmente un modelo pequeño con capacidades matemáticas y posible soporte de imagen en hardware de consumo, pero la ausencia de documentación técnica y de licencia explícita limita seriamente su uso en producción sin una evaluación previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, etiqueta `qwen3_5`); detalles no disponibles |
| Parámetros totales | 1.942.653.248 (aprox. 1,94B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16 (proyector multimodal `Qwen3.5-2B.F16-mmproj.gguf`) y Q8_0 (`Qwen3.5-2B.Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp / llama-cpp); safetensors referenciado en los metadatos del repo |

## Arquitectura y entrenamiento

La información disponible solo permite afirmar que el modelo pertenece a la familia Qwen 3.5 (etiqueta `qwen3_5`) con aproximadamente 1,94B de parámetros y que se ha convertido a GGUF mediante Unsloth. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado específico para matemáticas.

El repositorio incluye un archivo `mmproj` en F16, lo que implica la presencia de un proyector visual para tareas multimodal (visión-lenguaje), aunque no se detalla qué codificador de visión se utiliza ni cómo se entrenó esa componente. Tampoco hay información sobre innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento matemático, presumiblemente reforzado por el ajuste indicado en el nombre, aunque no hay evidencia documentada.
- Procesamiento de imágenes: la presencia del proyector `mmproj` y la etiqueta `vision-language-model` indican soporte multimodal vía `llama-mtmd-cli`.
- Compatibilidad con endpoints (`endpoints_compatible`), lo que sugiere que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Uso con plantillas Jinja (`--jinja`), lo que permite aplicar la plantilla de chat del modelo en llama.cpp.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la documentación.

## Casos de uso

- Asistencia matemática local: ejecutar el modelo con llama.cpp en un portátil para resolver problemas de álgebra y cálculo paso a paso, aprovechando su tamaño reducido y su cuantización Q8_0.
- Tutor de ejercicios con imágenes: usar `llama-mtmd-cli` para enviar una foto de un problema manuscrito y obtener una resolución guiada, gracias al proyector multimodal incluido.
- Prototipado de chatbots conversacionales: desplegar un asistente de chat ligero en una estación de trabajo sin GPU dedicada, aplicando la plantilla Jinja para mantener el formato de turnos.
- Evaluación de pipelines llama.cpp: servir el modelo como endpoint compatible para probar integraciones de inferencia local antes de migrar a modelos mayores.
- Filtrado y verificación de expresiones matemáticas: integrar el modelo en scripts de validación que comprueben resultados numéricos en documentación técnica.
- Educación y demos offline: distribuir el GGUF en entornos sin conexión (aulas, laboratorios) donde se requiera un modelo pequeño con capacidad de razonamiento básico y lectura de imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en Q8_0, aproximadamente 2,1 GB para los pesos (1,94B parámetros a ~8,5 bits efectivos); en F16, unos 3,9 GB para los pesos del modelo más el proyector `mmproj` en F16.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos profesionales, A100 o H100 no aportan ventaja por el tamaño del modelo.
- Cabe en GPU consumer: sí, holgadamente, incluso en GPUs de gama de entrada con 6 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli`), llama-cpp con soporte multimodal (`llama-mtmd-cli`); otras opciones como vLLM, TGI u Ollama no están documentadas para este repo.
- Latencia y throughput: no disponibles; por el tamaño, se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Astral-2B-Math | ~1,94B | no disponible | no disponible | GGUF (F16, Q8_0) | Derivado de Qwen 3.5, con proyector visual |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 tokens (típico en la familia) | Apache 2.0 (según la familia Qwen) | safetensors, GGUF comunitario | Especializado en matemáticas, sin visión |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (típico en la familia) | Apache 2.0 | safetensors, GGUF | Uso general, sin especialización matemática |
| Gemma-2-2B | 2,6B | 8.192 tokens | Gemma Terms of Use | safetensors, GGUF | Uso general, sin visión |

La comparación es orientativa: los datos de contexto y licencia de los modelos alternativos corresponden a sus familias publicadas, mientras que para Astral-2B-Math esos campos no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es un riesgo legal para producción.
- Model card mínima: no hay información sobre datos de entrenamiento, sesgos, idiomas ni evaluación, lo que impide auditar el modelo.
- Riesgo de alucinación: sin benchmarks ni evaluación publicada, no hay evidencia de fiabilidad en matemáticas más allá del nombre del modelo.
- Idiomas: no se documenta qué lenguas soporta; se desconoce el rendimiento en castellano.
- Contexto: se desconoce la ventana máxima, lo que limita el diseño de aplicaciones con conversaciones largas.
- Repositorio sin tracción: 0 descargas y 0 likes, sin validación de la comunidad ni issues reportados.
- Herencia de Qwen 3.5: los sesgos y limitaciones del modelo base se trasladan, pero no están documentados en este repo.
- Formato GGUF únicamente práctico: aunque el repo referencia safetensors, la distribución principal es GGUF, lo que condiciona el stack de despliegue a llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/Astral4Provider/Astral-2B-Math
- Unsloth (herramienta de conversión): https://github.com/unslothai/unsloth
- llama.cpp (runtime recomendado): https://github.com/ggml-org/llama.cpp
