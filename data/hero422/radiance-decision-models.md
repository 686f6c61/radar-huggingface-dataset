# Hero422/radiance-decision-models

## Resumen

`Hero422/radiance-decision-models` es un repositorio de distribucion que empaqueta 13 modelos de decision (readout decision models) en contenedores `.rad` con cuantizacion IQ8R, para ser servidos por el motor de inferencia radiance. No es un modelo entrenado por el autor: es una conversion de pesos de terceros a un formato propietario del ecosistema radiance. Los modelos originales proceden de cuatro familias (GLiDE de Fastino, PKU-KCL-Meteor-v1.5 de chiranko, Adjudex de newsbang y pplx-decider de Perplexity AI) y cubren tamanos de 0,8B a 27B parametros.

La relevancia de este repositorio es operativa, no cientifica: permite ejecutar modelos de decision (que seleccionan una opcion entre varias, en lugar de generar texto libre) sobre el runtime radiance con endpoints dedicados `/v1/systemone` y `/v1/decisions`. La cuantizacion IQ8R aplica int8 round-to-nearest en el dominio de Hadamard de 128 anchos sobre el tronco, manteniendo bf16 en readout, embeddings y normas. Segun la model card, la desviacion media de probabilidad por pregunta frente a la inferencia original en torch es de 0,003 a 0,010.

