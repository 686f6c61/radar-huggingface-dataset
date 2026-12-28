# jasonjimnz/BOE-SHEL-qwen3-4b-18-merged-v1

## Resumen
BOE-SHEL-qwen3-4b-18-merged-v1 es un modelo de generacion de texto de 4.022 millones de parametros derivado de Qwen/Qwen3-4B mediante un fine-tune con LoRA fusionado (merge_and_unload) en safetensors completos. Lo desarrolla el autor de Hugging Face jasonjimnz dentro del proyecto BOE-SHEL, un bucle automatizado de entrenamiento por cadenas que va encadenando iteraciones de LoRA sobre el modelo fusionado anterior y publica los pesos resultantes.

La tematica del modelo es legal y en espanol (tags legal, es, boe-shel), orientada a generacion conversacional e instructa. La iteracion 2 de la linea qwen3-4b-18 parte de Qwen/Qwen3-4B y de un checkpoint previo ckpt-qwen3-4b-18-it1. El modelo es relevante como ejemplo de pipeline de fine-tuning legal en espanol sobre modelos densos pequeños de 4B, con licencia MIT y disponibles en formato transformers/safetensors, aunque no incluye evaluaciones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (modelo base Qwen/Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion posterior con herramientas externas) |
| Idiomas soportados | no disponible en metadatos; el autor indica tematica en espanol (`es`) |
| Licencia | MIT |
| Formato de pesos | safetensors (8.1 GB repo) |

## Arquitectura y entrenamiento
Modelo denso de 4.022 millones de parametros basado en Qwen/Qwen3-4B (arquitectura transformer con cabezal causal de generacion de texto). La iteracion 18-it2 parte del modelo base original y de un checkpoint LoRA previo (`ckpt-qwen3-4b-18-it1`), aplicando un fine-tuning por LoRA sobre el merged de la iteracion anterior: la cadena entrena sobre los pesos fusionados acumulados.

El metodo es LoRA en GPU dedicadas (Nan) usando datos en JSONL con formato `messages`, y merge posterior con `merge_and_unload` de PEFT en CPU, generando safetensors completos. El conjunto de entrenamiento es un sub-dataset generado por tema, privado (en RustFS), y no se publica; el ledger BOE-SHEL del loop registra el entrenamiento. No se detalla numero de tokens ni composicion del dataset, ni si hubo RLHF/DPO posteriores. La publicacion se automatizo desde `train/chain.py` el 2026-12-28.

## Capacidades
- Generacion de texto causal e instrucciones conversacionales en contexto multi-turno (formato messages JSONL).
- Fine-tune orientado a tematica legal en espanol (tags `legal`, `es`, `boe-shel`), aunque sin evaluaciones que acrediten capacidades especificas.
- Hereda capacidades generales de Qwen3-4B: razonamiento, generacion de codigo y matematicas basicas, segun corresponda al modelo base.
- No se documenta soporte especifico de tool calling, function calling ni agentes en la model card; no disponible.
- No se documenta modo de razonamiento (`think`) ni vision/audio; la model card no menciona esas capacidades.

## Casos de uso
- Consulta de normativa BOE en espanol: usar el modelo como asistente conversacional para responder preguntas sobre legislacion y textos legales en castellano, apoyandose en su ajuste tematico legal.
- Sumarizacion de documentos legales: procesar articulados, resoluciones o noticias regulatorias y generar resumenes en formato messages multi-turno.
- Atencion al ciudadano en tramitacion administrativa: interfaz conversacional para orientar sobre requisitos y pasos en procedimientos publicos, con supervision humana por riesgo de alucinacion.
- Generacion de borradores de escritos: redactar plantillas o borradores de cartas a administraciones y reclamaciones, eligiendo el tono y el registro.
- Prototipo de asistente para despachos: integrar el modelo en un pipeline transformers con vLLM/TGI para pruebas internas de clasificacion o respuesta sobre textos juridicos.
- Base para un segundo fine-tune: aprovechar los pesos fusionados como punto de partida para LoRA adicionales sobre sub-dominios del BOE (empleo, contratacion, medioambiente, etc.).
- Evaluacion de pipelines de entrenamiento legal: usar el modelo como referencia comparativa en experimentos de fine-tuning de modelos densos de 4B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "sin eval registrado todavía" y no aporta metricas de MMLU, HumanEval, GSM8K ni evaluaciones legales.

## Requisitos de hardware
- Inferencia en BF16/FP16: aproximadamente 8 GB de memoria (4B x 2 bytes + overhead), en linea con el tamano del repo (8.1 GB).
- Cuantizacion 8 bits: ~4-5 GB de VRAM; cuantizacion 4 bits (~2,3-3 GB) candidata a GPU consumer (RTX 3060 12 GB, RTX 4070, RTX 4090 sobrada).
- GPU recomendadas para produccion: A100 40 GB, H100 80 GB o L40S para batched inference con TGI/vLLM; la RTX 4090 24 GB cubre BF16 en una sola tarjeta.
- Despliegue: transformers (soporte nativo indicado), text-generation-inference (tag endpoints_compatible), vLLM (usado en el loop de entrenamiento segun la model card) y llama.cpp/Ollama tras conversion a GGUF no disponible en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BOE-SHEL-qwen3-4b-18-merged-v1 | 4.02B | no disponible | sin evals publicadas | MIT | Hugging Face (transformers/safetensors) |
| Qwen/Qwen3-4B | ~4B | no disponible en la informacion | benchmarks oficiales del modelo base no recogidos aqui | Apache 2.0 (segun el modelo base; no verificado en la informacion) | Hugging Face |
| Modelos legales en espanol (p. ej. variantes tipo legal-es) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos suficientes para comparativas cuantitativas con alternativas especificas; la referencia directa es Qwen/Qwen3-4B, del que este modelo es un fine-tune LoRA fusionado.

## Limitaciones y advertencias
- No hay evaluaciones registradas; la calidad del ajuste legal no esta acreditada y puede degradar capacidades generales del modelo base.
- Riesgo de alucinacion en materia legal: la generacion de citas, articulos o plazos sin verificacion es un riesgo significativo en produccion; requiere validacion humana.
- Dataset de entrenamiento privado y no publicado: no es posible auditar la composicion ni el sesgo de los datos.
- Idiomas no declarados formalmente en metadatos; solo la etiqueta `es` sugiere foco en espanol, sin datos de cobertura multilingue.
- Tamanos de contexto y tool calling no documentados; cualquier uso que dependa de ventanas largas debe verificarse.
- Licencia MIT permisiva para uso comercial, pero el termino del modelo base (Qwen3-4B) debe revisarse por separado al derivar pesos.
- Cero descargas y cero likes en el momento de la ficha: ecosistema de uso minimo, sin validacion externa.

## Enlaces
- Hugging Face: https://huggingface.co/jasonjimnz/BOE-SHEL-qwen3-4b-18-merged-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios, demos) en la informacion proporcionada.
