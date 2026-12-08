# hksharma2004/citeqa-qwen3-4b-sft

## Resumen

citeqa-qwen3-4b-sft es un ajuste fino supervisado (SFT) de Qwen3-4B-Instruct-2507, desarrollado por el usuario hksharma2004 para la competicion White Circle Halo. El modelo esta especializado en question answering con citas verificables: responde unicamente a partir de las secciones de documento que recibe en el prompt, cierra cada afirmacion con una cita copiada literalmente de la seccion correspondiente y devuelve exactamente la cadena `Not found in the provided documents.` cuando ninguna seccion contiene la respuesta. Es la primera etapa de entrenamiento del modelo enviado a la competicion, citeqa-qwen3-4b-grpo-h1-wc, sobre el que se aplica despues un stage de GRPO offline.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales, y se ha entrenado mediante LoRA de rango 64 sobre todas las proyecciones de atencion y MLP, con 2 epocas a learning rate 1e-4 sobre una unica H100 en Modal, fusionando despues los adaptadores en pesos completos. El resultado es un checkpoint de 8,1 GB en safetensors, publicado bajo licencia Apache 2.0 y orientado exclusivamente al ingles.

Su relevancia practica esta en el problema de la atribucion en sistemas RAG: el modelo base Qwen3-4B-Instruct-2507 obtiene una precision con grounding de 0,6049 y una tasa de citas alucinadas de 0,152 sobre el conjunto de evaluacion, mientras que este ajuste eleva la precision con grounding a 0,9198 y reduce las citas alucinadas al 0,0233, manteniendo practicamente intactas las capacidades generales (IFEval, MMLU-Pro, GSM8K, BFCL). Es, por tanto, un modelo pequeno y desplegable en hardware modesto para pipelines de QA documental con trazabilidad estricta de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; al ser un modelo transformers estandar es compatible con cuantizacion posterior, pero el autor no la documenta) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4.022 millones de parametros que hereda la arquitectura de Qwen3-4B-Instruct-2507. El entrenamiento consiste en un ajuste fino supervisado con LoRA de rango 64 aplicado a todas las proyecciones de atencion y MLP, durante 2 epocas con learning rate 1e-4, ejecutado sobre una unica GPU H100 en Modal. Los adaptadores LoRA se fusionan posteriormente en los pesos completos, de modo que el checkpoint publicado es un modelo denso estandar sin dependencias de PEFT en inferencia.

El dataset de entrenamiento es citeqa-sft, y la evaluacion se realiza sobre citeqa-eval (split test), con 108 preguntas retenidas procedentes de 41 documentos de los que ninguna fila de entrenamiento proviene. El formato de prompt esta documentado en la model card del modelo enviado a la competicion (citeqa-qwen3-4b-grpo-h1-wc). La innovacion tecnica principal no esta en la arquitectura sino en el objetivo de entrenamiento: forzar al modelo a producir citas literales extraidas de las secciones proporcionadas y a abstenerse con una cadena fija cuando la respuesta no esta en el contexto. El stage posterior de GRPO parte de este checkpoint y las respuestas de sus datasets de GRPO se muestrearon a partir de el.

## Capacidades

- Generacion de texto y question answering fundamentado (grounded QA) exclusivamente sobre secciones de documento incluidas en el prompt.
- Citacion literal: cada afirmacion se cierra con una cita copiada palabra por palabra de la seccion correspondiente.
- Abtencion controlada: devuelve exactamente `Not found in the provided documents.` cuando ninguna seccion contiene la respuesta.
- Razonamiento y conocimiento general preservados del modelo base: MMLU-Pro del 56,33 % y GSM8K del 92,44 %.
- Tool calling / function calling: BFCL del 93,0 %, practicamente identico al modelo base.
- Seguimiento de instrucciones: IFEval del 82,44 %, sin degradacion respecto al base.
- Capacidades conversacionales y de generacion de codigo heredadas de Qwen3-4B-Instruct-2507 (no evaluadas especificamente en esta ficha).
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- QA documental con trazabilidad en entornos legales o regulatorios: el modelo responde solo con las secciones que se le pasan y adjunta una cita literal, lo que permite auditar cada afirmacion contra el texto fuente y reduce el riesgo de citas inventadas a una tasa medida del 2,33 %.
- Pipelines RAG en produccion: al integrarse como generador final de un sistema de recuperacion, su tasa de citas alucinadas del 2,33 % y su precision con grounding del 91,98 % lo hacen adecuado para respuestas sobre bases documentales donde la atribucion es requisito.
- Asistentes de atencion al cliente sobre base de conocimiento: el modelo puede responder consultas usando exclusivamente los articulos de ayuda recuperados y abstenerse explicitamente cuando la respuesta no esta en la documentacion, evitando respuestas inventadas.
- Verificacion de contratos y polizas: dado un conjunto de clausulas, el modelo extrae la respuesta con cita textual de la clausula, lo que facilita la revision humana y el cumplimiento normativo.
- Analisis de documentacion tecnica interna: respuestas sobre manuales, runbooks o especificaciones con referencia exacta a la seccion consultada, util para equipos de soporte e ingenieria.
- Evaluacion y benchmark de sistemas RAG: sirve como generador de referencia para medir grounded accuracy y citation validity en pipelines propios, dado que el autor publica el conjunto de evaluacion citeqa-eval y las metricas del modelo base como linea base.
- Moderacion de respuestas con abtencion: en flujos donde una respuesta incorrecta es peor que una negativa, la precision de rechazo del 100 % en el conjunto de evaluacion permite usarlo como capa de abtencion ante preguntas no cubiertas por la documentacion.

