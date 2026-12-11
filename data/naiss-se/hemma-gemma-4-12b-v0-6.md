# naiss-se/hemma-gemma-4-12b-v0.6

## Resumen

Hemma-gemma-4-12b-v0.6 es un modelo de lenguaje denso de 12 mil millones de parametros, especializado en sueco mediante post-entrenamiento, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y Renaissance Labs. Se construye sobre el checkpoint naiss-se/hemma-gemma-4-12b-v0.5, que a su vez deriva de google/gemma-4-12B-it. El objetivo es inyectar conocimiento factual sueco (civico, legal, medico, Wikipedia) sin degradar las capacidades generales del modelo base, un problema habitual del SFT off-policy convencional.

La propuesta tecnica combina un Delta LoRA SFT quirurgico de 250 pasos con un 30% de replay anti-olvido, seguido de 300 pasos de GRPO unificado con verificadores deterministas sobre entornos del sector publico sueco. El resultado declarado es una mejora del promedio de 27 tareas de EuroEval Swedish (57,43 frente a 57,21 en v0.5) manteniendo el primer puesto en la tabla de 8 tareas few-shot para modelos abiertos de 12B o menos.

El modelo esta orientado a generacion de texto conversacional y acepta entrada imagen-texto segun sus tags, aunque la model card no documenta capacidades de vision en detalle. Su interes radica en ser un ejemplo de post-entrenamiento soberano para un idioma de bajos recursos, con datos abiertos o de dominio publico sueco y una receta reproducible de bajo coste computacional (5,31 horas de GPU H200).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gemma4_unified), derivado de google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 24,0 GB |
| Libreria | transformers |
| Pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 12B parametros, heredado de la familia Gemma 4 y ajustado en dos etapas. La etapa A consiste en un Delta LoRA SFT de 250 pasos con rango r=16, learning rate 5e-6 y longitud maxima de secuencia 2048, partiendo del checkpoint v0.5. El conjunto de entrenamiento tiene 5.100 filas de entrenamiento y 300 de validacion: 1.600 de QA sobre Wikipedia sueca, 800 de hechos civicos y estatutarios suecos, 800 de MedQA sueco auditado, 600 de QA limpio en sueco y 1.600 filas (30%) de replay anti-olvido. La perdida de validacion bajo de 4,5566 a 2,7533 sin sobreajuste declarado.

La etapa B aplica GRPO unificado durante 300 pasos con G=4, beta=0,04 y learning rate 1,5e-6, sobre 43 entornos del sector publico sueco (naiss-se/svenska-rl) y 7 verificadores deterministas de agencia, RAG y klarspråk (RenaissanceLabsEU/svenska-agency-rl-v1), ademas de un juez CascadeRLJudge calibrado. La recompensa media del verificador subio de 0,400 a 0,615 con KL estable en 0,0005. El coste total declarado es de 5,31 horas de GPU H200.

## Capacidades

- Generacion de texto conversacional en sueco e ingles con formato de chat (apply_chat_template).
- Razonamiento y respuesta a preguntas factuales sobre conocimiento sueco: Wikipedia, estadisticas civicas y municipales, normativa y derecho administrativo.
- Respuesta a preguntas de dominio medico en sueco (MedQA-SV auditado).
- Seguimiento de instrucciones (multi-ifeval-sv) y gramatica sueca (scala-sv).
- Reconocimiento de entidades nombradas en sueco (suc3).
- Traduccion ingles-sueco (wmt24pp-en-sv, flores-en-sv).
- Resumen de documentos en suedo (swedn).
- Recuperacion aumentada con generacion (RAG) sobre indices de tablas y documentos, segun los verificadores de la etapa GRPO.
- Redaccion administrativa en estilo klarspråk (lenguaje claro sueco).
- Soporte declarado de entrada imagen-texto en los tags, sin documentacion adicional en la model card.
- No se documenta soporte explicito de tool calling ni de modo thinking.

## Casos de uso

- Atencion al ciudadano en sueco: el modelo responde preguntas sobre tramites, plazos legales y normativa administrativa (por ejemplo, plazos de resolucion segun la forvaltningslagen) gracias al entrenamiento sobre el indice civico y estatutario sueco.
- Asistencia en redaccion administrativa: genera y reescribe textos en klarspråk para organismos publicos, apoyandose en los verificadores de estilo incluidos en la etapa GRPO.
- QA sobre documentacion publica con RAG: integrado en un pipeline de recuperacion sobre indices de tablas y documentos oficiales, responde con menor tasa de alucinacion (0,44% en RAGTruth-sv).
- Traduccion EN-SV en entornos editoriales o institucionales: util para localizar contenido al sueco con calidad medida en WMT24pp y Flores.
- Resumen de actas e informes en sueco: sintetiza documentos largos para boletines o informes internos, con rendimiento medido en swedn.
- Extraccion de entidades en textos suecos: procesa corpus administrativos o noticias para poblar bases de datos con NER (suc3).
- Soporte educativo: responde preguntas tipo examen sueco (skolprov) y ayuda a estudiantes con explicaciones gramaticales.
- Procesamiento de formularios con imagen: si se confirma la capacidad image-text-to-text, podria extraer datos de documentos escaneados, aunque no esta documentado.

