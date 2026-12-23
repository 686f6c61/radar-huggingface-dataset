# mradermacher/FlowScribe-350M-GGUF

## Resumen

FlowScribe-350M-GGUF es una coleccion de cuantizaciones estaticas en formato GGUF del modelo FlowScribe-350M, publicada por el usuario mradermacher a partir del repositorio original de Abdullahu5mani. Se trata de una conversion de pesos a formatos optimizados para inferencia en CPU y GPU de consumo mediante llama.cpp y ecosistemas compatibles.

El modelo base tiene 350 millones de parametros, lo que lo situa en la categoria de modelos pequenos orientados a despliegue ligero. La model card disponible no documenta la arquitectura, el dataset de entrenamiento ni las capacidades del modelo original, por lo que la evaluacion tecnica detallada no es posible con la informacion proporcionada.

Su relevancia practica radica en la disponibilidad de multiples niveles de cuantizacion (desde Q2_K hasta F16) que permiten ajustar el equilibrio entre precision y huella de memoria en entornos con recursos limitados. No obstante, la ausencia de descargas, likes y metadatos de licencia o idioma sugiere un repositorio recien creado y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 350M |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base FlowScribe-350M en la model card disponible. El repositorio es una conversion de pesos: los metadatos indican `convert_type: hf`, `quantize_version: 2` y `output_tensor_quantised: 1`, lo que confirma que se parte de pesos en formato Hugging Face y se generan cuantizaciones estaticas en GGUF.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas.

## Capacidades

- Generacion de texto: no confirmada explicitamente, pero es la capacidad esperable en un modelo de lenguaje de 350M.
- Razonamiento, codigo y matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

La unica capacidad verificable es la de ejecucion en formatos GGUF mediante runtimes compatibles con llama.cpp.

## Casos de uso

- Inferencia en CPU sin GPU: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en equipos sin acelerador grafico, usando llama.cpp como backend.
- Prototipado en portatiles: con 350M de parametros y cuantizacion Q4, el modelo cabe en pocos cientos de megabytes de RAM, lo que facilita pruebas locales de pipelines de generacion de texto.
- Despliegue en dispositivos edge: las variantes Q2_K y Q3_K_S reducen la huella de memoria al minimo, siendo adecuadas para entornos con restricciones severas de RAM.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantizacion del mismo modelo, lo que permite medir el impacto de la precision en la calidad de salida.
- Integracion en aplicaciones de escritorio: mediante bindings de llama.cpp (Python, Rust, Go) se puede incrustar el modelo en herramientas locales sin dependencia de servicios en la nube.
- Filtrado previo o clasificacion ligera: si el modelo base fue entrenado para tareas de cribado o etiquetado, su tamano permite ejecutarlo como primera etapa en pipelines de procesamiento de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,3 GB en Q2_K, 0,4-0,5 GB en Q4_K_M y 0,7-0,8 GB en F16 (estimacion basada en 350M de parametros; no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo no requiere aceleradores de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, incluidas integradas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python o text-generation-webui.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FlowScribe-350M-GGUF | 350M | no disponible | no disponible | GGUF | Hugging Face |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| SmolLM2-360M-Instruct | 360M | 8K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2K | Apache 2.0 | safetensors, GGUF | Hugging Face |

Los modelos comparables de la misma categoria (sub-1B) cuentan con documentacion completa de arquitectura, licencia y benchmarks, a diferencia de FlowScribe-350M-GGUF, del que no se dispone de esos datos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado; los modelos de 350M suelen presentar tasas elevadas de alucinacion en tareas de conocimiento factual.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia para uso comercial: la licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor original.
- Caveats para produccion: el repositorio no tiene descargas ni likes, no incluye model card tecnica y no se ha validado su calidad; no se recomienda su uso en produccion sin evaluacion previa.
- La cuantizacion Q2_K puede degradar notablemente la calidad de salida en modelos pequenos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/FlowScribe-350M-GGUF
- Modelo base: https://huggingface.co/Abdullahu5mani/FlowScribe-350M
