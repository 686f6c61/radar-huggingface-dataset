# mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF

## Resumen

Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF es un repositorio de cuantizaciones GGUF publicadas por mradermacher a partir del modelo base SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16. El modelo original pertenece a la familia Mako-Glimmer (etiqueta `muse-glimmer`), con un tamaño nominal de 30B y 27.854.794.240 parámetros reales según los metadatos del Hub. La variante "Abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir los comportamientos de negativa del modelo.

El repositorio es relevante porque ofrece el modelo en más de una decena de formatos GGUF cuantizados (desde Q2_K de 10,8 GB hasta Q8_0 de 29,7 GB), lo que permite ejecutarlo en hardware de consumo con llama.cpp y derivados, además de incluir ficheros `mmproj` para un componente multimodal. El modelo está orientado a generación de código, depuración y tool calling, según los tags y los datasets de entrenamiento citados (trazas de coding y debugging de modelos como Kimi, GLM o DeepSeek).

El modelo base fue entrenado con datos en inglés exclusivamente y se distribuye bajo licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 20 de diciembre de 2026, por lo que se trata de una publicación muy reciente y sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia `muse-glimmer`; no se detalla en la model card) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,9B; nombre comercial 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, número de capas, atención, etc.). El tag `muse-glimmer` sugiere una familia propia del autor original, y la etiqueta `bf16` indica que el modelo base se publicó en precisión bfloat16. No hay información sobre número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO.

Los metadatos del Hub listan cuatro datasets empleados en el desarrollo del modelo base, todos centrados en código y depuración: `DSFFGFG456/fable-5-coding-and-debugging-traces`, `Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill`, `greghavens/kimi-k3-coding-and-debugging-traces` y `greghavens/glm-5.2-coding-and-debugging-traces`. Esto indica un enfoque de destilación o fusión de trazas de coding de modelos de terceros. La variante "Abliterated" implica una modificación post-entrenamiento para eliminar la dirección de rechazo, algo que puede afectar a la alineación de seguridad del modelo. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto en inglés con foco en código y depuración, según los datasets de entrenamiento.
- Tool calling / function calling, indicado explícitamente en los tags.
- Capacidad multimodal: el repositorio incluye ficheros `mmproj-Q8_0` y `mmproj-f16` ("multi-modal supplement"), lo que sugiere soporte de entrada de imágenes, aunque no se detalla qué modalidades ni cómo se activa.
- Conversacional: el tag `conversational` y la integración con `transformers` indican uso en chat.
- Razonamiento multi-paso y agentes: no disponible explícitamente, aunque el tool calling y los datos de debugging apuntan a uso en pipelines agénticos.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente de depuración de código en local: el modelo puede analizar trazas de error y proponer parches ejecutándose en una GPU de consumo con cuantización Q4_K_M (17 GB), gracias a que el repositorio ofrece versiones GGUF listas para llama.cpp.
- Integración en pipelines de CI/CD para revisión automática de código: el soporte de tool calling permite invocar linters, ejecutar tests o consultar documentación desde el propio modelo en un bucle agéntico.
- Autocompletado y generación de código en IDE: con Q4_K_S (16,2 GB) o Q3_K_M (13,8 GB) se puede servir con latencia aceptable en una RTX 4090 o similar, usando llama.cpp como backend.
- Asistente conversacional técnico en inglés: el tag `conversational` y la ventana de contexto (no disponible) permiten mantener diálogos multi-turno sobre temas de programación.
- Análisis de capturas o diagramas técnicos: los ficheros mmproj habilitan entrada multimodal, útil para revisar pantallazos de errores o diagramas de arquitectura, aunque la modalidad exacta no está documentada.
- Experimentación en investigación sobre ablación de rechazo: la variante "Abliterated" es útil para estudiar cómo la eliminación de la dirección de rechazo afecta a la utilidad y a la seguridad del modelo en tareas de código.
- Prototipado de agentes de coding en entornos con recursos limitados: las cuantizaciones Q2_K (10,8 GB) y Q3_K_S (12,6 GB) permiten probar el modelo en GPUs de 12-16 GB, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin KV cache): Q2_K 10,8 GB; Q3_K_S 12,6 GB; Q3_K_M 13,8 GB; Q3_K_L 14,8 GB; Q4_K_S 16,2 GB; Q4_K_M 17,0 GB; Q5_K_S 19,4 GB; Q5_K_M 19,9 GB; Q6_K 23,0 GB; Q8_0 29,7 GB. Hay que añadir la memoria del contexto y, si se usa multimodal, entre 2,2 GB (mmproj-Q8_0) y 3,9 GB (mmproj-f16).
- GPU recomendadas: para Q4_K_M o Q5_K_M se necesita una GPU de 24 GB (RTX 4090, RTX 3090, A5000) o superior; para Q8_0 se recomienda A100 40 GB, H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M/Q5_K_M; en GPUs de 12-16 GB solo con Q2_K a Q3_K_S y contexto corto.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base es compatible con `transformers` y con endpoints compatibles según los tags.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de información suficiente para comparar con alternativas concretas de la misma categoría. La model card no cita modelos comparables ni benchmarks. Como referencia estructural, cualquier modelo denso de ~28B en GGUF Q4_K_M ocupa un espacio similar (16-18 GB) y requiere hardware equivalente, pero no se pueden establecer comparaciones de calidad sin datos publicados.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mako-Glimmer-1.5-30B-Fusion-Abliterated (este) | 27,9B | no disponible | Apache 2.0 | GGUF en HF (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo "Abliterated": la ablación de la dirección de rechazo puede degradar la alineación de seguridad y aumentar la probabilidad de respuestas dañinas o de cumplir peticiones que un modelo alineado rechazaría. No se documenta el método ni su impacto.
- Sesgos conocidos: no disponibles; el entrenamiento se basa en trazas de código de terceros, lo que puede heredar sesgos de esos datasets.
- Riesgo de alucinación: no evaluado; no hay benchmarks publicados.
- Limitaciones de idioma: solo inglés según el campo `language`; el rendimiento en castellano no está garantizado.
- Longitud de contexto: no disponible, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener condiciones adicionales no reflejadas en este repositorio; conviene revisar la licencia del modelo base SharkQuant.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes, creado en diciembre de 2026; no hay validación comunitaria ni garantías de calidad de las cuantizaciones. Las cuantizaciones Q2_K y Q3_K pueden degradar notablemente la calidad.
- El repositorio ocupa 197,5 GB en total; hay que descargar solo el fichero GGUF deseado, no el repo completo.
- No se ofrecen cuantizaciones con imatrix/weighted según el autor ("weighted/imatrix quants seem not to be available (by me) at this time").
- La modalidad multimodal (mmproj) no está documentada en detalle; su funcionamiento y calidad son inciertos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF
- Modelo base: https://huggingface.co/SharkQuant/Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16
- Página de descarga del autor: https://hf.tst.eu/model#Mako-Glimmer-1.5-30B-Fusion-Abliterated-BF16-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Datasets citados: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces, https://huggingface.co/datasets/Jackrong/DeepSeek-V4.1-Flash-Nemotron-Competitive-Coding-Distill, https://huggingface.co/datasets/greghavens/kimi-k3-coding-and-debugging-traces, https://huggingface.co/datasets/greghavens/glm-5.2-coding-and-debugging-traces
