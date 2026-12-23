# mradermacher/Qwen3.5-2B-Uncensored-GGUF

## Resumen

Qwen3.5-2B-Uncensored-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo hletrd/Qwen3.5-2B-Uncensored, un modelo de lenguaje de aproximadamente 1.940 millones de parametros derivado de la familia Qwen3.5 (2B) de Alibaba. El modelo ha sido sometido a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir los mecanismos de negativa del modelo original, y mradermacher lo ha empaquetado en multiples niveles de cuantizacion para su uso con llama.cpp y otros motores compatibles con GGUF.

La relevancia de esta ficha es doble: por un lado, ofrece una via sencilla para ejecutar un modelo de 2B en hardware de consumo (desde 1,1 GB en Q2_K hasta 4,0 GB en f16); por otro, documenta un caso de modelo "uncensored" con licencia Apache 2.0, lo que plantea consideraciones de uso responsable y de evaluacion de sesgos. El repositorio incluye tambien suplementos multimodales (mmproj), lo que indica que el modelo base Qwen3.5-2B soporta entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun metadatos del modelo base; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.942.653.248 (~1,94B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien existe el modelo base en transformers/safetensors) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica de hletrd/Qwen3.5-2B-Uncensored, que a su vez deriva de la familia Qwen3.5 de 2B parametros. La model card no proporciona detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). Tampoco se documenta el proceso de abliteration aplicado por hletrd mas alla de la etiqueta "abliterated"/"uncensored".

La innovacion tecnica destacable de este repositorio es el empaquetado: mradermacher genera cuantizaciones estaticas (sin imatrix) en 12 niveles de precision, incluyendo suplementos multimodales mmproj en Q8_0 y f16, lo que permite usar el modelo con entrada de vision en llama.cpp. No se indica que existan cuantizaciones ponderadas/imatrix en el momento de la publicacion.

## Capacidades

- Generacion de texto conversacional en ingles (etiqueta "conversational").
- Entrada multimodal (imagen) mediante los ficheros mmproj incluidos, heredada del modelo base Qwen3.5-2B.
- Comportamiento "uncensored": el proceso de abliteration reduce las negativas del modelo, lo que amplia el rango de respuestas pero aumenta el riesgo de contenido inapropiado.
- Compatibilidad con vLLM y endpoints compatibles (etiquetas "vllm" y "endpoints_compatible").
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.

## Casos de uso

- Experimentacion con modelos "uncensored" en investigacion de seguridad: util para estudiar como la abliteration afecta a la tasa de rechazo y a la calidad de las respuestas, comparando con el modelo Qwen3.5-2B original.
- Despliegue en hardware de consumo: con cuantizaciones Q4_K_M (1,4 GB) o Q4_K_S (1,3 GB) puede ejecutarse en portatiles con GPU integrada o CPU, ideal para prototipos locales sin conexion.
- Generacion de texto en ingles para tareas creativas o de escritura sin filtros editoriales, donde el usuario asume la responsabilidad del contenido.
- Clasificacion y anotacion de datos en ingles: un modelo de 2B cuantizado a Q8_0 (2,2 GB) permite procesar lotes de texto en local con bajo coste.
- Evaluacion de cuantizaciones: el repositorio ofrece 12 niveles de precision, lo que permite medir el impacto de la cuantizacion en perplejidad y calidad (la model card enlaza graficas comparativas de ikawrakow).
- Integracion en pipelines con llama.cpp/Ollama: al ser GGUF, se puede cargar directamente en herramientas locales para asistentes personales o bots de chat en ingles.
- Pruebas de vision con mmproj: los suplementos multimodales permiten experimentar con descripcion de imagenes en llama.cpp, aunque la calidad no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K) a 4,0 GB (f16), mas overhead de contexto y KV cache (no cuantificado en los datos).
- GPU recomendadas: cualquier GPU con >=2 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q8_0/f16 con contexto amplio. No se requieren A100/H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 4GB en adelante) con cuantizaciones Q4_K_M o inferiores; tambien en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (etiqueta "vllm"), y cualquier runtime compatible con GGUF. Los ficheros mmproj requieren soporte multimodal de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/Qwen3.5-2B-Uncensored-GGUF | ~1,94B | no disponible | Apache 2.0 | GGUF | Cuantizaciones de un modelo abliterated; solo ingles |
| hletrd/Qwen3.5-2B-Uncensored | ~1,94B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este repo |
| Qwen3.5-2B (original) | ~2B | no disponible | Apache 2.0 (segun familia Qwen) | safetensors/GGUF | Version no abliterated; comportamiento alineado |
| Otros modelos 2B GGUF (p. ej. Llama 3.2 1B/3B, Gemma 2 2B) | 1-3B | variable | licencias propias | GGUF | Alternativas de tamano similar; no se dispone de comparativa de rendimiento |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este modelo con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el proceso de abliteration puede degradar la alineacion y aumentar la probabilidad de respuestas sesgadas o inapropiadas.
- Riesgo de alucinacion: propio de un modelo de 2B; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del contenido generado por un modelo "uncensored".
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K tienen calidad reducida (la propia model card marca Q3_K_M como "lower quality"); se recomienda Q4_K_M o superior. No hay cuantizaciones imatrix/ponderadas disponibles. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria.
- El modelo base es una modificacion no oficial de Qwen3.5; no esta respaldado por Alibaba.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#Qwen3.5-2B-Uncensored-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- README de referencia para GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
