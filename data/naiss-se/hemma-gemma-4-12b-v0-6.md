# naiss-se/hemma-gemma-4-12b-v0.6

## Resumen

Hemma-gemma-4-12b-v0.6 es un modelo de lenguaje denso de aproximadamente 12.000 millones de parametros (11.959.730.224 segun los pesos en safetensors), desarrollado por NAISS y Renaissance Labs como un ajuste post-entrenamiento en sueco sobre `google/gemma-4-12B-it`, partiendo de la version intermedia `naiss-se/hemma-gemma-4-12b-v0.5`. Su objetivo es inyectar conocimiento especifico del dominio sueco (administracion publica, legislacion, medicina, Wikipedia) sin degradar las capacidades generales del modelo base, un problema habitual del SFT off-policy, que suele colapsar la gramatica sueca y aumentar las alucinaciones.

La relevancia del modelo radica en su metodologia: combina un SFT con LoRA de bajo rango y delta quirurgico (250 pasos, r=16, lr=5e-6) con un 30% de datos de replay anti-olvido, seguido de un entrenamiento de refuerzo GRPO unificado (300 pasos) sobre entornos verificables del sector publico sueco. El resultado declarado es una mejora del promedio de 27 tareas de EuroEval en sueco (57,43 frente a 57,21 de v0.5) manteniendo el primer puesto entre modelos abiertos de hasta 12B en el leaderboard de 8 tareas few-shot.

El modelo es multimodal (pipeline image-text-to-text, arquitectura `gemma4_unified`) y esta orientado a generacion de texto conversacional en sueco e ingles, con enfasis en precision factual en dominios regulados. La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`gemma4_unified`), derivado de `google/gemma-4-12B-it` |
| Parametros totales | 11.959.730.224 (aprox. 12B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso `max_seq_len=2048`) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso multimodal de unos 12B parametros construido sobre la familia Gemma 4 (`gemma4_unified`), con capacidad image-text-to-text segun los tags del repositorio. El post-entrenamiento se estructura en dos etapas. La etapa A es un SFT con LoRA de delta quirurgico: 250 pasos, rango r=16, learning rate 5e-6 y longitud maxima de secuencia 2048, partiendo de v0.5. El conjunto de datos consta de 5.100 filas de entrenamiento y 300 de validacion: 1.600 pares de QA de Wikipedia sueca, 800 hechos civicos y estatutarios suecos, 800 preguntas auditadas de MedQA en sueco, 600 pares de QA limpios y 1.600 filas (30%) de replay anti-olvido. La perdida de validacion bajo de 4,5566 a 2,7533 sin sobreajuste declarado, con un coste de 0,36 horas de GPU H200.

La etapa B aplica GRPO unificado durante 300 pasos con G=4, beta=0,04 y lr=1,5e-6 sobre 43 entornos del sector publico sueco (`naiss-se/svenska-rl`) y 7 verificadores deterministas de agencia, RAG y lenguaje claro (`RenaissanceLabsEU/svenska-agency-rl-v1`), mas un juez calibrado `CascadeRLJudge` (Ting). La recompensa media del verificador subio de 0,400 a 0,615 manteniendo la divergencia KL en 0,0005, con un coste de 4,95 horas de GPU H200. El entrenamiento total asciende a 5,31 horas de GPU H200. La innovacion principal es el uso de recompensas verificables directamente (RLVR) sobre tareas administrativas y regulatorias suecas, en lugar de preferencias humanas, lo que reduce el riesgo de recompensa especulativa.

## Capacidades

