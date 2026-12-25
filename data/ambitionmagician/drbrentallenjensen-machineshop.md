# ambitionmagician/drbrentallenjensen-machineshop

## Resumen

drbrentallenjensen-machineshop es un ajuste fino (LoRA) del modelo Qwen2.5-1.5B-Instruct, publicado por el investigador independiente Dr. Brent Allen Jensen dentro de su linea «Deep Archives» y de la coleccion «Forgotten Crafts» (numero 5). Su especialidad es el conocimiento historico de taller mecanico: torno, cepillado, fresado, engranajes, correas, fabricacion de herramientas y metrologia, tal como se practicaba en el taller industrial entre 1887 y 1911.

El modelo se ha entrenado sobre tres libros de dominio publico verificados (Rose, 1887; Brookes, 1906; Kaup, 1911) que suman 1.010.103 palabras. El objetivo es recuperar y hacer accesible esa tradicion tecnica con respuestas directas y concisas: segun la model card, la longitud media de respuesta en su conjunto de examen paso de unos 653 caracteres en el modelo base a unos 108 tras el ajuste.

Es relevante porque ilustra un caso de especializacion vertical con recursos minimos (un modelo de 1,5B parametros, cuantizado en GGUF y ejecutable en local con Ollama) y porque documenta un protocolo de evaluacion sin fuga de datos: el 15% final de cada libro fuente se reservo antes del entrenamiento para construir un examen sellado de 50 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct; LoRA en proyecciones q/v, r=8, alpha=16) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, no se explicita en la ficha) |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,54B parametros. Sobre el se aplico un ajuste fino con LoRA limitado a las proyecciones q y v, con rango 8 y alpha 16. El entrenamiento se desarrollo en 364 actualizaciones (updates) sobre un corpus de 1.010.103 palabras extraido de tres libros de dominio publico verificados: *Modern Machine-Shop Practice* de Rose (1887), *20th Century Machine Shop Practice* de Brookes (1906) y *Machine Shop Practice* de Kaup (1911). No se indica si hubo tecnicas adicionales como RLHF o DPO; el procedimiento descrito es exclusivamente ajuste supervisado con LoRA.

Como innovacion metodologica destaca el diseno del examen: antes de iniciar el entrenamiento se aparto el 15% final de cada libro fuente, de modo que las 50 preguntas de evaluacion no aparecen en los datos de entrenamiento. La model card afirma que se verifico ausencia de fuga (leakage). No se emplean tecnicas como decodificacion especulativa ni atencion lineal; es un ajuste de dominio sobre la arquitectura estándar de Qwen2.5.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Respuesta a preguntas sobre practicas historicas de taller mecanico: torno, limadora, fresadora, engranajes, transmisiones por correa, ajustes, medicion y organizacion de un taller en activo.
- Terminologia historica y arcaica del oficio, aprendida de las fuentes originales.
- Respuestas cortas y directas (media de unos 108 caracteres en el examen frente a unos 653 del modelo base).
- Conocimiento de magnitudes y relaciones de velocidad, proporciones y pasos de roblonado en el contexto de la epoca.
- No se declaran capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento o etiquetas think.

## Casos de uso

- Consulta de referencia sobre practicas de taller del siglo XIX y principios del XX: permite resolver rapidamente dudas sobre como se sujetaba una placa circular o como se variaba una relacion de velocidad con la terminologia exacta de la epoca.
- Proyectos de recreacion historica y conservacion patrimonial: un restaurador de maquinaria antigua puede consultar procedimientos y proporciones de piezas documentadas en la literatura de 1887-1911.
- Base para un asistente de museo o exposicion industrial: responde preguntas del publico con el lenguaje de los propios mecanicos espanoles... (en este caso, ingleses), adecuado para paneles y audioguias.
- Investigacion academica en historia de la tecnologia: actua como interfaz interrogable sobre tres tratados de dominio publico, con respuestas trazables a la tradicion documental.
- Prototipado de chatbots de nicho en local: con 1,5B parametros se puede desplegar en hardware modesto como pieza de bajo coste para un dominio acotado.
- Ejemplo docente de especializacion con LoRA y evaluacion anti-leakage: sirve de caso practico para explicar ajuste fino, conjuntos sellados y diferencia de F1 entre modelo base y ajustado.
- Generacion de textos breves en estilo tecnico decimonónico: glosarios, notas de taller o descripciones de maquinaria con registro historico.

