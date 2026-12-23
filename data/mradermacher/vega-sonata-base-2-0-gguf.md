# mradermacher/vega-sonata-base-2.0-GGUF

## Resumen

Vega Sonata Base 2.0 es un modelo de lenguaje de tipo base desarrollado por aiqlick-ab y distribuido en formato GGUF por mradermacher. Se trata de un modelo de aproximadamente 8.950 millones de parametros (8,95B) orientado al dominio de recursos humanos y reclutamiento, segun las etiquetas de la model card (hr, recruitment), y entrenado mediante preentrenamiento continuado (continued-pretraining) sobre un modelo base. Soporta sueco (sv) e ingles (en) y se publica bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que mradermacher ofrece cuantizaciones estaticas listas para usar en llama.cpp y entornos compatibles con GGUF, lo que facilita el despliegue en hardware de consumo. El repositorio incluye tambien ficheros mmproj (multi-modal supplement), lo que sugiere soporte de entrada multimodal en el modelo original, aunque la informacion disponible no detalla la naturaleza exacta de esa capacidad. El modelo se distribuye como base model, es decir, sin ajuste instruccional, por lo que su uso en produccion requerira tecnicas de prompting o fine-tuning adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer, segun metadatos de transformers) |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas) y safetensors en el modelo base original |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo pertenece a la familia de transformers y que se ha obtenido mediante preentrenamiento continuado (continued-pretraining) a partir de un modelo base. Las etiquetas de la model card lo identifican como base-model y lo asocian a los dominios de recursos humanos y reclutamiento (hr, recruitment), lo que sugiere que el preentrenamiento continuado se ha orientado a corpus de ese sector. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo base, es esperable que no incluya ajuste por preferencias, pero no se confirma en la informacion disponible.

La model card de la cuantizacion menciona ficheros mmproj (multi-modal supplement) en Q8_0 y f16, lo que apunta a que el modelo original incorpora algun componente multimodal. Sin embargo, no se detalla que modalidad adicional soporta (vision, audio u otra) ni como se integra en la arquitectura. No se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en sueco e ingles.
- Modelo base sin ajuste instruccional: no se garantiza el seguimiento de instrucciones ni el formato conversacional sin prompting o fine-tuning adicional.
- Especializacion declarada en el dominio de recursos humanos y reclutamiento (etiquetas hr y recruitment).
- Soporte multimodal inferido por la presencia de ficheros mmproj, aunque la modalidad concreta no esta documentada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a sueco e ingles segun los metadatos.
- Modo thinking: no disponible.

## Casos de uso

- Clasificacion y filtrado de candidatos: el modelo puede procesar descripciones de puesto y curriculos en sueco o ingles para generar representaciones o continuaciones utiles en tareas de matching, aprovechando su preentrenamiento continuado en el dominio de reclutamiento.
- Generacion de borradores de ofertas de empleo: al estar especializado en HR, puede completar plantillas de anuncios de vacantes en sueco e ingles, aunque requerira prompting cuidadoso al ser un modelo base.
- Analisis de textos de recursos humanos: extraccion y resumen de informacion de politicas internas, evaluaciones o informes de desempeno, usando el modelo como base para fine-tuning supervisado.
- Fine-tuning para tareas especificas de seleccion de personal: su tamano de ~8,95B y licencia Apache 2.0 lo hacen adecuado como punto de partida para ajuste en tareas de scoring de candidatos o generacion de preguntas de entrevista.
- Despliegue en entornos con hardware limitado: las cuantizaciones Q4_K_S (5,5 GB) y Q4_K_M (5,8 GB) permiten ejecutar el modelo en GPU de consumo para prototipado de aplicaciones de HR.
- Investigacion en preentrenamiento continuado: el modelo sirve como referencia para estudiar el efecto de la especializacion de dominio en modelos de ~9B, comparando su comportamiento frente al modelo base original.
- Procesamiento de documentos multimodales: si se confirma la capacidad multimodal sugerida por los ficheros mmproj, podria emplearse para extraer informacion de curriculos escaneados o documentos con imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~4,0 GB; Q3_K_S ~4,4 GB; Q3_K_M ~4,8 GB; Q3_K_L ~5,1 GB; IQ4_XS ~5,4 GB; Q4_K_S ~5,5 GB; Q4_K_M ~5,8 GB; Q5_K_S ~6,4 GB; Q5_K_M ~6,6 GB; Q6_K ~7,5 GB; Q8_0 ~9,6 GB; f16 ~18,0 GB. A estas cifras hay que sumar el overhead de contexto y el fichero mmproj (~0,7-1,0 GB) si se usa la parte multimodal.
- GPU recomendadas: para f16 se requiere una GPU con al menos 24 GB (RTX 3090/4090, A10, L4); para Q8_0 basta con 12-16 GB (RTX 4070 Ti, RTX 4080); para Q4_K_M es viable en GPU de 8 GB (RTX 3070, RTX 4060 Ti) con contexto moderado.
- Cabe en GPU de consumo: si, en cuantizaciones Q4_K_S y Q4_K_M en tarjetas de 8 GB o superiores; Q2_K y Q3_K en tarjetas de 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el modelo base original en safetensors puede servirse con transformers, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vega Sonata Base 2.0 (este modelo) | ~8,95B | No disponible | Apache 2.0 | GGUF (mradermacher) y safetensors (aiqlick-ab) |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Muy amplia, multiples formatos |
| Mistral 7B v0.3 | 7,3B | 32K | Apache 2.0 | Muy amplia, multiples formatos |
| Gemma 2 9B | 9,2B | 8K | Gemma Terms of Use | Amplia, formatos GGUF y safetensors |

La comparativa se ofrece a nivel de tamano y licencia; no hay datos de rendimiento publicados para Vega Sonata Base 2.0 que permitan una comparacion cuantitativa. Frente a Llama 3.1 8B y Mistral 7B, este modelo se diferencia por su especializacion declarada en HR y su soporte nativo de sueco, mientras que los modelos citados tienen cobertura multilingue mas amplia y contextos documentados.

## Limitaciones y advertencias

- Al ser un modelo base, no esta ajustado para seguir instrucciones; su uso directo en produccion producira resultados inconsistentes sin prompting estructurado o fine-tuning.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad frente a alternativas.
- La longitud de contexto no esta documentada, lo que impide planificar aplicaciones que requieran ventanas largas.
- Cobertura linguistica limitada a sueco e ingles; no se garantiza un buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en el dominio de HR, esto es especialmente sensible si se usa para evaluar candidatos o generar contenido sobre personas.
- Sesgos potenciales derivados del corpus de preentrenamiento continuado en HR, no documentados; pueden afectar a tareas de seleccion de personal.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyos terminos no se detallan en la informacion disponible, conviene verificar la licencia del modelo original aiqlick-ab/vega-sonata-base-2.0 antes de desplegar en produccion.
- El soporte multimodal sugerido por los ficheros mmproj no esta documentado; no debe asumirse su funcionamiento sin validacion.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/vega-sonata-base-2.0-GGUF
- Modelo base original: https://huggingface.co/aiqlick-ab/vega-sonata-base-2.0
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#vega-sonata-base-2.0-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Web del cuantizador: https://www.nethype.de/