- Generacion de texto conversacional en sueco e ingles con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas factuales en dominios regulados: derecho administrativo sueco, normativa civica, medicina (MedQA-SV) y Wikipedia.
- Comprension lectora y QA multi-turno sobre contexto documental (evaluado en `multi-wiki-qa-sv` y en el pilar Table-RAG de `sv-eval quick`).
- Reconocimiento de entidades nombradas en sueco (evaluado en `suc3`).
- Seguimiento de instrucciones (evaluado en `multi-ifeval-sv`, con 87,87 en zero-shot).
- Traduccion ingles-sueco (evaluado en `wmt24pp-en-sv` y `flores-en-sv`).
- Resumen de documentos en sueco (evaluado en `swedn`).
- Correccion y evaluacion gramatical en sueco (evaluado en `scala-sv`).
- Capacidad multimodal image-text-to-text segun los tags del repositorio (no se detalla en la model card).
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Atencion al ciudadano en administraciones publicas suecas: el modelo responde consultas sobre tramites, plazos y normativa (por ejemplo, plazos de resolucion segun la forvaltningslagen), apoyandose en el entrenamiento con el indice civico y estatutario sueco y en su baja tasa de alucinacion medida (0,44% en RAGTruth-sv).
- Asistencia juridica de primer nivel: clasificacion y respuesta a preguntas sobre legislacion administrativa sueca, con derivacion a un profesional cuando proceda; adecuado por el entrenamiento RLVR sobre verificadores de agencia y lenguaje claro.
- Triaje y soporte clinico documental: respuesta a preguntas de MedQA en sueco para profesionales sanitarios, con la advertencia de que no sustituye el criterio medico y debe auditarse el contenido generado.
- Generacion de lenguaje claro (klarspråk) en textos administrativos: reescritura de comunicaciones oficiales para cumplir los criterios de claridad incluidos en los verificadores de entrenamiento.
- Traduccion y localizacion EN-SV en entornos editoriales o institucionales: el modelo obtiene 64,47 en FLORES en-sv zero-shot y 53,96 en WMT24pp, lo que lo hace util para borradores que luego revisa un traductor humano.
- Resumen automatico de actas, informes y documentacion publica en sueco: soportado por el entrenamiento en `swedn` y por la ventana de contexto (no documentada, pero el entrenamiento uso secuencias de 2048 tokens).
- Extraccion de entidades y estructura en documentos administrativos suecos (nombres de organismos, fechas, referencias legales) para pipelines de digitalizacion, gracias a su rendimiento en `suc3`.
- Evaluacion y filtrado de contenido generado en sueco: uso como modelo juez o verificador en pipelines internos, dado su bajo indice de alucinacion y su capacidad de seguir instrucciones.

## Benchmarks y rendimiento

Resultados publicados en la model card (EuroEval sueco; formato zero-shot / few-shot cuando se indica):

