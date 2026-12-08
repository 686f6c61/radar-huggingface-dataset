# DuloVod/hw4-ucu-gemma-sft-b-uk-math-lora

## Resumen

Gemma-SFT-B es un adaptador LoRA entrenado sobre el modelo base `unsloth/gemma-3-4b-it` (Gemma 3 de 4.000 millones de parametros en su variante instruction-tuned) para resolver problemas de matematicas escolares ucranianas de quinto grado mediante la estrategia program-of-thought: el modelo no responde con el resultado directamente, sino que escribe un pequeno programa Python que, al ejecutarse, produce la variable `answer` con la prediccion final. Lo desarrolla el autor DuloVod en el contexto de la asignatura Homework 4 del curso de IA de la UCU (Universidad Catolica de Ucrania) para 2026, bajo el enunciado "Ukrainian School Math with Small LLMs".

El adaptador se entrena con 5.256 problemas supervisados generados por el profesor `Qwen/Qwen3-4B-Instruct-2507` y filtrados por rejection sampling (solo se conservan las soluciones cuyo programa ejecutado coincide con la respuesta de referencia), complementados con problemas sinteticos generados por plantillas que cubren 29 habilidades y garantizan concordancia nominal en ucraniano. El resultado reportado por el autor es una precision de validacion del 98,37% en un split estratificado fijo de 306 problemas, tanto en decodificacion greedy como con self-consistency de 9 votos.

Es relevante porque demuestra que un modelo pequeno (4B) con un adaptador LoRA de rango 16 (0,2 GB de pesos) puede alcanzar precision casi perfecta en un dominio matematico estrecho y bien delimitado cuando se combina program-of-thought con datos sinteticos de alta calidad y validacion por ejecucion. No obstante, se trata de un artefacto academico con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicos fuera del split interno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 3 (modelo base `unsloth/gemma-3-4b-it`) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Gemma 3 4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Gemma 3 4B) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Gemma 3) |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre todas las capas lineales del modelo de lenguaje del base `unsloth/gemma-3-4b-it`. El entrenamiento se realizo con Unsloth, learning rate 2e-4 con scheduler coseno, 2 epocas, batch de 16 y precision fp16 sobre una GPU Tesla T4, calculando la perdida unicamente sobre las respuestas (loss on responses only). El dataset de entrenamiento combina la parte de train de `train.csv` con problemas sinteticos generados por plantillas propias que cubren 29 habilidades, con respuestas exactas en `Fraction`/`Decimal` y concordancia nominal ucraniana; cualquier problema sintetico que coincidiera con un enunciado de validacion o test fue eliminado para evitar filtracion.

La innovacion principal es el uso de program-of-thought con distillation desde un profesor mayor (`Qwen3-4B-Instruct-2507`) y rejection sampling por ejecucion: solo se conservan las 5.256 soluciones cuyo programa Python, al ejecutarse, reproduce exactamente la respuesta de referencia. La inferencia esperada sigue el mismo esquema: se construye un prompt con reglas de sistema y el par `Тема: <skill_title>` / `Задача: <statement>`, el modelo devuelve un bloque `python` que se ejecuta y se lee la variable `answer`.

## Capacidades

- Razonamiento matematico de nivel escolar (quinto grado) en ucraniano mediante generacion de codigo Python ejecutable.
- Program-of-thought: produce programas cortos que calculan la respuesta en lugar de emitirla directamente.
- Cobertura de 29 habilidades matematicas definidas por el generador de plantillas del autor (aritmetica con fracciones y decimales, concordancia nominal en ucraniano, etc.).
- Generacion de codigo Python limitada al calculo de la respuesta (no es un modelo de codigo general).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla del propio PoT.
- Capacidad multilingue limitada al ucraniano para esta tarea; el base Gemma 3 4B es multilingue, pero el adaptador solo se ha entrenado en `uk`.
- No se documentan capacidades de vision, audio ni modo thinking, aunque el base Gemma 3 4B es multimodal (texto e imagen); el adaptador LoRA se aplica solo sobre capas del modelo de lenguaje segun la model card.

## Casos de uso

