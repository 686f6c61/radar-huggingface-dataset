# GistProof-AI/GistProof-12.26

## Resumen

GistProof-12.26 es un modelo de generacion de texto y resumen especializado en documentos legislativos y de politicas publicas, desarrollado por GistProof-AI. Se obtiene por ajuste fino de Qwen/Qwen2.5-7B-Instruct y se distribuye como pesos fusionados en 16 bits (safetensors), lo que permite cargarlo directamente con la libreria transformers sin necesidad de PEFT. Su proposito es destilar textos normativos densos en informes estructurados en tres secciones: resumen ejecutivo, hechos y cifras clave, y banderas de verificacion.

El modelo tiene 7.615.616.512 parametros (aproximadamente 7.600 millones) y esta orientado a un unico idioma, el ingles. El repositorio ocupa 15,2 GB. Su relevancia actual radica en la combinacion de resumen con senales de auditoria (fechas, referencias cruzadas y clausulas de obligacion o prohibicion), un enfoque poco habitual en modelos genericos.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; no se han publicado resultados de benchmarks independientes ni datos detallados de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia Qwen2, base Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (~7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card no lo especifica; el modelo base Qwen2.5-7B-Instruct admite 32.768 tokens) |
| Tipos de cuantizacion | No disponible en el repo; pesos publicados en 16 bits (bfloat16) fusionados. Compatible con cuantizacion via transformers/llama.cpp pero sin versiones GGUF publicadas |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (pesos fusionados, 16 bits) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de la familia Qwen2, heredada de Qwen2.5-7B-Instruct, con pesos fusionados a 16 bits. La model card indica que se trata de un modelo "merged", es decir, un ajuste fino cuyos adaptadores se han integrado en los pesos base antes de publicarlos, por lo que no requiere peft en inferencia.

El entrenamiento se realizo sobre el dataset FiscalNote/billsum, orientado a resumen de proyectos de ley estadounidenses. La model card reporta una perdida de entrenamiento de 0,5616, una perdida de validacion de 0,5021, un tiempo de entrenamiento de aproximadamente 5,3 minutos y un pico de VRAM de 27,3 GB. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ninguna otra fase de alineamiento adicional. Tampoco se describen innovaciones tecnicas propias mas alla del formato de salida estructurado en tres secciones.

## Capacidades

- Generacion de texto y resumen extractivo-abstractivo de documentos legislativos y de politicas.
- Produccion de salida estructurada en tres bloques: resumen ejecutivo estilo CRS, hechos y cifras clave, y banderas de verificacion.
- Extraccion de metricas cuantitativas, fechas, plazos e identificadores presentes en el documento fuente.
- Generacion de senales de auditoria: fechas y plazos, referencias cruzadas a provisiones externas y clausulas de obligacion o prohibicion.
- Conversacion multi-turno mediante plantilla de chat heredada de Qwen2.5-Instruct.
- Procesamiento en un solo idioma (ingles); no se declara capacidad multilingue.
- No se documenta soporte de tool calling, function calling, modo agente, vision ni audio.

## Casos de uso

- Resumen de proyectos de ley para equipos de asuntos publicos: el modelo transforma el texto integro de un bill en un resumen ejecutivo con agencias responsables y requisitos estatutarios, reduciendo el tiempo de lectura previa a una reunion.
- Deteccion de plazos y obligaciones en contratos y normativa interna: la seccion de banderas de verificacion resalta fechas, plazos y clausulas de obligacion o prohibicion que requieren revision humana, lo que facilita el triaje documental en departamentos legales.
- Elaboracion de briefs ejecutivos para direccion: la salida en tres secciones se puede volcar directamente en plantillas corporativas de informes, al estar disenada para consumo por parte de no juristas.
- Revision de cumplimiento normativo (compliance): las referencias cruzadas extraidas permiten construir listas de verificacion de provisiones externas a consultar antes de aprobar un documento.
- Enriquecimiento de pipelines de analisis documental: al cargarse con transformers y ser compatible con text-generation-inference y endpoints, puede integrarse en un servicio que reciba PDFs legislativos y devuelva el resumen estructurado.
- Indexacion y busqueda semantica de corpus legales: los resumenes generados sirven como representacion comprimida de cada documento para alimentar un motor de busqueda o un sistema RAG sobre legislacion.
- Formacion y evaluacion interna: equipos de investigacion pueden usar el modelo como referencia para estudiar la calidad de resumenes con banderas de verificacion frente a lineas base genericas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento (0,5616) y validacion (0,5021), junto con metricas de coste de entrenamiento (aprox. 5,3 minutos, 27,3 GB de VRAM pico). No hay datos de MMLU, HumanEval, GSM8K, ROUGE ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits (bfloat16): aproximadamente 15-16 GB solo para los pesos, mas margen para KV cache y activaciones; en la practica se recomienda disponer de 20-24 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para despliegue sin restricciones; una RTX 4090 (24 GB) es suficiente para inferencia en 16 bits con documentos de longitud moderada.
- Cabida en GPU de consumo: si cabe en RTX 4090 (24 GB) y, con cuantizacion a 8 o 4 bits (no publicada oficialmente, pero factible con herramientas estandar), podria ejecutarse en GPUs de 12-16 GB como RTX 4080 o 4070 Ti.
- Opciones de despliegue: transformers (metodo previsto por el autor), text-generation-inference (etiqueta text-generation-inference presente en el repo) y endpoints compatibles; llama.cpp u Ollama requeririan conversion previa a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GistProof-12.26 | ~7,6 mil millones | No disponible (base: 32.768) | Resumen legislativo con banderas de verificacion | Apache-2.0 | Hugging Face, 3 descargas, 0 likes |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | ~7,6 mil millones | 32.768 tokens | Instrucciones generales, multilingue | Apache-2.0 | Hugging Face, ampliamente utilizado |
| GistProof-Commercial (segun model card) | No disponible | No disponible | Resumen y verificacion | Apache-2.0 | Referenciado en la model card como nombre del modelo |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento de GistProof-12.26 frente a su base ni frente a otros modelos de resumen.

## Limitaciones y advertencias

- Idioma unico: solo ingl procede del ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Entrenamiento limitado a billsum: el dominio de ajuste son proyectos de ley estadounidenses, por lo que el rendimiento puede degradarse en normativa de otras jurisdicciones o en documentos tecnicos no legislativos.
- Riesgo de alucinacion: al ser un modelo generativo de 7,6 mil millones de parametros, puede inventar cifras, fechas o referencias cruzadas; las banderas de verificacion no sustituyen la revision humana.
- Datos de entrenamiento no detallados: no se documenta el numero de tokens ni la composicion exacta del dataset, lo que dificulta evaluar sesgos y cobertura.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a la linea base.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion del modelo base (© Alibaba Cloud) y del dataset billsum.
- Repositorio con uso minimo (3 descargas, 0 likes) y creado el mismo dia de la ficha: no hay senales de comunidad ni de mantenimiento.
- La model card llama al modelo "GistProof-Commercial" mientras el ID del repositorio es GistProof-12.26; conviene verificar la nomenclatura en produccion.
- Ausencia de versiones cuantizadas oficiales: el despliegue en hardware modesto exige conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/GistProof-AI/GistProof-12.26
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de ajuste fino: https://huggingface.co/datasets/FiscalNote/billsum
