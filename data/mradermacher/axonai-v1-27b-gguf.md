# mradermacher/AxonAI-v1-27B-GGUF

## Resumen

AxonAI-v1-27B es un modelo de lenguaje de gran tamano desarrollado por AxonDAO, orientado al dominio biomedico y publicado originalmente en formato transformers. Esta ficha cubre la version cuantizada en GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y entornos compatibles con GGUF. El modelo cuenta con 26.895.998.464 parametros totales (aproximadamente 27B) y se distribuye bajo una licencia no especificada en la informacion disponible.

El modelo parte de una base de 27B parametros y ha sido ajustado mediante LoRA segun las etiquetas de la model card, lo que sugiere un proceso de especializacion sobre un modelo base previo orientado a tareas biomedicas y conversacionales. La informacion publica disponible es limitada: no se detallan la arquitectura exacta, la longitud de contexto, el numero de tokens de entrenamiento ni los datos de benchmarks, por lo que muchos campos de esta ficha se marcan como no disponibles.

La relevancia de esta publicacion radica en la disponibilidad de cuantizaciones GGUF estaticas (desde Q2_K hasta Q8_0) que reducen el peso del modelo desde 28,7 GB hasta 11,2 GB, facilitando su despliegue local en GPUs de consumo y en CPU. El repositorio acumula 1828 descargas, lo que indica un interes moderado de la comunidad, aunque con un unico "like".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun la libreria transformers; detalles no publicados) |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en formato transformers/safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base AxonDAO/AxonAI-v1-27B. La libreria declarada es transformers y el modelo se presenta como un transformer de aproximadamente 27B parametros, pero no se especifican el tipo de atencion, la presencia de componentes MoE, SSM o hibridos, ni la configuracion de capas y cabezas. Las etiquetas de la model card indican el uso de LoRA, lo que apunta a un ajuste fino de bajo rango sobre un modelo base previo, presumiblemente orientado al dominio biomedico.

Tampoco se publican datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. La model card del repositorio cuantizado se limita a describir el proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf) y a listar los ficheros GGUF generados. Cualquier afirmacion sobre el entrenamiento mas alla de lo indicado seria especulativa.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y orientado a dialogos multi-turno.
- Dominio biomedico: la etiqueta "biomedical" sugiere especializacion en terminologia y tareas del ambito de la salud y las ciencias de la vida.
- Ajuste mediante LoRA: el modelo base incorpora un adaptador LoRA, lo que indica una especializacion sobre un modelo generalista.
- Idiomas: la model card declara unicamente ingles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" sugiere integracion con infraestructura de inferencia tipo Hugging Face Endpoints.

## Casos de uso

- Asistencia en documentacion biomedica: el modelo puede resumir articulos, informes clinicos o notas de laboratorio en ingles, aprovechando su especializacion declarada en el dominio biomedical.
- Chatbot de apoyo a investigadores: integrado en un asistente conversacional para resolver dudas sobre terminologia medica y biologica, con despliegue local mediante llama.cpp u Ollama.
- Prototipado en entornos con recursos limitados: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB) permiten ejecutar el modelo en una unica GPU de consumo de 24 GB, facilitando pruebas de concepto sin infraestructura en la nube.
- Generacion de borradores de textos cientificos: redaccion asistida de secciones de introduccion o discusion en ingles para publicaciones del ambito biosanitario, con revision humana obligatoria.
- Extraccion de informacion de literatura cientifica: uso del modelo para identificar entidades, relaciones o hallazgos en abstracts y textos completos, siempre con validacion posterior.
- Despliegue en CPU para entornos aislados: la cuantizacion Q2_K (11,2 GB) permite ejecutar el modelo en servidores sin GPU, util para entornos con requisitos de privacidad o sin acceso a hardware acelerado.
- Educacion y formacion: asistente de estudio para estudiantes de medicina o biologia que necesiten explicaciones en ingles sobre conceptos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y ventana de contexto):
  - Q2_K: ~11,2 GB de pesos; con overhead de contexto, ~12-13 GB.
  - Q3_K_S: ~12,2 GB; Q3_K_M: ~13,6 GB; Q3_K_L: ~14,8 GB.
  - IQ4_XS: ~15,5 GB; Q4_K_S: ~15,7 GB; Q4_K_M: ~16,8 GB.
  - Q5_K_S: ~18,8 GB; Q5_K_M: ~19,4 GB.
  - Q6_K: ~22,2 GB.
  - Q8_0: ~28,7 GB.
- GPU recomendadas: para Q4_K_M o superiores, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB; para Q2_K o Q3_K, GPUs de 16 GB como RTX 4080 o A4000.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB con Q2_K o Q3_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone del formato original.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas (contexto, licencia) que permitan una comparativa rigurosa con modelos de tamano similar. Se indica a continuacion una comparacion estructural basica con alternativas de la misma categoria, marcando los campos no verificados.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AxonAI-v1-27B (esta ficha) | ~27B | no disponible | no disponible | GGUF, transformers | Especializado en biomedico, solo ingles |
| Mistral Small 24B | ~24B | no disponible en esta ficha | Apache 2.0 (segun publicacion del autor) | safetensors, GGUF | Modelo generalista, multilingue |
| Gemma 2 27B | ~27B | no disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF | Modelo generalista de Google DeepMind |

La comparativa de rendimiento no puede realizarse al no haberse publicado benchmarks del modelo AxonAI-v1-27B en la informacion disponible.

## Limitaciones y advertencias

- Informacion insuficiente: la model card no detalla arquitectura, contexto, datos de entrenamiento ni licencia, lo que dificulta evaluar su idoneidad para produccion.
- Licencia no especificada: al no indicarse la licencia, no se puede confirmar el uso comercial; se recomienda contactar con AxonDAO antes de cualquier despliegue productivo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano; especialmente critico en el dominio biomedico, donde las respuestas erroneas pueden tener consecuencias graves. Requiere validacion humana y fuentes verificables.
- Limitacion idiomatica: la model card declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto limitado: al no publicarse la longitud de contexto, no se puede asumir una ventana larga; conviene probar con documentos de distinta extension antes de usarlo en tareas de resumen de textos extensos.
- Especializacion biomedica: el ajuste LoRA puede haber reducido el rendimiento en tareas generales fuera del dominio.
- Naturaleza del repositorio: esta ficha describe una cuantizacion de terceros (mradermacher); la calidad final depende del modelo base AxonDAO/AxonAI-v1-27B y del proceso de cuantizacion.
- Fecha de creacion: el repositorio data de 2026-11-26, lo que puede implicar que el modelo base haya sido actualizado o retirado posteriormente.

## Enlaces

- Repositorio Hugging Face (cuantizacion GGUF): https://huggingface.co/mradermacher/AxonAI-v1-27B-GGUF
- Modelo base: https://huggingface.co/AxonDAO/AxonAI-v1-27B
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/AxonAI-v1-27B-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#AxonAI-v1-27B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Web de nethype GmbH: https://www.nethype.de/