- Evaluacion academica de matematicas escolares en ucraniano: el modelo resuelve problemas de quinto grado generando un programa Python que se ejecuta y devuelve `answer`; es adecuado porque el 98,37% de precision reportada en el split interno del autor sugiere un comportamiento fiable dentro del dominio.
- Generacion de soluciones verificables automaticamente: al ser la respuesta el resultado de ejecutar codigo, cualquier pipeline puede validar la correccion con un sandbox de Python, lo que reduce el riesgo de alucinacion numerica frente a modelos que responden en texto libre.
- Tutor automatico con correccion paso a paso: el programa generado sirve como explicacion ejecutable del razonamiento, util para mostrar al alumno como se llega al resultado.
- Aumento de datos para entrenamiento: el adaptador puede generar pares (problema, programa) que, tras filtrarse por ejecucion, alimentan datasets de matematicas en ucraniano.
- Benchmark interno de modelos pequenos: sirve como referencia de hasta donde llega un 4B con LoRA y PoT en un dominio estrecho, util para comparar estrategias de distillation y rejection sampling.
- Despliegue en hardware modesto para demos educativas: al ser un adaptador de 0,2 GB sobre un base de 4B, puede servirse con vLLM, TGI o llama.cpp en una unica GPU consumer, lo que facilita prototipos en entornos docentes.
- Investigacion sobre sintesis de datos con plantillas: el componente sintetico con 29 habilidades y concordancia nominal es reutilizable para estudiar el impacto de la calidad de datos en modelos pequenos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Validacion interna (split estratificado fijo del 20% de `train.csv`, 306 problemas) | Precision, decodificacion greedy | 98,37% |
| Validacion interna (mismo split) | Precision, self-consistency con 9 votos | 98,37% |

No se han publicado resultados de benchmarks publicos (MMLU, GSM8K, HumanEval u otros) en la informacion disponible. Los unicos datos son los del split interno del autor, por lo que no son directamente comparables con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,2 GB; sumado al base Gemma 3 4B, se estima en torno a 8-9 GB en fp16 y 3-4 GB en cuantizacion de 4 bits (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o con 4-6 GB en 4 bits (RTX 3050, RTX 4060); A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas con 6-8 GB de VRAM segun cuantizacion.
- Opciones de despliegue: vLLM y TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requieren fusionar el adaptador con el base antes de convertir a GGUF; Unsloth para carga rapida del adaptador en investigacion.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta entrenamiento en Tesla T4 con fp16, sin mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-SFT-B (este adaptador) | 4B (base) + LoRA r=16 | No disponible | PoT + distillation + rejection sampling, ucraniano | Gemma | Hugging Face (0 descargas) |
| Gemma 3 4B IT (base) | 4B | No disponible en la informacion | Instruccion general, multilingue | Gemma | Hugging Face (oficial) |
| Qwen3-4B-Instruct-2507 (profesor) | 4B | No disponible en la informacion | Instruccion general, usado como teacher | Apache 2.0 (segun su model card) | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad. Cualquier comparacion de precision requeriria evaluar los tres modelos sobre el mismo split, lo que no se ha publicado.

## Limitaciones y advertencias

- Dominio muy estrecho: solo matematicas escolares de quinto grado en ucraniano; fuera de ese dominio el adaptador no aporta ninguna ventaja sobre el base.
- Precision reportada sobre un split interno del propio autor (306 problemas); no hay validacion externa ni benchmarks publicos, por lo que el 98,37% no es directamente extrapolable.
- Riesgo de alucinacion en el codigo generado: aunque el diseno PoT permite validar por ejecucion, un programa sintacticamente valido pero logicamente incorrecto puede producir una respuesta erronea sin senal de error.
- Dependencia de un sandbox de ejecucion Python: el uso en produccion exige aislar la ejecucion del codigo generado para evitar riesgos de seguridad.
- Limitacion idiomatica: entrenado solo en ucraniano; el rendimiento en otros idiomas no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribucion; conviene revisarlas antes de desplegar.
- Artefacto academico con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni mantenimiento posterior.
- No se documentan sesgos especificos, pero al entrenarse con datos sinteticos generados por plantillas y por un profesor, puede heredar sesgos de ambos.
- El adaptador se aplica solo sobre capas del modelo de lenguaje; las capacidades multimodales del base Gemma 3 4B no se han entrenado ni evaluado con este LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/DuloVod/hw4-ucu-gemma-sft-b-uk-math-lora
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
- Profesor usado para distillation: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
