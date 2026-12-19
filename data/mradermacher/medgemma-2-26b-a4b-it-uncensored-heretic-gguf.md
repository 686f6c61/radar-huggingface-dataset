# mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF

## Resumen

`mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF` es una colección de cuantizaciones GGUF del modelo `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`, una variante "abliterated" (sin mecanismos de rechazo) de un modelo médico de la familia Gemma 2. El nombre indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones activos por token, orientada a razonamiento médico y conversación en inglés.

El modelo base deriva de MedGemma, la línea de modelos médicos publicada por Google bajo la licencia Health AI Developer Foundations. La variante "UNCENSORED-heretic" elimina las capas de rechazo del modelo instruct original, lo que permite respuestas sin filtros de seguridad en dominios clínicos o sensibles. Esta ficha corresponde únicamente a la conversión a GGUF realizada por mradermacher, que facilita la ejecución local con llama.cpp, Ollama y otros motores compatibles.

La relevancia de esta publicación radica en que ofrece cuantizaciones reproducibles desde Q2_K (10,7 GB) hasta Q8_0 (27 GB), además de ficheros `mmproj` para el proyector multimodal, lo que permite desplegar un modelo médico de gran tamaño en hardware de consumo o en servidores con GPUs de gama media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el nombre del modelo (A4B indica ~4B activos) |
| Parametros totales | 25.233.142.046 (~25,2B) segun metadatos del Hub |
| Parametros activos | ~4B (inferido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (other) |
| Formato de pesos | GGUF (con ficheros mmproj para vision) |

## Arquitectura y entrenamiento

El modelo base es una variante de MedGemma 2 con arquitectura de mezcla de expertos, tal como sugiere el sufijo `A4B` (aproximadamente 4.000 millones de parámetros activos sobre un total de 25.200 millones). La model card del repositorio no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documenta la innovación técnica concreta respecto al MedGemma original.

La publicación de mradermacher es una conversión estática a GGUF del checkpoint `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`, que a su vez es una versión "abliterated" del modelo médico instruct. El proceso de abliteration elimina direcciones de activación asociadas al rechazo, de modo que el modelo responde a peticiones que el modelo original rechazaría. La conversión incluye ficheros `mmproj` (proyector multimodal) en Q8_0 y f16, lo que indica que el modelo base conserva capacidad de visión. No se dispone de información sobre el proceso de cuantización más allá de los tipos publicados y las notas de calidad de la model card.

## Capacidades

- Generacion de texto en ingles con orientacion medica y de razonamiento clinico.
- Razonamiento medico multi-paso (tags: medical, medical-reasoning).
- Capacidad multimodal (vision) mediante los ficheros `mmproj` incluidos.
- Conversacion multi-turno (tag: conversational).
- Respuestas sin filtros de rechazo gracias a la variante "uncensored/heretic/abliterated".
- Compatible con endpoints de inferencia (tag: endpoints_compatible).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento estructurado (etiquetas think).

## Casos de uso

- Asistente de documentacion clinica: el modelo puede resumir historiales, notas de evolucion y resultados de pruebas en ingles, aprovechando su entrenamiento medico y su ventana conversacional para mantener contexto entre turnos.
- Analisis de imagenes medicas en local: los ficheros `mmproj` permiten procesar radiografias o imagenes dermatologicas en un entorno sin conexion, util en investigacion o entornos con requisitos de privacidad.
- Investigacion en seguridad de modelos medicos: la variante abliterated permite estudiar el comportamiento de un modelo sin filtros de rechazo, comparando respuestas con la version original para evaluar riesgos.
- Generacion de preguntas y casos clinicos para formacion: el modelo puede producir escenarios de simulacion y preguntas de examen en ingles, con la ventaja de no rechazar temas sensibles como toxicologia o salud mental.
- Prototipado de chatbots medicos en hardware de consumo: con cuantizaciones Q4_K_M (16,9 GB) o Q3_K_M (13,4 GB) puede ejecutarse en GPUs de 16-24 GB, ideal para pruebas de concepto.
- Extraccion y estructura de informacion de literatura medica: el modelo puede resumir articulos y extraer entidades clinicas en pipelines de procesamiento por lotes con llama.cpp.
- Evaluacion comparativa de cuantizaciones: la publicacion ofrece 11 niveles de cuantizacion, lo que permite medir el impacto de la compresion en tareas medicas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~10,7 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,4 GB
  - Q3_K_L: ~13,9 GB
  - IQ4_XS: ~14,2 GB
  - Q4_K_S: ~15,6 GB
  - Q4_K_M: ~16,9 GB
  - Q5_K_S: ~18,1 GB
  - Q5_K_M: ~19,2 GB
  - Q6_K: ~22,7 GB
  - Q8_0: ~27,0 GB
  - Proyector multimodal: ~0,9 GB (Q8_0) o ~1,3 GB (f16)
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M o Q5_K_M; A100 40/80 GB o H100 para Q8_0 y contextos largos; GPUs de 16 GB (RTX 4080, 4070 Ti Super) para Q3_K_M o Q4_K_S con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con Q4_K_M, Q5_K_M o Q6_K; en GPUs de 16 GB con Q3_K_M o Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier motor compatible con GGUF; los ficheros `mmproj` requieren soporte multimodal de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser MoE con ~4B activos, el throughput deberia ser superior al de un modelo denso de 25B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| medgemma-2-26B-A4B-it-UNCENSORED-heretic (GGUF) | ~25,2B totales / ~4B activos | No disponible | health-ai-developer-foundations | Hugging Face (GGUF) |
| MedGemma original (familia) | Variable (4B y 27B en la familia) | No disponible | health-ai-developer-foundations | Hugging Face |
| Gemma 2 27B IT | 27B densos | 8K (segun documentacion publica de Gemma 2) | Gemma Terms of Use | Hugging Face |
| Llama 3.1 8B Instruct | 8B densos | 128K | Llama 3.1 Community License | Hugging Face |

La comparativa se limita a caracteristicas estructurales; no hay datos de benchmarks en la informacion proporcionada para comparar rendimiento real. La principal diferencia frente al MedGemma original es la eliminacion de filtros de rechazo y el formato GGUF listo para inferencia local.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" elimina los mecanismos de rechazo del modelo original; puede generar contenido medico peligroso, consejos clinicos incorrectos o respuestas inapropiadas sin advertencia.
- Riesgo de alucinacion elevado en un dominio donde los errores tienen consecuencias graves; no debe usarse como sustituto de diagnostico o tratamiento profesional.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La licencia health-ai-developer-foundations impone restricciones de uso; es necesario revisar los terminos en el enlace oficial antes de cualquier despliegue comercial o clinico.
- La model card no documenta la longitud de contexto, los datos de entrenamiento ni los benchmarks, lo que dificulta evaluar su calidad real.
- El proceso de abliteration puede degradar capacidades generales del modelo respecto al original.
- Los ficheros `mmproj` requieren versiones recientes de llama.cpp con soporte multimodal; no todos los motores GGUF los manejan.
- El tamano del repositorio (184,9 GB) incluye todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF
- Pagina de descargas: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
