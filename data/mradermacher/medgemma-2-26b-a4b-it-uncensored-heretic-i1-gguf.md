# mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF

## Resumen

`medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF` es una cuantizacion en formato GGUF, generada con el metodo i1 (imatrix) por el usuario mradermacher, del modelo `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`. El nombre sugiere un derivado de la familia MedGemma 2 de Google orientado al ambito medico, con un ajuste "uncensored/heretic" que elimina o relaja las restricciones de rechazo del modelo base, y con una arquitectura MoE de 26B parametros totales y unos 4B activos por token (segun la nomenclatura A4B).

El repositorio contiene unicamente pesos cuantizados en GGUF (tamano total de 80,0 GB repartidos en multiples ficheros), pensados para inferencia local con llama.cpp y derivados. No incluye informacion sobre licencia, idiomas ni pipeline en los metadatos del Hub, y no se han publicado resultados de benchmarks en la informacion disponible.

Su relevancia practica es limitada pero concreta: permite ejecutar en hardware de consumo o en servidores modestos un modelo de la familia MedGemma 2 con decodificacion MoE eficiente, aunque el ajuste "uncensored" introduce riesgos relevantes en un dominio tan sensible como la medicina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun nomenclatura A4B del nombre del modelo; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (aproximadamente 25,2B, segun metadatos del Hub) |
| Parametros activos | Aproximadamente 4B (deducido del sufijo A4B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL (small), Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizacion i1 / imatrix) |

## Arquitectura y entrenamiento

La model card del repositorio es practicamente un volcado de metadatos de la herramienta de cuantizacion (quantize_version 2, output_tensor_quantised 1, convert_type hf) y una lista de cuantizaciones generadas. Indica explicitamente que se trata de "weighted/imatrix quants" del modelo `xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic`, es decir, cuantizaciones ponderadas con matriz de importancia (imatrix) para reducir la perdida de calidad respecto a cuantizaciones naive.

La arquitectura subyacente corresponde a la del modelo original MedGemma 2 26B A4B, que por la nomenclatura es un transformer con mezcla de expertos (MoE) de aproximadamente 25,2B parametros totales y unos 4B activos por token. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, proceso de alineacion (RLHF, DPO) ni innovaciones tecnicas especificas del modelo base. El sufijo "it" indica ajuste por instrucciones y "UNCENSORED-heretic" sugiere un proceso de abliteracion o ajuste para eliminar comportamientos de rechazo.

## Capacidades

- Generacion de texto conversacional en el ambito medico, heredada del modelo base MedGemma 2.
- Razonamiento y respuesta a preguntas clinicas, segun el dominio del modelo original.
- Ajuste por instrucciones (variante "it").
- Comportamiento "uncensored": el modelo tiende a no rechazar peticiones que el modelo base rechazaria, lo que incluye potencialmente contenido medico sensible o inapropiado.
- Soporte de conversaciones multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints compatibles (tag `endpoints_compatible`).
- Capacidades multilingues: no disponibles.
- Tool calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes medicos en investigacion: el modelo puede ejecutarse en una GPU de consumo o en CPU con llama.cpp gracias a las cuantizaciones Q4_K_M o Q5_K_M, permitiendo experimentar con respuestas clinicas sin depender de APIs externas.
- Evaluacion de sesgos y seguridad en modelos medicos: al ser una variante "uncensored", resulta util como caso de estudio para medir como cambia la tasa de rechazo y la calidad de las respuestas al eliminar las salvaguardas del modelo base.
- Generacion de resumenes de historiales clinicos en entornos aislados: el modelo puede procesar notas medicas y producir resumenes estructurados en despliegues on-premise donde no se permite enviar datos a la nube, siempre que se valide la calidad y seguridad de las salidas.
- Educacion y simulacion de casos clinicos: investigadores pueden usar el modelo para generar escenarios de pacientes simulados o preguntas de examen medico, aprovechando el conocimiento del dominio de MedGemma 2.
- Extraccion de informacion de literatura biomedica: el modelo puede emplearse para tareas de lectura y sintesis de articulos en pipelines de investigacion, con verificacion humana obligatoria.
- Chatbot interno de consulta sobre guias clinicas: con cuantizaciones medias (Q4_K_M, Q5_K_M) puede desplegarse con llama.cpp o vLLM-compatible servers para responder preguntas frecuentes de personal sanitario en un entorno controlado.
- Benchmarking de cuantizaciones i1: el repositorio ofrece 25 variantes de cuantizacion del mismo modelo, lo que permite comparar calidad frente a tamano en un caso real de MoE medico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantizacion. Para Q4_K_M, aproximadamente 15-16 GB; para Q5_K_M, unos 18-19 GB; para Q6_K, unos 21-22 GB; para Q8 o equivalentes no listados, mas de 25 GB. Las cuantizaciones IQ2/IQ3 pueden bajar de 10-12 GB con perdida notable de calidad.
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_M o Q6_K; RTX 3090 (24 GB) similar; A100 40/80 GB o H100 para cuantizaciones altas y mayor contexto; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y GPUs de 16 GB con cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o vLLM con soporte GGUF experimental). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Al ser un MoE con unos 4B activos, se espera un throughput superior al de un modelo denso de 25B, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF | ~25,2B totales, ~4B activos (MoE) | No disponible | No disponible | No disponible | GGUF en Hugging Face |
| xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic | ~25,2B totales, ~4B activos (MoE) | No disponible | No disponible | No disponible | Pesos originales en Hugging Face |
| MedGemma 2 26B A4B (modelo base de Google) | ~25,2B totales, ~4B activos (MoE) | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Hugging Face (familia MedGemma) |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- El ajuste "UNCENSORED-heretic" elimina o relaja las salvaguardas del modelo base, lo que en un dominio medico implica un riesgo alto de respuestas inseguras o inapropiadas. No debe usarse en produccion clinica sin revision humana y controles adicionales.
- Riesgo de alucinacion: como cualquier LLM, puede inventar dosis, diagnosticos o referencias. En medicina esto es especialmente grave.
- La licencia no esta declarada en el repositorio; antes de cualquier uso comercial o distribucion es imprescindible verificar la licencia del modelo original MedGemma 2 y del ajuste intermedio.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- La longitud de contexto no esta documentada; las cuantizaciones GGUF pueden requerir ajustes especificos para contextos largos.
- Las cuantizaciones IQ1/IQ2 pueden degradar significativamente la calidad; no se recomiendan para tareas medicas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.
- El tamano del repo (80,0 GB) implica descargar multiples ficheros; conviene seleccionar solo la cuantizacion deseada.
- No se han publicado benchmarks ni evaluaciones de seguridad del ajuste.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/medgemma-2-26B-A4B-it-UNCENSORED-heretic-i1-GGUF
- Modelo original cuantizado: https://huggingface.co/xtools-at/medgemma-2-26B-A4B-it-UNCENSORED-heretic
