# ambitionmagician/drbrentallenjensen-machineshop

## Resumen

drbrentallenjensen-machineshop es un modelo de lenguaje especializado publicado por el usuario ambitionmagician (atribuido a "Dr. Brent Allen Jensen — Radical Blueprinting Research") como parte de la línea "Deep Archives", concretamente la entrega "Forgotten Crafts #5". Se trata de un fine-tune LoRA sobre Qwen2.5-1.5B-Instruct, orientado exclusivamente a responder preguntas sobre prácticas históricas de taller mecánico (torno, cepillado, fresado, engranajes, correas, medición y herramienta) tal como se documentaban entre 1887 y 1911.

El modelo parte de la arquitectura transformer densa de Qwen2.5-1.5B-Instruct (1.543.714.304 parámetros) y se distribuye en formato GGUF, lo que permite ejecutarlo con llama.cpp u Ollama en hardware modesto. Su propuesta de valor no es la capacidad generalista, sino la adaptación estilística y terminológica a un corpus histórico concreto: según la model card, reduce la longitud media de respuesta de unos 653 a unos 108 caracteres y mejora el F1 en un examen sellado de 50 preguntas de 0,165 a 0,340.

Es relevante ahora como ejemplo de fine-tune de nicho sobre un modelo base pequeño y de licencia permisiva, útil para quien necesite un asistente de dominio muy acotado con requisitos de hardware mínimos, y como caso de estudio de evaluación sellada (holdout del 15% de cada libro fuente antes del entrenamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens, pero la model card no lo confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (el repo se distribuye como GGUF; no se detallan los niveles incluidos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf; compatible con endpoints) |

## Arquitectura y entrenamiento

El modelo es un fine-tune mediante LoRA (q/v, rango 8, alpha 16) sobre Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros con atencion causal estandar. El entrenamiento consistio en 364 actualizaciones sobre un corpus de 1.010.103 palabras extraidas de tres libros de taller mecanico verificados como de dominio publico: Rose, *Modern Machine-Shop Practice* (1887); Brookes, *20th Century Machine Shop Practice* (1906); y Kaup, *Machine Shop Practice* (1911). La model card indica que el entrenamiento se realizo en diciembre de 2026.

La innovacion metodologica destacable no esta en la arquitectura sino en el protocolo de evaluacion: antes de entrenar se reservo el ultimo 15% de cada libro fuente como conjunto de examen sellado (50 preguntas), de modo que ninguna respuesta del examen estuviera presente en los datos de entrenamiento. La model card afirma "zero leakage, verified". No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en ingles sobre temas de taller mecanico historico: torno, cepilladora, fresadora, engranajes, correas, medicion y fabricacion de herramientas.
- Respuesta a preguntas de procedimiento y de cantidades (por ejemplo, relaciones de velocidad, pasos de remache, sujecion de placas circulares).
- Uso de terminologia arcaica de la epoca (1887-1911), segun los resultados del examen por categoria.
- Estilo de respuesta conciso y directo (longitud media reducida de ~653 a ~108 caracteres frente al modelo base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repo.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Consulta de referencia para historiadores de la tecnica: el modelo responde en la terminologia original de los manuales de 1887-1911, lo que permite contrastar vocabulario y procedimientos de la epoca sin releer los textos completos.
- Asistente educativo para talleres de mecanizado historico o museos de patrimonio industrial: puede explicar como se sujetaba una pieza en un torno de la epoca o como se calculaba una relacion de transmision por correas, con la ventaja de que cabe en un portatil.
- Generacion de material divulgativo sobre oficios olvidados: dado su estilo conciso y su dominio del lexico arcaico, sirve para redactar fichas o guiones sobre practicas de taller antiguas, siempre con revision humana.
- Prototipado rapido de asistentes de nicho: al ser un GGUF de ~1 GB ejecutable con Ollama, permite validar en local un flujo de preguntas y respuestas de dominio antes de invertir en modelos mayores.
- Demostracion de evaluacion sellada en docencia o investigacion: el par base/fine-tune y el conjunto de examen retenido permiten reproducir un experimento controlado de especializacion con leakage cero.
- Base para un corrector terminologico: puede emplearse para normalizar o detectar terminos de taller historico en corpus digitalizados (OCR de manuales antiguos), como paso previo a una revision por expertos.
- Filtro de seguridad documental: util para etiquetar pasajes de manuales antiguos que describen practicas peligrosas (maquinaria sin proteccion, correas abiertas) y marcarlos como registro historico y no como consejo vigente.

## Benchmarks y rendimiento

Resultados del examen sellado de 50 preguntas publicado en la model card (F1):

| Metrica | Modelo base | Fine-tune |
|---|---|---|
| F1 global | 0,165 | 0,340 |
| Cantidades | 0,163 | 0,378 |
| Procesos | 0,193 | 0,370 |
| Nombres | 0,154 | 0,315 |
| Terminos arcaicos | 0,121 | 0,209 |

Comparacion cara a cara contra su propio modelo base: 42 victorias de 50, con 4 derrotas y 4 empates. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo GGUF ocupa 1,0 GB, por lo que la inferencia en cuantizaciones de 4-8 bits deberia situarse en el rango de 1-2 GB de VRAM, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia ser suficiente para un modelo de 1.500 millones de parametros en GGUF; no se especifican modelos concretos.
- Cabe en GPU consumer: si, previsiblemente en GTX 1650, RTX 3050, RTX 4060 y superiores; no confirmado por el autor.
- Opciones de despliegue: Ollama (comando documentado: `ollama run ambitionmagician/drbrentallenjensen-machineshop`), llama.cpp por ser formato GGUF, y endpoints compatibles segun la etiqueta del repo. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-machineshop | 1,54 B | No disponible | Taller mecanico historico (1887-1911) | Apache 2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | 32.768 tokens (segun modelo base) | Generalista, instrucciones | Apache 2.0 | Safetensors, GGUF |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | No disponible | No disponible | Carpinteria historica | No disponible | GGUF (presumible) |
| drbrentallenjensen-metalwork (Forgotten Crafts #2) | No disponible | No disponible | Metalisteria historica | No disponible | GGUF (presumible) |

La comparacion mas directa y con datos disponibles es contra su propio modelo base: el fine-tune mejora el F1 de 0,165 a 0,340 en el examen de dominio, a costa de perder generalidad y de limitarse al ingles. Los modelos hermanos de la linea Deep Archives comparten metodologia pero no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: esta entrenado solo con tres libros de taller mecanico; fuera de ese ambito su calidad degrada respecto al modelo base y no debe usarse como asistente general.
- Solo ingles: la etiqueta de idioma del repo es "en"; no hay evidencia de capacidad en castellano.
- Riesgo de alucinacion: como todo modelo de 1.500 millones de parametros, puede inventar cifras, nombres o procedimientos; el F1 de 0,340 en el examen sellado indica que acierta parcialmente, no de forma fiable.
- Contenido peligroso como registro historico: la model card advierte explicitamente de que los libros describen maquinaria sin proteccion, correas abiertas, ejes de transmision, ausencia de bloqueo y productos quimicos de la epoca. El modelo puede reproducir esas practicas; nunca deben tomarse como consejo actual.
- Sesgos historicos: el corpus refleja la perspectiva y el lenguaje de autores de 1887-1911, con los sesgos culturales y tecnicos de su epoca.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud ni idoneidad; la responsabilidad de validacion recae en el usuario.
- Contexto: la model card no documenta la ventana de contexto efectiva del fine-tune; no asumir la del modelo base sin verificacion.
- Atribucion y trazabilidad: el modelo se publica bajo el usuario ambitionmagician con autoria atribuida a una figura ("Dr. Brent Allen Jensen") cuya verificacion independiente no se ha realizado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-machineshop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelo hermano (Forgotten Crafts #1): https://huggingface.co/ambitionmagician/drbrentallenjensen-woodwork
- Modelo hermano (Forgotten Crafts #2): https://huggingface.co/ambitionmagician/drbrentallenjensen-metalwork
- Modelo hermano (Forgotten Crafts #3): https://huggingface.co/ambitionmagician/drbrentallenjensen-sewing
- Modelo hermano (Forgotten Crafts #4): https://huggingface.co/ambitionmagician/drbrentallenjensen-leather
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
