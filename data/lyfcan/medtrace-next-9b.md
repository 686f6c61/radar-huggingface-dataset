# lyfcan/MedTrace-Next-9B

## Resumen

MedTrace-Next-9B es un modelo de vision-lenguaje (VLM) de 9.653 millones de parametros especializado en razonamiento sobre imagenes medicas, desarrollado por Yifan Lu y colaboradores (proyecto MedTrace). Se construye mediante ajuste fino de parametros completos con aprendizaje por refuerzo sobre Qwen3.5-9B, y responde a preguntas textuales acompanadas de una o varias imagenes medicas generando respuestas textuales con capacidad de encadenamiento de pensamiento (chain of thought, CoT).

Su relevancia radica en el enfoque de entrenamiento: MedTrace-Data reutiliza anotaciones medicas existentes para construir referencias de cada paso de lectura, incluyendo preguntas multi-imagen, multi-corte (multi-slice) y con fundamento en conocimiento. Durante el entrenamiento, la recompensa de cada paso verificado se asigna solo a los tokens de ese paso, lo que permite un refuerzo a nivel de paso. La variante "Next" anade curacion de datos orientada al razonamiento y una segunda etapa de RL especifica, consiguiendo mejoras en tareas de razonamiento visual medico (por ejemplo, 84,86 en VQA-RAD frente a 80,88 de la variante 9B base).

