# mradermacher/medgemma-2-26B-A4B-it-i1-GGUF

## Resumen

medgemma-2-26B-A4B-it-i1-GGUF es una cuantizacion en formato GGUF del modelo google/medgemma-2-26B-A4B-it, publicada por el usuario mradermacher. El modelo base es un modelo medico multimodal desarrollado por Google dentro de la familia Health AI Developer Foundations (HAI-DEF), disenado para tareas de comprension y generacion de contenido clinico a partir de texto e imagenes medicas. Esta version concreta emplea cuantizacion con imatrix (etiquetada como i1) para reducir el peso del modelo manteniendo la mayor calidad posible por tamano.

El modelo base presenta una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.230 millones de parametros totales y alrededor de 4.000 millones de parametros activos por token (de ahi el sufijo A4B), lo que lo situa en la gama de modelos eficientes en inferencia pese a su tamano total. Esta orientado al ambito sanitario: interpretacion de imagenes medicas, respuesta a preguntas clinicas y generacion de texto especializado.

La relevancia de esta ficha radica en que ofrece el modelo medico de Google en un formato cuantizado y ejecutable localmente mediante llama.cpp y herramientas compatibles, lo que facilita su evaluacion por parte de desarrolladores e investigadores sin necesidad de infraestructura de GPU de gran escala. La licencia Health AI Developer Foundations impone condiciones especificas de uso que deben revisarse antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, segun nomenclatura del modelo base (A4B) |
| Parametros totales | 25.233.142.046 (25,23 mil millones) |
| Parametros activos | Aproximadamente 4 mil millones (inferido del sufijo A4B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | Ingles (segun la model card del autor) |
| Licencia | health-ai-developer-foundations (terminos en developers.google.com/health-ai-developer-foundations/terms) |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it emplea una arquitectura de mezcla de expertos (MoE), tal como indica el sufijo A4B de su denominacion, con 25,23 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Esta configuracion permite un coste computacional por token comparable al de un modelo denso de 4B, manteniendo la capacidad representacional de un modelo de 25B. Es un modelo multimodal orientado a vision, ya que la model card del cuantizador indica explicitamente que se trata de un modelo de vision y remite a los ficheros mmproj del repositorio estatico.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Esta version i1-GGUF se ha generado mediante cuantizacion con imatrix (importance matrix), un metodo que pondera la cuantizacion segun la importancia de cada tensor para reducir la perdida de calidad respecto a la cuantizacion estatica. El autor ofrece tambien cuantizaciones estaticas en un repositorio separado.

## Capacidades

- Generacion de texto especializado en el dominio medico.
- Procesamiento de imagenes medicas (modelo multimodal de vision), con ficheros mmproj disponibles en el repositorio estatico del autor.
- Respuesta a preguntas clinicas y conversacion multi-turno (etiqueta conversational).
- Capacidades inferidas del modelo base MedGemma: interpretacion de radiologia, dermatologia y otras modalidades de imagen medica; no confirmadas de forma explicita en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Evaluacion local de modelos medicos: un investigador puede descargar la cuantizacion i1-Q4_K_M (16,9 GB) y ejecutarla en una GPU de consumo para comparar su comportamiento con el modelo original en safetensors, sin necesidad de infraestructura en la nube.
- Prototipado de asistentes clinicos: el modelo puede gestionar conversaciones multi-turno sobre casos clinicos en ingles, sirviendo como base para validar flujos de triaje o anamnesis antes de invertir en despliegues mayores.
- Analisis de imagenes medicas en entornos con recursos limitados: gracias a los ficheros mmproj y a las cuantizaciones de menor tamano (a partir de 8,4 GB en i1-IQ1_S), es posible experimentar con clasificacion o descripcion de imagenes radiologicas en estaciones de trabajo con una sola GPU.
- Educacion medica: generacion de explicaciones y resumenes de conceptos clinicos en ingles para materiales de formacion, con la advertencia de que requiere revision por profesionales.
- Investigacion en cuantizacion: el repositorio incluye el fichero imatrix (0,2 GB), lo que permite a otros desarrolladores generar sus propias cuantizaciones personalizadas y estudiar el impacto de distintas tecnicas en un modelo medico MoE.
- Despliegue en llama.cpp u Ollama para pruebas de latencia: las cuantizaciones i1-Q4_0 (14,6 GB) e i1-Q4_K_M (16,9 GB) permiten medir throughput en hardware de consumo y estimar costes antes de migrar al modelo completo.
- Integracion en pipelines de investigacion clinica: uso del modelo como componente de extraccion de informacion a partir de texto medico en ingles, siempre bajo supervision humana y con las salvaguardas que exige la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 8,4 GB (i1-IQ1_S) y 22,7 GB (i1-Q6_K) para los pesos cuantizados, mas overhead de contexto y, en su caso, del proyector multimodal mmproj.
- Cuantizaciones recomendadas por el autor: i1-Q4_K_M (16,9 GB, "fast, recommended") e i1-Q4_K_S (15,6 GB, "optimal size/speed/quality").
- GPU recomendadas: para las cuantizaciones Q4 y superiores se aconseja una GPU con 24 GB de VRAM (RTX 3090, RTX 4090) o superior; para Q6_K se recomienda A100 o H100. Las cuantizaciones IQ2 e IQ3 (9,4-13,9 GB) pueden caber en GPU de 12-16 GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones hasta Q5_K_M (19,2 GB) con margen ajustado; en RTX 4070 Ti o similar (12-16 GB) con cuantizaciones IQ2/IQ3.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF. El modelo base es compatible con transformers y vLLM, pero esta version cuantizada esta pensada para llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un MoE con aproximadamente 4B parametros activos, se espera un throughput notablemente superior al de un denso de 25B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-i1-GGUF (este) | 25,23B totales / ~4B activos | no disponible | health-ai-developer-foundations | GGUF | Cuantizacion i1 con imatrix de un modelo medico de Google |
| google/medgemma-2-26B-A4B-it | 25,23B totales / ~4B activos | no disponible | health-ai-developer-foundations | safetensors | Modelo base original, mayor precision, requiere mas VRAM |
| mradermacher/medgemma-2-26B-A4B-it-GGUF | 25,23B totales / ~4B activos | no disponible | health-ai-developer-foundations | GGUF | Cuantizaciones estaticas del mismo modelo base |
| Qwen3-30B-A3B (familia) | 30B totales / ~3B activos | no disponible | Apache 2.0 (segun familia Qwen3) | safetensors, GGUF | Alternativa MoE generalista, no especializada en dominio medico |

La comparacion con modelos medicos de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio medico: no debe utilizarse como sustituto del criterio clinico profesional. Cualquier salida debe ser revisada por personal sanitario cualificado.
- Riesgo de alucinacion: inherente a los modelos generativos; en contexto medico el impacto potencial es alto, por lo que se requiere validacion rigurosa.
- Idioma: la model card declara unicamente ingles, lo que limita su uso directo en castellano sin evaluacion adicional.
- Licencia restrictiva: la licencia health-ai-developer-foundations impone condiciones especificas para uso comercial y sanitario; es obligatorio revisar los terminos enlazados antes de cualquier despliegue en produccion.
- Cuantizaciones de baja calidad: el propio autor advierte que i1-IQ1_S es "for the desperate", i1-IQ1_M "mostly desperate" y i1-Q2_K_S "very low quality"; estas versiones no son adecuadas para uso real.
- Perdida de precision por cuantizacion: incluso las cuantizaciones Q4-Q6 pueden degradar el rendimiento en tareas clinicas sensibles respecto al modelo en safetensors; se recomienda evaluar cada cuantizacion en el caso de uso concreto.
- Vision: los ficheros mmproj no estan en este repositorio, sino en el repositorio estatico del autor; hay que descargarlos por separado para usar las capacidades multimodales.
- Sin datos de benchmarks: no hay mediciones publicadas que permitan estimar la perdida de calidad de cada cuantizacion en tareas medicas.
- Fecha de publicacion: el repositorio figura creado en diciembre de 2026; conviene verificar su vigencia y posibles actualizaciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-i1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#medgemma-2-26B-A4B-it-i1-GGUF
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Solicitudes de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Perfil GitHub del autor: https://github.com/mradermacher
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
