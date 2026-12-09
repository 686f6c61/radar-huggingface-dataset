# mradermacher/Veloxy-Qwen4-35B-A9B-GGUF

## Resumen

Veloxy-Qwen4-35B-A9B-GGUF es la distribucion en formato GGUF del modelo Veloxy-Qwen4-35B-A9B, un modelo de lenguaje multimodal (vision-lenguaje) de arquitectura MoE construido sobre la familia Qwen4. El modelo original lo desarrolla zveloxy y esta cuantizado por mradermacher, un autor habitual de cuantizaciones GGUF en Hugging Face. El paquete incluye tanto los pesos del modelo en distintos niveles de cuantizacion como los ficheros `mmproj` necesarios para el procesamiento de imagenes.

El modelo se presenta con rasgos de "uncensored" y "abliterated", lo que indica que ha sido modificado para reducir los rechazos de contenido, y con la etiqueta "active-expert-upscaling", que sugiere una estrategia de escalado de expertos activos en la arquitectura MoE. Aunque el nombre comercial indica "35B-A9B" (35.000 millones de parametros totales y 9.000 millones activos), el recuento real de parametros en los safetensors del modelo base es de 56.376.690.560, una discrepancia que conviene tener en cuenta al planificar el despliegue.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware de consumo mediante cuantizacion GGUF, con licencia Apache 2.0 y compatibilidad con endpoints. No obstante, la informacion publicada sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal vision-language; detalles internos no disponibles |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 9.000 millones (segun denominacion comercial "A9B"); no verificado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles), tr (turco) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |
| Tamano del repo | 62,3 GB |
| Fecha de creacion | 2026-12-09 |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo MoE (etiquetas `moe` y `qwen4_moe`) de tipo vision-language, con capacidades multimodales evidenciadas por los ficheros `mmproj` incluidos en el repositorio GGUF. La etiqueta `active-expert-upscaling` sugiere que el modelo base aplica una tecnica de escalado del numero de expertos activos, aunque no se detalla el mecanismo concreto. La etiqueta `lossless-bf16` indica que el modelo base se distribuye en bf16 sin perdida de precision respecto al entrenamiento original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal. Las etiquetas `uncensored` y `abliterated` indican que el modelo ha sido modificado para eliminar o reducir los comportamientos de rechazo, pero no se documenta la metodologia empleada.

## Capacidades

- Generacion de texto conversacional en ingles y turco.
- Procesamiento de imagenes y lenguaje (vision-language) mediante los ficheros `mmproj` incluidos.
- Razonamiento multi-paso y conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su despliegue en plataformas de inferencia gestionada.
- Comportamiento "uncensored"/"abliterated": menor probabilidad de rechazar peticiones, orientado a usos donde se requiere menor filtrado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de codigo y matematicas: no documentadas especificamente.

## Casos de uso

- Asistente conversacional multilingue (ingles-turco): el modelo puede gestionar dialogos multi-turno en ambos idiomas, adecuado para atencion al cliente en mercados turco e internacional.
- Analisis de imagenes en local: gracias a los ficheros `mmproj`, puede describir o interpretar imagenes en estaciones de trabajo con GPU de consumo, sin depender de APIs externas.
- Procesamiento de documentos con contenido visual: extraccion de informacion de capturas, diagramas o formularios combinando vision y texto.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en local con llama.cpp u Ollama, los datos no salen de la infraestructura propia.
- Prototipado rapido de aplicaciones multimodales: las cuantizaciones Q4_K_S (35,3 GB) permiten iterar en hardware de gama alta de consumo.
- Investigacion sobre modelos abliterated: util para estudiar el comportamiento de modelos sin filtrado de rechazo en tareas controladas.
- Integracion en pipelines de inferencia gestionada: la etiqueta `endpoints_compatible` facilita su uso en plataformas compatibles con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~25,7 GB; Q4_K_S ~35,3 GB; f16 ~112 GB (estimacion a partir del recuento de parametros).
- Los ficheros `mmproj` anaden entre 0,7 GB (Q8_0) y 1,0 GB (f16) para las capacidades de vision.
- GPU recomendadas: para Q4_K_S se requiere al menos 48 GB de VRAM (A6000, A100 40/80 GB, H100); para Q2_K puede intentarse en GPUs de 32 GB con offloading parcial.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) a cuantizaciones medias; solo con offloading agresivo a RAM o en configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y endpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La discrepancia entre el nombre comercial (35B) y el recuento real de parametros (56,4B) puede provocar errores al estimar requisitos de memoria.
- El modelo esta marcado como "uncensored" y "abliterated": puede generar contenido que otros modelos rechazarian, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Soporte limitado a ingles y turco; el rendimiento en castellano no esta documentado.
- Longitud de contexto desconocida, lo que impide garantizar el rendimiento en tareas de contexto largo.
- Aunque la licencia es Apache 2.0, las modificaciones de abliteration pueden afectar a la responsabilidad legal del desplegador.
- Cuantizaciones bajas (Q2_K, Q3_K_S) degradan la calidad; el autor recomienda Q4_K_S como opcion equilibrada.
- No hay cuantizaciones ponderadas/imatrix disponibles en el momento de la publicacion.
- Cero descargas y cero likes en el momento de la consulta: modelo muy reciente y sin validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Veloxy-Qwen4-35B-A9B-GGUF
- Modelo base: https://huggingface.co/zveloxy/Veloxy-Qwen4-35B-A9B
- Pagina de descargas del autor: https://hf.tst.eu/model#Veloxy-Qwen4-35B-A9B-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
