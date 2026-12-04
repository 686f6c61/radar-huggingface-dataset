# mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-GGUF

## Resumen

Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated en formato GGUF es una cuantizacion estatica del modelo base del mismo nombre, publicada por el usuario mradermacher. Se trata de una variante "abliterated" (con el rechazo o alineamiento de seguridad atenuado mediante la ablacion de direcciones en el espacio de activaciones) del modelo Ministral 3 de 3B parametros en su version Instruct de diciembre de 2025, distribuida originalmente por 3MPER0RR. El modelo conserva la arquitectura Mistral 3 y el tokenizador mistral-common, con un total de 3.429.006.336 parametros.

El interes de esta publicacion es practico: ofrece el modelo en multiples niveles de cuantizacion GGUF (desde Q2_K de 1,6 GB hasta f16 de 7,0 GB), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp u Ollama. Incluye ademas ficheros mmproj (Q8_0 y f16) que actuan como suplemento multimodal, aunque la model card etiqueta el modelo como "text-only" y "vision-encoder-removed", lo que sugiere que el encoder de vision fue eliminado o desactivado en el modelo base.

La licencia es Apache 2.0 y el unico idioma declarado es el ingles. El modelo esta pensado para generacion de texto conversacional y tareas de instrucciones, sin garantias de alineamiento de seguridad debido a su naturaleza abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3, segun tags mistral3 y mistral-common) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |
| Tamano del repositorio | 32,5 GB |
| Modelo base | 3MPER0RR/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated |
| Libreria | transformers |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Ministral 3 de Mistral AI, con arquitectura transformer y tokenizador mistral-common, segun los tags del repositorio. La variante publicada por 3MPER0RR aplica la tecnica de "abliteration", que consiste en identificar y restar las direcciones de activacion asociadas al rechazo de peticiones para reducir el comportamiento de negativa del modelo alineado original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La contribucion de mradermacher es exclusivamente de cuantizacion: genera versiones GGUF estaticas (convert_type hf, quantize_version 2, output_tensor_quantised 1) a partir de los pesos en BF16 del modelo base. Tambien ofrece cuantizaciones ponderadas/imatrix en un repositorio separado. No se documenta ninguna innovacion arquitectonica adicional ni cambios en el entrenamiento respecto al modelo original.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles.
- Razonamiento y respuesta a prompts de tipo instruct (hereda del modelo Instruct-2512).
- Compatibilidad con text-generation-inference y endpoints compatibles (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades de vision: los ficheros mmproj sugieren soporte multimodal en el formato, pero el modelo esta etiquetado como "text-only" y "vision-encoder-removed", por lo que la vision no esta garantizada.
- Modo thinking: no disponible en la informacion proporcionada.
- Comportamiento de rechazo atenuado (abliterated): responde a peticiones que el modelo alineado rechazaria.

## Casos de uso

- Generacion de texto local en hardware de consumo: con cuantizaciones Q4_K_M de 2,2 GB, el modelo puede ejecutarse en portatiles con GPU integrada o CPU mediante llama.cpp, ideal para prototipado sin conexion.
- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno en ingles para aplicaciones de chat internas, aunque no se documenta la ventana de contexto exacta.
- Procesamiento por lotes de texto: al ser un modelo de 3B, permite alto throughput en tareas de clasificacion, resumen o reescritura de textos en ingles sobre GPUs modestas.
- Investigacion sobre alineamiento y seguridad: la variante abliterated es util para estudiar el comportamiento de modelos sin rechazo y comparar con la version original alineada.
- Despliegue en entornos con recursos limitados: los formatos Q2_K (1,6 GB) y Q3_K_S (1,7 GB) permiten ejecucion en dispositivos con poca memoria, a costa de calidad.
- Integracion en pipelines de generacion con TGI: el tag endpoints_compatible facilita su uso detras de APIs compatibles con text-generation-inference.
- Experimentacion con cuantizacion: el repositorio ofrece 12 variantes de cuantizacion, lo que permite evaluar el compromiso entre tamano y calidad para un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB con Q4_K_M (2,2 GB de pesos) mas overhead de contexto; unos 4-5 GB con Q8_0 (3,8 GB); unos 8 GB con f16 (7,0 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060, RTX 4090 para mayor velocidad; A100 o H100 solo si se busca throughput masivo.
- Cabe en GPU consumer: si, practicamente en todas las GPU modernas con 4 GB o mas de VRAM en cuantizaciones Q4; las versiones Q2_K y Q3_K_S pueden caber incluso en GPUs de 2 GB.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (tag endpoints_compatible), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ministral-3-3B-Instruct-2512-abliterated (este) | 3,43B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles |
| Ministral 3B Instruct original (Mistral AI) | ~3B | no disponible | no disponible en esta ficha | safetensors | Version alineada con rechazo de seguridad |
| Llama 3.2 3B Instruct | 3,21B | 128K | Llama 3.2 Community License | safetensors, GGUF | Multilingue, alineado |
| Qwen2.5 3B Instruct | 3,09B | 32K | Apache 2.0 | safetensors, GGUF | Multilingue, buen rendimiento en codigo |

La comparativa se basa en caracteristicas generales de modelos de tamano similar; no se dispone de datos de rendimiento comparativo del modelo evaluado.

## Limitaciones y advertencias

- Al ser una variante abliterated, el modelo carece de los mecanismos de rechazo del modelo alineado original, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado en produccion.
- Riesgo de alucinacion inherente a modelos de 3B parametros, especialmente en tareas de conocimiento factual.
- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Longitud de contexto no documentada en la informacion disponible.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y de cumplimiento; se recomienda evaluacion propia antes de desplegar.
- La etiqueta "vision-encoder-removed" sugiere que las capacidades multimodales pueden estar desactivadas pese a la presencia de ficheros mmproj.
- El modelo base es una modificacion de terceros (3MPER0RR) sobre Ministral 3; no hay garantia de que Mistral AI respalde esta variante.
- No se han publicado benchmarks que permitan validar la calidad tras la ablacion y la cuantizacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-GGUF
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-i1-GGUF
- Modelo base: https://huggingface.co/3MPER0RR/Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated
- Pagina de descargas del autor: https://hf.tst.eu/model#Ministral-3-3B-Instruct-2512-BF16-3MPER0RR-abliterated-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
