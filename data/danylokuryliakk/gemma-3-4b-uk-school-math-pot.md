# danylokuryliakk/gemma-3-4b-uk-school-math-pot

## Resumen

Gemma-3-4b-uk-school-math-pot es un adaptador LoRA sobre google/gemma-3-4b-it, desarrollado por danylokuryliak para la asignatura UCU AI 2026 (Homework 4) y publicado en el contexto de la competición de Kaggle "ukrainian-school-math-slm-hw4-ucu-ai-2026". El modelo resuelve problemas de matemáticas de quinto de primaria redactados en ucraniano mediante una estrategia de program-of-thought (PoT): en lugar de responder directamente, escribe un breve plan y un programa en Python que calcula la respuesta con aritmética exacta de fracciones (`Fraction`), y el resultado se obtiene ejecutando dicho programa fuera del modelo.

El adaptador se entrena con destilación desde Qwen/Qwen3-4B en modo no-thinking, con rejection sampling y verificación por ejecución: solo se conservan soluciones cuyo programa produce la respuesta de referencia. El resultado es un adaptador pequeño (repo de 0,2 GB) que eleva la precisión de validación del 93,1 % del modelo base con prompting PoT al 98,4 % en modo greedy, sobre un conjunto de 306 problemas nunca vistos en entrenamiento.

