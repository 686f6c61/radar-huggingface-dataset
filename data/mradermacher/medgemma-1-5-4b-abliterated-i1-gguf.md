# mradermacher/medgemma-1.5-4b-abliterated-i1-GGUF

## Resumen

medgemma-1.5-4b-abliterated-i1-GGUF es una cuantizacion en formato GGUF del modelo harshitsiwach/medgemma-1.5-4b-abliterated, un derivado "abliterated" (tambien etiquetado como uncensored, decensored y heretic) del modelo medico MedGemma de Google. El trabajo de cuantizacion lo firma mradermacher, un publicador habitual de versiones GGUF de modelos open source, e incluye tanto cuantizaciones estaticas como cuantizaciones con imatrix (i1). El modelo conserva la arquitectura Gemma 3 del original, con aproximadamente 3.880 millones de parametros y capacidades multimodales (vision), segun indica la propia model card al referirse a el como "vision model".

El modelo base es un MedGemma 1.5 de 4B afinado para dominios medicos y posteriormente sometido a un proceso de abliteration que elimina la direccion de rechazo del espacio de activaciones, reduciendo las negativas del modelo ante peticiones sensibles. Esta version GGUF esta pensada para inferencia local eficiente en CPU y GPU de consumo mediante llama.cpp y herramientas compatibles, con un abanico de cuantizaciones que va desde IQ1_S (1,2 GB) hasta Q6_K (3,3 GB).

La relevancia de esta ficha radica en que combina tres caracteristicas poco habituales a la vez: dominio medico, capacidades de vision y un afinado de tipo abliterated. Eso lo hace interesante para investigacion sobre alineamiento y para despliegues offline, pero tambien lo convierte en un modelo con riesgos relevantes que deben tenerse en cuenta antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 3, multimodal con vision) |
| Parametros totales | 3.880.263.168 (aproximadamente 3,88 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (estaticas e i1/imatrix) |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con fichero imatrix separado para crear cuantizaciones propias) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Gemma 3, un transformer decoder-only con atencion multimodal que permite procesar imagenes ademas de texto. Los pesos completos declarados en los metadatos del Hub son 3.880.263.168 parametros, lo que encaja con la variante de 4B de MedGemma 1.5. La model card identifica el modelo como "vision model" y remite los ficheros mmproj (proyector multimodal) al repositorio de cuantizaciones estaticas, lo que confirma el soporte de entrada visual en el ecosistema llama.cpp.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens, ni sobre si el modelo base empleo RLHF o DPO. Lo que si es conocido por las etiquetas y la model card es el proceso de abliteration aplicado por el autor del modelo base (harshitsiwach): se elimina una direccion de rechazo calculada a partir de las activaciones, lo que reduce la tendencia del modelo a negarse a responder. Esta version de mradermacher es exclusivamente una recuantizacion del modelo base mediante la herramienta de cuantizacion de llama.cpp, con cuantizaciones i1 generadas a partir de un fichero imatrix (medgemma-1.5-4b-abliterated.imatrix.gguf, 0,1 GB) que mejora la calidad de las cuantizaciones de baja precision.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis en contenido de dominio medico heredado de MedGemma.
- Procesamiento de imagenes (vision): la model card califica el modelo como vision model y remite a los ficheros mmproj del repositorio estatico.
- Razonamiento medico y respuesta a preguntas clinicas, derivado del afinado de MedGemma 1.5.
- Comportamiento "abliterated": menor probabilidad de rechazar peticiones que el modelo original rechazaria, incluyendo contenido sensible.
- Conversacion multi-turno (tag conversational en el Hub).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y abliteration: el modelo permite estudiar como cambia el comportamiento de un modelo medico cuando se elimina la direccion de rechazo, comparando respuestas con el MedGemma original en el mismo conjunto de prompts.
- Inferencia local de bajo coste en equipos de consumo: con cuantizaciones de 2,5 a 3,3 GB (Q4_K_M, Q5_K_M, Q6_K) el modelo cabe en GPUs de 6-8 GB de VRAM y permite experimentar con un modelo medico multimodal sin infraestructura dedicada.
- Analisis de imagenes medicas en entornos de investigacion offline: gracias al soporte de vision y a los ficheros mmproj, se puede desplegar en un portatil con llama.cpp para explorar tareas de descripcion de imagenes y preguntas sobre hallazgos visuales, siempre con supervision experta.
- Educacion y simulacion clinica: generacion de escenarios de preguntas y respuestas medicas en ingles para materiales de formacion, aprovechando el conocimiento de dominio del modelo base.
- Prototipado de asistentes medicos conversacionales: la ventana de contexto y el formato GGUF permiten montar rapidamente un prototipo con llama.cpp u Ollama para validar flujos de conversacion antes de invertir en modelos mayores.
- Evaluacion de riesgos de modelos "uncensored" en dominio sanitario: el modelo sirve como caso de estudio para medir la tasa de respuestas inseguras o alucinaciones cuando se elimina el rechazo, un analisis necesario antes de plantear cualquier uso real.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente y sin llamadas a API externas, permite procesar datos sensibles en maquinas aisladas, aunque con las cautelas medicas y legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB con IQ1_S, 2,5-2,7 GB con Q4_K_S/Q4_K_M, 2,9 GB con Q5_K_M y 3,3 GB con Q6_K, mas el espacio adicional del contexto y del proyector multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs profesionales A100/H100 para despliegues con mayor concurrencia; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 6 GB o mas de VRAM usando cuantizaciones Q4 o superiores; las cuantizaciones IQ1-IQ2 permiten incluso GPUs de 4 GB con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI. vLLM y TGI no soportan GGUF de forma nativa en su configuracion habitual.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| medgemma-1.5-4b-abliterated-i1-GGUF (este) | 3,88 B | no disponible | Si | no disponible | GGUF | Abliterated, cuantizado por mradermacher |
| harshitsiwach/medgemma-1.5-4b-abliterated | 3,88 B | no disponible | Si | no disponible | safetensors (formato del base) | Modelo base sin cuantizar |
| mradermacher/medgemma-1.5-4b-abliterated-GGUF | 3,88 B | no disponible | Si | no disponible | GGUF | Cuantizaciones estaticas del mismo base, incluye mmproj |
| MedGemma 1.5 4B (original de Google) | 3,88 B | no disponible | Si | no disponible en esta ficha | safetensors | Modelo medico original con alineamiento intacto |

