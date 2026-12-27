# Esha2006/urdu-qwen2.5-0.5b-instruct

## Resumen

Urdu-Qwen 0.5B es un modelo de lenguaje conversacional bilingue (urdu e ingles) derivado de Qwen/Qwen2.5-0.5B, desarrollado por un equipo de tres estudiantes (Esha Shabbir, Abeera Amir y Uswa Khan) como proyecto de la asignatura CS 417 Large Language Models en el NUST SEECS. El objetivo es adaptar un modelo base de 494 millones de parametros, originalmente debil en urdu, a traves de preentrenamiento continuado y ajuste supervisado (SFT) sobre datos curateados en urdu e ingles.

El modelo resuelve el problema de la escasa representacion del urdu en modelos pequenos: segun la evaluacion del autor, reduce la perplejidad en urdu de 14,86 a 4,48 y eleva la tasa de respuestas en urdu ante consultas en urdu del 52 % al 97 %, a costa de un aumento de la perplejidad en ingles de 15,88 a 25,25. Sigue el formato de chat ChatML, usa el tokenizador original de Qwen2.5 (sin vocabularity extendida, probada y descartada como ablation) y se publica bajo licencia Apache 2.0 en safetensors.

Es relevante por su enfoque reproducible de adaptacion low-resource (continual pretraining con replay en ingles mas SFT con pocos datos) y por mostrar que un modelo de 0,5B puede ganar utilidad conversacional en urdu con ~100M tokens de preentrenamiento adicional y 54,7k conversaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, derivado de Qwen2.5-0.5B) |
| Parametros totales | 494.032.768 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia usada en entrenamiento); contexto nativo de Qwen2.5 no especificado |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; apto para cuantizacion GGUF/INT8 en herramientas estandar, no documentado por el autor) |
| Idiomas soportados | Urdu (ur) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-0.5B: un transformer denso decoder-only con atencion causal estandar y tokenizador Qwen original. El entrenamiento se dividio en dos fases documentadas:

1. **Preentrenamiento continuado:** 100M tokens en total, el 75 % en urdu procedente de un corpus propio de 1,10 GB (Wikipedia, FineWeb-2, CC-100, UFAL, Hum Sub, Wikisource) y el 25 % de replay en ingles desde FineWeb-Edu. Fine-tuning completo con pico de learning rate de 1e-4, re-warmup y decaimiento coseno, longitud de secuencia 1.024 y batch global de 32k tokens.
2. **SFT:** 54,7k conversaciones en formato ChatML (36k en urdu y 18k en ingles) provenientes de urdu-instruct, XL-Sum, Aya, alpaca-cleaned y Dolly. Se calculo la perdida solo sobre los tokens del asistente, con 2 epochs y pico de learning rate de 2e-5.

No se documenta uso de RLHF ni DPO. El tokenizador se mantuvo igual al de Qwen2.5: el equipo probo un vocabulario extendido en urdu como ablation y lo descarto.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con etiquetas think opcionales segun la plantilla del tokenizador (el autor no documenta un modo de razonamiento activo).
- Comprension y respuesta en urdu e ingles, con un 97 % de respuestas en urdu ante peticiones en urdu (frente al 52 % del base instruct).
- Traduccion basica ingles-urdu y urdu-ingles (chrF de 20,1 y 22,0 respectivamente en la evaluacion del autor).
- Resumen de textos (corpus de entrenamiento SFT incluye XL-Sum).
- Seguimiento de instrucciones en un turno mediante system prompt (ejemplo documentado de asistente bilingue).
- No se documenta soporte de tool calling, function calling, modo agente, visibilidad (vision) ni audio.

## Casos de uso