Es relevante por tres motivos: demuestra que un ajuste LoRA barato (54 minutos en una T4) sobre un modelo de 4B puede superar a alternativas más grandes en una tarea acotada, ilustra un patrón de destilación con verificación por ejecución reutilizable para dominios con respuesta exacta, y publica un pipeline completo (código de extracción y ejecución en sandbox) que facilita su reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA sobre las proyecciones de atención y MLP del modelo de lenguaje; torre de visión congelada |
| Parametros totales | No disponible (adaptador LoRA de rango 16 sobre un base de 4B; el repo del adaptador ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de longitud máxima durante el entrenamiento; el modelo base Gemma 3 soporta contextos mayores, pero no se especifica en la información disponible |
| Tipos de cuantizacion | Entrenamiento QLoRA con base en 4 bits; el adaptador se distribuye en safetensors. No se detallan otros formatos (GGUF, etc.) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base se carga por separado desde google/gemma-3-4b-it |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-3-4b-it, un transformer decoder-only de la familia Gemma 3 con capacidades multimodales (torre de visión), aunque el ajuste congela la torre de visión y solo entrena el modelo de lenguaje. El entrenamiento es QLoRA con la librería Unsloth: base cuantizada en 4 bits, LoRA con r = 16, alpha = 16, dropout 0, aplicado a todas las proyecciones de atención y MLP. Se realiza una época (494 pasos), batch efectivo 16 (4 × 4 de acumulación de gradiente), learning rate 2e-4 con schedule coseno y 20 pasos de warmup, AdamW de 8 bits con weight decay 0,01 y longitud máxima de 2048. La pérdida se calcula solo sobre la respuesta del modelo (`train_on_responses_only`); la pérdida de entrenamiento baja de 0,60 a 0,08 en una Colab T4 de 16 GB en 54 minutos.

Los datos de entrenamiento se construyen por destilación con rejection sampling desde Qwen/Qwen3-4B en modo no-thinking, con temperatura 0,7 y top-p 0,9, generando 4 soluciones PoT por problema. Se parte de 1.220 problemas de `train.csv` (menos el split de validación) y 2.900 problemas sintéticos (100 por cada una de las 29 habilidades, generados con plantillas Python propias que imitan el enunciado de cada habilidad). Cada programa se ejecuta y solo se conserva si su resultado coincide con la respuesta de referencia, con un máximo de 2 soluciones correctas distintas por problema. El resultado son 7.892 ejemplos de entrenamiento (2.361 de train y 5.531 sintéticos), con 1.198/1.220 y 2.842/2.900 problemas con al menos una solución verificada respectivamente. No se usó ningún LLM propietario en el proceso. La innovación técnica destacable es precisamente el uso de program-of-thought con aritmética exacta de fracciones y verificación por ejecución como señal de filtrado.

## Capacidades

- Resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante program-of-thought: genera un plan breve y un programa Python.
- Aritmética exacta con `Fraction`: usa `Fraction('5.4')` para decimales y `Fraction(a, b)` para fracciones, evitando errores de coma flotante.
- Salida estructurada: produce un bloque de código delimitado por ```python y deja el resultado final en una variable `answer`.
- Generación de explicaciones intermedias: incluye un plan de resolución antes del código.
- Capacidad multilingüe limitada al ucraniano para esta tarea; el modelo base Gemma 3 soporta otros idiomas, pero el adaptador está entrenado solo en ucraniano.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión (aunque el base la tenga, la torre está congelada y no se entrena) ni modo thinking nativo. El modelo base Gemma 3 puede tener capacidades adicionales, pero el adaptador no las preserva explícitamente.

## Casos de uso

- Evaluación educativa automatizada: el modelo puede corregir o resolver problemas de matemáticas de quinto de primaria en ucraniano, generando un programa verificable que produce la respuesta exacta, lo que permite auditar el razonamiento y detectar errores lógicos.
- Generación de soluciones paso a paso para plataformas de aprendizaje: dado un enunciado, produce un plan y un programa que un sistema externo ejecuta para mostrar al alumno tanto el razonamiento como el resultado exacto, evitando alucinaciones numéricas.
- Investigación en destilación con verificación por ejecución: el adaptador sirve como caso de estudio reproducible de cómo filtrar soluciones de un teacher mediante ejecución y respuesta de referencia, aplicable a otros dominios con respuesta exacta.
- Benchmarking de modelos pequeños en tareas matemáticas: con 98,4 % de precisión en validación, es un punto de comparación útil para evaluar modelos de 4B en matemáticas escolares en ucraniano.
- Prototipado rápido de asistentes matemáticos: al ser un adaptador de 0,2 GB sobre un base de 4B, se puede desplegar en una GPU consumer (T4, RTX 3060/4060 con 8-16 GB) para demos y pruebas de concepto.
- Pipeline de generación de datos sintéticos: las plantillas y el proceso de verificación descritos pueden reutilizarse para crear datasets de entrenamiento en otros idiomas o niveles educativos, usando el adaptador como generador de soluciones candidatas.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Modelo | Precisión de validación (306 problemas) |
|---|---|
| Gemma-3-4B-it, prompt PoT (sin entrenamiento) | 93,1 % |
| MamayLM-4B, prompt CoT (mejor resultado de prompting para MamayLM) | 88,9 % |
| Este adaptador, PoT, greedy | 98,4 % |
| Este adaptador, PoT, 5 muestras + voto mayoritario | 98,7 % |

En la competición de Kaggle, el leaderboard público con PoT greedy reporta 0,9775. El split de validación corresponde al 20 % de cada habilidad de `train.csv`, con semilla 42, y esos problemas nunca se usaron en entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con base en 4 bits (QLoRA), el modelo de 4B requiere aproximadamente 3-4 GB para los pesos, más overhead de activaciones y contexto; en la práctica, unos 6-8 GB para contexto de 2048 tokens. En precisión completa (bf16) serían unos 8-9 GB solo para pesos.
- GPU recomendadas: el entrenamiento se realizó en una Colab T4 de 16 GB. Para inferencia, una T4, RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 son suficientes. Para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM usando cuantización 4 bits.
- Opciones de despliegue: Unsloth (`FastModel.from_pretrained` con `load_in_4bit=True`), PEFT estándar, y potencialmente vLLM o TGI cargando el adaptador sobre el base, aunque no se documenta explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles. La generación es greedy con hasta 1024 tokens nuevos, lo que implica un coste de decodificación secuencial; no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en la tarea (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (gemma-3-4b-uk-school-math-pot) | 4B (base) + LoRA r=16 | 2048 (entrenamiento) | 98,4 % greedy; 98,7 % con voto mayoritario | gemma | Hugging Face |
| google/gemma-3-4b-it (base, prompt PoT) | 4B | No disponible en la información | 93,1 % | gemma | Hugging Face |
| MamayLM-4B (prompt CoT) | 4B | No disponible en la información | 88,9 % | No disponible en la información | Hugging Face |

La comparación se limita a los datos publicados en la model card; no se dispone de resultados de otros modelos en esta tarea concreta ni de benchmarks estándar para comparar.

## Limitaciones y advertencias

- Los errores restantes en validación son fallos lógicos dentro del programa, por ejemplo multiplicar el entero 8875 por 100 en lugar de 887,5, o pasar un float a `Fraction(126, 1/0.2)`.
- El modelo solo cubre los tipos de problemas de quinto de primaria del dataset de la competición; no generaliza a otros niveles educativos ni a otros dominios matemáticos.
- La ejecución del código generado por el modelo requiere un sandbox; ejecutarlo sin aislamiento supone un riesgo de seguridad.
- El adaptador está entrenado únicamente en ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia gemma impone las condiciones de los Gemma Terms of Use, que incluyen restricciones de uso comercial y obligaciones de atribución; conviene revisarlas antes de un despliegue en producción.
- Riesgo de alucinación en el plan o en el código: aunque la verificación por ejecución filtra soluciones en entrenamiento, en inferencia no hay garantía de que el programa sea correcto; el resultado debe validarse.
- El modelo base tiene torre de visión, pero está congelada y no se entrena; no se debe asumir capacidad multimodal en este adaptador.
- No se documentan sesgos específicos; al estar entrenado con datos sintéticos y destilados de Qwen3-4B, puede heredar sesgos de ese teacher y de las plantillas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danylokuryliakk/gemma-3-4b-uk-school-math-pot
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Teacher: https://huggingface.co/Qwen/Qwen3-4B
- Competición de Kaggle: https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026
- Código del proyecto: https://github.com/DanyloKuryliak/ucu-ai-hw4-ukrainian-math-slm
