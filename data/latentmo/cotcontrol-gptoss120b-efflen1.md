# latentMO/cotcontrol-gptoss120b-efflen1

## Resumen

`cotcontrol-gptoss120b-efflen1` es un adaptador LoRA de investigación (rango 32) entrenado sobre el modelo base `openai/gpt-oss-120b` de OpenAI. Lo publica el usuario `latentMO` como artefacto de un sprint MATS sobre controlabilidad de la cadena de pensamiento (chain-of-thought), dentro de la categoría de "model organisms" para investigación en seguridad de IA. Su propósito no es el despliegue productivo, sino servir como objeto de estudio experimental: el autor indica explícitamente "Do not deploy".

El adaptador implementa un objetivo de longitud de razonamiento (`len2`) que fija objetivos de 160, 310 y 650 tokens para los niveles `low`, `medium` y `high` respectivamente. La particularidad es que la longitud objetivo no se indica en el prompt de usuario, sino únicamente a través de la línea de sistema `Reasoning: low|medium|high` propia de gpt-oss. El entrenamiento se realizó con GRPO (el código de recompensa de longitud está en `cot-control/rl/grpo_length.py`) y el checkpoint exportado corresponde al paso 100 del muestreador de Tinker.

El repositorio ocupa 5,3 GB y contiene el adaptador en formato PEFT/safetensors junto con un fichero `tinker_provenance.json` que documenta la ruta `tinker://` de origen. No se proporcionan datos de licencia, idiomas soportados ni pipeline en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 32) sobre transformer `openai/gpt-oss-120b` |
| Parametros totales | No disponible (el adaptador LoRA es de rango 32; el modelo base tiene 120B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | PEFT / safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de rango 32 exportado desde un checkpoint del muestreador de Tinker (paso 100) y montado sobre `openai/gpt-oss-120b`. No se trata de un modelo entrenado desde cero, sino de un ajuste fino por LoRA cuyo objetivo es modificar el comportamiento de longitud de la cadena de razonamiento del modelo base.

El entrenamiento emplea GRPO con una recompensa de longitud (`len2`) que persigue objetivos de 160, 310 y 650 tokens para los niveles de esfuerzo `low`, `medium` y `high`. La señal de longitud se transmite exclusivamente mediante la línea de sistema `Reasoning: low|medium|high` de gpt-oss, sin instrucción de longitud en el prompt. El código de entrenamiento, configuraciones y evaluaciones están en el repositorio `johntrob14/tricky_little_guys`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `openai/gpt-oss-120b`.
- Control de la longitud de la cadena de pensamiento en función del nivel de esfuerzo indicado en la línea de sistema (`low`, `medium`, `high`), con objetivos aproximados de 160, 310 y 650 tokens.
- Comportamiento de "model organism" diseñado para estudiar la controlabilidad del razonamiento y posibles riesgos de seguridad.
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada (dependen del modelo base y no se documentan para el adaptador).

## Casos de uso

- Investigación en seguridad de IA: el adaptador sirve como objeto de estudio para analizar si la longitud de la cadena de pensamiento puede manipularse mediante señales de sistema, un aspecto relevante para evaluar el control de modelos de razonamiento.
- Auditoría de fidelidad del razonamiento: permite comparar la cadena de pensamiento generada bajo distintos niveles de esfuerzo y detectar si el modelo "compromete" la longitud sin cambiar la calidad de la respuesta.
- Experimentos de alineación y recompensas: el código GRPO con recompensa de longitud es reutilizable para estudiar cómo las recompensas de forma (longitud) afectan al comportamiento del modelo.
- Reproducción de resultados: el fichero `tinker_provenance.json` y el repositorio de código permiten reproducir el entrenamiento y las evaluaciones del sprint MATS.
- Estudio de "reasoning effort" como interfaz de control: útil para diseñar y validar mecanismos de control de presupuesto de cómputo en modelos de razonamiento.
- Docencia y formación: ejemplo práctico de cómo construir un adaptador LoRA con PEFT sobre un modelo de 120B para modificar un comportamiento concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA es pequeño (repositorio de 5,3 GB), pero requiere cargar el modelo base `openai/gpt-oss-120b` para su inferencia.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; por el tamaño de 120B, la inferencia en precisión completa excede ampliamente las GPU de consumo.
- GPU recomendadas: no disponibles en la información proporcionada (para un modelo de 120B se requerirían GPUs de数据中心 como A100/H100, pero no se documenta).
- Cabe en GPU de consumo: no disponible; el modelo base de 120B no es viable en GPU de consumo sin cuantización agresiva, y no se documentan opciones de cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, se carga mediante la librería `peft` sobre el modelo base; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni resultados de rendimiento que permitan establecer una comparativa. Se trata de un artefacto de investigación (model organism) sin benchmarks publicados.

## Limitaciones y advertencias

- El autor indica explícitamente "Do not deploy": es un artefacto de investigación, no un modelo para producción.
- Es un adaptador LoRA que depende del modelo base `openai/gpt-oss-120b`; su comportamiento no es autónomo.
- Licencia no disponible: no se puede confirmar el uso comercial permitido.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; dependen del modelo base.
- El objetivo de longitud (160/310/650 tokens) es una aproximación de recompensa, no una garantía exacta de la longitud generada.
- No se documentan evaluaciones de calidad de las respuestas bajo el control de longitud, por lo que no se puede afirmar que el control no degrade el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/latentMO/cotcontrol-gptoss120b-efflen1
- Repositorio de código, configuraciones y evaluaciones: https://github.com/johntrob14/tricky_little_guys
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
