# mradermacher/Logistes-1.0-GGUF

## Resumen

Logistes-1.0 es un modelo de lenguaje de aproximadamente 1.170 millones de parametros, desarrollado originalmente por Openwist y distribuido en formato GGUF por mradermacher. Se trata de un modelo afinado mediante LoRA y posteriormente fusionado (merged), orientado especificamente a tareas de contabilidad, negocios y uso de herramientas (tool-use). Su tamano compacto lo situa en la categoria de modelos pequenos, aptos para despliegue en hardware de consumo.

El modelo parte de una base no especificada en la informacion disponible y se ha especializado mediante un adaptador LoRA en dominios financieros y de gestion empresarial. La ficha tecnica del repositorio incluye las etiquetas "accounting", "business" y "tool-use", lo que indica un enfoque hacia la automatizacion de flujos contables y la integracion con funciones externas mediante function calling.

La relevancia actual de este modelo radica en su ligereza (poco mas de mil millones de parametros) combinada con una especializacion vertical en un nicho concreto. El repositorio GGUF ofrece un abanico de cuantizaciones desde Q2_K hasta f16, lo que permite ejecutarlo en equipos con recursos limitados. La licencia lfm1.0 impone condiciones especificas que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base no especificada en la informacion disponible) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de tratarse de un transformer de aproximadamente 1.170 millones de parametros. El modelo se ha construido mediante un proceso de afinado con LoRA sobre una base no identificada en la documentacion, seguido de una fusion (merge) del adaptador con los pesos base. Esta tecnica permite especializar un modelo generalista en un dominio concreto sin reentrenar la totalidad de los parametros.

El entrenamiento se ha orientado a tres areas segun las etiquetas del repositorio: contabilidad, negocios y uso de herramientas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal. La informacion sobre el proceso de entrenamiento es, por tanto, muy limitada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Soporte de tool calling / function calling, segun la etiqueta "tool-use" del repositorio.
- Especializacion en tareas contables y de gestion empresarial (etiquetas "accounting" y "business").
- Capacidad de mantener conversaciones multi-turno (etiqueta "conversational").
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- Capacidades multilingues limitadas al ingles segun el campo "language".
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Automatizacion contable: el modelo puede procesar y generar asientos contables, clasificar transacciones y redactar resumenes financieros, aprovechando su especializacion en el dominio contable.
- Asistencia en gestion empresarial: redaccion de informes, correos y documentos internos con terminologia de negocios, adecuado para pymes que necesiten un asistente ligero.
- Integracion de tool calling en flujos financieros: el modelo puede invocar funciones externas para consultar saldos, calcular impuestos o registrar operaciones, gracias a su soporte de function calling.
- Chatbot de atencion al cliente para servicios financieros: conversaciones multi-turno sobre productos contables o fiscales, con la ventaja de su bajo coste de inferencia.
- Extraccion de datos de facturas y documentos: generacion de respuestas estructuradas a partir de texto financiero, util en pipelines de digitalizacion contable.
- Prototipado rapido en entornos con hardware limitado: al ser un modelo de ~1.1B parametros con cuantizaciones desde 0.6 GB, permite desplegar asistentes especializados en portatiles o GPUs de consumo.
- Educacion y formacion en contabilidad: generacion de explicaciones y ejemplos sobre conceptos contables en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB (Q2_K), 0.8 GB (Q4_K_M), 1.3 GB (Q8_0) y 2.4 GB (f16), segun los tamanos de fichero del repositorio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; tarjetas como RTX 3060, RTX 4060 o superiores son mas que suficientes. Para f16, una RTX 4090 o A100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y cualquier runtime compatible con GGUF. El modelo base en safetensors puede servirse con vLLM o TGI si se dispone de los pesos originales.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera una latencia baja en GPU de consumo, pero no hay datos medidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia cualitativa, modelos de tamano similar (aproximadamente 1-1.5B parametros) incluyen Qwen2.5-1.5B, Llama-3.2-1B o SmolLM2-1.7B, pero no se dispone de resultados comparativos de Logistes-1.0 frente a ellos.

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| Logistes-1.0 | ~1.17B | no disponible | lfm1.0 | Contabilidad, negocios, tool-use |
| Qwen2.5-1.5B | ~1.5B | 32K (tipico) | Apache 2.0 | Generalista |
| Llama-3.2-1B | ~1.2B | 128K (tipico) | Llama 3.2 | Generalista |
| SmolLM2-1.7B | ~1.7B | 8K (tipico) | Apache 2.0 | Generalista |

Nota: los datos de los modelos comparativos son orientativos y no proceden de la informacion proporcionada; verificar en sus fichas oficiales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo afinado en un dominio concreto, puede presentar sesgos derivados de los datos de entrenamiento no publicados.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje; especialmente critico en contextos contables donde datos erroneos pueden tener consecuencias legales o financieras.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide garantizar el manejo de documentos largos.
- Limitaciones de idioma: el modelo solo declara soporte de ingles; su rendimiento en castellano no esta garantizado.
- Restricciones de licencia: la licencia lfm1.0 ("other") puede imponer condiciones para uso comercial; es imprescindible revisar el fichero LICENSE antes de desplegarlo en produccion.
- Caveat de produccion: la ausencia de benchmarks publicados y de documentacion sobre el entrenamiento dificulta la evaluacion objetiva de su calidad; se recomienda validacion propia antes de usarlo en entornos criticos.
- El repositorio es una cuantizacion estatica de terceros (mradermacher); no se ofrecen cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Logistes-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Logistes-1.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Logistes-1.0-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
