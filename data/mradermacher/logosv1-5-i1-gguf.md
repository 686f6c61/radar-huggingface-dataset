# mradermacher/LOGOSv1.5-i1-GGUF

## Resumen

LOGOSv1.5-i1-GGUF es la colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base LOGOS-Hub/LOGOSv1.5, un modelo de lenguaje científico de tipo mixture-of-experts (MoE) y autoregresivo. El modelo original está orientado al razonamiento científico y cubre dominios como ADN, ARN, proteínas, anticuerpos, moléculas, retrosíntesis y ciencia de materiales, según los metadatos de la model card.

El repositorio reúne cuantizaciones con método imatrix (etiquetadas como i1) en un rango que va desde IQ1_S (7,7 GB) hasta Q6_K (28,6 GB), lo que permite ejecutar el modelo en hardware muy diverso, desde equipos de escritorio con GPU de consumo hasta servidores. El modelo base declara 34.660.610.688 parámetros según los metadatos del Hub, aunque al ser MoE el número de parámetros activos no está disponible.

Su relevancia radica en que ofrece una vía práctica de despliegue local de un modelo especializado en ciencias biológicas y químicas con licencia CC-BY-4.0, permisible para uso comercial con atribución, y con 6.042 descargas registradas en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) autoregresiva; detalles internos (número de capas, expertos, atención) no disponibles |
| Parámetros totales | 34.660.610.688 (según metadatos del Hub) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | imatrix (i1): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (más archivo imatrix para crear cuantizaciones propias) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base está en formato transformers |

## Arquitectura y entrenamiento

El modelo base LOGOSv1.5 es un modelo de lenguaje científico autoregresivo con arquitectura de mezcla de expertos (MoE), según las etiquetas de la model card: mixture-of-experts y autoregressive. Los metadatos del Hub indican 34.660.610.688 parámetros totales. No se dispone de información sobre el número de capas, el tamaño de la dimensión oculta, el número de expertos, la estrategia de enrutamiento ni la longitud de contexto máxima.

Tampoco se han publicado detalles sobre el corpus de entrenamiento (número de tokens, composición del dataset), el proceso de alineación (RLHF, DPO u otros) ni innovaciones técnicas específicas. Este repositorio concreto no entrena el modelo: mradermacher aplica cuantización con pesos de importancia calculados mediante imatrix (fichero LOGOSv1.5.imatrix.gguf de 0,5 GB), lo que produce cuantizaciones i1 de mayor fidelidad que las estáticas equivalentes. Existe además un repositorio paralelo con cuantizaciones estáticas: mradermacher/LOGOSv1.5-GGUF. La model card menciona que es un modelo de visión y que los ficheros mmproj, si existen, residen en el repositorio estático.

## Capacidades

