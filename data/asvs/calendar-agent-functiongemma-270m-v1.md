# asvs/calendar-agent-functiongemma-270m-v1

## Resumen

Calendar Agent v1 (FunctionGemma 270M) es un ajuste fino mediante LoRA del modelo FunctionGemma 270M IT de Google, orientado a la gestion de eventos de calendario a traves de llamadas a herramientas. Lo publica el usuario asvs en Hugging Face como proyecto de aprendizaje, no como producto acabado. Su funcion es interpretar peticiones en lenguaje natural (anadir, mover, borrar y listar eventos) y emitir llamadas a cuatro herramientas definidas, dentro de un bucle de agente.

El modelo hereda la arquitectura Gemma 3 text de 270 millones de parametros y se entrena sobre un conjunto de 600 secuencias generadas sinteticamente en ingles. Su interes es practico para desarrolladores que quieran estudiar el ajuste fino de modelos diminutos para function calling y despliegues en entornos con recursos muy limitados, aunque sus prestaciones son todavia experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) |
| Parametros totales | 270 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin variantes GGUF publicadas) |
| Idiomas soportados | Ingles |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/functiongemma-270m-it`, un ajuste de FunctionGemma sobre la familia Gemma 3. La adaptacion se realizo con LoRA de rango 16 sobre 600 ejecuciones generadas por codigo (semilla 7, script `make_examples.py`, conjunto `asvs/calendar-agent-train-v1`), durante 2 epocas con tasa de aprendizaje 2e-4. Solo se supervisaron los turnos propios del modelo, y los pesos LoRA se fusionaron en el modelo completo mediante `code/train_lora.py`.

Las herramientas expuestas son cuatro (anadir, mover, eliminar y listar eventos), descritas en `code/calendar_agent.py` y con las descripciones exactas usadas en entrenamiento en `setup("inside")` de `code/experiment_3.py`. Las fechas devueltas permanecen en las palabras del usuario (por ejemplo, "next Friday") y deben convertirse a fechas reales con `code/dates.py`.

## Capacidades

- Function calling y tool use limitado a cuatro herramientas de calendario.
- Generacion de argumentos estructurados para anadir, mover, eliminar y listar eventos.
- Agente de un paso a varios turnos mediante bucle externo (no nativo).
- Gestion basica de expresiones de fecha relativa en ingles ("next Friday", "tomorrow"), sin resolucion autonoma a fecha absoluta.
- Conversacion en ingles; no hay soporte multilingue declarado.

## Casos de uso

- Prototipado de asistentes de agenda en entornos con GPU de baja capacidad: el modelo cabe en memoria muy reducida y permite iterar sobre prompts y descripciones de herramientas sin infraestructura dedicada.
- Investigacion sobre ajuste fino de modelos sub-1B para function calling: sirve como caso de estudio reproducible con scripts, datos y evaluacion publicados.
- Integracion como parser de comandos de calendario en pipelines internos: recibe texto en ingles y emite llamadas a herramientas que el backend traduce a fechas reales con `code/dates.py`.
- Docencia y formacion en LoRA y agentes: el repositorio incluye `train_lora.py`, `make_examples.py` y `experiment_3.py`, que documentan el flujo completo.
- Evaluacion de metodologia: el par de conjuntos `calendar-agent-train-v1` y `calendar-agent-eval-v1` permite medir sobreajuste y comparar variantes.
- Despliegue en edge o CPU para demostraciones de voz/texto: al ser 270M, puede ejecutarse en portatiles o contenedores pequenos con `transformers` y Text Generation Inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`).

## Benchmarks y rendimiento

Resultados de evaluacion publicados por el autor (exito sobre dev y conjunto oculto):

| Modelo | Dev (40 tareas) | Oculto (12 tareas) |
|---|---|---|
| v0 sin entrenar | 10 | 0 |
| v0 con codigo de fechas | 9 | 2 |
| v1 entrenado | 35 | 11 |

El autor advierte de que estas cifras son probablemente optimistas: parte de las frases de entrenamiento se parecen a las tareas de desarrollo, y el modelo base se puntuo sin el codigo de conversion de fechas que usa v1.

## Requisitos de hardware

- Inferencia en cuantizacion completa (safetensors): aproximadamente 0,5 a 1 GB de VRAM o memoria, estimacion orientativa para 270M en FP16/BF16, sujeta al tamaño real de pesos no verificado.
- Cabe en cualquier GPU consumer reciente (RTX 3050, 4060, 4070, 4090) y tambien en CPU.
- GPU de datacenter (A100, H100) innecesarias para inferencia.
- Opciones de despliegue: `transformers`, Text Generation Inference (`text-generation-inference`, `endpoints_compatible`); llama.cpp, Ollama y vLLM no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| asvs/calendar-agent-functiongemma-270m-v1 | 270M | No disponible | Cuatro herramientas de calendario | Gemma Terms of Use | HF publico |
| unsloth/functiongemma-270m-it (base) | 270M | No disponible | FunctionGemma general | Gemma Terms of Use | HF publico |
| google/functiongemma-270m-it | 270M | No disponible | FunctionGemma general | Gemma Terms of Use | HF publico |

No se dispone de resultados comparativos de benchmarks frente a esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Calcula mal duraciones: falla con peticiones del tipo "8 pm for two hours".
- Puede borrar solo algunos eventos cuando se le pide limpiar un dia completo y afirmar despues que los ha borrado todos.
- Puede inventar una hora en lugar de preguntar cuando falta el dato.
- Solo entrenado en ingles; no se garantiza comportamiento en castellano.
- Las fechas se devuelven como texto relativo y requieren conversion explicita con `code/dates.py`.
- Las cifras de evaluacion estan sesgadas por similitud entre entrenamiento y desarrollo, segun el propio autor.
- Es un proyecto de aprendizaje; no recomendado como base de produccion sin reevaluacion.
- Licencia Gemma: uso sujeto a los Gemma Terms of Use, prohibiciones de la seccion 3.2 y la politica de usos prohibidos; las restricciones deben transmitirse a terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asvs/calendar-agent-functiongemma-270m-v1
- Conjunto de entrenamiento: https://huggingface.co/datasets/asvs/calendar-agent-train-v1
- Tareas y resultados de evaluacion: https://huggingface.co/datasets/asvs/calendar-agent-eval-v1
- Modelo base: https://huggingface.co/unsloth/functiongemma-270m-it
- FunctionGemma original: https://huggingface.co/google/functiongemma-270m-it
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
