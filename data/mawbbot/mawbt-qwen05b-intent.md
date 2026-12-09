# mawbbot/mawbt-qwen05b-intent

## Resumen

mawbt-qwen05b-intent es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-0.5B, desarrollado por mawbbot dentro de la denominada "MawbSwarm LoRA ladder". Su funcion es la clasificacion de intenciones (intent classification) sobre el conjunto de datos SNIPS, emitiendo como salida un unico digito del 1 al 7 que corresponde a una de las siete intenciones disponibles. Es el decimo adaptador de una familia de tareas distintas y se presenta como ortogonal a las nueve anteriores (sentimiento, ABSA, emocion, rating, topico, tipo de QA, resumen, identificacion de idioma, etc.).

El modelo resuelve un problema acotado y bien definido: dado un enunciado de usuario en ingles, predecir su objetivo conversacional. No es un modelo generativo de proposito general, sino un clasificador de 7 clases implementado mediante generacion restringida a un digito. Su relevancia practica radica en que demuestra que un modelo de 0,5B parametros con un adaptador LoRA ligero puede alcanzar una precision del 96,4 % en un holdout disjunto, con un coste de entrenamiento muy bajo (unos 2272 segundos en una GPU Quadro P2200).

La arquitectura subyacente es la de Qwen2.5-0.5B (transformer decoder-only), y el adaptador se distribuye en formato safetensors con la libreria PEFT. El modelo esta pensado exclusivamente para ingles y su licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa max_len 384) |
| Tipos de cuantizacion | no disponible (entrenado en fp16; el adaptador es compatible con cuantizacion del base via PEFT, pero no se detalla) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre Qwen/Qwen2.5-0.5B, un transformer decoder-only de 0,5 mil millones de parametros. El adaptador se entrena con PEFT y se infiere con la plantilla de chat de Qwen: el turno de usuario se construye como la cabecera de instruccion mas el texto precedido de "USER: ". La salida esperada es un unico digito del 1 al 7. El entrenamiento se realizo en precision mixta fp16 con gradient checkpointing, batch de tamano 2 y longitud maxima de 384 tokens, durante 1400 pasos, con una perdida final de 0,0001 y un tiempo de pared de aproximadamente 2272 segundos en una NVIDIA Quadro P2200 (Pascal, fp16).

Los datos de entrenamiento provienen de mawbbot/snips_intent_coarse, derivado de DeepPavlov/snips, con 7 clases balanceadas. El conjunto de entrenamiento consta de 2800 ejemplos (400 por clase, barajados) y el holdout de 140 ejemplos (20 por clase, barajados), disjuntos entre si. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado clasico sobre el modelo base. La innovacion tecnica destacable es el enfoque de "escalera de LoRAs" con tareas ortogonales y una compuerta de validacion (gate) que exige cuatro comprobaciones: precision por encima de la mayoria, precision minima, cobertura completa de las 7 clases y que el base sin adaptador quede por debajo.

## Capacidades

- Clasificacion de intenciones en ingles sobre 7 clases SNIPS (calendario, hora, recordatorio, musica, temporizador/volumen), emitidas como digito 1-7.
- Generacion de texto restringida a un unico digito como respuesta; no esta pensada para texto libre.
- Inferencia con plantilla de chat de Qwen obligatoria; sin plantilla degrada a continuacion de texto plano.
- Cobertura completa de las 7 clases en el holdout (todas las clases fueron predichas al menos una vez).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision/audio segun la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo clasifica el enunciado del usuario en una de las 7 intenciones SNIPS para dirigir la peticion al modulo correspondiente (calendario, clima, musica, etc.), aprovechando su precision del 96,4 % en dominio.
- Clasificacion previa en pipelines de dialogo: se usa como primer paso para etiquetar la intencion antes de invocar un modelo mayor o un sistema de reglas, reduciendo coste computacional gracias al tamano de 0,5B.
- Prototipado rapido de clasificadores de intencion: al ser un adaptador LoRA ligero con licencia MIT, sirve para validar taxonomias de 7 clases en entornos de investigacion con hardware modesto (cabe en GPUs consumer).
- Filtrado y analisis de logs conversacionales: procesar lotes de enunciados en ingles para agruparlos por intencion y generar metricas de uso en productos de voz.
- Demostracion de la metodologia MawbSwarm: usar el adaptador como referencia reproducible de un pipeline de entrenamiento LoRA con compuerta de validacion y holdout disjunto.
- Componente en sistemas de evaluacion de modelos: comparar la precision de un base de 0,5B sin adaptador (0,000) frente al adaptador (0,964) para estudiar el efecto del ajuste LoRA en tareas de clasificacion.