- Generación de texto y razonamiento científico en dominios de biología molecular (ADN, ARN, proteínas, anticuerpos), química (moléculas, retrosíntesis) y ciencia de materiales, según las etiquetas de la model card.
- Formato conversacional, por la etiqueta conversational del Hub.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidad de visión declarada en la model card (los ficheros mmproj, si existen, están en el repositorio estático).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta language.
- Otras capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Análisis de secuencias biológicas asistido por lenguaje: plantear preguntas en inglés sobre secuencias de ADN, ARN o proteínas y obtener explicaciones o resúmenes funcionales, aprovechando la especialización del modelo en estos dominios.
- Soporte a la predicción de estructura y función de proteínas: generar hipótesis textuales sobre dominios, motivos o interacciones a partir de descripciones, como apoyo a pipelines de bioinformática que requieren explicaciones legibles.
- Diseño asistido de anticuerpos: consultas sobre regiones variables, CDR y estrategias de humanización, integradas en herramientas internas de investigación que necesiten resúmenes técnicos en inglés.
- Planificación de rutas de retrosíntesis: proponer descomposiciones retrosintéticas preliminares y discutir alternativas de reactivos, útil como borrador inicial para químicos antes de validación experimental.
- Exploración de ciencia de materiales: consultar propiedades y estrategias de síntesis en inglés para cribado preliminar de candidatos, combinado con bases de datos externas.
- Despliegue local de un asistente científico en servidor: usar la cuantización Q4_K_M (21,3 GB) o Q5_K_M (24,8 GB) en una GPU de 24-32 GB para experimentación con datos sensibles sin salida a servicios externos.
- Evaluación comparativa de cuantizaciones: emplear el archivo imatrix y las distintas variantes para medir en pipelines propios el compromiso entre tamaño, velocidad y calidad en tareas científicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio de cuantizaciones no incluye tablas de evaluación (MMLU, HumanEval, GSM8K ni específicos de dominios científicos), y no se dispone de datos del modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización elegida; aproximadamente el tamaño del fichero más el contexto y el overhead. Referencias: IQ1_S ~7,7 GB, IQ2_M ~11,8 GB, IQ3_M ~15,6 GB, Q4_K_M ~21,3 GB, Q5_K_M ~24,8 GB, Q6_K ~28,6 GB.
- GPU recomendadas: para Q4_K_M y superiores, GPU de 24 GB (RTX 4090, RTX 3090) o profesionales (A10, L4, A100, H100); para cuantizaciones IQ2/IQ3, GPU de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) o inferencia parcial en CPU.
- Cabe en GPU de consumo: sí, con cuantizaciones IQ1 a IQ3 en tarjetas de 8-16 GB, y con Q4_K_M/Q5_K_M en tarjetas de 24 GB; en configuraciones con poca VRAM puede recurrirse a offload a RAM mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en formato transformers puede servirse con vLLM o TGI si existe soporte para su arquitectura MoE (no disponible en la información).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de modelos comparables del mismo tamaño ni de la misma especialización científica con datos verificables (parámetros activos, contexto, benchmarks). Se incluye el modelo base como referencia directa:

| Modelo | Parámetros totales | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| LOGOSv1.5-i1-GGUF (este) | 34,66 B | GGUF cuantizado (i1/imatrix) | CC-BY-4.0 | Hugging Face, 6.042 descargas |
| LOGOS-Hub/LOGOSv1.5 (base) | 34,66 B | transformers (safetensors, presumiblemente) | CC-BY-4.0 | Hugging Face |
| LOGOSv1.5-GGUF (cuantizaciones estáticas) | 34,66 B | GGUF estático | CC-BY-4.0 | Hugging Face |
| Otros modelos científicos comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentación sobre sesgos en la información proporcionada.
- Riesgo de alucinación: no evaluado; como modelo generativo, puede producir afirmaciones científicas plausibles pero incorrectas, especialmente en cuantizaciones de muy baja precisión (IQ1, Q2) que el propio autor califica como «for the desperate» o «very low quality».
- Limitaciones de idioma: el modelo está etiquetado únicamente en inglés; no hay garantía de calidad en castellano.
- Limitaciones de contexto: la longitud de contexto no está disponible, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario citar autoría y mantener el aviso de licencia.
- Caveats para producción: las cuantizaciones i1 de baja precisión degradan la calidad; se recomienda Q4_K_M o superior para tareas críticas. La model card advierte de que es un modelo de visión y que los ficheros mmproj, si existen, están en el repositorio estático, por lo que el soporte multimodal en este repositorio puede ser incompleto. El repositorio ocupa 372,1 GB en total, lo que exige planificar el almacenamiento. Los parámetros activos del MoE no se han publicado, por lo que el coste real de cómputo por token es incierto.

## Enlaces

- Repositorio Hugging Face (cuantizaciones imatrix): https://huggingface.co/mradermacher/LOGOSv1.5-i1-GGUF
- Modelo base: https://huggingface.co/LOGOS-Hub/LOGOSv1.5
- Repositorio de cuantizaciones estáticas: https://huggingface.co/mradermacher/LOGOSv1.5-GGUF
- Página de resumen del modelo en hf.tst.eu: https://hf.tst.eu/model#LOGOSv1.5-i1-GGUF
- Guía de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Preguntas frecuentes y solicitudes de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica comparativa de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Perfil de nicoboss: https://huggingface.co/nicoboss
