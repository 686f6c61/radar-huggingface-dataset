# mawbbot/mawbt-qwen05b-squad

## Resumen

mawbt-qwen05b-squad es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-0.5B para responder preguntas breves al estilo SQuAD. Lo desarrolla el autor mawbbot (proyecto Mawb Swarm) y se publica como adaptador PEFT independiente, no como modelo completo: hay que cargarlo encima del checkpoint original de Qwen2.5-0.5B. El objetivo declarado no es alcanzar un estado del arte, sino demostrar un pipeline reproducible y gratuito de extremo a extremo (datos, LoRA, evaluacion y publicacion) ejecutado en una unica GPU local de 5 GB.

La relevancia de esta ficha es acotada: se trata de un experimento de bajo coste con un modelo de 0,5 mil millones de parametros, un unico epoch y 2.000 filas de entrenamiento. El adaptador modifica aproximadamente el 0,2 % de los pesos del modelo base (1.081.344 parametros entrenables) y mejora de forma clara la perplejidad en el conjunto de validacion, aunque el rendimiento absoluto en exact match sigue siendo bajo (3 de 32 aciertos). Resulta util como referencia para quienes quieran montar un flujo similar en hardware modesto, no como solucion de calidad para produccion.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B y su ventana de contexto, aunque la model card no detalla estos datos para el adaptador. La licencia no esta declarada en la informacion disponible, lo que condiciona cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-0.5B |
| Parametros totales | 1.081.344 parametros entrenables en el adaptador (~0,2 % del modelo base); total del modelo base no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B) |
| Tipos de cuantizacion | no disponible (el adaptador se entrena y publica en fp16; el base admite las cuantizaciones habituales de Qwen2.5, no documentadas en la model card) |
| Idiomas soportados | no disponibles (no declarados; el dataset SQuAD es en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango r=8 y alpha=16 sobre las proyecciones q, k, v y o del modelo base Qwen2.5-0.5B. El entrenamiento uso 2.000 filas del split de entrenamiento de rajpurkar/squad, un unico epoch, tamano de lote 4, longitud de secuencia 160, learning rate 2e-4 y optimizador AdamW. El formato de chat es un turno de usuario con el texto "Answer the question briefly." seguido de la pregunta, y una respuesta breve del asistente; la perdida se calcula solo sobre los tokens de respuesta, enmascarando el prompt con -100.

El entrenamiento se ejecuto en una Quadro P2200 de 5 GB (Pascal sm_61) con fp16, sin servicios en la nube, con un pico de memoria de 2,24 GB y un tiempo total de 713 segundos (unos 12 minutos). El stack fue Python 3.11.16, torch 2.7.1+cu118, transformers 5.26.0, peft 0.22.0 y datasets 5.2. La evaluacion se hizo sobre 256 filas reservadas para perplejidad y 32 filas para exact match con decodificacion greedy y un maximo de 32 tokens nuevos. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto y respuesta a preguntas breves de tipo extractivo (SQuAD), en formato de un solo turno.
- Respuesta concisa: el entrenamiento fuerza respuestas cortas (maximo 32 tokens nuevos en la evaluacion).
- Seguimiento de una plantilla de chat concreta: turno de usuario con la instruccion "Answer the question briefly." seguido de la pregunta.
- Capacidades heredadas del modelo base Qwen2.5-0.5B (generacion general, codigo basico, matematicas simples), aunque el adaptador no las refuerza y puede degradarlas ligeramente al especializarse.
- Soporte de tool calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de respuestas en un corpus de preguntas-respuestas de dominio acotado: el adaptador responde de forma breve a preguntas factuales, adecuado para prototipos de QA extractivo donde la latencia y el coste importan mas que la precision absoluta.
- Prueba de concepto de pipelines de fine-tuning en hardware de gama baja: sirve como plantilla reproducible (datos, LoRA, evaluacion, publicacion) para equipos con una unica GPU de 5 GB.
- Generacion de respuestas cortas en asistentes embebidos o de borde: el modelo base de 0,5 mil millones de parametros y el adaptador de 1,08 millones de parametros permiten despliegue en entornos con memoria muy limitada.
- Evaluacion comparativa de tecnicas de PEFT: util como caso de referencia para medir el efecto de un LoRA pequeno (r=8) sobre la perplejidad y el exact match de un modelo pequeno.
- Filtrado y anotacion semiautomatica de conjuntos de datos de QA: puede generar respuestas candidatas breves que luego se revisan manualmente.
- Docencia y experimentacion: ejemplo didactico de entrenamiento LoRA completo con metricas reales y script reproducible.
- Base para futuros fine-tunes: punto de partida para quien quiera continuar el entrenamiento con mas datos o mas epochs sobre el mismo adaptador.

## Benchmarks y rendimiento

Datos extraidos de train_metrics.json segun la model card:

| Metrica | Base (sin adaptador) | Con adaptador |
|---|---|---|
| Perplejidad de completado (slice de 64 filas) | 54,25 | 12,06 |
| Perplejidad (256 filas reservadas completas) | no disponible | 16,37 |
| Exact match, 32 filas reservadas (greedy, <=32 tokens nuevos) | 0/32 | 3/32 |
| Perdida de entrenamiento (primer -> ultimo paso) | no disponible | 4,23 -> 1,96 |
| Memoria GPU pico | no disponible | 2,24 GB |
| Tiempo total (entrenamiento + evaluacion) | no disponible | 713 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso 2,24 GB de pico en fp16; la inferencia del modelo base de 0,5 mil millones de parametros mas el adaptador cabe holgadamente en menos de 2 GB en fp16 y en torno a 1 GB o menos con cuantizacion de 4 bits (estimacion, no documentada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una Quadro P2200 de 5 GB. Tambien funciona en RTX 3060, RTX 4060, RTX 4090, A100 o H100, aunque estas ultimas estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna con 4 GB o mas.
- Opciones de despliegue: transformers con peft (metodo documentado en la model card); llama.cpp, Ollama o vLLM requeririan fusionar el adaptador con el modelo base, lo que no esta documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-squad | 1,08 M entrenables (base 0,5 B) | no disponible | LoRA sobre Qwen2.5-0.5B para QA breve | no disponible | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5 B | no disponible en esta ficha | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Otros fine-tunes de Qwen2.5-0.5B para QA | variable | variable | LoRA o full fine-tune | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la unica comparacion documentada es contra el modelo base sin adaptador (ver seccion de benchmarks).

## Limitaciones y advertencias

- Rendimiento absoluto bajo: solo 3 de 32 aciertos en exact match sobre el conjunto reservado; no es adecuado para produccion sin validacion adicional.
- Entrenamiento muy limitado: un epoch, 2.000 filas y secuencia de 160 tokens; el adaptador puede sobreajustarse al formato exacto de SQuAD y fallar fuera de ese dominio.
- Dependencia estricta del formato de prompt: la instruccion "Answer the question briefly." y el formato de chat son parte del entrenamiento; otros formatos pueden degradar la calidad.
- Idioma: el dataset es en ingles; el comportamiento en castellano no esta documentado ni validado.
- Licencia no declarada: no hay garantia de uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede inventar respuestas plausibles, especialmente con preguntas fuera del dominio de SQuAD.
- Sesgos: no documentados por el autor; el modelo base Qwen2.5 puede arrastrar sesgos de sus datos de preentrenamiento.
- Contexto: la ventana de contexto del adaptador no esta documentada; se asume la del modelo base, pero no se verifica.
- Repositorio de 0,0 GB segun Hugging Face: conviene verificar que los pesos del adaptador esten efectivamente subidos antes de depender de ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-squad
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Repositorio MawbT (script work/lora/train_full.py): no disponible como enlace directo en la informacion proporcionada
- Paper de LoRA: no disponible en la informacion proporcionada
- Blog o demo: no disponibles en la informacion proporcionada
