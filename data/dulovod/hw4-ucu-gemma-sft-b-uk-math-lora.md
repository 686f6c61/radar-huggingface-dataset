# DuloVod/hw4-ucu-gemma-sft-b-uk-math-lora

## Resumen

Gemma-SFT-B es un adaptador LoRA entrenado sobre el modelo base `unsloth/gemma-3-4b-it` (familia Gemma 3 de Google, 4 mil millones de parámetros) para resolver problemas de matemáticas escolares en ucraniano de quinto grado mediante la estrategia de program-of-thought. En lugar de responder directamente con un número, el modelo genera un breve programa Python que se ejecuta y cuya variable `answer` constituye la predicción final. El adaptador lo publica el usuario DuloVod como entrega de la tarea 4 del curso de IA de la Universidad Católica de Ucrania (UCU) 2026, centrado en matemáticas escolares ucranianas con modelos pequeños.

El modelo resuelve un problema concreto: la fiabilidad del razonamiento aritmético en modelos pequeños cuando se enfrentan a enunciados en un idioma de recursos limitados como el ucraniano. Al delegar el cálculo a un intérprete de Python, el modelo evita errores de cómputo típicos de los LLM pequeños y se apoya en la sintaxis y la semántica del lenguaje de programación, más robustas que el cálculo mental. El adaptador ocupa 0,4 GB y se distribuye en formato PEFT/safetensors.

La relevancia es doble: por un lado, demuestra que un modelo de 4B parámetros con un ajuste fino ligero (LoRA r=16) puede alcanzar precisión perfecta en un subconjunto de validación de 306 problemas; por otro, ilustra una receta reproducible de destilación con rejection sampling a partir de un profesor mayor (Qwen3-4B-Instruct-2507) y de datos sintéticos generados por plantillas. El contexto y otras especificaciones del modelo base no se detallan en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA |
| Parámetros totales | 4B (modelo base); adaptador LoRA de tamaño no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base puede cuantizarse, pero no se especifica) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (PEFT/LoRA); el base en el repositorio de Unsloth |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gemma-3-4b-it`, un transformer decoder-only de la familia Gemma 3 con 4B parámetros. El ajuste fino emplea LoRA con r=16 y alpha=16 sobre todas las capas lineales del modelo de lenguaje, optimizador con learning rate 2e-4 y scheduler coseno, 2 épocas, batch de 16 y precisión fp16 sobre una GPU Tesla T4. La pérdida se calcula únicamente sobre las respuestas (loss on responses only), lo que concentra el aprendizaje en la generación del programa Python y no en el enunciado.

Los datos de entrenamiento son 6485 problemas con soluciones Python escritas por el profesor `Qwen/Qwen3-4B-Instruct-2507` y filtradas por rejection sampling: solo se conservan aquellas cuya ejecución produce exactamente la respuesta de referencia. A ello se suman problemas sintéticos generados por una plantilla propia que cubre 29 habilidades, con respuestas exactas en `Fraction`/`Decimal` y concordancia nominal en ucraniano; se eliminaron los problemas que coincidían con enunciados de validación o test. La innovación técnica principal es el uso de program-of-thought con ejecución determinista del código como mecanismo de verificación, combinado con destilación desde un profesor y datos sintéticos controlados.

## Capacidades

- Generación de programas Python breves a partir de enunciados matemáticos en ucraniano (estrategia program-of-thought).
- Resolución de problemas de matemáticas escolares de quinto grado: aritmética, fracciones, decimales y problemas de enunciado.
- Ejecución verificable: la predicción es el valor de la variable `answer` tras ejecutar el bloque de código.
- Autoconsistencia: el modelo card reporta precisión del 100% con voto mayoritario de 9 muestras (self-consistency).
- Manejo de concordancia nominal en ucraniano en los datos sintéticos de entrenamiento.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito más allá del program-of-thought.
- Capacidad multilingüe limitada al ucraniano según la metadata del modelo.

## Casos de uso

- Corrección automática de deberes de matemáticas: el modelo recibe el enunciado en ucraniano y devuelve un programa cuya ejecución produce la respuesta exacta, lo que permite verificar el resultado de forma determinista antes de mostrarlo al alumno.
- Generación de ejercicios con solución verificable: integrado en un generador de problemas, el modelo produce tanto el enunciado como el programa que lo resuelve, facilitando la creación de bancos de ejercicios con respuesta comprobada por ejecución.
- Tutoría escolar en ucraniano: el modelo puede explicar el procedimiento a través del código generado, adecuado para un asistente educativo de primaria con contexto acotado y problemas de un solo paso.
- Evaluación de modelos pequeños en tareas STEM: sirve como referencia reproducible para medir la eficacia de LoRA y program-of-thought en modelos de 4B parámetros sobre un idioma de recursos limitados.
- Pipeline de destilación y filtrado: la receta (profesor Qwen3-4B, rejection sampling, datos sintéticos por plantillas) es reutilizable para construir adaptadores en otras lenguas o dominios con presupuesto de cómputo reducido.
- Despliegue en hardware modesto: al ser un adaptador LoRA sobre un base de 4B, puede servirse en una GPU de consumo o en CPU con cuantización del base, adecuado para prototipos y entornos educativos.

## Benchmarks y rendimiento

| Conjunto | Método | Precisión |
|---|---|---|
| Validación (20% estratificado de train.csv, 306 problemas) | Greedy | 100,00% |
| Validación (20% estratificado de train.csv, 306 problemas) | Self-consistency (9 votos) | 100,00% |

No se han publicado resultados en benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible. Los datos anteriores corresponden únicamente al split de validación interno del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, un modelo base de 4B en fp16 requiere aproximadamente 8 GB, y en cuantización de 4 bits alrededor de 3-4 GB, aunque el autor no lo especifica.
- GPU recomendadas: el entrenamiento se realizó en una Tesla T4 (16 GB), lo que sugiere que la inferencia cabe en GPUs de gama media; no se detallan otras GPU.
- GPU de consumo: probablemente cabe en RTX 3060/4060 y superiores con cuantización del base, pero no está confirmado por el autor.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base `unsloth/gemma-3-4b-it` con la librería `peft`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SFT-B (este) | 4B (base) + LoRA | no disponible | Program-of-thought en ucraniano | gemma | Hugging Face (39 descargas) |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | no disponible | Instrucción general, usado como profesor | no disponible en la ficha | Hugging Face |
| Gemma 3 4B IT (base) | 4B | no disponible | Instrucción general multilingüe | gemma | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El adaptador está entrenado exclusivamente para matemáticas escolares de quinto grado en ucraniano; su rendimiento fuera de ese dominio o idioma no está evaluado.
- La precisión del 100% se mide sobre un split de validación interno de 306 problemas; no hay evaluación en un test externo ni en benchmarks públicos, por lo que puede existir sobreajuste al formato de entrenamiento.
- El modelo depende de la ejecución de código Python generado; en producción es imprescindible sandboxear el intérprete para evitar ejecución de código malicioso o no deseado.
- Riesgo de alucinación en la generación del programa: si el código no se ejecuta o produce un error, la predicción falla; el autor no documenta tasas de error de ejecución.
- Sesgos conocidos: no documentados; al entrenarse con datos sintéticos y destilados, puede heredar sesgos del profesor Qwen3-4B y de las plantillas.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; conviene revisarlas antes de un despliegue en producción.
- El repositorio tiene 39 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad; tratar como prototipo de investigación, no como modelo listo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/DuloVod/hw4-ucu-gemma-sft-b-uk-math-lora
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Profesor de destilación: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