El repositorio tiene 137,1 GB de tamano y 0 descargas en el momento de la consulta. Requiere una version de radiance con el PR de decision-readout (aun en trabajo, commit `bd138c0a` de la rama `pr/decision-readout`), por lo que no es un artefacto estable para produccion. Los pesos se distribuyen bajo licencias heterogeneas por modelo, incluida una CC-BY-NC-4.0 no comercial para la familia Meteor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformers de decision con readout (tronco tipo Qwen3.5 segun el tag `qwen3.5`, capa de readout para seleccion de opciones); detalles exactos por modelo no disponibles |
| Parametros totales | 0,8B, 2B, 4B, 9B y 27B segun el modelo (13 contenedores en total) |
| Parametros activos | no disponible (no se indica que sean MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ8R (int8 rotado en dominio Hadamard de 128, bf16 en readout/embeddings/normas); conversion a bf16 posible con `rad-convert` |
| Idiomas soportados | no disponible |
| Licencia | por modelo: Fastino Community License (GLiDE), CC-BY-NC-4.0 no comercial (Meteor), Apache-2.0 (Adjudex y pplx-decider) |
| Formato de pesos | `.rad` (contenedor propietario de radiance) |

## Arquitectura y entrenamiento

Cada contenedor corresponde a un modelo de decision de terceros convertido al formato `.rad`. La model card identifica el tronco como derivado de Qwen3.5 (tag `qwen3.5`) y describe un esquema de "readout": el modelo no genera texto libre, sino que produce probabilidades por opcion ante un estado o pregunta dada. La cuantizacion IQ8R se aplica solo al tronco, en el dominio de Hadamard de 128 anchos con redondeo al mas cercano y sin datos de calibracion; readout, embeddings y capas de normalizacion permanecen en bf16.

No se aportan datos sobre el entrenamiento original de cada familia (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que el autor del repositorio solo realiza la conversion. La innovacion tecnica destacable es el propio pipeline de conversion: el comando `rad-convert` con `--arch readout` y la receta `qwen35-readout-iq8r.recipe`, que permite regenerar los contenedores en bf16 si la precision es critica. Cada contenedor fue verificado cargandolo en la ruta CPU de radiance y comparando los ids de tokens del prompt y las probabilidades por pregunta contra el codigo de inferencia original en torch.

## Capacidades

- Seleccion de decisiones: dado un estado o pregunta con varias opciones, el modelo devuelve probabilidades por opcion (tipo readout), no texto generativo.
- Endpoints dedicados en radiance: `/v1/systemone` y `/v1/decisions`.
- Plantillas por familia: `glide`, `meteor`, `adjudex` y `pplx`, cada una con su formato de prompt y readout.
- Verificacion de fidelidad: probabilidades comparables a la inferencia original en torch (desviacion media 0,003-0,010 en IQ8R).
- Ejecucion en CPU: los 13 contenedores se validaron en la ruta CPU de radiance.
- Generacion de texto, codigo, matematicas, vision, tool calling, agentes y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de peticiones en pipelines de agentes: usar `/v1/decisions` para elegir entre herramientas o rutas de ejecucion con probabilidades calibradas, en lugar de parsear texto libre de un LLM generativo.
- Clasificacion de tickets o consultas: los modelos de 0,8B y 2B permiten etiquetar entradas en CPU con latencia baja y sin GPU, adecuado para preprocesado masivo.
- Moderacion o adjudicacion de contenido: la familia Adjudex (4B, 9B, 27B, Apache-2.0) esta pensada para decidir entre opciones con criterio, lo que encaja en flujos de revision con licencia permisiva.
- Seleccion de respuestas en sistemas de generacion aumentada: pplx-decider (Apache-2.0) puede puntuar candidatos generados por otro modelo antes de devolver la respuesta final.
- Investigacion sobre cuantizacion: el repositorio documenta la receta IQ8R y permite regenerar en bf16 con `rad-convert`, util para medir el impacto de int8 en tareas de decision.
- Despliegue en entornos sin GPU: al validarse en la ruta CPU de radiance, los contenedores de 0,8B y 2B pueden ejecutarse en servidores sin acelerador, aunque el rendimiento no se documenta.
- Evaluacion comparativa de familias de decision: al reunir cuatro familias y cinco tamanos bajo el mismo runtime, facilita experimentos controlados de readout.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Solo documenta una verificacion de fidelidad de la cuantizacion:

| Metrica | IQ8R | bf16 (referencia) |
|---|---|---|
| Desviacion media de max abs(delta p) por pregunta | 0,003-0,010 | 0,002-0,005 |
| Peor pregunta (2B en adelante) | 2-3 puntos porcentuales | no disponible |
| Peor pregunta (modelos 0,8B) | 5-6 puntos porcentuales | no disponible |
| Coincidencia de respuesta top con bf16 | casi todas las preguntas | referencia |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: proporcional al tamano del contenedor; aproximadamente 0,95 GiB (0,8B), 2,24-2,86 GiB (2B), 5,16 GiB (4B), 8,38-9,24 GiB (9B) y 26,04 GiB (27B) en IQ8R, segun los tamanos de fichero indicados.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, los modelos de 0,8B a 9B caben en GPUs de consumo con 8-16 GB de VRAM, y el de 27B requiere 24 GB o mas (por ejemplo, RTX 4090 o A100/H100).
- Cabe en GPU de consumo: si para los tamanos de 0,8B a 9B; el de 27B en IQ8R (26,04 GiB) supera los 24 GB justos, por lo que necesitaria GPU profesional o cuantizacion adicional.
- Opciones de despliegue: exclusivamente el motor radiance con el PR de decision-readout (commit `bd138c0a`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se confirma que los contenedores responden en la ruta CPU de radiance.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| radiance decision models (este repo) | 0,8B-27B | no disponible | `.rad` (IQ8R) | por modelo (Fastino, CC-BY-NC-4.0, Apache-2.0) | requiere radiance con PR |
| fastino/GLiDE (original) | 0,8B-27B | no disponible | safetensors (presumible) | Fastino Community License | Hugging Face |
| newsbang/adjudex (original) | 4B-27B | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face |
| perplexity-ai/pplx-decider (original) | flash y v1.3 | no disponible | safetensors (presumible) | Apache-2.0 | Hugging Face |

La comparativa relevante es contra los repositorios originales: este repositorio no cambia el modelo, solo el formato y la cuantizacion. Para uso fuera de radiance, los originales son la opcion directa; para uso dentro de radiance con CPU o VRAM limitada, los contenedores IQ8R son la via documentada.

## Limitaciones y advertencias

- Dependencia de software inestable: requiere radiance con el PR de decision-readout, aun en trabajo; los ficheros pueden reemplazarse tras el rebase sobre radiance 2.5.0.
- Licencias heterogeneas: la familia Meteor es CC-BY-NC-4.0 (prohibido uso comercial); GLiDE usa la Fastino Community License, cuyos terminos no se detallan en la informacion; solo Adjudex y pplx-decider son Apache-2.0.
- Precision: la cuantizacion IQ8R introduce desviaciones de hasta 5-6 puntos porcentuales en la peor pregunta de los modelos de 0,8B; para casos sensibles debe regenerarse en bf16.
- Formato propietario: los `.rad` no son compatibles con el ecosistema safetensors/GGUF; la portabilidad fuera de radiance no esta documentada.
- Sin datos de sesgo, alucinacion ni cobertura idiomatica: la model card no los menciona y no deben asumirse.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estandar mas alla de la verificacion de fidelidad.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide el artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hero422/radiance-decision-models
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- PR de decision-readout: https://codeberg.org/StillDeadcode/radiance/pulls/789
- Modelo original GLiDE-0.8B: https://huggingface.co/fastino/GLiDE-0.8B
- Modelo original GLiDE-2B: https://huggingface.co/fastino/GLiDE-2B
- Modelo original GLiDE-9B: https://huggingface.co/fastino/GLiDE-9B
- Modelo original GLiDE-27B: https://huggingface.co/fastino/GLiDE-27B
- Modelo original PKU-KCL-Meteor-v1.5-0.8B: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-0.8B
- Modelo original PKU-KCL-Meteor-v1.5-2B: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-2B
- Modelo original PKU-KCL-Meteor-v1.5-4B: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-4B
- Modelo original PKU-KCL-Meteor-v1.5-9B: https://huggingface.co/chiranko/PKU-KCL-Meteor-v1.5-9B
- Modelo original adjudex-4b-v7: https://huggingface.co/newsbang/adjudex-4b-v7
- Modelo original adjudex-9b-v5: https://huggingface.co/newsbang/adjudex-9b-v5
- Modelo original adjudex-27b-v5: https://huggingface.co/newsbang/adjudex-27b-v5
- Modelo original pplx-decider-flash-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Modelo original pplx-decider-v1.3: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