El checkpoint sigue la nomenclatura de su modelo base Qwen3.5-9B y se distribuye bajo licencia Apache 2.0. Aunque el modelo base exhibe mecanismos propios de Qwen3.5 (incluyendo un modulo de prediccion multi-token, MTP), la model card no detalla la arquitectura interna ni la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-9B (transformador multimodal; incluye codificador de vision y modulo de prediccion multi-token, MTP) |
| Parametros totales | 9.653.104.368 (9,653 mil millones; incluye codificador de vision y modulo MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publican pesos en safetensors; el autor no detalla variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MedTrace-Next-9B parte de Qwen3.5-9B, un modelo de tipo vision-lenguaje, y se somete a ajuste fino de parametros completos con aprendizaje por refuerzo. Segun la model card, el entrenamiento utiliza MedTrace-Data, un conjunto que mapea anotaciones existentes de imagenes medicas a referencias de cada paso individual de lectura e incluye preguntas multi-imagen, multi-corte y con conocimiento externo. La senal de refuerzo se aplica de forma granular: la recompensa de un paso verificado se asigna unicamente a los tokens que componen ese paso.

La variante Next emplea ademas una curacion de datos orientada especificamente al razonamiento y una segunda etapa de RL dirigida. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF/DPO. La model card tampoco detalla innovaciones como decodificacion especulativa o atencion lineal mas alla de la referencia al modulo MTP heredado de Qwen3.5.

## Capacidades

- Razonamiento visual sobre imagenes medicas: genera observaciones por imagen y conclusiones a partir de preguntas de texto.
- Encadenamiento de pensamiento (CoT): un prompt paso a paso permite obtener detalles del examen, observaciones por imagen y conclusion. El codigo de ejemplo admite desactivar el modo think mediante `enable_thinking=False` (etiquetas think).
- Preguntas con multiples imagenes y multiples cortes (multi-slice), asi como preguntas con fundamento en conocimiento.
- Respuesta directa (direct answer) y respuesta paso a paso (step-by-step).
- Preguntas y respuestas visuales (visual question answering) sobre dominios como patologia, radiologia y conjuntos medicos generales.
- Generacion de texto conversacional en formato chat (apply_chat_template).
- No se documentan explicitamente capacidades de tool calling, function calling, uso de agentes ni audio.

## Casos de uso

- Evaluacion de razonamiento medico en investigacion: el modelo sirve para medir F1 de pasos de razonamiento y precision de respuesta en M3CoTBench, con configuracion de prompt directo o paso a paso.
- Soporte a literatura y anotacion de radiologia: dado un conjunto de imagenes de corte, el modelo puede generar observaciones estructuradas que ayudan a anotadores, siempre con verificacion humana.
- Investigacion en patologia (PathVQA): permite experimentar con preguntas visuales sobre preparaciones patologicas para estudiar limites de los VLM actuales.
- Preguntas de conocimiento visual sobre imagenes biomedicas (SLAKE, PMC-VQA): util para construir lineas base en estudios reproducibles.
- Prototipado de asistentes en investigacion clinica: con multiples imagenes y preguntas compuestas, se puede evaluar la generacion de conclusiones responder-de-cada-paso en escenarios de investigacion, no de uso clinico.
- Estudio de metodologias RL a nivel de paso: el checkpoint sirve como referencia para reproducir tecnicas de recompensa por paso en razonamiento multimodal.
- Analisis de multiples cortes (multi-slice) para examenes de imagen: las mejoras en VQA-RAD (84,86) sugieren uso experimental en investigacion sobre series de imagenes.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito MedTrace (porcentajes; M3CoTBench informa F1 y precision con prompt directo y paso a paso; el resto, precision de respuesta):

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench step-by-step | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| **MedTrace-Next-9B** | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

No se han publicado resultados de benchmarks generales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653M parametros en safetensors y 19,3 GB de repositorio, cargar el modelo en precision completa (por ejemplo, fp16/bf16) requiere aproximadamente 19,3 GB de VRAM para pesos, mas memoria para activaciones de vision y KV-cache; no se publican cifras oficiales.
- Comportamiento en consumer GPU: no es viable en GPU consumer de 8-12 GB en precision completa; solo seria posible con cuantizaciones (no publicadas). Modelos de 24 GB podrian caber en bf16 con gestion de memoria cuidadosa, dato no confirmado.
- GPU recomendadas: no especificadas por el autor. Por tamano, se espera que requiera GPU de centro de datos (A100/H100) o workstation con 24-48 GB de VRAM.
- Opciones de despliegue: la model card muestra uso con `transformers>=5.5.4`, `torch`, `torchvision`, `accelerate` y `pillow`, con `AutoModelForImageTextToText`, `AutoProcessor` y `device_map="auto"`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas externas con modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada. La unica comparativa disponible es interna a la familia MedTrace:

| Modelo | Parametros | Avg. (segun manuscrito) | Licencia |
|---|---:|---:|---|
| MedTrace-Next-9B | 9,653B | 73,40 | Apache 2.0 |
| MedTrace-9B | no disponible | 72,38 | Apache 2.0 |
| MedTrace-Next-4B | no disponible | 69,94 | Apache 2.0 |
| MedTrace-4B | no disponible | 68,75 | Apache 2.0 |

## Limitaciones y advertencias

- Uso previsto: exclusivamente investigacion sobre razonamiento de imagenes medicas y evaluacion de benchmarks; no es un dispositivo medico ni debe usarse en decisiones clinicas.
- Riesgo de alucinacion: la propia model card advierte de que el modelo puede leer mal imagenes individuales o producir conclusiones incorrectas.
- Cobertura de las referencias: cada referencia de entrenamiento cubre solo las propiedades respaldadas por la anotacion de origen; los detalles fuera de ese alcance pueden quedar sin verificar.
- Verificacion manual recomendada: las observaciones y respuestas deben comprobarse de forma independiente al analizar el comportamiento del modelo.
- Idiomas y contexto: no se documentan en la model card, por lo que el rendimiento fuera de lo evaluado (en su mayoria tareas en ingles de benchmarks medicos) es desconocido.
- Sesgos y privacidad: no se detallan consideraciones sobre sesgos; los datos medicos empleados no se documentan en la model card.
- Licencia: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso medico recae en el usuario; el modelo base Qwen3.5-9B se distribuye bajo la misma licencia.

## Enlaces

- Hugging Face: https://huggingface.co/lyfcan/MedTrace-Next-9B
- Sitio del proyecto: https://csyifan.github.io/medtrace/
- Codigo: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Variantes MedTrace: https://huggingface.co/lyfcan/MedTrace-4B · https://huggingface.co/lyfcan/MedTrace-9B · https://huggingface.co/lyfcan/MedTrace-Next-4B
