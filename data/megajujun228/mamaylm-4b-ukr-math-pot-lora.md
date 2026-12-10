# Megajujun228/MamayLM-4B-ukr-math-pot-lora

## Resumen

MamayLM-4B-ukr-math-pot-lora es un adaptador LoRA entrenado sobre el modelo base INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4 mil millones de parámetros derivado de la familia Gemma 3 de Google. El adaptador lo publica el usuario Megajujun228 en el contexto del curso UCU AI 2026 y de la competición de Kaggle "Ukrainian School Math with Small LLMs". Su propósito es muy concreto: resolver problemas de matemáticas de quinto de primaria redactados en ucraniano mediante la técnica de program-of-thought (PoT), es decir, generando un pequeño programa en Python cuyo resultado se ejecuta y se toma como respuesta final.

El modelo no es un modelo generalista ni un chat assistant al uso: es un adaptador especializado que transforma el comportamiento del modelo base para que, ante un enunciado matemático en ucraniano, produzca un bloque de código Python con comentarios en ucraniano y guarde el resultado en una variable `answer`. El entrenamiento se hizo con destilación desde Qwen/Qwen3-8B en modo no-thinking, generando programas verificados por ejecución contra la respuesta dorada, más un conjunto de problemas sintéticos generados por el propio profesor.

La relevancia es doble: por un lado, demuestra una receta reproducible de destilación con verificación por ejecución en un dominio muy acotado; por otro, muestra cómo un modelo pequeño (4B) puede alcanzar precisión prácticamente perfecta en una tarea de razonamiento matemático acotada cuando se le entrena para externalizar el razonamiento en código ejecutable. El adaptador tiene un tamaño de repositorio de 0,2 GB y licencia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 4B) con adaptador LoRA sobre proyecciones de atención y MLP |
| Parametros totales | 4B (modelo base); el adaptador LoRA es de rango 16 y tamaño de repositorio 0,2 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | no disponible; el entrenamiento se hizo en float16, aunque al ser un adaptador PEFT se puede fusionar y cuantizar con las herramientas estándar de llama.cpp, vLLM o bitsandbytes |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); existe una versión fusionada para vLLM en Megajujun228/MamayLM-4B-ukr-math-pot |

## Arquitectura y entrenamiento

El adaptador se aplica sobre MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4B parámetros de la familia Gemma 3 adaptado al ucraniano por INSAIT-Institute. El LoRA tiene rango 16, alpha 32, dropout 0, y se aplica a todas las proyecciones de atención y MLP del modelo de lenguaje. El entrenamiento se realizó con Unsloth en una única GPU T4 en float16, optimizador AdamW de 8 bits, learning rate 0,0002 con scheduler coseno y 5% de warmup, una época, batch efectivo de 16 y pérdida calculada únicamente sobre la respuesta del modelo. El entrenamiento duró 69 minutos y terminó con una pérdida de entrenamiento de 0,1267.

Los datos de entrenamiento combinan dos fuentes. La primera es destilación desde Qwen/Qwen3-8B en modo no-thinking: para cada problema del `train.csv` del curso (excepto el split fijo de validación de 306 problemas) el profesor generó programas PoT con 4 muestras a temperatura 0,7, con un reintento de 8 muestras para los no resueltos; solo se conservaron los programas cuya ejecución coincidía con la respuesta dorada, con un máximo de 2 programas distintos por problema, resolviéndose 1181 de 1220 problemas. La segunda son problemas sintéticos: se mostraron 4 problemas aleatorios de una misma habilidad al profesor y se le pidieron 10 nuevos problemas del mismo tipo (16 peticiones por habilidad); se eliminaron duplicados y coincidencias textuales con train/validación/test, y cada nuevo problema se resolvió 5 veces con PoT, conservándose solo si al menos 4 de 5 ejecuciones coincidían, resultando en 3153 problemas. En total, 3874 ejemplos de entrenamiento.

La innovación técnica principal es el uso de program-of-thought con verificación por ejecución: el modelo no produce la respuesta numérica directamente, sino un programa Python que se ejecuta y cuyo valor en la variable `answer` es la predicción. Esto externaliza el cálculo aritmético y reduce errores de cómputo típicos de los LLM pequeños. El prompt de inferencia exige comentarios en ucraniano antes de cada paso, uso de `Fraction` para fracciones ordinarias, decimales con punto, y reglas de redondeo escolar (mitades hacia arriba) mediante `round(x, -1)`, `round(x, -2)` o `round(x, -3)`.

## Capacidades

- Generación de programas Python a partir de enunciados matemáticos de quinto de primaria en ucraniano, con comentarios explicativos en ucraniano.
- Razonamiento aritmético mediante ejecución de código (program-of-thought), incluyendo fracciones con `Fraction` y decimales.
- Aplicación de reglas de redondeo escolar (redondeo a decenas, centenas y millares con mitades hacia arriba).
- Resolución de problemas de varias habilidades matemáticas escolares (el conjunto sintético se organiza por habilidades).
- Generación de texto conversacional en ucraniano (heredado del modelo base IT).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información proporcionada.
- Capacidad multilingüe limitada al ucraniano según la etiqueta de idioma del modelo.

## Casos de uso

