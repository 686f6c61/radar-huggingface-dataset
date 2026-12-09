# chinesepowered-halo/ministral-3-8b-cite-or-abstain

## Resumen

ministral-3-8b-cite-or-abstain es un adaptador LoRA para el modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario chinesepowered-halo en el marco de la competicion White Circle Halo (pista `ft-mistral`). El adaptador transforma un modelo instructivo generalista de 8.000 millones de parametros en un sistema de respuesta fundamentada (grounded QA) con citas a nivel de pasaje: dado un conjunto de entre uno y cinco documentos fragmentados en pasajes con identificadores como `[D1.P3]`, el modelo responde exclusivamente a partir de ellos, cierra cada frase con los identificadores de los pasajes que la sustentan y, cuando la respuesta no figura en los documentos, emite literalmente la frase "The documents do not answer this question.".

La relevancia del adaptador reside en su objetivo de reducir alucinaciones en tareas de recuperacion aumentada (RAG) mediante un comportamiento de citar-o-abstenerse medible. Segun la model card, alcanza 93,4 puntos de fundamentacion en una evaluacion propia de 581 elementos, frente a 78,4 del modelo base, con un intervalo de confianza del 95% de +11,6 a +18,3, sin una caida clara en matematicas, conocimiento, seguimiento de instrucciones o uso de herramientas.

El adaptador se distribuye como un unico repositorio de 0,9 GB en formato safetensors con la libreria PEFT, con licencia Apache 2.0 heredada del modelo base. No se especifican idiomas soportados mas alla de los del modelo base, ni se publican resultados en benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 96) sobre transformer decoder-only Ministral-3-8B-Instruct |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 96 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16; el base admite las cuantizaciones habituales de Ministral) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8.000 millones de parametros. El entrenamiento consta de dos fases. La primera es un SFT con LoRA sobre 2.279 respuestas muestreadas del propio modelo (la respuesta cualificada de longitud mediana por elemento) mas 977 repeticiones de sus propias respuestas generales y de llamada a herramientas, con las herramientas declaradas en el prompt; esto produce un adaptador de rango 64. La segunda fase es una pasada de GRPO offline sobre 104 grupos de 4 respuestas muestreadas a la temperatura de evaluacion (0,15), recompensadas con las reglas de puntuacion de la evaluacion, con los grupos de guarda limitados a los 14 grupos trampa; entrena un adaptador de rango 32 sobre el modelo fusionado durante 13 pasos y lo integra de forma exacta, resultando un rango total de 96.

Los datos de entrenamiento estan publicados en el dataset chinesepowered-halo/halo-grounded-cite-or-abstain, con las configuraciones `ministral_sft` y `ministral_grpo`. El adaptador esta pensado para ejecutarse en la ranura LoRA de vLLM sobre el modelo base, con el prompt y la plantilla de chat que usa la evaluacion (`competition/grounded/prompts.py` y la plantilla incluida en el repositorio).

## Capacidades

- Generacion de respuestas fundamentadas exclusivamente en documentos proporcionados, con citas a nivel de pasaje al final de cada frase.
- Abtencion explicita y literal cuando los documentos no contienen la respuesta.
- Manejo de entre uno y cinco documentos fragmentados en pasajes con identificadores.
- Razonamiento multi-salto (items "bridge"), con una mejora reportada del 52,4% al 77,1% en ese subconjunto respecto al adaptador SFT.
- Uso de herramientas (tool calling) preservado mediante las repeticiones de respuestas de llamada a herramientas durante el SFT.
- Capacidades generales del modelo base (matematicas, conocimiento, seguimiento de instrucciones) sin una caida clara segun la model card.
- Capacidades multilingues: no disponibles de forma explicita; dependen del modelo base.

## Casos de uso

