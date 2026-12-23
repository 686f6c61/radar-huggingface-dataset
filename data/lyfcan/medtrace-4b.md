# lyfcan/MedTrace-4B

## Resumen
MedTrace-4B es un modelo de vision-lenguaje (VLM) especializado en razonamiento sobre imagenes medicas, desarrollado por el equipo MedTrace (autor del repositorio: lyfcan). Se construye como un ajuste fino (fine-tuning) de Qwen/Qwen3.5-4B y toma como entrada una pregunta de texto junto con una o varias imagenes para generar una respuesta textual. Su entrenamiento se basa en aprendizaje por refuerzo de parametros completos sobre Qwen3.5, con datos derivados de anotaciones medicas existentes y un esquema de recompensa por paso verificado.

El modelo esta disenado para tareas de visual question answering (VQA) medica, incluyendo preguntas de multiples imagenes, multiples cortes y con fundamento en conocimiento. Con un prompt paso a paso puede producir detalles del examen, observaciones por imagen y una conclusion. Su relevancia radica en que aplica RL verificable a un modelo de 4B parametros, lo que lo hace ejecutable en hardware de consumo, y publica resultados comparativos en benchmarks medicos como M3CoTBench, MedFrameQA, PMC-VQA, SLAKE, PathVQA y VQA-RAD.

Los pesos contienen 4.660 millones de parametros, incluyendo el codificador visual y el modulo de prediccion multi-token (MTP). La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-4B (transformer multimodal con codificador visual y modulo MTP) |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
MedTrace-4B parte de Qwen/Qwen3.5-4B, un modelo multimodal de tipo vision-lenguaje. El checkpoint incluye el codificador visual y un modulo de prediccion multi-token (MTP), segun indica la model card. El entrenamiento se realiza mediante aprendizaje por refuerzo de parametros completos sobre Qwen3.5.

Los datos de entrenamiento, denominados MedTrace-Data, se construyen mapeando anotaciones de imagenes medicas existentes a referencias para pasos individuales de lectura. El conjunto incluye preguntas con multiples imagenes, multiples cortes y con fundamento en conocimiento. Durante el entrenamiento, se asigna una recompensa por paso verificado a los tokens de ese paso, lo que permite un entrenamiento verificable a nivel de paso. Las variantes "Next" emplean una curacion de datos orientada al razonamiento y una segunda etapa de RL especifica. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades
- Generacion de texto condicionada a imagenes medicas (image-text-to-text).
- Razonamiento visual sobre imagenes medicas con prompts paso a paso: detalles del examen, observaciones por imagen y conclusion.
- Visual question answering (VQA) medica, incluyendo preguntas de multiples imagenes y multiples cortes.
- Preguntas con fundamento en conocimiento (knowledge-grounded questions).
- Soporte de modo de pensamiento: la plantilla de chat admite el parametro enable_thinking (desactivado en el ejemplo de la model card).
- Capacidad conversacional (tag conversational).
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidades multilingues: no disponible.

## Casos de uso
- Evaluacion de razonamiento sobre imagenes medicas: el modelo permite comparar respuestas directas frente a respuestas paso a paso en benchmarks como M3CoTBench, util para investigar el efecto del razonamiento explicito en VQA medica.
- Investigacion en VQA medica sobre conjuntos publicos: se puede usar para obtener predicciones en MedFrameQA, PMC-VQA, SLAKE, PathVQA y VQA-RAD y analizar errores por imagen.
- Analisis de preguntas con multiples imagenes o cortes: el modelo acepta varias imagenes en el prompt, lo que permite preguntas que requieren comparar o relacionar varias vistas.
- Generacion de descripciones estructuradas de hallazgos: con un prompt paso a paso se obtienen observaciones por imagen y una conclusion, util como borrador para revision humana.
- Estudio de tecnicas de RL verificable: el esquema de recompensa por paso verificado sirve como referencia para experimentos de aprendizaje por refuerzo con recompensas a nivel de paso.
- Prototipado en hardware de consumo: al ser un modelo de 4B parametros con licencia Apache 2.0, puede ejecutarse en entornos de investigacion con recursos limitados para pruebas preliminares.

## Benchmarks y rendimiento
Resultados reportados en el manuscrito de MedTrace (precision de respuesta; M3CoTBench reporta F1 de pasos de razonamiento y precision de respuesta con prompt directo y paso a paso):

| Modelo | M3CoTBench F1 | M3CoTBench directo | M3CoTBench paso a paso | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

La media usa la precision de respuesta directa para M3CoTBench y la precision de los otros cinco benchmarks.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 9,3 GB en safetensors; con 4,66 mil millones de parametros, la inferencia en precision completa o bf16 requiere aproximadamente 9-10 GB de VRAM, y en cuantizacion de 8 bits o 4 bits se reduce sustancialmente (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas en cuantizacion, aunque no se documenta oficialmente.
- Opciones de despliegue: la model card solo documenta el uso con Transformers (transformers>=5.5.4, torch, torchvision, accelerate, pillow) mediante AutoModelForImageTextToText y AutoProcessor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media en benchmarks medicos | Licencia |
|---|---|---|---|---|
| MedTrace-4B | 4,66 mil millones | no disponible | 68,75 | Apache 2.0 |
| MedTrace-Next-4B | 4,66 mil millones (mismo base) | no disponible | 69,94 | Apache 2.0 |
| MedTrace-9B | no disponible (variante 9B) | no disponible | 72,38 | Apache 2.0 |
| MedTrace-Next-9B | no disponible (variante 9B) | no disponible | 73,40 | Apache 2.0 |

No se dispone de comparativas frente a otros modelos medicos externos en la informacion proporcionada.

## Limitaciones y advertencias
- Uso previsto exclusivamente para investigacion en razonamiento sobre imagenes medicas y evaluacion de benchmarks; no es un dispositivo medico ni debe usarse para diagnostico clinico.
- Puede leer mal imagenes individuales o producir conclusiones incorrectas.
- Durante el entrenamiento, cada referencia cubre solo las propiedades respaldadas por su anotacion de origen; los detalles fuera de ese alcance pueden quedar sin verificar.
- Se recomienda comprobar de forma independiente las observaciones por imagen y las respuestas al analizar el comportamiento del modelo.
- Riesgo de alucinacion en descripciones de hallazgos no presentes en la imagen.
- No se documentan sesgos conocidos, limitaciones de contexto ni de idioma.
- Licencia Apache 2.0, que permite uso comercial, pero sujeta al aviso de uso previsto y a la licencia del modelo base Qwen3.5-4B.
- Requiere transformers>=5.5.4 y autenticacion con hf auth login mientras el repositorio sea privado, segun la model card.

## Enlaces
- Hugging Face: https://huggingface.co/lyfcan/MedTrace-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Web del proyecto: https://csyifan.github.io/medtrace/
- Codigo de entrenamiento y evaluacion: https://github.com/csyifan/medtrace
- Paper (arXiv): https://arxiv.org/abs/2612.36561
- Checkpoint MedTrace-9B: https://huggingface.co/lyfcan/MedTrace-9B
- Checkpoint MedTrace-Next-4B: https://huggingface.co/lyfcan/MedTrace-Next-4B
- Checkpoint MedTrace-Next-9B: https://huggingface.co/lyfcan/MedTrace-Next-9B
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
