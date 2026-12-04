# dakopi/qwen3.5-4b-hf-hub-qa-glm-5.3-flash-4x-a-lora

## Resumen

El modelo `dakopi/qwen3.5-4b-hf-hub-qa-glm-5.3-flash-4x-a-lora` es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario dakopi. No se trata de un modelo completo, sino de un ajuste fino especializado que se carga encima del modelo base mediante la librería PEFT. Su propósito concreto es responder preguntas sobre el Hugging Face Hub utilizando la CLI `hf` (perteneciente a `huggingface_hub` 2.4.0) como herramienta, dentro del entorno de ejecución `pi@1.6.0`.

El adaptador se ha entrenado mediante una técnica de destilación de agentes (agent-distill) a partir de trazas generadas por GLM-5.3-Flash, un modelo profesor. El conjunto de datos contiene 4.406 trazas aceptadas y deduplicadas, correspondientes a 4 intentos sobre cada una de las 1.162 preguntas de entrenamiento del conjunto `hf-hub-facts-v2`, con un máximo de 12 llamadas a herramientas por traza. La receta empleada elimina el razonamiento y la prosa visible del profesor, anteponiendo una etiqueta think vacía y no supervisada antes de cada acción.

La relevancia de este adaptador radica en su especialización: convierte un modelo de 4.000 millones de parámetros en un agente capaz de consultar el Hub de Hugging Face de forma autónoma mediante llamadas a herramientas, con un rendimiento en preguntas factuales muy cercano al del profesor (146/150 frente a 147/150). El repositorio tiene un tamaño de 0,1 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | no disponible (el adaptador LoRA tiene r=16, alpha=32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3.5-4B, un transformer de 4.000 millones de parámetros, mediante LoRA con rango 16, alpha 32 y sin dropout. El entrenamiento se realizó con la receta denominada (a), la receta de formato cruzado del artículo CoT-proxy sin CoT-proxies: se emplean trayectorias completas en las que se descartan el razonamiento y la prosa visible del profesor, y se antepone una etiqueta think vacía y no supervisada antes de cada acción. El modo thinking permanece activado en inferencia.

El conjunto de datos de entrenamiento es `dakopi/hf-hub-qa-glm-5.3-flash-4x`, con 4.406 trazas aceptadas y deduplicadas de GLM-5.3-Flash (4 intentos sobre cada una de las 1.162 preguntas de `hf-hub-facts-v2`, con un máximo de 12 llamadas a herramientas). Se aplicó KL replay con 17 muestras del profesor y 3 de replay por actualización, usando el pool `qwen35-4b-think-replay-openr1-oasst`. Los ajustes fueron: 8 pasadas (2.074 actualizaciones), tasa de aprendizaje 3e-5 constante tras 2 actualizaciones de calentamiento, longitud máxima 32.768, semilla 0. El resultado final fue una entropía cruzada (CE) de 0,103, un KL de replay de 0,00198 y una deriva en held-out de 0,0020 nats/token.

## Capacidades

- Generación de texto conversacional y respuesta a preguntas factuales sobre el Hugging Face Hub.
- Uso de herramientas (tool calling) mediante la CLI `hf` de `huggingface_hub` 2.4.0.
- Razonamiento agéntico multi-paso: planificación y ejecución de hasta 12 llamadas a herramientas por traza durante el entrenamiento (límites de evaluación de 15 y 20 llamadas).
- Modo thinking activado en inferencia (etiquetas think).
- Especialización en consultas sobre metadatos, modelos, datasets y operaciones del Hub.
- Capacidades multilingües: no disponibles (no se especifican en la información).

## Casos de uso

- Asistente de consulta del Hub: el adaptador puede responder preguntas sobre modelos, datasets y espacios de Hugging Face ejecutando comandos `hf` de forma autónoma, lo que lo hace adecuado para integrarse en interfaces de chat o bots de documentación.
- Automatización de tareas de exploración del Hub: un pipeline puede delegar en el agente la búsqueda y verificación de metadatos (descargas, licencias, tamaños) mediante llamadas a la CLI, reduciendo el trabajo manual.
- Agente de soporte para desarrolladores: dado su entrenamiento en preguntas factuales con referencias en vivo, puede resolver dudas técnicas sobre el uso de `huggingface_hub` y sus comandos.
- Generación de informes sobre el ecosistema: el modelo puede encadenar varias consultas al Hub para construir respuestas estructuradas sobre tendencias, modelos populares o compatibilidades.
- Evaluación de pipelines agénticos: sirve como banco de pruebas de bajo coste (4B parámetros) para validar arquitecturas de agentes con tool calling antes de escalar a modelos mayores.
- Prototipado de asistentes especializados: al ser un adaptador LoRA ligero (0,1 GB), puede desplegarse junto al modelo base en entornos con recursos limitados para experimentar con destilación de agentes.

## Benchmarks y rendimiento

| Benchmark | Este adaptador | Profesor GLM-5.3-Flash |
|---|---|---|
| hf-hub-facts-v2 test, primeras 150 preguntas (factual, exacto) | 146/150 | 147/150 |
| hf-hub-qa juzgado, 51 preguntas abiertas (juez Gemini, referencias en vivo) | 37/51 | 45/51 |

Tasa de acierto factual tras cada pasada: 145, 146, 147, 148, 148, 144, 146, 146 (de 150). Evaluación juzgada tras las pasadas 1, 4 y 8: 25, 31, 37 (de 51). Límites de evaluación: 15 llamadas a herramientas y 300 s (factual), 20 llamadas y 600 s (juzgado). Servido con vLLM (LoRA sobre el modelo base) y el parser de razonamiento `qwen3`, con temperatura 0,6, top-p 0,95, top-k 20 y 8.192 tokens de salida por turno. El banco juzgado tiene 51 preguntas, por lo que diferencias de pocos puntos están dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un adaptador LoRA sobre un modelo de 4B, los requisitos son los del modelo base más el adaptador (0,1 GB).
- GPU recomendadas: no disponible en la información; el modelo se sirvió con vLLM, lo que sugiere GPUs de datacenter (A100, H100) o equivalentes.
- ¿Cabe en GPU de consumo? No se especifica; un modelo de 4B en cuantización de 4 bits podría caber en GPUs de consumo, pero no hay datos confirmados.
- Opciones de despliegue: vLLM con LoRA sobre el modelo base y parser de razonamiento `qwen3`. Otras opciones (llama.cpp, Ollama, TGI) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-4B) | 4B (base) + LoRA r16 | 32.768 | 146/150 factual; 37/51 juzgado | Apache-2.0 | Hugging Face |
| GLM-5.3-Flash (profesor) | no disponible | no disponible | 147/150 factual; 45/51 juzgado | MIT (según la model card) | no disponible |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base Qwen/Qwen3.5-4B y la librería PEFT.
- El banco de evaluación juzgado tiene solo 51 preguntas, por lo que las diferencias de pocos puntos no son estadísticamente significativas.
- El rendimiento en preguntas abiertas (37/51) es notablemente inferior al del profesor (45/51), lo que indica una brecha en calidad de razonamiento y prosa.
- La tasa de acierto factual fluctúa entre pasadas (llegó a bajar a 144/150 en la pasada 6), lo que sugiere cierta inestabilidad en el entrenamiento.
- Especialización estrecha: está entrenado exclusivamente para la tarea `hf-hub-qa` con la CLI `hf`; su rendimiento fuera de ese dominio no está evaluado.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingüe.
- Riesgo de alucinación en preguntas factuales no cubiertas por las herramientas o cuando las llamadas a la CLI fallan.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las trazas de entrenamiento provienen de GLM-5.3-Flash (MIT), lo que conviene verificar en despliegues comerciales.
- Sin datos de cuantización ni de latencia, lo que dificulta planificar despliegues en producción.

## Enlaces

- [Hugging Face: dakopi/qwen3.5-4b-hf-hub-qa-glm-5.3-flash-4x-a-lora](https://huggingface.co/dakopi/qwen3.5-4b-hf-hub-qa-glm-5.3-flash-4x-a-lora)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Dataset de entrenamiento: dakopi/hf-hub-qa-glm-5.3-flash-4x](https://huggingface.co/datasets/dakopi/hf-hub-qa-glm-5.3-flash-4x)
- [Pool de replay: qwen35-4b-think-replay-openr1-oasst](https://huggingface.co/datasets/agent-distillation-hf/qwen35-4b-think-replay-openr1-oasst)
