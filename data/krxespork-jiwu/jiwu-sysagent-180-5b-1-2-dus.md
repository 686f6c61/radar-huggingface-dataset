# KRxEspork-JiWu/JiWu-SysAgent-180.5b-1.2-DUS

## Resumen

JiWu-SysAgent-180.5b-1.2-DUS es un modelo de lenguaje de gran tamano (180.500 millones de parametros) publicado por el colectivo KRxEspork-JiWu en Hugging Face. Se trata de un fine-tune del modelo JiWu-SysAgent-1.1-Ultra-150.5b, orientado, segun su nomenclatura, a tareas de agente de sistema (SysAgent) y especializado en chino tradicional con enfasis en Taiwan. La ficha se publica bajo licencia Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en la plataforma.

El modelo se distribuye en formato compatible con la libreria transformers y declara compatibilidad con endpoints, lo que facilita su despliegue en infraestructuras de inferencia gestionadas. La informacion publica disponible es muy limitada: no se detallan la arquitectura interna, la composicion del dataset de entrenamiento ni resultados de benchmarks, por lo que esta ficha recoge lo que consta en la model card y en los metadatos del repositorio, marcando explicitamente como "no disponible" todo aquello que no se ha publicado.

Su relevancia actual radica en el nicho al que apunta: modelos de gran escala afinados para flujos de agente y para el idioma chino tradicional, un segmento con menos oferta que el chino simplificado o el ingles. No obstante, la ausencia de documentacion tecnica y de evaluaciones publicas limita seriamente su evaluacion objetiva antes de un despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base JiWu-SysAgent-1.1-Ultra-150.5b) |
| Parametros totales | 180,5 mil millones (180.5B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), con especializacion declarada en chino tradicional y Taiwan |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (compatible con transformers; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo. Por el nombre y el tamano (180,5B) se trata de un transformer de gran escala, pero se desconoce si emplea mezcla de expertos (MoE), atencion lineal u otras variantes. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

El unico dato tecnico verificable es que se trata de un fine-tune del modelo KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b, lo que implica un incremento de parametros respecto al base (de 150,5B a 180,5B) y una especializacion orientada a tareas de agente de sistema. No se dispone de informacion sobre la innovacion tecnica que justifica ese incremento de tamano ni sobre el proceso de ajuste.

## Capacidades

- Generacion de texto en chino, con especializacion declarada en chino tradicional y variante de Taiwan.
- Orientacion a tareas de agente de sistema (SysAgent), segun la nomenclatura del modelo.
- Compatibilidad con la libreria transformers y con endpoints de inferencia.
- No consta soporte explicito de tool calling ni de function calling en la informacion disponible.
- No consta soporte de vision, audio ni modo de razonamiento extendido (thinking mode).
- No consta capacidad multilingue mas alla del chino.

## Casos de uso

- Asistencia tecnica en chino tradicional: el modelo puede gestionar conversaciones de soporte dirigidas a usuarios de Taiwan, aprovechando su especializacion idiomatica declarada, aunque la falta de datos sobre contexto maximo impide garantizar conversaciones multi-turno largas.
- Automatizacion de tareas de sistema: por su orientacion SysAgent, encaja en flujos donde un agente ejecuta acciones sobre un entorno (gestion de ficheros, consultas a APIs internas) siempre que se valide su comportamiento con pruebas propias, dado que no hay benchmarks publicos.
- Generacion de contenido editorial en chino tradicional: redaccion y reescritura de textos para publicos de Taiwan, con revision humana obligatoria por el riesgo de alucinacion inherente a los modelos de lenguaje.
- Prototipado de asistentes conversacionales regionales: util para equipos que necesitan un modelo base en chino tradicional sobre el que construir productos verticales, aunque el acceso restringido y el tamano exigen planificacion de infraestructura.
- Investigacion sobre fine-tuning de gran escala: su condicion de fine-tune de un modelo de 150,5B lo hace interesante como objeto de estudio de tecnicas de ajuste y escalado, no como modelo de produccion inmediata.
- Traduccion y localizacion zh-TW: apoyo en la adaptacion de contenidos del chino simplificado al tradicional, con supervision editorial para corregir terminologia regional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de 180,5B en precision FP16 requeriria del orden de 360 GB de VRAM, y en cuantizacion de 8 bits alrededor de 180 GB; en 4 bits, en torno a 90-100 GB. Estas cifras son estimaciones generales y no proceden de la model card.
- GPU recomendadas: para FP16, multiples A100 80GB o H100 80GB en configuracion multi-GPU; para cuantizaciones agresivas, podria plantearse en una unica GPU de 80-96 GB, sin confirmacion oficial.
- Cabe en GPU de consumo: no de forma realista en una sola GPU de consumo (RTX 4090 con 24 GB) salvo cuantizaciones muy agresivas y con degradacion probable; no hay datos publicados al respecto.
- Opciones de despliegue: transformers (libreria declarada); no consta soporte verificado de vLLM, llama.cpp, Ollama o TGI, aunque vLLM y TGI suelen cubrir arquitecturas transformer estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparacion cuantitativa fiable. A continuacion se comparan unicamente caracteristicas verificables de la ficha con alternativas de gran escala de codigo abierto.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Acceso |
|---|---|---|---|---|---|
| JiWu-SysAgent-180.5b-1.2-DUS | 180,5B | no disponible | Apache 2.0 | zh | restringido (gated) |
| Qwen2.5-72B | 72B | 128K (segun model card publica) | Apache 2.0 (variantes) | multilingue | abierto |
| Llama 3.1 70B | 70B | 128K (segun model card publica) | licencia Llama | multilingue | abierto con condiciones |
| DeepSeek-V3 | 671B totales (MoE) | 128K (segun model card publica) | licencia propia | multilingue | abierto |

La comparacion de rendimiento no es posible porque el modelo no publica benchmarks. Los datos de los modelos alternativos corresponden a sus fichas publicas y se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de documentacion tecnica: no es posible evaluar su calidad real frente a alternativas.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a la adopcion y puede limitar la reproducibilidad.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de gran escala; sin evaluaciones publicas no puede acotarse su magnitud.
- Sesgos conocidos: no documentados; la especializacion en chino tradicional de Taiwan puede introducir sesgos regionales no evaluados.
- Limitacion idiomatica: solo declara chino; su uso en castellano u otros idiomas no esta respaldado por la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (JiWu-SysAgent-1.1-Ultra-150.5b) antes de desplegar en produccion.
- Requisitos de hardware elevados: 180,5B parametros implican infraestructura multi-GPU para precision completa, con costes operativos significativos.
- Falta de datos sobre tool calling y contexto: no puede confirmarse su idoneidad para pipelines de agentes complejos sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-180.5b-1.2-DUS
- Modelo base: https://huggingface.co/KRxEspork-JiWu/JiWu-SysAgent-1.1-Ultra-150.5b
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