- Corrección automática de problemas matemáticos escolares en ucraniano: el modelo genera un programa, se ejecuta en un entorno controlado con `Fraction` disponible y se compara el valor de `answer` con la solución esperada, permitiendo evaluar ejercicios de forma automática y explicable.
- Tutor educativo que muestra el razonamiento paso a paso: los comentarios en ucraniano dentro del código sirven como explicación didáctica del procedimiento, útil en plataformas de aprendizaje para alumnos de primaria.
- Generación de datasets sintéticos de problemas matemáticos: la receta de generación y verificación por ejecución (5 muestras, consenso 4/5) se puede reutilizar para crear nuevos bancos de ejercicios con respuesta verificada.
- Evaluación comparativa de modelos pequeños en ucraniano: sirve como baseline especializado para medir la brecha entre modelos generalistas y adaptadores afinados en tareas de matemáticas escolares.
- Integración en pipelines de Kaggle o investigación educativa: el adaptador fusionado para vLLM permite desplegar inferencia por lotes sobre el split de test de la competición.
- Prototipado de asistentes de resolución de problemas con cálculo verificable: al ejecutar el código generado en un sandbox, se obtiene una respuesta numérica auditable, lo que reduce el riesgo de alucinación aritmética en producción.
- Enseñanza de técnicas de destilación y LoRA: el repositorio documenta hiperparámetros, tiempos y composición de datos, por lo que es un caso de estudio reproducible para cursos de IA.

## Benchmarks y rendimiento

Resultados sobre el split fijo de validación de `train.csv` (306 problemas), según la model card:

| Modelo | Método | Accuracy |
|---|---|---|
| ft_A_distill | PoT n=4 | 100,0% |
| ft_B_distill_synth | PoT n=4 | 100,0% |
| ft_B_distill_synth | PoT n=1 | 99,7% |
| ft_A_distill | PoT n=1 | 99,4% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores corresponden únicamente al conjunto de validación del curso y deben interpretarse con cautela por el posible solapamiento de dominio con los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en float16 ocupa aproximadamente 0,2 GB; el modelo base de 4B en float16 requiere unos 8 GB, en int8 unos 4-5 GB y en int4 unos 2,5-3 GB.
- GPU recomendadas: T4 (usada en entrenamiento), RTX 3090, RTX 4090, A100, H100. Cabe en GPUs de consumo con al menos 8 GB de VRAM en float16 y en GPUs de 4-6 GB con cuantización int4.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: vLLM (recomendado por el autor mediante los pesos fusionados Megajujun228/MamayLM-4B-ukr-math-pot), llama.cpp/Ollama tras conversión a GGUF, TGI, y PEFT + transformers para cargar el adaptador directamente.
- Latencia y throughput: no disponible en la información proporcionada; el entrenamiento en una T4 duró 69 minutos para 3874 ejemplos y una época.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM-4B-ukr-math-pot-lora | 4B + LoRA r=16 | no disponible | Matemáticas escolares en ucraniano con PoT | gemma | Hugging Face |
| MamayLM-Gemma-3-4B-IT-v1.0 (base) | 4B | no disponible | Chat general en ucraniano | gemma | Hugging Face |
| Qwen/Qwen3-8B (profesor) | 8B | no disponible | Razonamiento general y matemáticas | no disponible en la información | Hugging Face |

La comparación con alternativas de la misma categoría (adaptadores LoRA para matemáticas escolares en ucraniano) no está disponible en la información proporcionada. El modelo base y el profesor son los únicos referentes documentados en la model card.

## Limitaciones y advertencias

- El adaptador está especializado exclusivamente en problemas de matemáticas de quinto de primaria en ucraniano; fuera de ese dominio su comportamiento no está caracterizado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: aunque el PoT con ejecución reduce errores aritméticos, el modelo puede generar programas que fallen, usen APIs no permitidas o produzcan resultados incorrectos si el enunciado es ambiguo o está fuera de distribución.
- La precisión del 100% en validación puede estar inflada por solapamiento de dominio con los datos de entrenamiento (destilación y problemas sintéticos derivados del mismo `train.csv`); no debe extrapolarse a test real sin validación independiente.
- Requiere un entorno de ejecución de código seguro (sandbox) con `Fraction` disponible y una implementación de `round` con redondeo escolar de mitades hacia arriba; ejecutar código generado por el modelo sin aislamiento es un riesgo de seguridad.
- Licencia Gemma: el uso comercial está sujeto a los términos de la Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; conviene revisarlos antes de desplegar en producción.
- Idiomas: solo ucraniano según la etiqueta del modelo; no se garantiza un rendimiento correcto en ruso, inglés u otros idiomas.
- El modelo está pensado para investigación educativa y competición; no se han documentado evaluaciones de sesgo, robustez ni seguridad.
- La longitud de contexto no está documentada en la información proporcionada y depende del modelo base Gemma 3 4B.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Megajujun228/MamayLM-4B-ukr-math-pot-lora
- Pesos fusionados para vLLM: https://huggingface.co/Megajujun228/MamayLM-4B-ukr-math-pot
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Modelo profesor (destilación): https://huggingface.co/Qwen/Qwen3-8B
- Repositorio del curso con el código de ejecución: no disponible como enlace directo en la información proporcionada
- Competición de Kaggle "Ukrainian School Math with Small LLMs": no disponible como enlace directo en la información proporcionada
- Curso UCU AI 2026: no disponible como enlace directo en la información proporcionada
