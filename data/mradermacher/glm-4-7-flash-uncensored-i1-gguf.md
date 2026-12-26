# mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF

## Resumen

GLM-4.7-Flash-Uncensored-i1-GGUF es una coleccion de cuantizacions en formato GGUF del modelo GLM-4.7-Flash-Uncensored, producida por el usuario mradermacher a partir de la version original de hletrd. Se trata de una variante "uncensored" (sin los filtros de contenido habituales) de un modelo de la familia GLM-4.7-Flash, orientada a uso conversacional y a inferencia local en equipos de consumo.

La relevancia de esta publicacion reside en que ofrece los pesos del modelo en decenas de niveles de cuantizacion (desde Q2_K hasta Q6_K, pasando por IQ1, IQ2, IQ3, IQ4 y Q5) generados con imatrix, lo que facilita desplegar el modelo en GPUs con VRAM limitada mediante llama.cpp, Ollama o derivados. El peso total en precision completa indicado en los metadatos del Hub es de 31.221.488.576 parametros (aproximadamente 31,2 mil millones), lo que situa al modelo en la categoria de 30B.

No se dispone de informacion verificada sobre arquitectura interna, contexto, datos de entrenamiento ni licencia en la informacion proporcionada; los datos que siguen se limitan a lo observado en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia GLM-4.7-Flash, arquitectura no detallada en la informacion disponible) |
| Parametros totales | 31.221.488.576 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizado con imatrix/weighted, convert_type: hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna, los datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion disponible. Por el nombre del modelo (GLM-4.7-Flash) cabe inferir que deriva de la familia GLM-4.7 en su variante "Flash", pero no hay datos verificables en el repositorio que confirmen detalles tecnicos concretos.

Lo unico documentado es el proceso de cuantizacion: los pesos se han convertido desde formato Hugging Face (convert_type: hf) a GGUF con cuantizacion ponderada mediante imatrix, version de cuantizacion 2 y output_tensor_quantised activado, partiendo del modelo base `hletrd/GLM-4.7-Flash-Uncensored`. El autor no detalla el dataset utilizado para calibrar el imatrix ni el procedimiento de cuantizacion mas alla de esos metadatos.

## Capacidades

- Generacion de texto libre y conversacional, con el matiz de ser una variante "uncensored" que relaja filtros de contenido.
- Soporte de conversaciones multi-turno (etiqueta "conversational").
- Compatible con endpoints (tag "endpoints_compatible"), lo que sugiere integracion con infraestructuras de inferencia estandar.
- Capacidades concretas de razonamiento, codigo, matematicas o vision: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: las cuantizaciones Q4_K_M e IQ4_XS permiten ejecutar un modelo de aproximadamente 31B en GPUs de 24 GB (por ejemplo, RTX 3090 o RTX 4090) con llama.cpp u Ollama, ajustando el contexto a la VRAM disponible.
- Asistentes conversacionales sin filtros de contenido: el modelo esta orientado a conversaciones donde se requiere baja censura, por ejemplo prototipos de escritura creativa o escenarios de investigacion sobre comportamiento de modelos.
- Evaluacion comparativa de cuantizaciones: la disponibilidad de mas de 20 niveles de cuantizacion (desde IQ1_S hasta Q6_K) permite medir el impacto de la precision en calidad y velocidad, como caso de estudio para investigadores que estudian cuantizacion con imatrix.
- Integracion en pipelines de inferencia compatible con endpoints: el tag "endpoints_compatible" facilita desplegar los pesos en infraestructura estandar de servidores de modelos.
- Generacion de texto en entornos con RAM limitada: con variantes IQ2/IQ3 el modelo puede cargarse en CPUs o GPUs con 12-16 GB, a costa de mayor perdida de calidad.
- Entorno offline o air-gapped: el formato GGUF y la ejecucion con llama.cpp permiten operar sin conexion a servicios en la nube, util en entornos restringidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Parametros: aproximadamente 31,2 mil millones.
- VRAM estimada segun cuantizacion (estimacion estandar de ~4 bits por peso en Q4_K_M, ~2 bits en IQ2, ~6 bits en Q6_K):
  - Q6_K: ~25-27 GB de VRAM, no cabe en GPUs de 24 GB sin offload parcial.
  - Q5_K_M: ~21-23 GB, justo en el limite de 24 GB.
  - Q4_K_M / IQ4_XS: ~17-19 GB, cabe comodamente en RTX 3090, RTX 4090, A6000.
  - Q3_K_M: ~14-16 GB, cabe en RTX 4080, RTX 3090 Ti y GPUs de 16 GB.
  - IQ2_M / Q2_K: ~10-12 GB, cabe en GPUs de 12 GB y en configuraciones CPU+GPU.
- GPU recomendadas: RTX 4090 / 3090 para Q4; A6000, A100 40/80 GB, H100 para las cuantizaciones mas grandes o contextos largos; GPUs de 12-16 GB para IQ2/IQ3.
- Despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere compatibilidad con infraestructura de endpoints estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-4.7-Flash-Uncensored-i1-GGUF | ~31,2B | no disponible | no disponible | GGUF (este repositorio) |
| GLM-4.7-Flash-Uncensored (base, hletrd) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de 30-32B en GGUF (familia Qwen, Llama, GLM) | no verificadas en la informacion disponible | no disponible | no disponible | varios |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento ni contexto con los modelos de referencia.

## Limitaciones y advertencias

- La etiqueta "Uncensored" implica que el modelo puede producir contenido sensible, ofensivo o no apto para produccion sin filtros; requiere politicas de moderacion adicionales si se expone a usuarios.
- Riesgo de alucinacion no documentado ni mitigado en la informacion disponible; en general, cualquiera de los niveles de cuantizacion IQ1/IQ2 puede degradar calidad de forma notable.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base original antes de desplegarlo.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta verificado.
- La informacion de la model card es minima y no documenta datos de entrenamiento, sesgos ni evaluaciones; no hay garantia de comportamiento.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicacion reciente y poco validada por la comunidad.
- Las cuantizaciones muy agresivas (IQ1, IQ2) no son recomendables para tareas que requieran precision; conviene usarlas solo en entornos con VRAM muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/mradermacher/GLM-4.7-Flash-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored
- Otros enlaces relevantes: no disponibles en la informacion proporcionada.
