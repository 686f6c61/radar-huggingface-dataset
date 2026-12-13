# dananopri/mamaylm-4b-ukr-math-pot-lora

## Resumen

MamayLM-4B-ukr-math-pot-lora es un adaptador LoRA de tipo PEFT publicado por el usuario dananopri sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, una variante de Gemma 3 de 4.000 millones de parametros ajustada para búlgaro y otros idiomas. El adaptador está especializado en la resolución de problemas de matemáticas de quinto de primaria en ucraniano mediante la técnica de program-of-thought: en lugar de responder con el número directamente, el modelo genera un pequeño programa en Python que calcula el resultado y lo almacena en la variable `answer`, que después se ejecuta de forma externa.

El modelo surge del contexto de la competición Kaggle *Ukrainian School Math with Small LLMs* (UCU AI 2026 HW4) y está pensado como una solución de bajo coste computacional: se entrenó con Unsloth QLoRA en una única GPU T4 de Kaggle, con un rango LoRA de 16 y cuantización de 4 bits del modelo base. El resultado reportado es una precisión del 99,7 % sobre una partición fija de validación de 306 problemas estratificada por habilidad, lo que lo convierte en una referencia interesante para pipelines de resolución matemática verificable en entornos educativos.

La relevancia actual del adaptador es doble: por un lado, demuestra que un modelo de 4.000 millones de parametros con un ajuste fino ligero puede alcanzar precisión casi perfecta en una tarea acotada de razonamiento aritmético; por otro, el enfoque de generar código ejecutable en lugar de texto libre permite verificar automáticamente las respuestas y reduce el riesgo de alucinación numérica, algo crítico en aplicaciones educativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base MamayLM-Gemma-3-4B-IT-v1.0) |
| Parámetros totales | 4.000 millones en el modelo base; el adaptador LoRA tiene r=16, alpha=16, dropout 0, aplicado a atención y MLP |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó max length 1024) |
| Tipos de cuantización | QLoRA 4 bits para el entrenamiento; el adaptador se distribuye en safetensors (el modelo base admite cuantizaciones habituales de Gemma 3, no detalladas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre MamayLM-Gemma-3-4B-IT-v1.0, un transformer decoder-only de la familia Gemma 3 con 4.000 millones de parametros, ajustado por INSAIT-Institute para búlgaro y otros idiomas. El entrenamiento del LoRA se realizó con Unsloth QLoRA en 4 bits, con rango r=16, alpha=16, dropout 0, aplicado a las capas de atención y MLP del modelo de lenguaje, con la pérdida calculada únicamente sobre el turno del asistente. Se usaron 2 épocas, learning rate 2e-4 con decaimiento lineal y 10 pasos de warmup, batch efectivo de 16 (8 × acumulación de gradiente 2), longitud máxima de 1024 tokens, optimizador AdamW de 8 bits y semilla 3407, todo en una sola GPU T4 de Kaggle.

Los datos de entrenamiento combinan un pool de problemas reales (train.csv menos una partición fija de validación de 306 problemas estratificada por habilidad) y 4.340 conversaciones sintéticas generadas a partir de 29 habilidades × 150 problemas con un generador de plantillas propio, con respuestas exactas verificadas. Las soluciones fueron escritas por el profesor Qwen/Qwen3-4B en modo non-thinking, con 4 muestras a temperatura 0,7, y solo se conservaron aquellas cuyo código ejecutado producía la respuesta de referencia. En total, el conjunto de conversaciones quedó en 1.217 del pool y 4.340 sintéticas. La innovación técnica principal es el formato program-of-thought: el modelo no responde con el número, sino con un programa Python que asigna el resultado a `answer`, lo que permite ejecución y verificación determinista.

## Capacidades

- Generación de programas Python cortos que calculan la respuesta a problemas aritméticos verbales de quinto de primaria en ucraniano.
- Razonamiento matemático verificable: la respuesta final se obtiene ejecutando el código generado, no leyendo texto libre.
- Resolución de problemas verbales con múltiples pasos aritméticos (sumas, restas, multiplicaciones, divisiones, proporciones, fracciones y operaciones combinadas propias del currículo de quinto curso).
- Salida estructurada mediante la variable `answer`, lo que facilita el parseo automático y la integración en pipelines.
- Soporte de instrucciones zero-shot mediante el prompt `POT_INSTR` del repositorio `hw4.prompts`.
- Capacidad multilingüe limitada al ucraniano para esta tarea; no se documenta soporte de otros idiomas en el adaptador.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información proporcionada.

## Casos de uso

- Corrección automática de deberes de matemáticas: el adaptador recibe el enunciado en ucraniano y devuelve un programa ejecutable; un corrector ejecuta el código y compara el valor de `answer` con la solución del alumno, eliminando la necesidad de comparación difusa de texto.
- Generación de soluciones paso a paso para plataformas educativas: el programa generado puede mostrarse como explicación estructurada o ejecutarse para producir la respuesta canónica que se presenta al estudiante.
- Evaluación a gran escala de modelos pequeños en ucraniano: sirve como referencia de precisión (99,7 % en validación) para comparar otros adaptadores o modelos base en la misma tarea.
- Construcción de datasets sintéticos verificados: el pipeline de generación de problemas con plantillas y verificación por ejecución puede reutilizarse para crear nuevos conjuntos de entrenamiento en otras lenguas o niveles.
- Asistente de refuerzo en aulas con recursos limitados: al ejecutarse sobre una GPU T4 o incluso consumer, permite desplegar un servicio de resolución matemática en centros educativos con infraestructura modesta.
- Integración en pipelines de CI/CD para validación de contenido matemático: el modelo puede generar y ejecutar código para comprobar automáticamente la coherencia de enunciados y soluciones en repositorios de material didáctico.
- Investigación en program-of-thought: el adaptador es un caso de estudio reproducible (código en GitHub, hiperparámetros completos) para analizar cómo el ajuste fino ligero induce el formato de código en modelos de 4.000 millones de parametros.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Precisión en validación fija (306 problemas, zero-shot, greedy) | 99,7 % | Partición estratificada por habilidad del conjunto de la competición Kaggle *Ukrainian School Math with Small LLMs* |

No se han publicado resultados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4.000 millones de parametros en 4 bits ocupa aproximadamente 2,5-3 GB; en 8 bits, en torno a 4,5 GB; en fp16, unos 8-9 GB. El adaptador LoRA añade solo decenas de megabytes.
- GPU recomendadas: NVIDIA T4 (16 GB), RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100. El entrenamiento se realizó en una única T4, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 8 GB.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantización de 4 u 8 bits.
- Opciones de despliegue: vLLM, llama.cpp (requiere conversión del modelo base a GGUF y fusión del adaptador), Ollama, TGI, o directamente con transformers + PEFT cargando el adaptador sobre el modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al tratarse de un modelo de 4.000 millones de parametros con salidas cortas (programas de pocas líneas), la latencia esperada es baja en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-math-pot-lora (este) | 4.000 M (base) + LoRA r=16 | no disponible | Matemáticas de quinto de primaria en ucraniano, program-of-thought | no disponible | Hugging Face (adaptador PEFT) |
| INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0 | 4.000 M | no disponible | Modelo base instructivo multilingüe (búlgaro y otros) | no disponible | Hugging Face |
| Qwen/Qwen3-4B | 4.000 M | no disponible | Modelo generalista con modo thinking y non-thinking; usado como profesor para generar soluciones | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para problemas de matemáticas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio o idioma no está documentado y probablemente sea deficiente.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; es imprescindible contactar con el autor o consultar la licencia del modelo base antes de desplegarlo en producción.
- El modelo base MamayLM-Gemma-3-4B-IT-v1.0 tiene sus propias limitaciones y sesgos, que se heredan en el adaptador.
- El enfoque program-of-thought depende de la ejecución externa de código Python; en producción es necesario sandboxing para evitar ejecución de código malicioso o no deseado generado por el modelo.
- La precisión del 99,7 % se midió sobre una partición de validación fija de 306 problemas; no hay evaluación en un conjunto de test independiente ni en problemas fuera de la distribución de las plantillas sintéticas.
- El modelo puede generar código incorrecto o incompleto en problemas ambiguos, con unidades inconsistentes o con operaciones no cubiertas por las 29 habilidades del generador de plantillas.
- No se documenta soporte de tool calling, agentes ni contexto largo más allá de los 1024 tokens usados en entrenamiento.
- Riesgo de alucinación en la generación de código: aunque la verificación por ejecución mitiga el error numérico, el programa puede ejecutarse sin error y producir un valor incorrecto si el enunciado se interpreta mal.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/dananopri/mamaylm-4b-ukr-math-pot-lora
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio de código: https://github.com/darinopri/hw4-ai
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
