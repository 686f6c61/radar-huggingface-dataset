# lyfcan/MedTrace-4B

## Resumen

MedTrace-4B es un modelo de vision-lenguaje (VLM) especializado en razonamiento sobre imagenes medicas, desarrollado por Yifan Lu y colaboradores (proyecto MedTrace) y publicado en el Hub bajo la cuenta `lyfcan`. Se construye mediante ajuste fino de parametros completos con aprendizaje por refuerzo sobre Qwen3.5-4B, y su tarea principal es responder preguntas textuales sobre una o varias imagenes medicas, pudiendo elicitar observaciones por imagen, detalles del examen y una conclusion si se le indica un prompt paso a paso.

El checkpoint contiene 4.660 millones de valores de parametros, incluyendo el codificador visual y el modulo de prediccion multi-token (MTP) heredados de la base. Es relevante ahora porque aborda un problema especifico y poco resuelto: la verificacion de pasos individuales de razonamiento sobre imagenes medicas, mediante el conjunto MedTrace-Data, que mapea anotaciones medicas existentes a referencias por paso e incluye preguntas multi-imagen, multi-corte y con fundamento en conocimiento.

La familia incluye variantes General y Next (con curacion de datos orientada a razonamiento y una segunda etapa de RL) en tamanos 4B y 9B. El modelo esta liberado bajo licencia Apache 2.0 y su codigo y sitio del proyecto son publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base Qwen3.5), con codificador visual y modulo MTP |
| Parametros totales | 4.659.865.088 (4.660 millones, incluye vision encoder y MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

MedTrace-4B parte de Qwen3.5-4B, un transformer multimodal con codificador visual y modulo de prediccion multi-token (MTP). El entrenamiento consistio en aprendizaje por refuerzo sobre parametros completos (full-parameter RL), no en un SFT convencional documentado. Durante el proceso, cada referencia del dataset MedTrace-Data cubre los pasos de lectura que su anotacion de origen respalda, y la recompensa por un paso verificado se asigna unicamente a los tokens de ese paso.

El conjunto MedTrace-Data transforma anotaciones medicas existentes en referencias por pasos individuales de lectura e incorpora preguntas con multiples imagenes, multiples cortes y fundamentadas en conocimiento. Las variantes Next anaden curacion de datos centrada en razonamiento y una segunda etapa de RL dirigida. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como DPO o RLHF clasico.

## Capacidades

- Generacion de texto a partir de una o varias imagenes medicas (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales (visual question answering) con soporte de prompts directos y paso a paso.
- Descomposicion del razonamiento en pasos: detalles del examen, observaciones por imagen y conclusion.
- Razonamiento multi-imagen y multi-corte.
- Preguntas con fundamento en conocimiento.
- Modo de razonamiento desactivable en la plantilla de chat (`enable_thinking=False` en el ejemplo oficial).
- Inferencia compatible con la libreria `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`) y endpoints compatibles segun los tags del Hub.

## Casos de uso

- Evaluacion de razonamiento visual sobre imagenes medicas: uso en investigacion para comparar trayectorias de razonamiento paso a paso frente a respuestas directas sobre conjuntos como M3CoTBench, usando prompts que solicitan observaciones por paso.
- Respuesta a preguntas visuales en dominios medicos publicos: aplicacion en investigacion sobre PMC-VQA, SLAKE, PathVQA y VQA-RAD para estudiar cobertura y errores por tipo de modalidad.
- Analisis de series multi-corte o multi-imagen: el modelo admite varias imagenes en el prompt, lo que permite estudiar correlacion entre cortes y observaciones agregadas.
- Investigacion en verificabilidad de pasos: su entrenamiento con recompensas por paso lo hace apto para analizar si un modelo puede alinear sus tokens con pasos verificados.
- Prototipado de asistentes de razonamiento medico en entornos academicos: integracion via `transformers` en cuadernos de investigacion para comparar variantes 4B y 9B de la familia MedTrace.
- Evaluacion comparativa de estrategias de prompting: el mismo checkpoint permite medir la diferencia entre pregunta directa y razonamiento paso a paso, util en estudios de ablacion.

## Benchmarks y rendimiento

Resultados reportados en el manuscrito MedTrace. M3CoTBench muestra F1 de pasos de razonamiento y exactitud de respuesta (directa y paso a paso); el resto reporta exactitud. El promedio usa la exactitud directa de M3CoTBench y la exactitud de los otros cinco benchmarks.

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench paso a paso | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **MedTrace-4B** | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

No se ofrecen comparaciones con modelos externos a la familia MedTrace en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos safetensors de 4.660 millones de parametros (repo de 9,3 GB), la inferencia en bf16 requiere aproximadamente 9-10 GB de VRAM para los pesos, mas memoria para el codificador visual, cache de KV y activaciones; en cuantizacion no se ofrecen archivos GGUF, aunque podrian generarse externamente.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; RTX 4090 (24 GB) cabe holgadamente en bf16.
- En GPU de consumo, una RTX 4090 o RTX 3090 (24 GB) es suficiente para bf16; una GPU de 12-16 GB podria requerir cuantizacion para el contexto largo o procesamiento multi-imagen.
- Libreria de referencia: `transformers>=5.5.4` con `torch`, `torchvision`, `accelerate` y `pillow`, segun el ejemplo oficial.
- Opciones de despliegue: directamente con `transformers`; existe el tag `endpoints_compatible` en el Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. en benchmarks medicos | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| MedTrace-4B | 4,660 M | no disponible | 68,75 | Apache-2.0 | Hugging Face |
| MedTrace-Next-4B | 4,660 M (misma base) | no disponible | 69,94 | Apache-2.0 | Hugging Face |
| MedTrace-9B | no disponible | no disponible | 72,38 | Apache-2.0 | Hugging Face |
| MedTrace-Next-9B | no disponible | no disponible | 73,40 | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con VLM medicos de terceros.

## Limitaciones y advertencias

- Uso previsto limitado a investigacion sobre razonamiento de imagenes medicas y evaluacion de benchmarks; no se indica aptitud para uso clinico.
- Riesgo de lectura erronea de imagenes individuales y de conclusiones incorrectas.
- Las referencias de entrenamiento cubren solo las propiedades respaldadas por la anotacion de origen; los detalles fuera de ese alcance pueden quedar sin verificar.
- No se documentan sesgos conocidos ni cobertura linguistica; los idiomas soportados figuran como no disponibles.
- No se documenta la longitud de contexto, lo que dificulta planificar entradas con muchas imagenes o preguntas largas.
- Licencia Apache-2.0 permite uso comercial segun sus terminos, pero la model card solo declara intencion de uso para investigacion; conviene revisar implicaciones regulatorias si se usa en ambito clinico.
- El repositorio requiere autenticacion (`hf auth login`) mientras sea privado, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/lyfcan/MedTrace-4B
- Sitio del proyecto: https://csyifan.github.io/medtrace/
- Codigo: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia ascendente: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Checkpoints relacionados: https://huggingface.co/lyfcan/MedTrace-Next-4B , https://huggingface.co/lyfcan/MedTrace-9B , https://huggingface.co/lyfcan/MedTrace-Next-9B
