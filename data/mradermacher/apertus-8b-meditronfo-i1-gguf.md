# mradermacher/Apertus-8B-MeditronFO-i1-GGUF

## Resumen

Apertus-8B-MeditronFO-i1-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo EPFLiGHT/Apertus-8B-MeditronFO, un modelo de lenguaje de 8.053.338.176 parametros (~8,05 B) especializado en dominio medico y clinico, desarrollado por EPFLiGHT y cuantizado por mradermacher. El modelo original se entrena sobre el dataset EPFLiGHT/fully-open-meditron y se distribuye bajo licencia Apache 2.0, lo que lo convierte en una alternativa completamente abierta para aplicaciones sanitarias.

La relevancia de esta publicacion radica en que ofrece cuantizaciones con imatrix (denominadas i1) que cubren desde 2,1 GB (IQ1_S) hasta 6,7 GB (Q6_K), permitiendo ejecutar un modelo medico de 8 B en GPUs de consumo y en CPU. El repositorio ocupa 95,0 GB e incluye 24 variantes de cuantizacion mas el fichero imatrix para generar cuantizaciones propias.

El modelo esta orientado a conversaciones en ingles (unico idioma declarado en los metadatos) y su pipeline en el Hub aparece como "no disponible". No se han publicado en la informacion disponible datos sobre arquitectura interna, longitud de contexto ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun library_name: transformers) |
| Parametros totales | 8.053.338.176 (~8,05 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-IQ3_XXS, i1-Q2_K, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-IQ4_XS, i1-Q3_K_L, i1-IQ4_NL, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en transformers/safetensors |
| Tamano del repositorio | 95,0 GB |
| Cuantizacion minima / maxima | 2,1 GB (IQ1_S) / 6,7 GB (Q6_K) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base EPFLiGHT/Apertus-8B-MeditronFO mas alla de que se carga mediante la libreria transformers, lo que sugiere una arquitectura de tipo transformer decoder-only. El modelo se presenta como una variante Meditron de la familia Apertus, orientada a dominio medico y clinico, y se entrena sobre el dataset EPFLiGHT/fully-open-meditron, cuyo contenido, numero de tokens y composicion no se especifican en la model card.

No se documentan en la informacion proporcionada detalles sobre tecnicas de alineacion (RLHF, DPO), datos de preentrenamiento, innovaciones tecnicas como decodificacion especulativa o atencion lineal, ni hiperparametros de entrenamiento. Las cuantizaciones i1 se generan con imatrix (importance matrix) y se basan en la conversion desde el formato Hugging Face (convert_type: hf), con output_tensor_quantised: 1. El autor indica que las cuantizaciones IQ suelen ser preferibles a cuantizaciones no-IQ de tamano similar, y que las variantes Q4_K_S y Q4_K_M son las recomendadas para equilibrio entre tamano, velocidad y calidad.

## Capacidades

- Generacion de texto conversacional en ingles, con orientacion a contenido medico y clinico (tags: medical, clinical, healthcare, medical-llm).
- Capacidad de mantener conversaciones multi-turno (tag conversational), aunque la longitud de contexto no esta documentada.
- Especializacion en dominio sanitario derivada del dataset fully-open-meditron; se desconoce el alcance exacto de capacidades clinicas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos (language: en).
- Capacidades especiales (vision, audio, modo pensamiento): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de consulta clinica en ingles: el modelo, especializado en dominio medico, puede responder preguntas de pacientes o profesionales en conversaciones multi-turno; su tamano de 8 B permite desplegarlo en infraestructura local para proteger datos sensibles.
- Triaje y clasificacion de sintomas: integrado en un chatbot de atencion primaria, el modelo puede recoger sintomas y sugerir niveles de urgencia, siempre con supervision humana y sin sustituir diagnostico profesional.
- Resumen de historiales clinicos: con las cuantizaciones Q5_K_M o Q6_K (5,9-6,7 GB) puede procesar notas clinicas y generar resumenes estructurados en ingles, aprovechando su dominio de entrenamiento sanitario.
- Soporte a la documentacion medica: generacion de borradores de informes, explicaciones para pacientes o material formativo, revisados posteriormente por personal sanitario.
- Investigacion en NLP clinico: como modelo completamente abierto (Apache 2.0) y con dataset publico, sirve de base para experimentos reproducibles en procesamiento de lenguaje clinico y para fine-tuning adicional.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_S (3,8 GB) o Q4_K_S (4,8 GB) permiten ejecutar el modelo en GPUs de consumo o incluso en CPU con llama.cpp, habilitando pruebas locales de asistentes medicos sin conexion.
- Educacion y simulacion de casos clinicos: el modelo puede generar escenarios de practica o preguntas tipo examen en ingles para estudiantes de medicina, con la advertencia de revisar la exactitud de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): aproximadamente 2,1 GB con i1-IQ1_S; 3,8 GB con i1-IQ3_S; 4,8 GB con i1-Q4_K_S; 5,2 GB con i1-Q4_K_M; 6,7 GB con i1-Q6_K. Hay que anadir el espacio para la cache KV, que depende de la longitud de contexto (no documentada).
- GPU recomendadas: para las cuantizaciones Q4_K_M o Q5_K_M, una RTX 3060 de 12 GB, RTX 4070 de 12 GB o RTX 4090 de 24 GB permiten ejecutar el modelo con contexto amplio; en entornos de servidor, A100 o H100 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas con 6-8 GB o mas usando cuantizaciones IQ3/IQ4; con 4-6 GB solo caben las variantes IQ2 y Q3 pequenas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Apertus-8B-MeditronFO-i1-GGUF (este) | ~8,05 B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en dominio medico, solo ingles |
| EPFLiGHT/Apertus-8B-MeditronFO | ~8,05 B | no disponible | Apache 2.0 | transformers/safetensors | Modelo base sin cuantizar del que deriva este |
| Apertus-8B-MeditronFO-GGUF (mradermacher) | ~8,05 B | no disponible | Apache 2.0 | GGUF (estaticas) | Cuantizaciones estaticas, sin imatrix |
| Otros LLM medicos de ~8 B (p. ej. Meditron-7B) | ~7 B | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparativa con alternativas de la misma categoria no puede completarse con datos verificados: la informacion proporcionada solo cubre el modelo base y la version de cuantizaciones estaticas del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al estar entrenado solo en ingles y en dominio medico, es probable que presente sesgos derivados de los datos clinicos utilizados.
- Riesgo de alucinacion: relevante en un modelo medico; las respuestas clinicas deben validarse siempre por profesionales sanitarios.
- Limitaciones de contexto o idioma: el modelo solo declara soporte de ingles; la longitud de contexto no esta documentada, lo que dificulta planificar casos de uso con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el uso en contexto clinico real exige cumplir normativas sanitarias y de proteccion de datos (por ejemplo, RGPD en la UE).
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 tienen calidad muy reducida segun el propio autor ("for the desperate", "very low quality"); se recomienda Q4_K_M o superior para uso real. El pipeline del Hub figura como "no disponible" y no hay benchmarks publicados que permitan estimar el rendimiento.
- Al ser una cuantizacion de terceros (mradermacher), conviene verificar la fidelidad respecto al modelo base EPFLiGHT/Apertus-8B-MeditronFO antes de desplegar en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Apertus-8B-MeditronFO-i1-GGUF
- Modelo base: https://huggingface.co/EPFLiGHT/Apertus-8B-MeditronFO
- Dataset de entrenamiento: https://huggingface.co/datasets/EPFLiGHT/fully-open-meditron
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/Apertus-8B-MeditronFO-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#Apertus-8B-MeditronFO-i1-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Web del autor (nethype GmbH): https://www.nethype.de/
