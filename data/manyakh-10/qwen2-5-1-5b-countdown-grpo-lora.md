# ManyaKh-10/qwen2.5-1.5b-countdown-grpo-lora

## Resumen

`ManyaKh-10/qwen2.5-1.5b-countdown-grpo-lora` es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization, el metodo de aprendizaje por refuerzo popularizado por DeepSeek-R1-Zero) sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct`. Su proposito es resolver el rompecabezas aritmetico Countdown: dado un conjunto de numeros y un objetivo, generar una ecuacion que use cada numero exactamente una vez con operaciones basicas (+, -, *, /).

El proyecto es un experimento academico de refuerzo a pequena escala: el adaptador se entrena con 2.000 problemas generados de Countdown (3 numeros entre 1 y 20, objetivos entre 1 y 100), LoRA de rango 16 sobre todas las capas lineales, y una unica recompensa binaria por correccion (sin recompensa de formato). La relevancia principal es metodologica: ilustra como GRPO con recompensa pura de correccion mejora el razonamiento en un modelo de 1,5B y muestra que anadir una pequena recompensa de formato (peso 0,2) degrada el rendimiento al acortar las cadenas de razonamiento.

El adaptador ocupa 0,1 GB en el repositorio y se distribuye bajo licencia Apache 2.0. Las metricas publicadas son modestas (15,5% de acierto en 200 problemas de test con decodificacion greedy, frente al 4,5% del modelo base), con alta varianza entre semillas de entrenamiento (hasta 25,5% con semilla 42).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-1.5B-Instruct) + adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA sobre modelo base de 1,5B; rango r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `Qwen/Qwen2.5-1.5B-Instruct` mediante PEFT con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales. El metodo de entrenamiento es GRPO implementado con Hugging Face TRL 1.19 (`loss_type="dapo"`, beta=0, epsilon=0,2), con un grupo de 8 muestras por problema y 32 muestras por paso, durante 150 pasos con tasa de aprendizaje 1e-5. La recompensa es binaria: 1,0 si la ecuacion es correcta y 0 en caso contrario, sin recompensa de formato.

El conjunto de datos son 2.000 problemas de Countdown generados sinteticamente, con 3 numeros entre 1 y 20 y objetivos entre 1 y 100. El entrenamiento se realizo en una unica NVIDIA T4 (nivel gratuito de Kaggle) durante aproximadamente 2 horas. La observacion tecnica principal del proyecto es que una recompensa de formato con peso 0,2 reduce la precision al acortar el razonamiento del modelo; sin esa recompensa, el modelo genera respuestas mas largas que prueban varias combinaciones antes de comprometerse con una ecuacion.

## Capacidades

- Generacion de texto y razonamiento aritmetico en el dominio especifico del rompecabezas Countdown.
- Resolucion de problemas de Countdown con 3 numeros: generar una ecuacion que use cada numero exactamente una vez y alcance el objetivo.
- Razonamiento en lenguaje natural antes de emitir la respuesta final (el modelo escribe el razonamiento fuera de las etiquetas think, ya que el formato no se recompenso).
- Generacion conversacional en ingles (heredada del modelo base Qwen2.5-1.5B-Instruct).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento se limita a una tarea de un solo paso.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: no se documentan vision, audio ni modo thinking estructurado.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: replicar el experimento GRPO sobre un modelo pequeno para estudiar el efecto de distintas funciones de recompensa (recompensa binaria frente a recompensa de formato) en el comportamiento de razonamiento.
- Experimentos academicos de LoRA y PEFT: usar el adaptador como ejemplo de referencia de entrenamiento LoRA con TRL en una unica GPU T4 durante 2 horas.
- Evaluacion comparativa de semillas: analizar la varianza de resultados entre semillas (15,5% con semilla 7 frente a 25,5% con semilla 42) para entender la estabilidad del entrenamiento con GRPO.
- Base para fine-tuning posterior en tareas aritmeticas: partir del adaptador para ampliar el dominio a problemas de Countdown con 4 o mas numeros o a otros rompecabezas aritmeticos.
- Demostracion educativa de razonamiento en modelos pequenos: ilustrar como un modelo de 1,5B mejora de 4,5% a 15,5% en una tarea aritmetica mediante refuerzo, sin necesidad de hardware de gran escala.
- Generacion sintetica de datos de razonamiento: usar las trazas de razonamiento producidas por el adaptador como material para analizar cadenas de pensamiento en tareas aritmeticas.

## Benchmarks y rendimiento

Resultados publicados por el autor en 200 problemas de test reservados, con decodificacion greedy:

| Modelo / configuracion | Precision |
|---|---|
| Qwen2.5-1.5B-Instruct sin entrenar | 4,5% |
| GRPO con recompensa de formato (peso 0,2) | 9,5% |
| Este adaptador (GRPO, solo recompensa de correccion, semilla 7) | 15,5% |
| Misma configuracion, semilla 42 | 25,5% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base Qwen2.5-1.5B-Instruct en precision completa (bf16/fp16) ocupa aproximadamente 3 GB de pesos; el adaptador LoRA anade una carga minima (0,1 GB en disco).
- GPU recomendadas: no especificadas. El entrenamiento se realizo en una NVIDIA T4 (nivel gratuito de Kaggle), lo que indica que el adaptador se entrena con recursos modestos.
- Cabe en GPU de consumo: no disponible de forma explicita, pero un modelo base de 1,5B es compatible con GPUs de consumo tipo RTX 3060, RTX 4060 o superiores en cuantizacion de 8 o 4 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre el modelo base); no se documentan opciones de vLLM, llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos similares en la informacion proporcionada. El adaptador es especifico de una tarea (Countdown) y no tiene equivalentes publicados en los datos disponibles. Como referencia, el propio autor compara contra el modelo base sin entrenar (4,5%) y contra la variante con recompensa de formato (9,5%), ambos en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenado para una unica tarea estrecha (Countdown con 3 numeros); no es un modelo de razonamiento general.
- No sigue el formato de las etiquetas think: el razonamiento se genera fuera de las etiquetas porque el formato no se recompenso.
- La aritmetica sigue siendo poco fiable: el modelo a veces afirma que una ecuacion es igual al objetivo cuando no lo es.
- Alta varianza entre semillas de entrenamiento: 15,5% frente a 25,5% con la misma configuracion y distinta semilla.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: presente en forma de ecuaciones incorrectas presentadas como correctas.
- Limitaciones de contexto o idioma: solo ingles segun la model card; longitud de contexto no especificada.
- Restricciones de licencia: Apache 2.0, permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse.
- Caveat para produccion: el adaptador requiere cargar el modelo base Qwen2.5-1.5B-Instruct junto con PEFT; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/ManyaKh-10/qwen2.5-1.5b-countdown-grpo-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio GitHub con codigo, registro de experimentos y analisis: https://github.com/Manya-kh10/DeepSeek-R1