## Benchmarks y rendimiento

| Tarea EuroEval Swedish | Base gemma-4-12B-it | hemma v0.5 | hemma v0.6 |
|---|---|---|---|
| Media 27 tareas | no disponible | 57,21 | 57,43 |
| Media 8 tareas few-shot | 57,28 | 59,36 | 59,11 |
| ragtruth-sv (alucinacion, menor mejor) | no disponible | 0,64% | 0,44% |
| multi-ifeval-sv (0-shot) | no disponible | 85,60 | 87,87 |
| suc3 (0-shot / few-shot) | no disponible / 78,58 | 55,69 / 75,37 | 58,30 / 76,29 |
| skolprov (0-shot / few-shot) | no disponible / 45,59 | 63,73 / 65,91 | 65,68 / 65,78 |
| scala-sv (0-shot / few-shot) | no disponible / 59,78 | 47,57 / 62,16 | 49,06 / 61,75 |
| swedish-facts (0-shot / few-shot) | no disponible / 32,94 | 25,82 / 28,90 | 26,67 / 27,03 |
| wmt24pp-en-sv (0-shot / few-shot) | no disponible | 52,10 / 61,78 | 53,96 / 61,21 |
| flores-en-sv (0-shot / few-shot) | no disponible | 62,74 / 68,27 | 64,47 / 67,85 |
| swedn (0-shot / few-shot) | no disponible / 38,73 | 36,08 / 36,64 | 36,26 / 36,68 |
| multi-wiki-qa-sv (0-shot / few-shot) | no disponible / 76,35 | 71,83 / 77,20 | 71,89 / 77,17 |
| sv-eval quick (30 sondas x 10 pilares) | no disponible | no disponible | 83,3% (25/30) |

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 32-40 GB para inferencia comoda.
- Cuantizacion a 8 bits: aproximadamente 12-14 GB de VRAM, viable en RTX 4090 (24 GB) o RTX 3090.
- Cuantizacion a 4 bits: aproximadamente 7-8 GB, viable en GPUs consumer de gama media-alta.
- GPU recomendadas para precision completa: H100, H200, A100 80GB; el entrenamiento declarado uso H200.
- Despliegue: transformers nativo (ejemplo en la model card); vLLM y TGI son compatibles con pesos safetensors en formato estandar, aunque no se documenta configuracion especifica. llama.cpp y Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.6 | ~12B denso | no disponible | Post-entrenamiento sueco (SFT + GRPO) | gemma | Hugging Face, 148 descargas |
| google/gemma-4-12B-it | ~12B denso | no disponible | Modelo base multilingue | gemma | Hugging Face |
| hemma-gemma-4-12b-v0.5 | ~12B denso | no disponible | Version anterior del mismo linaje | gemma | Hugging Face |

No se dispone de datos de benchmarks de otros modelos suecos comparables en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- El modelo esta especializado en sueco e ingles; su rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del base multilingue.
- La mejora en la media de 27 tareas es marginal (+0,22) y algunas tareas empeoran en few-shot respecto a v0.5 (swedish-facts -1,87, scala-sv -0,41, wmt24pp -0,57), lo que indica un compromiso entre conocimiento inyectado y capacidades previas.
- La tasa de alucinacion medida (0,44% en RAGTruth-sv) es baja en ese benchmark concreto, pero no garantiza ausencia de alucinaciones en dominios no cubiertos por el entrenamiento.
- El entrenamiento excluyo libros con copyright, sentencias judiciales y decisiones del JO, por lo que el conocimiento legal es parcial y no sustituye asesoramiento juridico.
- La licencia gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Gemma antes de desplegar en produccion.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de casos de uso con documentos largos.
- El modelo tiene muy poca traccion (148 descargas, 1 like) y no ha sido validado de forma independiente; los benchmarks son autoinformados por el autor.
- La capacidad image-text-to-text aparece en los tags pero no esta documentada en la model card; no debe asumirse su funcionamiento sin verificacion.
- No se documenta soporte de tool calling ni de modo thinking, por lo que no es adecuado para pipelines de agentes que requieran function calling nativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Modelo base (v0.5): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.6/
- Dataset Wikipedia QA sueco: https://huggingface.co/datasets/elliottdury/svenska-wikipedia-qa-small
- Dataset indice civico sueco: https://huggingface.co/datasets/naiss-se/sverige-medborgar-index
