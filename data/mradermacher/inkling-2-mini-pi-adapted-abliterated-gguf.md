# mradermacher/Inkling-2-Mini-pi-adapted-abliterated-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-abliterated-GGUF es una distribucion de cuantizaciones GGUF del modelo prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated, preparada por mradermacher. Se trata de una variante "abliterated" (decensored) del modelo base Inkling-2-Mini, orientada a eliminar los mecanismos de rechazo del modelo original. El modelo cuenta con aproximadamente 26.070 millones de parametros totales segun los pesos en safetensors y se distribuye bajo licencia Apache 2.0.

El repositorio incluye cuantizaciones estaticas en multiples niveles (desde Q2_K hasta Q8_0, ademas de IQ4_XS) y ficheros mmproj para el componente multimodal, lo que permite desplegar el modelo en hardware de consumo mediante llama.cpp u Ollama. La model card del autor de las cuantizaciones es escueta y no documenta arquitectura interna, datos de entrenamiento ni resultados de benchmarks.

La relevancia de esta ficha radica en que permite evaluar rapidamente una variante sin censura de un modelo Mixture-of-Experts con capacidades multimodales y soporte de agentes, aunque la informacion tecnica publicada por el cuantizador es limitada y no sustituye a la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun tags del repositorio; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE (mixture of experts) con capacidades multimodales, segun las etiquetas del repositorio que incluyen "moe", "multimodal", "multi-token-prediction" y "speculative-decoding". Los tags tambien mencionan tecnicas de entrenamiento como TRL, GRPO, async-GRPO y LoRA, lo que sugiere un ajuste fino con refuerzo sobre el modelo original. El dataset de referencia citado es harness-hub/UltraTerminal.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset, la configuracion de expertos ni el proceso exacto de abliteration aplicado. El sufijo "pi-adapted" sugiere una adaptacion para el harness o framework "pi" mencionado en los tags. No se dispone de datos sobre innovaciones tecnicas adicionales (atencion lineal, decodificacion especulativa implementada, etc.) mas alla de las etiquetas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Capacidades multimodales (vision) segun los tags y los ficheros mmproj incluidos.
- Razonamiento multi-paso y soporte de agentes (tags "agents", "harbor", "harness-adapter").
- Tool calling / function calling segun tags "text-generation-inference" y "endpoints_compatible".
- Decodificacion especulativa y multi-token prediction (segun tags).
- Modo "abliterated" / "uncensored": el modelo ha sido modificado para reducir rechazos.
- Soporte de cuantizacion mixta ("mixed-precision").

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (17,6 GB) permiten ejecutar el modelo en GPUs con 24 GB de VRAM mediante llama.cpp u Ollama.
- Experimentacion con agentes autonomos: los tags de "agents", "harness-adapter" y "harbor" indican que el modelo esta adaptado para integrarse en frameworks de agentes y ejecutar tareas multi-paso.
- Procesamiento de documentos con imagenes: el componente mmproj permite pasar imagenes junto al texto para tareas de extraccion o descripcion, siempre que se use el fichero mmproj correspondiente.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, es util para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados.
- Generacion de codigo asistida: el tag "UltraTerminal" del dataset sugiere entrenamiento en tareas de terminal y codigo, aunque no hay benchmarks que lo confirmen.
- Prototipado rapido de asistentes conversacionales en ingles: el formato GGUF y la compatibilidad con TGI/endpoints facilitan la integracion en pipelines existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11 GB (Q2_K), 16-18 GB (Q4_K_S / Q4_K_M), 24-28 GB (Q6_K / Q8_0), mas el fichero mmproj (0,4-0,7 GB) si se usa vision.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M con margen ajustado; A100 40/80 GB o H100 para Q6_K/Q8_0 y contexto largo.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4 o inferiores; en GPUs de 16 GB solo Q2_K/Q3_K_S con riesgo de desbordamiento.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (tags del repo), endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La variante "abliterated" elimina o reduce los rechazos del modelo, lo que aumenta el riesgo de generar contenido inapropiado, ofensivo o danino; no se recomienda su uso en produccion orientada al publico sin filtros adicionales.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus adaptaciones pueden tener condiciones adicionales no documentadas en esta ficha.
- La model card del cuantizador no documenta arquitectura, contexto ni datos de entrenamiento; la informacion es insuficiente para garantias de produccion.
- El repositorio ocupa 190,5 GB; la descarga de todas las cuantizaciones es costosa en disco.
- No se dispone de informacion sobre sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Inkling-2-Mini-pi-adapted-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Inkling-2-Mini-pi-adapted-abliterated-i1-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#Inkling-2-Mini-pi-adapted-abliterated-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
