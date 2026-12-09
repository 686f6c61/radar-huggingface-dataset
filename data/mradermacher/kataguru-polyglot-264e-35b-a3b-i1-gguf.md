# mradermacher/Kataguru-Polyglot-264E-35B-A3B-i1-GGUF

## Resumen

Kataguru-Polyglot-264E-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por kataguru, publicado originalmente en formato BF16 y cuantizado en GGUF por mradermacher. El nombre indica 264 expertos, 35B de parametros totales y 3B de parametros activos por token, lo que lo situa en la categoria de modelos MoE eficientes en inferencia. El dato real de safetensors confirma 36.537.721.984 parametros totales.

El modelo esta disenado para tareas multilingues (con enfasis en lenguas aglutinantes y de bajos recursos como fines, estonio, hungaro, lituano, letón, islandes, euskera, georgiano, gales y turco), generacion de codigo, tool calling, function calling, razonamiento agentico y RAG cross-lingual. La model card tambien menciona capacidades multimodales y de vision, ademas de matemáticas, STEM y razonamiento.

Esta ficha cubre especificamente la version cuantizada i1-GGUF (imatrix) publicada por mradermacher, que ofrece un rango de cuantizaciones desde Q2_K hasta Q6_K, con tamanos entre 13,7 GB y 30,2 GB. La licencia es Apache 2.0, lo que permite uso comercial. La relevancia actual radica en su combinacion de bajo coste de inferencia (3B activos) con una ventana de contexto y capacidades multilingues poco habituales en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), familia qwen3_5_moe |
| Parametros totales | 36.537.721.984 (36,5B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, fi, et, hu, lt, lv, is, eu, ka, cy, tr |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (version cuantizada); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 264 expertos y 3B de parametros activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso de 36,5B. La etiqueta qwen3_5_moe sugiere que la arquitectura deriva de la familia Qwen 3.5 MoE, aunque no se dispone de detalles oficiales sobre la configuracion exacta de expertos, atencion o normalizacion en la informacion proporcionada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o decodificacion especulativa. La model card menciona capacidades multimodales y de vision, pero no detalla la arquitectura de esas componentes. Las cuantizaciones i1-GGUF de mradermacher usan ficheros imatrix para mejorar la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto y razonamiento general, con etiquetas think para modos de razonamiento explicito.
- Generacion de codigo y tareas de programacion (tags coder, coding).
- Tool calling y function calling para integracion en pipelines y agentes.
- Razonamiento agentico multi-paso y soporte para RAG (incluido RAG cross-lingual).
- Traduccion y capacidades multilingues centradas en lenguas aglutinantes y de bajos recursos (fi, et, hu, lt, lv, is, eu, ka, cy, tr).
- Capacidades multimodales y de vision segun los tags de la model card.
- Matematicas, STEM y razonamiento cuantitativo.
- Modelo "uncensored" segun los tags, con menor filtrado de contenido.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Traduccion automatica entre lenguas aglutinantes: el modelo esta entrenado especificamente para fines, estonio, hungaro, lituano, letón, islandes, euskera, georgiano, gales y turco, lo que lo hace adecuado para traduccion de documentos tecnicos y legales en esos idiomas.
- RAG cross-lingual: permite recuperar documentos en un idioma y responder en otro, util para bases de conocimiento multilingues en empresas con presencia en el norte de Europa y el Caucaso.
- Generacion de codigo en produccion: con soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests en multiples lenguajes.
- Agentes autonomos: el razonamiento multi-paso y el function calling permiten construir agentes que consulten APIs, ejecuten herramientas y resuelvan tareas encadenadas.
- Atencion al cliente multilingue: puede gestionar conversaciones multi-turno en los idiomas soportados, con coste de inferencia reducido gracias a los 3B de parametros activos.
- Analisis de documentos con vision: los tags multimodales sugieren uso en extraccion de informacion de imagenes y documentos escaneados, combinado con razonamiento STEM.
- Asistencia en matematicas y STEM: util para tutoria automatica y resolucion de problemas cuantitativos en entornos educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: i1-Q2_K ~13,7 GB; i1-IQ3_S ~16,2 GB; i1-Q4_K_M ~22,4 GB; i1-Q5_K_M ~26,2 GB; i1-Q6_K ~30,2 GB.
- GPU recomendadas: para cuantizaciones Q4_K_M y superiores se recomienda una GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40GB, H100). Para Q2_K/IQ3_S puede caber en GPUs de 16 GB con offloading parcial.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o inferiores; en GPUs de 16 GB solo con cuantizaciones Q2_K/IQ3 y posible offloading.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. Para el modelo base BF16, vLLM o TGI con soporte MoE.
- Latencia y throughput: no disponibles. Al tener solo 3B de parametros activos, el throughput por token deberia ser notablemente superior al de un modelo denso de 36B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Kataguru-Polyglot-264E-35B-A3B (i1-GGUF) | 36,5B | 3B | no disponible | Apache 2.0 | GGUF |
| Qwen3 MoE (familia de referencia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos densos de ~30-35B | ~30-35B | denso | no disponible | variable | GGUF/safetensors |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas. La comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a alternativas es desconocido.
- La model card no detalla la longitud de contexto soportada, lo que impide planificar cargas con ventanas largas.
- El modelo esta marcado como "uncensored", lo que implica menor filtrado de contenido y mayor riesgo de generar material inapropiado en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan datos sobre mitigaciones.
- La cobertura multilingue se centra en un conjunto concreto de idiomas (fi, et, hu, lt, lv, is, eu, ka, cy, tr); el rendimiento en otros idiomas no esta documentado.
- Las cuantizaciones de baja precision (Q2_K, IQ3) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base kataguru/Kataguru-Polyglot-264E-35B-A3B antes de un despliegue comercial.
- El repo ocupa 287,4 GB, lo que exige planificacion de almacenamiento y ancho de banda para la descarga.

## Enlaces

- Modelo cuantizado: https://huggingface.co/mradermacher/Kataguru-Polyglot-264E-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/kataguru/Kataguru-Polyglot-264E-35B-A3B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Kataguru-Polyglot-264E-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Kataguru-Polyglot-264E-35B-A3B-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