## Benchmarks y rendimiento

Evaluacion sobre 108 preguntas retenidas de 41 documentos no vistos en entrenamiento (citeqa-eval, split test), media de 3 semillas, vLLM, temperatura 0,7, top_p 0,8, top_k 20.

| Medida | Qwen3-4B-Instruct-2507 | Este modelo | Tras GRPO (enviado) |
|---|---|---|---|
| Grounded accuracy | 0,6049 | 0,9198 | 0,9228 |
| Citation validity | 0,5965 | 0,9643 | 0,9719 |
| Hallucinated citation rate | 0,152 | 0,0233 | 0,0139 |
| Answerable accuracy | 0,5688 | 0,9239 | 0,9384 |
| Refusal recall | 0,8125 | 0,8958 | 0,8333 |
| Refusal precision | 1,0 | 1,0 | 1,0 |
| IFEval (%) | 82,44 | 82,44 | 82,0 |
| MMLU-Pro (%) | 55,0 | 56,33 | 57,0 |
| GSM8K (%) | 93,44 | 92,44 | 92,67 |
| BFCL (%) | 92,83 | 93,0 | 92,67 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB en FP16/BF16 para los 4.022 millones de parametros, mas el coste del contexto; con cuantizacion de 8 bits o 4 bits (no documentada por el autor) cabria en GPUs consumer de gama media.
- GPU recomendadas: H100 para entrenamiento (configuracion usada por el autor); para inferencia, cualquier GPU con al menos 8-10 GB de VRAM en precision completa, como RTX 3090, RTX 4090, A10G o L4.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en BF16, y con margen amplio si se cuantiza.
- Opciones de despliegue: transformers (libreria declarada), vLLM (usado por el autor en la evaluacion), text-generation-inference (tag text-generation-inference) y endpoints compatibles. Al ser un modelo transformers estandar, es compatible con llama.cpp u Ollama previa conversion a GGUF, aunque el autor no publica esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounded accuracy | Citation validity | Licencia |
|---|---|---|---|---|---|
| citeqa-qwen3-4b-sft | 4.022 M | no disponible | 0,9198 | 0,9643 | Apache 2.0 |
| citeqa-qwen3-4b-grpo-h1-wc | 4.022 M (derivado) | no disponible | 0,9228 | 0,9719 | Apache 2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 0,6049 | 0,5965 | Apache 2.0 |

La comparativa se limita a los modelos documentados en la informacion proporcionada; no se dispone de datos de otros modelos especializados en QA con citas para establecer una comparacion adicional.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles; no se garantiza comportamiento correcto en castellano u otros idiomas.
- Responde unicamente a partir de las secciones que se le proporcionan: si la recuperacion del pipeline RAG falla, el modelo se abstendra o citara material irrelevante, pero no suplira la falta de contexto con conocimiento propio.
- La tasa de citas alucinadas es baja (2,33 %) pero no nula; en produccion conviene validar programaticamente que cada cita aparece literalmente en la seccion referenciada.
- Su recall de rechazo (0,8958) es inferior al del modelo tras GRPO (0,8333) en el modelo enviado, pero el autor senala que este checkpoint rechaza preguntas no respondibles con mas frecuencia que el modelo final y cita con menos fiabilidad; elegir entre ambos depende de si se prioriza cobertura o precision de citas.
- No se documentan sesgos especificos, riesgos de alucinacion fuera del dominio de citas ni limitaciones de longitud de contexto; estos datos no estan disponibles.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero el modelo base Qwen3-4B-Instruct-2507 conserva sus propios terminos, que deben revisarse.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no ha pasado por validacion independiente de la comunidad; las metricas proceden exclusivamente del autor.
- El formato de prompt no esta en esta model card sino en la del modelo enviado a la competicion; usarlo con otro formato puede degradar el comportamiento de citacion y abtencion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hksharma2004/citeqa-qwen3-4b-sft
- Modelo enviado a la competicion (tras GRPO): https://huggingface.co/hksharma2004/citeqa-qwen3-4b-grpo-h1-wc
- Dataset de entrenamiento: https://huggingface.co/datasets/hksharma2004/citeqa-sft
- Dataset de evaluacion: https://huggingface.co/datasets/hksharma2004/citeqa-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de Halo: https://github.com/whitecircle/halo