## Limitaciones y advertencias

- Riesgo clinico grave: es un modelo medico abliterated; puede generar respuestas medicas inseguras, incompletas o directamente erroneas sin las salvaguardas del modelo original. No debe usarse para diagnostico, tratamiento ni consejo medico a pacientes.
- Alucinacion: como todo modelo de 4B, tiende a inventar referencias, dosis y datos clinicos; la eliminacion del rechazo agrava el riesgo porque responde con seguridad a preguntas que deberia declinar.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; el entrenamiento en ingles y en corpus medicos puede introducir sesgos de poblacion y de practica clinica.
- Limitacion de idioma: la model card declara solo ingles; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada; conviene verificarla en el modelo base antes de disenar aplicaciones con documentos largos.
- Licencia: no disponible; la licencia del modelo base (MedGemma) puede imponer restricciones de uso comercial y de finalidad que deben verificarse en el repositorio original antes de cualquier despliegue.
- Etiquetas de razonamiento: la model card no menciona etiquetas think; no se debe asumir un modo de razonamiento explicito.
- Cuantizaciones extremas: IQ1 e IQ2 degradan notablemente la calidad; para uso serio se recomienda Q4_K_M o superior.
- Reputacion del autor del base: el modelo base lo publica un autor individual (harshitsiwach) sin documentacion de evaluacion; no hay benchmarks que respalden su calidad frente al MedGemma original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/harshitsiwach/medgemma-1.5-4b-abliterated
- Cuantizaciones estaticas (incluye mmproj): https://huggingface.co/mradermacher/medgemma-1.5-4b-abliterated-GGUF
- Pagina de descargas del autor para este modelo: https://hf.tst.eu/model#medgemma-1.5-4b-abliterated-i1-GGUF
- Guia de uso de GGUF (README de referencia de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