| Tarea | Base `gemma-4-12B-it` | v0.5 | v0.6 | v0.6 vs v0.5 |
|---|---|---|---|---|
| Media 27 tareas EuroEval SV | — | 57,21 | 57,43 | +0,22 |
| Media leaderboard 8 tareas few-shot | 57,28 | 59,36 (#1 ≤12B) | 59,11 (#1 ≤12B) | -0,25 |
| `ragtruth-sv` (alucinacion, menor es mejor) | — | 0,64% | 0,44% | -0,20% (31% menos) |
| `multi-ifeval-sv` (0s) | — | 85,60 | 87,87 | +2,27 |
| `suc3` (0s / fs) | — / 78,58 | 55,69 / 75,37 | 58,30 / 76,29 | +2,61 / +0,92 |
| `skolprov` (0s / fs) | — / 45,59 | 63,73 / 65,91 | 65,68 / 65,78 | +1,95 / -0,13 |
| `scala-sv` (0s / fs) | — / 59,78 | 47,57 / 62,16 | 49,06 / 61,75 | +1,49 / -0,41 |
| `swedish-facts` (0s / fs) | — / 32,94 | 25,82 / 28,90 | 26,67 / 27,03 | +0,85 / -1,87 |
| `wmt24pp-en-sv` (0s / fs) | — | 52,10 / 61,78 | 53,96 / 61,21 | +1,86 / -0,57 |
| `flores-en-sv` (0s / fs) | — | 62,74 / 68,27 | 64,47 / 67,85 | +1,73 / -0,42 |
| `swedn` (0s / fs) | — / 38,73 | 36,08 / 36,64 | 36,26 / 36,68 | +0,18 / +0,04 |
| `multi-wiki-qa-sv` (0s / fs) | — / 76,35 | 71,83 / 77,20 | 71,89 / 77,17 | +0,06 / -0,03 |
| `sv-eval quick` (30 sondas × 10 pilares) | — | — | 83,3% (25/30) | 100% en gramatica, derecho, medicina, NLI, Table-RAG y seguridad |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 40-48 GB para secuencias largas.
- Cuantizacion a 8 bits: aproximadamente 12 GB de pesos; a 4 bits: aproximadamente 6-7 GB, aunque no se confirman cuantizaciones oficiales publicadas.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80GB o A100 40GB para precision completa; en consumer, RTX 4090 (24 GB) solo en cuantizacion 8 bits o inferior, y RTX 3090/4080 con cuantizaciones mas agresivas.
- Opciones de despliegue: transformers (soporte confirmado en la model card); vLLM, TGI, llama.cpp u Ollama no se mencionan en la informacion disponible, por lo que su compatibilidad no esta confirmada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-gemma-4-12b-v0.6 | ~12B denso | No disponible | Post-entrenamiento sueco (SFT + GRPO) sobre Gemma 4 | Gemma | Hugging Face |
| google/gemma-4-12B-it (base) | ~12B denso | No disponible | Modelo base multimodal | Gemma | Hugging Face |
| hemma-gemma-4-12b-v0.5 | ~12B denso | No disponible | Version previa del mismo linaje | Gemma | Hugging Face |

No se dispone de datos de benchmarks de terceros (por ejemplo, modelos suecos como GPT-SW3 o Viking) en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas externas.

## Limitaciones y advertencias

- Modelo especializado en sueco e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea inferior al del modelo base.
- El conocimiento inyectado se limita a los dominios del dataset de entrenamiento (Wikipedia sueca, normativa civica, MedQA-SV); fuera de ellos persiste el riesgo de alucinacion, aunque la tasa medida en RAGTruth-sv sea baja (0,44%).
- En varias tareas few-shot el modelo v0.6 empeora ligeramente respecto a v0.5 (por ejemplo, `swedish-facts` -1,87 y `scala-sv` -0,41), lo que sugiere un compromiso entre inyeccion de conocimiento y rendimiento general.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de Google Gemma antes de un despliegue en produccion.
- No se documenta la longitud de contexto real del modelo; el entrenamiento uso secuencias de 2048 tokens, por lo que el rendimiento mas alla de esa longitud no esta validado.
- No se confirma soporte de tool calling, function calling ni modo thinking, lo que limita su uso en pipelines agenticos complejos sin validacion previa.
- El modelo no debe usarse como sustituto de asesoramiento juridico o medico profesional; los contenidos en esos dominios requieren revision humana.
- El numero de descargas es 0 y el repositorio es muy reciente (creado el 2026-12-07), por lo que no existe aun validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6
- Modelo base intermedio: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.5
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.pdf
- Fuente LaTeX del paper: https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.6/blob/main/paper/hemma_swedish_post_training.tex
- Tracker de entrenamiento en vivo: https://learn.renaissancelabs.eu/runs/gemma-4-12b-sv-hemma-v0.6/
- Dataset de QA de Wikipedia sueca: https://huggingface.co/datasets/elliottdury/svenska-wikipedia-qa-small
- Dataset civico y estatutario sueco: https://huggingface.co/datasets/naiss-se/sverige-medborgar-index
- Entornos RL suecos: https://huggingface.co/datasets/naiss-se/svenska-rl
- Verificadores de agencia y RAG: https://huggingface.co/datasets/RenaissanceLabsEU/svenska-agency-rl-v1