- Asistente conversacional bilingue para usuarios de urdu: el modelo responde en urdu cuando se le pregunta en urdu, con un 97 % de cumplimiento del idioma segun la evaluacion del autor, adecuado para chatbots sencillos de atencion en portales de organizaciones que atienden poblacion urduparlante.
- Resumen de articulos en urdu: entrenado con XL-Sum, puede generar sumarios breves de noticias o documentos en urdu; util en pipelines de curaduria editorial a pequena escala, siempre con revision humana por el riesgo de alucinacion.
- Traduccion asistida en entornos con recursos limitados: su ventaja frente al base instruct en urdu lo hace adecuado como primer borrador de traduccion ingles-urdu o urdu-ingles antes de edicion humana.
- Generacion de datos sinteticos en urdu: el modelo puede producir pares pregunta-respuesta en urdu que se usen para aumentar datasets de entrenamiento en proyectos low-resource.
- Educacion y tutoria basica en urdu: explicaciones de conceptos generales en nivel introductorio, por ejemplo para asignaturas escolares, aceptando que no es fiable en datos facticos precisos.
- Prototipado en entornos sin GPU dedicada: con 494M parametros cabe en CPU o GPU de consumo, lo que permite demos y pruebas de concepto de aplicaciones en urdu sin infraestructura de pago.
- Avaluacion de tecnicas de adaptacion low-resource: sirve como caso de estudio reproducible (continual pretraining + replay + SFT) para investigacion en modelos pequenos para idiomas con pocos datos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Qwen2.5-0.5B-Instruct | Este modelo |
|---|---:|---:|
| Perplejidad en urdu | 14,86 | 4,48 |
| Perplejidad en ingles | 15,88 | 25,25 |
| Respuestas en urdu a consultas en urdu | 52 % | 97 % |
| chrF ingles a urdu | 13,7 | 20,1 |
| chrF urdu a ingles | 28,7 | 22,0 |
| Comparacion por pares (150 casos, juez Claude Opus 5.6, orden intercambiado) | Pierde 29 % | Gana 67 % |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1 GB en FP16/BF16 (494M parametros), ~0,5 GB en INT8 y ~0,25-0,35 GB en cuantizacion de 4 bits, segun implementacion.
- GPU recomendadas: cualquier GPU consumer con >= 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090 sobrada); tambien A100, H100 o L4 para despliegue en produccion aunque no son necesarias.
- Cabe holgadamente en GPU de consumo y en CPU (por ejemplo, con llama.cpp u Ollama).
- Opciones de despliegue: transformers (ejemplo documentado en la model card), vLLM, TGI, llama.cpp y Ollama, previa conversion a GGUF si se requiere cuantizacion.
- Latencia y throughput estimados: no disponible (el autor no publica mediciones; con 494M parametros se esperan decenas de tokens por segundo en GPU consumer, pero sin dato verificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en urdu segun el autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uno-Qwen 0.5B (este) | 494M | 1.024 obligatorios en entrenamiento (nativo mayor, no documentado) | PPL 4,48; 97 % respuestas en urdu; gana 67 % en juicio por pares | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494M | 32.768 (documentado en Qwen2.5) | PPL 14,86; 52 % respuestas en urdu; pierde 29 % en juicio por pares | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32.768 | No evaluado en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con otros ajustes de urdu de la misma familia; no disponible.

## Limitaciones y advertencias

- A 0,5B parametros el modelo escribe urdu fluido pero con frecuencia afirma hechos incorrectos; no debe usarse en escenarios donde la exactitud factica sea critica.
- Mistranslates de entidades nombradas y numeros, tanto en traduccion como en generacion.
- Puede inventar detalles ausentes en un texto que resume (alucinacion en resumen documentada por el autor).
- La calidad en ingles disminuye significativamente (PPL 15,88 a 25,25 respecto al base instruct); para tareas en ingles el modelo oficial es preferible.
- El entrenamiento uso longitud de secuencia de 1.024; el comportamiento mas alla de esa ventana no esta documentado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones de Qwen2.5-0.5B; verificar la licencia del base (Apache 2.0) si se redistribuye.
- No se documenta soporte de tool calling, agentes ni generacion estructurada JSON fiable.
- Proyecto academico con 0 descargas y 0 likes en el momento de la ficha; sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Esha2006/urdu-qwen2.5-0.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Qwen2.5-0.5B-Instruct (comparacion): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
