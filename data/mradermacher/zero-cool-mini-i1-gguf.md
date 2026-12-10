# mradermacher/Zero-Cool-Mini-i1-GGUF

## Resumen

Zero-Cool-Mini-i1-GGUF es la distribucion en formato GGUF del modelo Zero-Cool-Mini, publicada por mradermacher a partir de los pesos originales de kshitijthakkar. Se trata de un modelo conversacional de aproximadamente 26.070 millones de parametros (26B) que incorpora innovaciones arquitectonicas poco habituales: etiquetas que apuntan a loop-transformer, decodificacion especulativa (speculative-decoding) y multi-token prediction (MTP), ademas de un perfil de uso orientado a seguridad, red-team, coding, MLOps y tool-use.

El modelo base esta marcado como "in-testing", lo que sugiere que es una version experimental. La model card original esta en ingles y el unico idioma declarado es el ingles. La licencia es "other", es decir, no es una licencia estandar de codigo abierto, por lo que conviene revisar los terminos del modelo base antes de cualquier uso comercial.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones imatrix (i1) en un rango muy amplio de tamanos, desde IQ1_S (8,7 GB) hasta Q6_K (23,6 GB), lo que permite desplegar un modelo de 26B en hardware de consumo con perdida controlada de calidad. El repositorio incluye ademas un archivo imatrix para generar cuantizaciones propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con innovaciones tipo loop-transformer, decodificacion especulativa y multi-token prediction (segun etiquetas de la model card) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; cuantizaciones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF (cuantizado); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas de la model card, que mencionan loop-transformer, dspark, speculative-decoding y mtp (multi-token prediction). Un loop-transformer implica reutilizacion de capas o iteracion sobre representaciones internas, mientras que MTP y la decodificacion especulativa apuntan a optimizar el throughput de generacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El modelo base se publica bajo el identificador kshitijthakkar/Zero-Cool-Mini y esta marcado como "in-testing". La model card del repositorio GGUF es fundamentalmente una ficha de cuantizacion de mradermacher, con la metodologia habitual de este autor: cuantizaciones ponderadas con imatrix para mejorar la calidad relativa en cada tamano. No se aportan detalles adicionales sobre el proceso de entrenamiento original.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y coding, segun las etiquetas de la model card.
- Tool calling y function calling (etiqueta tool-use).
- Uso en escenarios de agentes y razonamiento multi-paso.
- Capacidades orientadas a seguridad y red-team (etiquetas security y red-team).
- Aplicaciones de MLOps.
- Capacidades multilingues limitadas al ingles declarado.
- No se confirma soporte de vision en la informacion disponible, aunque la model card menciona que "es un modelo de vision" y remite los archivos mmproj al repositorio estatico; no se puede verificar su disponibilidad ni alcance.

## Casos de uso

- Red-team automatizado de sistemas: el modelo puede generar prompts adversariales y analizar respuestas para identificar debilidades en clasificadores o filtros, dado su perfil declarado de seguridad.
- Asistencia a desarrolladores en tareas de coding: generacion y revision de codigo en pipelines de integracion, apoyandose en tool calling para consultar documentacion o ejecutar pruebas.
- Automatizacion de operaciones MLOps: interpretacion de logs, generacion de scripts de despliegue y diagnostico de fallos en pipelines, con contexto conversacional multi-turno.
- Agentes con uso de herramientas: el soporte de tool-use permite construir asistentes que consulten APIs, bases de datos o sistemas de tickets en flujos multi-paso.
- Analisis de seguridad de configuraciones: revision de ficheros de infraestructura y deteccion de malas practicas, integrado en revisiones de codigo.
- Despliegue local en hardware de consumo: gracias a las cuantizaciones i1 de 8,7 a 23,6 GB, puede ejecutarse en estaciones de trabajo con GPU consumer para tareas de prototipado y pruebas sin depender de la nube.
- Evaluacion comparativa de tecnicas de decodificacion: util para investigadores que quieran estudiar el comportamiento de loop-transformers y decodificacion especulativa en un modelo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: aproximadamente 9-11 GB para IQ1/IQ2, 12-14 GB para IQ3, 15-18 GB para Q4, 19-21 GB para Q5 y 24 GB o mas para Q6_K (tamanos de fichero de 8,7 a 23,6 GB, mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M con contexto moderado; RTX 3090 o 4080 (16 GB) para IQ3 o Q4_K_S; A100/H100 para despliegues de mayor throughput o contexto largo.
- Cabe en GPU consumer: si, en modelos con 16-24 GB de VRAM usando cuantizaciones IQ3 a Q5; las cuantizaciones IQ1/IQ2 permiten incluso GPUs de 12 GB con calidad reducida.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF; no se indica compatibilidad con vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zero-Cool-Mini-i1-GGUF | 26B | no disponible | other | GGUF | Modelo experimental con loop-transformer, MTP y decodificacion especulativa |
| Alternativas de ~24-32B en GGUF | no disponible | no disponible | no disponible | GGUF | No se dispone de datos verificables en la informacion proporcionada para establecer una comparacion rigurosa |

No se dispone de informacion suficiente para comparar este modelo con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Modelo marcado como "in-testing": puede presentar inestabilidad, comportamiento inconsistente o cambios sin aviso.
- Licencia "other": es imprescindible revisar los terminos del modelo base antes de cualquier uso comercial.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- No se publican datos de sesgos, evaluaciones de seguridad ni resultados de benchmarks.
- Las cuantizaciones de menor tamano (IQ1, IQ2, Q2_K) degradan la calidad de forma notable; la propia model card las califica como "for the desperate" o "very low quality".
- El repositorio pesa 311,6 GB en total; conviene descargar unicamente la cuantizacion necesaria.
- No se confirma la disponibilidad de archivos mmproj para vision en este repositorio; se remiten al repositorio estatico.
- La fecha de creacion del repositorio (2026) es posterior a la fecha actual de referencia habitual, lo que conviene tener en cuenta al evaluar su vigencia.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Zero-Cool-Mini-i1-GGUF
- Modelo base: https://huggingface.co/kshitijthakkar/Zero-Cool-Mini
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Zero-Cool-Mini-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Zero-Cool-Mini-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
