# Grimxlock/OMH-Alpha-GGUF

## Resumen

OMH-Alpha 120B GGUF es una distribucion cuantizada en formato GGUF del modelo OMH-Alpha, un modelo de lenguaje de 116.829.156.672 parametros (~116,8 mil millones) desarrollado por el usuario Grimxlock. La arquitectura base corresponde a GPT-OSS 120B, sobre cuyos pesos cuantizados de Unsloth se ha fusionado un adaptador fine-tuned (epoch 3) en 144 proyecciones de atencion en F16, manteniendo los tensores de expertos en su almacenamiento original. El resultado son ficheros GGUF autocontenidos listos para ejecutarse con llama.cpp.

El modelo esta orientado a generacion de texto conversacional y se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La relevancia principal de esta publicacion es de distribucion: ofrece cuatro builds cuantizados (Q4_K_M, Q5_K_M, Q6_K y Q8_0) de aproximadamente 64 GB cada uno, verificados con sumas SHA256 y manifiestos de test, lo que facilita el despliegue local en entornos con llama.cpp sin necesidad de aplicar el adaptador manualmente.

No obstante, la ficha del modelo presenta lagunas importantes de informacion: no se especifican idiomas soportados, longitud de contexto, datos de entrenamiento ni resultados de benchmarks, por lo que varios apartados se completan con "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo GPT-OSS (MoE segun la referencia a "expert tensors" en la model card); detalles exactos no disponibles |
| Parametros totales | 116.829.156.672 (~116,8B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 2048`, pero no confirma el maximo del modelo) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La model card indica que cada fichero GGUF parte de los pesos cuantizados de Unsloth GPT-OSS 120B y que sobre ellos se ha fusionado el adaptador OMH-Alpha (epoch 3) en 144 proyecciones de atencion en precision F16. Los tensores de expertos conservan su almacenamiento original, motivo por el cual los cuatro ficheros tienen tamanos muy similares (~64 GB) pese a las distintas etiquetas de cuantizacion: las etiquetas describen los presets de origen, no una recuantizacion completa del modelo fusionado.

La referencia a "expert tensors" sugiere una arquitectura de mezcla de expertos (MoE), coherente con la familia GPT-OSS, pero la model card no detalla el numero de expertos, parametros activos por token, datos de entrenamiento, numero de tokens vistos ni si hubo etapas de RLHF o DPO. Tampoco se documenta el proceso de fine-tuning que produjo el adaptador OMH-Alpha. No hay innovaciones tecnicas declaradas mas alla de la fusion del adaptador y la verificacion mediante manifiestos.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion local mediante llama.cpp en modo conversacional (`-cnv`).
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o vision: no documentadas en la informacion disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modos especiales (thinking, audio, etc.): no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse con `llama-cli -cnv` en una maquina con suficiente memoria para los ~64 GB de pesos mas el contexto, sirviendo como chatbot privado sin dependencia de la nube.
- Despliegue en entornos air-gapped: al ser un GGUF autocontenido con pesos fine-tuned incluidos, se puede copiar un unico fichero a un servidor sin red y verificar su integridad con SHA256SUMS antes de ejecutarlo.
- Experimentacion con fine-tuning sobre GPT-OSS: investigadores que quieran reproducir o comparar el efecto del adaptador OMH-Alpha pueden usar estos builds como referencia cuantizada frente al modelo base sin adaptador.
- Servicio de generacion de texto en infraestructura propia: integrable en un servidor llama.cpp o en un wrapper compatible con API OpenAI para tareas de generacion de texto general.
- Evaluacion comparativa de cuantizaciones: los cuatro presets (Q4_K_M a Q8_0) permiten medir el impacto de la cuantizacion en calidad y rendimiento sobre un mismo adaptador fusionado.
- Prototipado de aplicaciones conversacionales: el modo `-cnv` de llama.cpp facilita iterar sobre prompts y flujos multi-turno antes de pasar a un despliegue mas robusto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que cada fichero supero nueve comprobaciones independientes en llama.cpp b13358 (CPU) cubriendo correccion, formato y manejo de secretos sinteticos, y advierte explicitamente que estas pruebas no establecen garantias amplias de precision ni de privacidad.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 64 GB solo para pesos en cualquiera de los cuatro presets, mas memoria adicional para contexto y overhead de runtime (la model card lo advierte explicitamente).
- GPU recomendadas: no disponibles en la informacion; por tamano, se requiere hardware de clase servidor (A100 80GB, H100, o configuraciones multi-GPU).
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) ni en 48 GB sin offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (verificado en b13358 CPU); otros runtimes compatibles con GGUF (Ollama, servidores basados en llama.cpp) no estan confirmados en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OMH-Alpha 120B GGUF | ~116,8B | no disponible | Apache 2.0 | GGUF | Adaptador OMH-Alpha fusionado sobre GPT-OSS 120B |
| GPT-OSS 120B (base) | ~120B | no disponible | no disponible en esta ficha | safetensors/GGUF (Unsloth) | Modelo de origen sin el adaptador OMH-Alpha |
| Unsloth GPT-OSS 120B GGUF | ~120B | no disponible | no disponible en esta ficha | GGUF | Pesos cuantizados de partida usados en esta publicacion |

La comparativa se limita a las variantes directamente relacionadas que aparecen en la informacion proporcionada; no hay datos de rendimiento para establecer diferencias de calidad entre ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados.
- Riesgo de alucinacion: no evaluado; las nueve comprobaciones de llama.cpp no miden precision factual.
- Idiomas y contexto: no especificados, lo que impide garantizar cobertura multilingue o ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los pesos base de GPT-OSS y de los GGUF de Unsloth, cuyas licencias no se detallan en esta ficha.
- Los cuatro ficheros tienen tamanos casi identicos (~64 GB) porque las etiquetas reflejan los presets de origen y los tensores de expertos no se recuantizan; no asumir que Q8_0 ofrece mayor precision efectiva que Q4_K_M en todas las capas.
- Las comprobaciones de "synthetic secret handling" no constituyen garantia de privacidad en produccion.
- Requiere memoria muy superior a 64 GB en la practica (pesos + contexto + overhead), lo que excluye GPUs de consumo.
- Sin benchmarks publicados, no hay evidencia de rendimiento frente a modelos de tamano similar.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF
- Modelo base: https://huggingface.co/Grimxlock/OMH-Alpha
- Pesos GGUF de origen (Unsloth GPT-OSS 120B): https://huggingface.co/unsloth/gpt-oss-120b-GGUF/tree/ff1a82da6ad466e32284fa3d2b86694db3204789
- Fichero Q4_K_M: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q4_K_M.gguf?download=true
- Fichero Q5_K_M: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q5_K_M.gguf?download=true
- Fichero Q6_K: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q6_K.gguf?download=true
- Fichero Q8_0: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/resolve/main/OMH-Alpha-120B-Q8_0.gguf?download=true
- Sumas de verificacion: https://huggingface.co/Grimxlock/OMH-Alpha-GGUF/blob/main/SHA256SUMS