- Atencion al cliente sobre base documental: el modelo responde consultas citando el pasaje exacto de la politica o manual que sustenta cada afirmacion, lo que permite auditar la respuesta y reducir reclamaciones por informacion inventada.
- Asistentes legales o regulatorios: dado un conjunto de clausulas o articulos, el modelo responde con la cita del fragmento concreto y se abstiene cuando la normativa no cubre la pregunta, un comportamiento critico en dominios de alta responsabilidad.
- RAG en documentacion tecnica: integrado en un pipeline de recuperacion, el adaptador transforma los fragmentos recuperados en respuestas con trazabilidad por pasaje, facilitando la verificacion por parte del usuario final.
- Analisis de contratos y licitaciones: comparacion de clausulas entre varios documentos con citas cruzadas a los pasajes relevantes de cada uno.
- Verificacion de hechos internos: dado un informe y una serie de afirmaciones, el modelo indica que pasajes las sustentan o declara que no hay evidencia en el documento.
- Generacion de respuestas auditables en entornos regulados: la abtencion explicita permite distinguir entre "no lo se" y "lo se y aqui esta la fuente", lo que simplifica el cumplimiento y la revision humana.
- Evaluacion de calidad de recuperadores: al medir la tasa de abtencion correcta e incorrecta, el adaptador sirve como juez de si un recuperador aporta los pasajes necesarios.

## Benchmarks y rendimiento

| Evaluacion | Adaptador | Modelo base / referencia | Diferencia |
|---|---|---|---|
| Grounded (581 items, eval propia) | 93,4 | 78,4 (base) | +15,0 (IC 95%: +11,6 a +18,3) |
| Grounded vs adaptador SFT (mismo job) | 93,4 | 91,1 (SFT) | +2,3 (IC 95%: +1,1 a +3,6) |
| Items bridge | 77,1% | 52,4% (SFT) | +24,7 puntos |
| Abtenciones erroneas (de 1.302 respuestas respondibles) | 33 | 64 (SFT) | -31 |
| Fresh eval (199 items, dataset `fresh_eval`) | 91,3 | 88,3 (SFT, mismo job) | +3,0 (IC 95%: +0,2 a +6,2) |
| Fresh eval vs base (job anterior) | 91,3 | 77,0 (base) | no comparable directamente por distinto job |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 8.000 millones de parametros en BF16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, alrededor de 8-9 GB; en 4 bits, alrededor de 5-6 GB. El adaptador LoRA anade una sobrecarga minima (rango 96).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o GPUs de 12-16 GB con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 sin cuantizar y en GPUs de 12-16 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM con ranura LoRA (metodo documentado por el autor, con el prompt y la plantilla de chat de la evaluacion); llama.cpp, Ollama o TGI requeririan fusionar el adaptador con el modelo base.
- Latencia y throughput: no disponibles; la model card menciona una sonda de latencia (`--latency-probe 20`) en el script de evaluacion, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ministral-3-8b-cite-or-abstain | 8B (LoRA rango 96) | no disponible | Grounded QA con citas y abtencion | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Instructivo generalista | Apache 2.0 | Hugging Face |
| Adaptador SFT del mismo autor (mismo job) | 8B (LoRA) | no disponible | Grounded QA con citas | Apache 2.0 | Hugging Face (dataset asociado) |

No se dispone de datos de benchmarks estandar para comparar con alternativas de la misma categoria; la comparativa se limita a las referencias internas del autor.

## Limitaciones y advertencias

- La evaluacion es propia del autor (581 items y 199 items frescos), no un benchmark independiente; los intervalos de confianza son amplios en algunos casos (por ejemplo, +0,2 a +6,2 en fresh eval).
- El adaptador esta disenado para responder solo a partir de documentos; fuera de ese regimen su comportamiento no esta caracterizado en la informacion disponible.
- La abtencion es literal y en ingles ("The documents do not answer this question."), lo que puede no encajar en interfaces en castellano sin postprocesado.
- Los idiomas soportados no se declaran; el comportamiento en castellano no esta validado por el autor.
- Riesgo de alucinacion residual: la metrica de fundamentacion no es del 100% (93,4 en la eval propia), por lo que persisten respuestas no sustentadas.
- La integracion esta documentada para vLLM con ranura LoRA; otros motores requieren fusionar el adaptador con el modelo base, lo que cambia el artefacto desplegado.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los terminos del modelo base para uso comercial.
- El repositorio tiene muy pocas descargas (8) y ningun "like", lo que indica una validacion externa limitada.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/chinesepowered-halo/ministral-3-8b-cite-or-abstain
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/chinesepowered-halo/halo-grounded-cite-or-abstain
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup de la competicion: https://chinesepowered-halo-halo-cite-or-abstain.static.hf.space/ft-mistral.html
