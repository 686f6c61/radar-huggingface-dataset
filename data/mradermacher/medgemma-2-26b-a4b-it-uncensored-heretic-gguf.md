# mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF

## Resumen

`mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF` es una coleccion de cuantizaciones en formato GGUF de un modelo derivado de la familia MedGemma 2, en su variante de 26B con aproximadamente 4B de parametros activos (nomenclatura A4B, indicativa de arquitectura MoE). El modelo ha sido modificado respecto al original mediante tecnicas de "abliteracion" o "decensado" (etiquetas heretic, uncensored, decensored, abliterated) para eliminar total o parcialmente los mecanismos de rechazo de contenido, y esta orientado a razonamiento medico en ingles.

El autor de las cuantizaciones es mradermacher, que publica versiones estaticas en GGUF (x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS) junto con ficheros mmproj para capacidades multimodales. El modelo base es `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`, a su vez derivado de la familia MedGemma de Google.

El interes actual radica en poder ejecutar localmente un modelo medical-reasoning de ~25.000 millones de parametros totales con cuantizacion GGUF y soporte multimodal via mmproj, algo relevante para investigacion clinica, prototipado de asistentes medicos y entornos con requisitos de privacidad donde no es viable enviar datos a APIs externas. La licencia `health-ai-developer-foundations` impone restricciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, inferida de la nomenclatura A4B); detalles exactos no disponibles |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (inferido de la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | health-ai-developer-foundations (otra, con enlace a terminos de Google) |
| Formato de pesos | GGUF (cuantizaciones estaticas) + mmproj GGUF para vision |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. La nomenclatura "26B-A4B" sugiere un transformer con mezcla de expertos (MoE) de aproximadamente 25.200 millones de parametros totales y unos 4.000 millones activos por token, lo que explicaria el tamano del repo (28 GB) frente a los pesos completos. El modelo es una variante "it" (instruction-tuned) de la familia MedGemma 2, especializada en razonamiento medico en ingles, y ha sido sometida a un proceso de "abliteracion" o "decensado" (etiquetas heretic, uncensored, decensored, abliterated) que modifica los pesos para eliminar los comportamientos de rechazo ante solicitudes sensibles.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documenta ninguna innovacion tecnica especifica (atencion lineal, decodificacion especulativa, etc.). El repositorio incluye ficheros mmproj, lo que confirma que el modelo base soporta entrada multimodal (imagenes), probablemente imagenes medicas como radiografias o histopatologia, aunque la model card no detalla el componente de vision.

## Capacidades

- Generacion de texto y razonamiento en dominio medico (medical-reasoning segun etiquetas).
- Capacidades multimodales inferidas por la presencia de ficheros mmproj (entrada de imagenes), aunque no se detalla el tipo de vision soportado.
- Conversacion multi-turno (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Comportamiento "decensado": se eliminan los rechazos habituales ante consultas sensibles, lo que amplia el rango de respuestas pero incrementa el riesgo de contenido inapropiado.
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Investigacion clinica asistida: el modelo puede analizar historiales y literatura medica en ingles para generar resumenes y hipotesis, aprovechando su especializacion medical-reasoning y su capacidad de procesar imagenes via mmproj.
- Prototipado de asistentes medicos en entornos aislados: al ejecutarse en GGUF con llama.cpp u Ollama, permite desplegar un asistente local sin enviar datos de pacientes a servicios externos, cumpliendo requisitos de privacidad.
- Analisis de imagenes medicas en investigacion: los ficheros mmproj habilitan la carga de radiografias, ecografias o laminas histologicas para tareas de descripcion o clasificacion preliminar en entornos de laboratorio.
- Generacion de resumenes de casos clinicos: con contexto conversacional, puede condensar notas de evolucion y resultados de pruebas en informes estructurados en ingles.
- Evaluacion de sesgos y robustez en modelos medicos: al ser una version abliterada, resulta util para estudiar como la eliminacion de rechazos afecta a la seguridad y la calidad de las respuestas en escenarios clinicos sensibles.
- Educacion medica interactiva: simulacion de tutorias o preguntas de razonamiento clinico en ingles, con la advertencia de que las respuestas no sustituyen criterio profesional.
- Investigacion sobre tecnicas de decensado: comparar el comportamiento del modelo original frente a la variante heretic para medir el impacto de la abliteracion en tareas medicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Con Q4_K_M (~15-16 GB para 25B) se requiere aproximadamente 16-18 GB de VRAM; con Q8_0 (~26-27 GB) se necesitan ~28 GB; con Q2_K (~9-10 GB) puede caber en ~10-12 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para cuantizaciones altas (Q8_0, f16); RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente.
- Cabe en GPU consumer: si, en RTX 4090/3090 con cuantizaciones Q4_K_M o inferiores; en GPUs de 12-16 GB solo con Q2_K o Q3_K_S y posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, vLLM (con soporte GGUF experimental), TGI no soporta GGUF directamente.
- Latencia y throughput estimados: no disponibles. Al ser MoE con ~4B activos, el throughput deberia ser superior al de un denso de 25B, pero no hay mediciones publicadas.
- Los ficheros mmproj (0,9 GB en Q8_0 y 1,3 GB en f16) anaden VRAM adicional si se usa la entrada multimodal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF | ~25,2 B totales / ~4 B activos | no disponible | health-ai-developer-foundations | GGUF | Version abliterada, multimodal via mmproj |
| MedGemma 2 26B-A4B-it (original) | ~25,2 B totales / ~4 B activos | no disponible | health-ai-developer-foundations | safetensors | Modelo base sin decensar, con rechazos activos |
| Gemma 2 27B | 27 B densos | 8.192 tokens | Gemma Terms | safetensors, GGUF | Denso, sin especializacion medica |
| Meditron 70B | 70 B densos | 4.096 tokens | Llama 2 | safetensors, GGUF | Especializado en medicina, mucho mayor |

La comparativa directa con el modelo original MedGemma 2 es la mas relevante: la diferencia principal es la eliminacion de rechazos, a costa de potencial perdida de seguridad. Frente a Gemma 2 27B, la variante MoE ofrece menor coste computacional por token a cambio de especializacion medica y menor contexto documentado. No hay datos de rendimiento para comparar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un modelo medico en ingles entrenado probablemente con literatura occidental, puede presentar sesgos hacia poblaciones y practicas clinicas de paises angloparlantes.
- Riesgo de alucinacion: alto en dominio medico, especialmente tras la abliteracion, que puede reducir la calibracion y aumentar la generacion de contenido plausible pero incorrecto.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo.
- Restricciones de licencia: `health-ai-developer-foundations` (terminos de Google) impone condiciones especificas para uso comercial y clinico; es imprescindible revisar el enlace antes de cualquier despliegue en produccion. No es una licencia permisiva tipo Apache o MIT.
- Caveat critico para produccion: el modelo esta decensado/abliterado, por lo que no aplica filtros de seguridad y puede responder a consultas medicas peligrosas o inapropiadas. No debe usarse en atencion clinica real sin supervision humana y controles adicionales.
- Al ser una cuantizacion GGUF estatica, la calidad puede degradarse respecto al modelo en f16, especialmente en cuantizaciones Q2_K y Q3_K.
- No hay informacion sobre el proceso de cuantizacion (imatrix no disponible), lo que puede afectar a la calidad de las cuantizaciones bajas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic
- Pagina de terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Pagina de conveniencia del autor: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-UNCENSORED-heretic-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del autor: https://www.nethype.de/
