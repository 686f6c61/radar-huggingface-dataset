# ADVEU/DictaLM-3.0-1.7B-Instruct-Q3_K_M-GGUF

## Resumen

DictaLM-3.0-1.7B-Instruct-Q3_K_M-GGUF es una cuantizacion en formato GGUF del modelo DictaLM 3.0 1.7B Instruct, desarrollado originalmente por Dicta (Israel Center for Text Analysis) y construido sobre la arquitectura Qwen3 de Alibaba Cloud. Esta variante concreta ha sido publicada por el usuario ADVEU y su proposito es ofrecer una version de 0,94 GB que quepa en la memoria disponible de una pestana de navegador en un telefono, donde la cuantizacion habitual Q4_K_M (1,11 GB) no cabe.

El modelo esta orientado a generacion de texto en hebreo e ingles, con 1.720.574.976 parametros en pesos completos y una cuantizacion Q3_K_M generada mediante `llama-quantize` a partir de un GGUF Q8_0, usando una matriz de importancia (imatrix) calculada sobre texto de Wikipedia en hebreo e ingles. La licencia es Apache 2.0, la misma del modelo original.

Su relevancia actual radica en que demuestra una via practica para ejecutar modelos de 1.7B en entornos muy restringidos de memoria (navegador movil) manteniendo un deterioro de perplejidad acotado y medido, lo que resulta util para despliegues en el borde (edge) y para evaluar el compromiso entre tamano y calidad en cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun la model card) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (este repo); el modelo base dispone de Q8_0 y Q4_K_M |
| Idiomas soportados | he (hebreo), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fichero `dictalm-3.0-1.7b-instruct-Q3_K_M.gguf`, 939.534.432 bytes |

## Arquitectura y entrenamiento

La model card indica que el modelo esta construido sobre Qwen3 de Alibaba Cloud, lo que implica una arquitectura transformer decoder-only. No se proporcionan detalles sobre el numero de capas, dimensiones de atencion, mecanismo de atencion (estandar o lineal) ni sobre el proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO). Tampoco se documenta si el modelo incorpora modo de razonamiento o etiquetas think.

La innovacion tecnica destacable de esta publicacion concreta es el proceso de cuantizacion: se parte de un GGUF Q8_0 del modelo y se aplica `llama-quantize` con el metodo Q3_K_M, guiado por una matriz de importancia (imatrix) calculada sobre texto de Wikipedia en hebreo e ingles. La model card reporta perplejidad en 12 fragmentos de 512 tokens de Wikipedia mantenida aparte: Q8_0 obtiene 6,62 en hebreo y 10,43 en ingles; Q4_K_M, 6,93 y 10,90; y Q3_K_M (este fichero), 7,47 y 11,34. El incremento de perplejidad respecto a Q8_0 es de aproximadamente 0,85 puntos en hebreo y 0,91 en ingles.

## Capacidades

- Generacion de texto en hebreo e ingles, con soporte de plantilla de chat ChatML (`<|im_start|>role ... <|im_end|>`), que no esta embebida en el GGUF y debe aplicarse externamente.
- Modelo de tipo Instruct, orientado a seguir instrucciones conversacionales.
- Ejecucion en llama.cpp y entornos compatibles con GGUF, incluido navegador movil segun el autor de la cuantizacion.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues limitadas a los dos idiomas declarados (he, en).

## Casos de uso

- Asistente conversacional en navegador movil: el fichero de 0,94 GB cabe en la memoria asignada a una pestana, permitiendo generar respuestas en hebreo e ingles sin servidor, aplicando la plantilla ChatML manualmente.
- Procesamiento de texto en hebreo en el borde: clasificacion, resumen o reescritura de documentos en hebreo en dispositivos con poca RAM, aprovechando que la imatrix se calculo sobre texto hebreo de Wikipedia.
- Prototipado rapido de aplicaciones de chat en local con llama.cpp u Ollama, sin necesidad de GPU, para validar prompts y plantillas antes de pasar a un modelo mayor.
- Traduccion y asistencia bilingue hebreo-ingles en entornos sin conectividad, como aplicaciones de escritorio o moviles con inferencia local.
- Educacion y demostraciones de inferencia en dispositivo: ejemplos didacticos de cuantizacion y ejecucion de LLM en navegador con un fichero de menos de 1 GB.
- Filtrado y preprocesado de corpus en hebreo dentro de pipelines ligeros, donde el coste de un modelo de 1.7B cuantizado es aceptable frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la perplejidad en Wikipedia mantenida aparte:

| Fichero | Tamano | Hebreo (perplejidad) | Ingles (perplejidad) |
|---|---|---|---|
| Q8_0 | 1,83 GB | 6,62 | 10,43 |
| Q4_K_M | 1,11 GB | 6,93 | 10,90 |
| Q3_K_M (este fichero) | 0,94 GB | 7,47 | 11,34 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB para los pesos en Q3_K_M (0,94 GB de fichero), mas la memoria del contexto y del runtime de llama.cpp; el autor indica que esta pensado para caber en la memoria de una pestana de navegador en un telefono.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU y en navegador movil.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de VRAM libres (por ejemplo, integradas o modelos de gama baja), aunque no se documentan pruebas concretas.
- Opciones de despliegue: llama.cpp, y por compatibilidad con GGUF, Ollama y otros runtimes compatibles; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DictaLM-3.0-1.7B-Instruct-Q3_K_M (este) | 1,72B | no disponible | Perplejidad 7,47 (he) / 11,34 (en) | Apache 2.0 | GGUF en Hugging Face |
| DictaLM-3.0-1.7B-Instruct Q4_K_M | 1,72B | no disponible | Perplejidad 6,93 (he) / 10,90 (en) | Apache 2.0 | GGUF, 1,11 GB |
| DictaLM-3.0-1.7B-Instruct Q8_0 | 1,72B | no disponible | Perplejidad 6,62 (he) / 10,43 (en) | Apache 2.0 | GGUF, 1,83 GB |
| dicta-il/DictaLM-3.0-1.7B-Instruct (base) | 1,72B | no disponible | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q3_K_M degrada la perplejidad respecto a Q8_0 (7,47 frente a 6,62 en hebreo; 11,34 frente a 10,43 en ingles), por lo que la calidad es inferior a la del modelo original.
- La plantilla de chat no esta embebida en el GGUF; es obligatorio aplicar ChatML manualmente o el modelo puede comportarse de forma incorrecta.
- Solo se declaran hebreo e ingles; no hay soporte documentado para castellano ni otros idiomas.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas; al ser un modelo de 1.7B, la fiabilidad factica y el razonamiento complejo son limitados.
- La licencia Apache 2.0 permite uso comercial, pero el credito del modelo corresponde a Dicta; esta publicacion solo cambia la cuantizacion.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con ventanas largas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria de la cuantizacion.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ADVEU/DictaLM-3.0-1.7B-Instruct-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/dicta-il/DictaLM-3.0-1.7B-Instruct