## Benchmarks y rendimiento

Datos del examen sellado de 50 preguntas (ultimo 15% de cada libro fuente, reservado antes del entrenamiento):

| Metrica | Modelo base | Modelo ajustado |
|---|---|---|
| F1 global | 0,165 | 0,340 |
| Categoria cantidades | 0,163 | 0,378 |
| Categoria procesos | 0,193 | 0,370 |
| Categoria nombres | 0,154 | 0,315 |
| Categoria terminos arcaicos | 0,121 | 0,209 |
| Comparacion cara a cara | — | 42 victorias en 50 (4 derrotas, 4 empates) |
| Longitud media de respuesta | aprox. 653 caracteres | aprox. 108 caracteres |

La mejora se observa en todas las categorias evaluadas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible de forma explicita; por tamano de pesos (1,54B parametros) y repo de 1,0 GB en GGUF, cabe en el rango de pocos GB segun cuantizacion.
- Cabe en GPU de consumo: si, al tratarse de un modelo 1,5B cuantizado en GGUF; no se detallan requisitos exactos por cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, es ejecutable en tarjetas de consumo y tambien en GPU de datacenter si se prefiere.
- Opciones de despliegue: Ollama (el autor indica `ollama run ambitionmagician/drbrentallenjensen-machineshop`), llama.cpp y cualquier runtime compatible con GGUF; tag endpoints_compatible en el Hub. No se mencionan vLLM, TGI ni motores de alto rendimiento para este repositorio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-machineshop | 1,54B | no disponible | GGUF | Apache-2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | no disponible en esta ficha (heredado) | safetensors/GGUF | Apache-2.0 | Hugging Face |
| drbrentallenjensen-woodwork (misma coleccion) | no disponible | no disponible | GGUF | Apache-2.0 | Hugging Face |
| drbrentallenjensen-metalwork (misma coleccion) | no disponible | no disponible | GGUF | Apache-2.0 | Hugging Face |

La comparacion directa relevante es frente a su modelo base: el ajuste mejora el F1 de 0,165 a 0,340 en su dominio y reduce la verborrea de las respuestas. Los hermanos de coleccion comparten base y procedimiento pero cubren otras disciplinas (carpinteria, metalisteria, costura, cuero). No hay datos publicados que comparen con otros modelos especializados de taller mecanico de terceros.

## Limitaciones y advertencias

- Riesgo de alucinacion: modelo de 1,5B parametros sobre un dominio documental estrecho; conviene verificar cualquier dato tecnico critico contra fuentes primarias.
- Seguridad historica: las fuentes son anteriores a las normas modernas de seguridad en taller (maquinaria sin proteccion, correas abiertas, ejes de transmision, ausencia de bloqueo, lubricantes y quimicos de epoca). La propia model card advierte que todo lo que repita sobre estos temas es registro historico y nunca recomendacion actual.
- Idioma: soporte solo en ingles; no se garantiza calidad en castellano.
- Cobertura limitada: solo tres libros, lo que acota tanto el vocabulario como los procedimientos conocidos.
- Contexto: no se especifica en la informacion disponible la ventana efectiva, por lo que no se puede asegurar un uso fiable en conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, siempre que se cumplan las condiciones de atribucion y aviso; no obstante, el contenido es dominio publico historico y no sustituye a documentacion tecnica actual.
- Caveat de produccion: el modelo no declara soporte de tool calling ni de agentes; para flujos automatizados habria que envolverlo externamente.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-machineshop
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Hermano de coleccion (carpinteria): drbrentallenjensen-woodwork en el Hub
- Hermano de coleccion (metalisteria): drbrentallenjensen-metalwork en el Hub
- Ejecucion local: `ollama run ambitionmagician/drbrentallenjensen-machineshop`
- Papers, blogs y repos adicionales: no disponibles en la informacion proporcionada.
