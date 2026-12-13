# keptn/medgemma-2-26b-a4b-ktq

## Resumen

keptn/medgemma-2-26b-a4b-ktq es una cuantizacion del modelo medico google/medgemma-2-26B-A4B-it, publicada por el usuario keptn. Se trata de una version comprimida del modelo base de Google orientada a inferencia eficiente en hardware AMD RDNA4 mediante la libreria radiance y el formato de cuantizacion KTQ (ktq-v1) combinado con EXL3 (exl3-v3). El modelo base es un Mixture of Experts (MoE) de 26 mil millones de parametros totales con aproximadamente 4 mil millones de parametros activos por token, disenado para tareas medicas multimodales (texto, vision e imagen/video).

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos medicos especializados, arquitecturas MoE eficientes en computo y tecnicas de cuantizacion avanzada para desplegar modelos grandes en GPUs de consumo o estaciones de trabajo con ROCm. El repositorio incluye etiquetas que apuntan a decodificacion especulativa (dflash, speculative-decoding), lo que sugiere optimizaciones adicionales de latencia sobre la cuantizacion base.

El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face. La licencia declarada es health-ai-developer-foundations, heredada del modelo base de Google, lo que impone restricciones especificas para uso comercial y clinico que deben revisarse antes de cualquier despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, segun etiquetas del modelo base (gemma4, moe, vision, video) |
| Parametros totales | 26 mil millones (26B) |
| Parametros activos | aproximadamente 4 mil millones (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KTQ (ktq-v1) combinado con EXL3 (exl3-v3) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | cuantizacion KTQ/EXL3 para la libreria radiance (no safetensors estandar ni GGUF) |

## Arquitectura y entrenamiento

El modelo base google/medgemma-2-26B-A4B-it es un Mixture of Experts de tipo transformer con 26B de parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. Las etiquetas del repositorio indican capacidades multimodales (vision y video) ademas de texto, coherentes con la linea MedGemma de Google orientada a aplicaciones medicas. La arquitectura exacta, el numero de tokens de entrenamiento, la composicion del dataset y si se aplico RLHF o DPO no estan disponibles en la informacion proporcionada.

Esta version concreta no reentrena el modelo: aplica una cuantizacion post-entrenamiento en formato KTQ (ktq-v1) con EXL3 (exl3-v3), pensada para la libreria radiance y aceleracion en GPUs AMD RDNA4 con ROCm. Las etiquetas dflash y speculative-decoding sugieren que el paquete esta preparado para decodificacion especulativa, una tecnica que acelera la generacion prediciendo varios tokens con un modelo borrador y verificandolos con el modelo principal. No se dispone de detalles sobre el algoritmo de cuantizacion, los niveles de bits empleados ni la calibracion utilizada.

## Capacidades

- Generacion de texto y razonamiento en dominio medico, heredadas del modelo base MedGemma.
- Procesamiento de imagenes medicas y vision (etiqueta vision), asi como posible soporte de video (etiqueta video).
- Capacidades multimodales de imagen-texto orientadas a interpretacion de estudios y documentacion clinica.
- Inferencia cuantizada optimizada para hardware AMD RDNA4 con ROCm.
- Soporte de decodificacion especulativa (etiquetas dflash y speculative-decoding) para reducir latencia.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistencia a la lectura de imagenes medicas: el modelo puede recibir una radiografia o imagen diagnostica junto con una consulta en texto y generar una descripcion estructurada, aprovechando su naturaleza multimodal para apoyar la revision preliminar por parte de personal clinico.
- Generacion de informes clinicos borrador: a partir de notas y hallazgos, el modelo puede redactar borradores de informes que el profesional revisa y firma, reduciendo tiempo administrativo.
- Busqueda y resumen de literatura medica: con contexto de texto largo, el modelo puede resumir articulos o guias clinicas y extraer recomendaciones, util para equipos de investigacion.
- Formacion y simulacion clinica: el modelo puede actuar como interlocutor en escenarios de preguntas y respuestas medicas para estudiantes, siempre bajo supervision docente.
- Despliegue en estaciones de trabajo con GPU AMD: gracias a la cuantizacion KTQ/EXL3 y ROCm, el modelo puede ejecutarse en equipos RDNA4 sin depender de GPUs NVIDIA, lo que facilita pilotos en infraestructura existente.
- Prototipado de triaje documental: clasificacion y extraccion de datos de historiales y formularios medicos en pipelines internos, con revision humana obligatoria antes de cualquier decision clinica.
- Investigacion en eficiencia de inferencia: el paquete sirve como banco de pruebas para medir el impacto de KTQ/EXL3 y decodificacion especulativa en latencia y calidad frente al modelo base sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; con 26B de parametros totales, la cuantizacion KTQ/EXL3 reduce el peso respecto a FP16 (que requeriria aproximadamente 52 GB solo para pesos), pero el nivel de bits concreto no se especifica.
- GPU recomendadas: el repositorio apunta a GPUs AMD RDNA4 (por ejemplo, Radeon RX 9000 series o Radeon Pro basadas en RDNA4) con ROCm; no se confirma soporte en NVIDIA.
- Cabe en GPU de consumo: probablemente si en GPUs RDNA4 de gama alta con suficiente VRAM, aunque el requisito exacto no esta documentado.
- Opciones de despliegue: libreria radiance (indicada en el repositorio); no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; las etiquetas de decodificacion especulativa sugieren optimizaciones, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keptn/medgemma-2-26b-a4b-ktq | 26B totales / ~4B activos (MoE) | no disponible | health-ai-developer-foundations | gated en Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 26B totales / ~4B activos (MoE) | no disponible | health-ai-developer-foundations | no disponible en la informacion proporcionada |
| Alternativas medicas de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de uso medico: no debe emplearse como sustituto del juicio clinico ni para diagnostico autonomo; requiere supervision de profesionales sanitarios.
- Licencia health-ai-developer-foundations: impone condiciones especificas para uso comercial y clinico que deben revisarse y aceptarse antes de cualquier despliegue.
- Acceso restringido (gated): es necesario solicitar y obtener acceso en Hugging Face, lo que limita la reproducibilidad inmediata.
- Riesgo de alucinacion: como todo modelo generativo, puede producir afirmaciones clinicas incorrectas con aparente seguridad; se recomienda verificacion factual.
- Cuantizacion post-entrenamiento: KTQ/EXL3 puede degradar la precision respecto al modelo base, especialmente en tareas de razonamiento medico o vision fina; no se han publicado evaluaciones de la perdida de calidad.
- Ecosistema limitado: depende de la libreria radiance y hardware AMD RDNA4 con ROCm; no se confirma compatibilidad con herramientas estandar como vLLM o llama.cpp.
- Idiomas y contexto: no disponibles; no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta.
- Datos de entrenamiento y sesgos: no disponibles; no se puede evaluar la representatividad poblacional del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/medgemma-2-26b-a4b-ktq
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Licencia health-ai-developer-foundations: no disponible en la informacion proporcionada
- Paper, blog o demo del modelo base: no disponible en la informacion proporcionada