## Benchmarks y rendimiento

| Metrica | Base (sin adaptador) | LoRA (este adaptador) |
|---|---|---|
| Precision (holdout 140, disjunto) | 0,000 (0/140) | 0,964 (135/140) |
| Perplejidad | 1608,98 | 1,062 |
| Cobertura de clases | no disponible | 7/7 (todas predichas) |
| Distribucion de predicciones | no disponible | {'1':19, '2':20, '3':19, '4':18, '5':21, '6':23, '7':20} |
| Perdida final de entrenamiento | no disponible | 0,0001 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 requiere aproximadamente 1 GB de VRAM; el adaptador LoRA anade una cantidad marginal. En cuantizacion de 8 bits o 4 bits el consumo puede reducirse por debajo de 1 GB, aunque no se detalla en la informacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizo en una NVIDIA Quadro P2200 (Pascal, fp16), lo que indica que GPUs consumer antiguas son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1060 en adelante, RTX 2060/3060/4090, etc.).
- Opciones de despliegue: transformers + PEFT (el metodo documentado); compatible potencialmente con vLLM, llama.cpp u Ollama si se fusiona el adaptador en el base, aunque no se detalla en la informacion.
- Latencia y throughput estimados: no disponibles; el entrenamiento de 1400 pasos tardo unos 2272 segundos en una Quadro P2200, lo que da una idea del orden de magnitud, pero no se proporcionan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SNIPS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mawbt-qwen05b-intent (este) | 0,5B + LoRA | no disponible | 0,964 (holdout 140) | MIT | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | no disponible | 0,000 (holdout 140) | Apache 2.0 (segun el base) | Hugging Face |
| Otros adaptadores MawbSwarm (9 familias) | 0,5B + LoRA | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos de clasificacion de intenciones (por ejemplo, clasificadores BERT o modelos SNIPS especializados) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con 7 intenciones gruesas de SNIPS; taxonomias distintas (ATIS, etc.) quedan fuera de distribucion.
- El modelo base es de 0,5B; se espera ~0,96 de precision en dominio, pero el rendimiento puede degradarse con formulaciones fuera de dominio.
- Requiere el formato exacto de prompt (cabecera + "USER: " + enunciado) y una respuesta de un solo digito; entradas de forma libre reducen la precision.
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion: al ser un modelo generativo restringido a un digito, puede emitir un digito incorrecto o un token distinto si el prompt no sigue el formato; no se debe usar como clasificador de alta fiabilidad sin validacion.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse solo con SNIPS puede heredar los sesgos de ese corpus.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun la informacion del base) que debe respetarse.
- No apto para produccion de alta criticidad sin evaluacion adicional; el holdout es pequeno (140 ejemplos) y la cobertura de clases, aunque completa, se basa en 18-23 predicciones por clase.

## Enlaces

- Hugging Face: https://huggingface.co/mawbbot/mawbt-qwen05b-intent
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset: https://huggingface.co/datasets/mawbbot/snips_intent_coarse
- Dataset original: https://huggingface.co/datasets/DeepPavlov/snips
- Libreria PEFT: https://github.com/huggingface/peft
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
