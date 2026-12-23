# mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF` es una coleccion de cuantizaciones GGUF estaticas de un modelo de lenguaje de 27.000 millones de parametros derivado de la familia Qwen3.8, publicado por el usuario mradermacher. El modelo subyacente (`llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1`) es una variante "abliterated" o "decensored": se ha intervenido sobre las capas de atencion para eliminar los mecanismos de rechazo del modelo original, de modo que responda sin las restricciones de alineacion tipicas de los modelos comerciales.

La relevancia de esta ficha no esta en la arquitectura (que hereda de Qwen3.8-27B), sino en el formato de distribucion: GGUF cuantizado en 12 variantes (desde Q2_K de 11,0 GB hasta Q8_0 de 29,1 GB) mas dos ficheros `mmproj` para el proyector multimodal, lo que permite ejecutar un modelo de 27B en GPUs de consumo y en CPU con llama.cpp. El repo acumula 4193 descargas y 7 likes, con licencia Apache 2.0.

El autor etiqueta el modelo con `heretic`, `uncensored`, `mpoa` y `mtp`, y conserva el soporte de "Native MTP" (multi-token prediction) del modelo base, una tecnica de decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia de Qwen3.8-27B); no se detalla en la informacion disponible |
| Parametros totales | 27B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con ficheros mmproj para multimodal) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mas alla de su nombre: se trata de un transformer de 27B de la familia Qwen3.8. Los tags `mpoa` y `mtp` indican que el modelo conserva el mecanismo de multi-token prediction nativo del modelo original, que permite predecir varios tokens por paso de decodificacion y acelera la generacion. El tag `heretic`/`abliterated` indica que se ha aplicado una tecnica de ablacion de direcciones de rechazo en los pesos, un procedimiento de edicion de modelo que no requiere reentrenamiento completo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. El proceso de cuantizacion de mradermacher es estandar: conversion a GGUF y cuantizacion estatica con los tipos listados; existe ademas una variante con cuantizacion ponderada/imatrix en `mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF`.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational` en los tags).
- Razonamiento y generacion de codigo: capacidades heredadas de Qwen3.8-27B, aunque no se documentan explicitamente en la model card.
- Soporte multimodal: la presencia de ficheros `mmproj` (proyector multimodal) indica capacidad de vision, aunque no se detalla el alcance.
- Decodificacion especulativa nativa via multi-token prediction (MTP), que reduce la latencia de generacion.
- Respuestas sin filtros de alineacion (modelo "uncensored"/"abliterated").
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de como la ablacion de direcciones de rechazo afecta al comportamiento, permitiendo comparar respuestas con el Qwen3.8-27B original en tareas sensibles.
- Generacion creativa sin restricciones: escritura de ficcion con tematicas adultas o violentas donde los modelos alineados rechazan peticiones, usando la cuantizacion Q4_K_M (16,9 GB) en una GPU de 24 GB.
- Evaluacion de jailbreaks y red teaming: analistas de seguridad pueden usar el modelo para generar prompts adversarios y estudiar la robustez de otros sistemas.
- Despliegue local en estaciones de trabajo: con Q4_K_S (15,9 GB) o IQ4_XS (15,5 GB) cabe en una RTX 4090 de 24 GB y permite inferencia offline con llama.cpp u Ollama.
- Procesamiento de documentos con vision: los ficheros mmproj permiten alimentar imagenes al modelo en entornos locales, aunque la calidad multimodal no esta documentada.
- Generacion de codigo en entornos aislados: el modelo puede integrarse en pipelines locales de desarrollo donde no se quiere depender de APIs externas, usando Q5_K_M (19,6 GB) para mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano de fichero GGUF, mas overhead de contexto):
  - Q2_K (11,0 GB): ~12-14 GB de VRAM.
  - Q4_K_M (16,9 GB): ~18-20 GB de VRAM; cabe en RTX 4090 (24 GB) y A6000 (48 GB).
  - Q8_0 (29,1 GB): ~32 GB de VRAM; requiere A100 40/80 GB, H100 o dos GPUs de 24 GB.
- GPU recomendadas: RTX 4090/3090 para cuantizaciones Q4-Q5; A100/H100 para Q8_0 y contextos largos; CPUs con 32-64 GB de RAM para cuantizaciones Q2-Q3 con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia).
- Latencia y throughput: no disponibles; el soporte MTP deberia reducir la latencia frente a decodificacion autoregresiva estandar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GGUF) | 27B | no disponible | Apache 2.0 | GGUF | Variante abliterated con MTP |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |
| mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF | 27B | no disponible | Apache 2.0 | GGUF imatrix | Cuantizacion ponderada, mayor calidad |
| Qwen3.8-27B original | 27B | no disponible | no disponible | no disponible | Modelo alineado de referencia |

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar filtros de seguridad; puede generar contenido danino, ilegal o eticamente problematico. No es apto para despliegues orientados al publico sin moderacion adicional.
- La ablacion de direcciones de rechazo puede degradar capacidades generales (razonamiento, coherencia) respecto al Qwen3.8-27B original; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo elevado de alucinacion, como en cualquier modelo de 27B sin verificacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo "uncensored" en produccion conlleva riesgos legales y reputacionales que deben evaluarse.
- Los datos de parametros y contexto no estan verificados; el recuento de parametros proviene del nombre del modelo.
- El repo ocupa 190,8 GB por incluir todas las cuantizaciones; descargar solo el fichero GGUF necesario.

## Enlaces

- Modelo GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v1
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos: https://huggingface.co/mradermacher/model_requests
