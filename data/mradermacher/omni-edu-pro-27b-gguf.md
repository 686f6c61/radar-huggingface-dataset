# mradermacher/Omni-Edu-Pro-27B-GGUF

## Resumen

Omni-Edu-Pro-27B es un modelo de lenguaje de aproximadamente 26.900 millones de parametros (26.895.998.464 segun los pesos en safetensors) orientado al ambito educativo, concretamente a la tutoria K-12 y a la fundamentacion en curriculos (curriculum-grounding). El modelo original fue desarrollado por el usuario lhpku20010120 y esta publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a la version cuantizada en formato GGUF elaborada por mradermacher, un conocido publicador de cuantizaciones para la comunidad.

La relevancia de esta publicacion radica en que pone a disposicion de equipos con hardware modesto un modelo de ~27B especializado en educacion, con capacidad multimodal (se incluyen ficheros mmproj para el proyector de vision) y un pipeline de aprendizaje por refuerzo (reinforcement-learning, con PPO) segun las etiquetas del repositorio. El paquete de cuantizaciones abarca desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que permite desplegarlo en un rango amplio de configuraciones.

No obstante, conviene senalar que la model card disponible es la generada automaticamente por la herramienta de cuantizacion de mradermacher y no incluye informacion detallada sobre arquitectura, datos de entrenamiento, contexto o benchmarks. Los datos que faltan se indican explicitamente como "no disponible" a lo largo de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal, segun etiquetas y ficheros mmproj) |
| Parametros totales | 26.895.998.464 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | ingles (segun el campo `language: en` de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base se distribuye en safetensors via transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Las etiquetas del repositorio indican `transformers`, `multimodal` y un pipeline de `reinforcement-learning` con `ppo`, lo que sugiere que el modelo base fue ajustado mediante aprendizaje por refuerzo con optimizacion de politica proximal (PPO), presumiblemente para alinear las respuestas con objetivos pedagogicos. La presencia de ficheros `mmproj` (proyector multimodal) confirma que el modelo incorpora capacidad de procesamiento de imagenes ademas de texto.

Respecto a los datos de entrenamiento, solo se conoce la referencia al dataset `lhpku20010120/Omni-Edu-Pro`, sin que se especifiquen el numero de tokens, la composicion del corpus ni los detalles del proceso de RLHF/DPO. Las etiquetas `education`, `k-12`, `tutoring` y `curriculum-grounding` apuntan a un entrenamiento orientado a contenidos curriculares escolares en ingles. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a tutoria educativa.
- Procesamiento multimodal: los ficheros `mmproj` permiten el tratamiento de entradas visuales junto con texto.
- Fundamentacion en curriculos (curriculum-grounding): el modelo esta disenado para alinear sus respuestas con contenidos curriculares K-12.
- Ajuste mediante aprendizaje por refuerzo (PPO), segun las etiquetas del repositorio.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo de razonamiento explicito (thinking mode), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Tutoria personalizada K-12: el modelo puede mantener conversaciones de apoyo al estudiante sobre materias curriculares en ingles, aprovechando su especializacion en educacion y su ajuste por refuerzo para respuestas pedagogicamente alineadas.
- Generacion de material didactico: produccion de ejercicios, explicaciones y resumenes adaptados a distintos niveles educativos, dado el enfasis del modelo en curriculum-grounding.
- Apoyo al profesorado: asistencia en la redaccion de planes de clase y preguntas de evaluacion, integrable en herramientas internas de centros educativos gracias a la licencia Apache 2.0.
- Analisis de material visual educativo: gracias al proyector multimodal (mmproj), el modelo puede procesar imagenes de libros de texto, diagramas o pizarras junto con instrucciones textuales.
- Despliegue local en entornos con recursos limitados: las cuantizaciones Q4_K_S (15,7 GB) y Q4_K_M (16,8 GB) permiten ejecutar el modelo en estaciones de trabajo con una sola GPU de 24 GB, util para prototipos educativos sin dependencia de la nube.
- Investigacion en alineacion educativa: al ser un modelo ajustado con PPO y licencia permisiva, sirve como base para experimentos academicos sobre alineacion pedagogica y evaluacion de respuestas en dominios escolares.
- Chatbots de refuerzo escolar en ingles: integracion en plataformas de aprendizaje para responder dudas de alumnos en conversaciones multi-turno, siempre que se valide previamente la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,2 GB.
  - Q3_K_M: ~13,6 GB.
  - IQ4_XS: ~15,5 GB.
  - Q4_K_M: ~16,8 GB.
  - Q5_K_M: ~19,4 GB.
  - Q6_K: ~22,2 GB.
  - Q8_0: ~28,7 GB.
  - Proyector multimodal adicional: 0,7 GB (Q8_0) o 1,0 GB (f16).
- GPU recomendadas: para Q8_0 se recomienda una GPU de 40 GB o superior (A100 40 GB, A100 80 GB, H100); para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB) con margen para contexto; para Q2_K, GPUs de 16 GB como RTX 4080 o A4000.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4 y Q5; en RTX 4080/4070 Ti (16 GB) con Q2_K o Q3_K_S, con contexto limitado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; para el modelo base en safetensors, vLLM o TGI (no confirmado para esta variante cuantizada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (educacion K-12, ~27B, multimodal) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La model card disponible es la generada automaticamente por el proceso de cuantizacion; no incluye informacion sobre sesgos, datos de entrenamiento ni evaluaciones.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en dominios educativos, las respuestas incorrectas pueden tener impacto directo en el aprendizaje, por lo que se recomienda supervision humana.
- Idioma: el modelo esta declarado unicamente en ingles; su rendimiento en castellano no esta documentado y no deberia asumirse.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el publicador de la cuantizacion no ofrece garantias sobre el modelo base ni sobre la calidad de las cuantizaciones de baja precision (Q2_K, Q3_K_S).
- Las cuantizaciones de baja precision (Q2_K, Q3_K) degradan la calidad; para produccion se recomienda Q4_K_M o superior.
- No hay informacion sobre el proceso de RLHF/PPO mas alla de la etiqueta, por lo que no puede verificarse el grado de alineacion pedagogica.
- El modelo base pertenece a un autor individual (lhpku20010120) sin trayectoria documentada en la informacion disponible; conviene validar su comportamiento antes de integrarlo en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Omni-Edu-Pro-27B-GGUF
- Modelo base: https://huggingface.co/lhpku20010120/Omni-Edu-Pro-27B
- Dataset: https://huggingface.co/datasets/lhpku20010120/Omni-Edu-Pro
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Omni-Edu-Pro-27B-i1-GGUF
- Pagina de descargas del publicador: https://hf.tst.eu/model#Omni-Edu-Pro-27B-GGUF
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
