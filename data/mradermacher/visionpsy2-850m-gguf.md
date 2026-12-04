# mradermacher/VisionPsy2-850M-GGUF

## Resumen

VisionPsy2-850M es un modelo de lenguaje y vision (vision-language model) desarrollado originalmente por el usuario qvac y distribuido en formato GGUF por mradermacher. Se trata de un modelo compacto de aproximadamente 752 millones de parametros (etiquetado comercialmente como "850M"), construido sobre la arquitectura Qwen3.5 segun las etiquetas de la model card. Su proposito es ofrecer capacidades multimodales (comprension de imagenes y texto) en un tamano lo suficientemente reducido como para ejecutarse en hardware de consumo.

La relevancia de esta publicacion reside en su formato: mradermacher ha generado un conjunto completo de cuantizaciones estaticas GGUF (desde Q2_K hasta f16, ademas de los ficheros mmproj para el codificador visual), lo que permite desplegar el modelo con llama.cpp y herramientas compatibles en equipos con recursos limitados. El modelo base esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial.

No obstante, la informacion disponible es muy escasa: no se detallan datos de entrenamiento, composicion del dataset, longitud de contexto ni resultados de benchmarks. La model card se limita a describir el proceso de cuantizacion. Esta ficha refleja unicamente los datos verificables a partir de la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), etiquetado como Qwen3.5 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna mas alla de la etiqueta "qwen3.5" y la clasificacion como "vision-language-model". Por la nomenclatura y el tamano, se trata presumiblemente de un transformer multimodal con un codificador visual acoplado a un modelo de lenguaje de ~750M parametros, pero no se confirma la estructura exacta (numero de capas, dimensiones, mecanismo de atencion ni estrategia de fusion vision-texto).

Tampoco se documentan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio de cuantizacion unicamente indica que los pesos se convirtieron desde el modelo base `qvac/VisionPsy2-850M` mediante un proceso de cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). No se han generado cuantizaciones ponderadas/imatrix, segun el propio autor.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como "conversational").
- Comprension de imagenes (vision-language model), con ficheros mmproj dedicados para el codificador visual.
- Procesamiento multimodal texto-imagen en un unico modelo compacto.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (thinking mode, audio): no disponible en la informacion.

## Casos de uso

- Clasificacion y etiquetado de imagenes en local: el modelo puede procesar pares imagen-texto para tareas de categorizacion o descripcion breve, ejecutandose en CPU o GPU de gama baja gracias a sus cuantizaciones de 0,5-0,9 GB.
- Descripcion automatica de imagenes (image captioning) en aplicaciones de accesibilidad o catalogacion, donde un modelo de ~750M evita costes de API en la nube.
- Asistentes conversacionales ligeros con entrada visual: integrable en aplicaciones de escritorio o moviles mediante llama.cpp, con respuestas en ingles.
- Prototipado rapido de pipelines multimodales: util para validar arquitecturas de vision-lenguaje antes de escalar a modelos mayores, dado su bajo coste de inferencia.
- Extraccion de informacion de capturas o documentos escaneados en entornos con requisitos de privacidad, al poder ejecutarse completamente offline.
- Educacion e investigacion: banco de pruebas para estudiar el comportamiento de modelos multimodales pequenos y el impacto de distintas cuantizaciones (Q2_K frente a Q8_0) en la calidad de salida.
- Filtrado de contenido visual en moderacion automatizada de baja latencia, donde un modelo pequeno y cuantizado puede desplegarse en muchos nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB con cuantizaciones Q2_K a Q4_K_M; 0,7 GB con Q5/Q6; 0,9 GB con Q8_0; 1,6 GB con f16. Hay que sumar el fichero mmproj del codificador visual (0,2-0,3 GB).
- GPU recomendadas: cualquier GPU consumer con 2-4 GB de VRAM es suficiente; tambien funciona en CPU. Para mayor throughput, una RTX 3060 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna e incluso en GPUs integradas con memoria compartida.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF y ficheros mmproj; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| VisionPsy2-850M | 752M | no disponible | Apache 2.0 | GGUF, safetensors | Vision-language, solo ingles |
| Qwen2.5-VL-3B | ~3B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Mayor tamano y capacidades, requiere mas VRAM |
| SmolVLM-500M | ~500M | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa compacta de vision-lenguaje |
| Moondream2 | ~1,9B | no disponible en esta ficha | Apache 2.0 | safetensors | Enfocado a tareas visuales |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada y deben verificarse en sus respectivas fichas; se incluyen solo como referencia de categoria.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan datos de entrenamiento, contexto, ni evaluaciones, lo que dificulta estimar su calidad real.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en tareas de razonamiento o descripcion visual detallada.
- Las cuantizaciones agresivas (Q2_K, Q3_K_S) pueden degradar notablemente la calidad; el autor recomienda Q4_K_S/Q4_K_M o superiores para uso practico.
- No hay cuantizaciones ponderadas/imatrix disponibles, que suelen ofrecer mejor calidad por tamano.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `qvac/VisionPsy2-850M` antes de un despliegue comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de comunidad ni validacion externa.
- No se confirma soporte de tool calling ni de agentes; no asumir estas capacidades en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/VisionPsy2-850M-GGUF
- Modelo base: https://huggingface.co/qvac/VisionPsy2-850M
- Pagina de descargas del autor: https://hf.tst.eu/model#VisionPsy2-850M-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
