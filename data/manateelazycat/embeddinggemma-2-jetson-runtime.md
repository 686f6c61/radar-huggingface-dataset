# manateelazycat/EmbeddingGemma-2-Jetson-Runtime

## Resumen

EmbeddingGemma-2-Jetson-Runtime es un paquete de runtimes nativos para vLLM orientado a los módulos Jetson AGX Thor y AGX Orin, publicado por el usuario manateelazycat. No se trata de un modelo de lenguaje completo, sino de un artefacto de despliegue: los archivos subidos contienen código de preprocesamiento verificado y código del compilador nativo, y excluyen explícitamente los checkpoints principales del modelo y las salidas de inferencia. El repositorio ocupa 28,9 GB y se distribuye bajo licencia Apache 2.0.

La versión etiquetada como 0.2.0 candidate corresponde a archivos de runtime que, según la model card, superaron las pruebas canónicas de calidad y uso de PyTorch sin modificaciones, además de todas las métricas de rendimiento de inferencia, el arranque completo del servicio y las comprobaciones de límites y recuperación en contextos de 8192 tokens y lotes de tamaño ocho. Se conservan la API pública, el alcance multilingüe de texto, imagen, audio y vídeo, las dimensiones y el límite de memoria de seis GiB.

Su relevancia es acotada pero concreta: facilita ejecutar EmbeddingGemma 2 sobre hardware Jetson con vLLM nativo, un escenario habitual en robótica, edge computing y sistemas embebidos con aceleración NVIDIA. La aceptación final del LPK del modelo instalado y del LPK de AI Pod está pendiente, por lo que estos archivos no constituyen una release de aplicación oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el artefacto es un runtime de vLLM para EmbeddingGemma 2; no se describen capas del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (verificado en las pruebas de límite del runtime) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (alcance declarado en la model card, sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (los archivos excluyen los checkpoints del modelo; se incluyen manifiestos `runtime-manifests.json` y `SHA256SUMS`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de EmbeddingGemma 2 ni su proceso de entrenamiento. El repositorio es un paquete de runtimes: incluye código de preprocesamiento verificado y código de compilador nativo para vLLM, con imágenes fuente nativas que pasaron las pruebas de calidad y uso del framework PyTorch canónico sin cambios. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO.

La innovación técnica documentada se limita al propio despliegue: runtimes nativos para AGX Thor y AGX Orin, verificación de arranque del servicio, comprobaciones de recuperación en el límite de 8192 tokens y en lotes de ocho, y un límite de memoria de seis GiB. Las identidades de runtime y los hashes SHA256 quedan registrados en `runtime-manifests.json` y `SHA256SUMS`, lo que permite verificar la integridad de los artefactos.

## Capacidades

- Ejecución de EmbeddingGemma 2 mediante vLLM nativo en plataformas Jetson AGX Thor y AGX Orin.
- Alcance multimodal declarado: texto, imagen, audio y vídeo.
- Soporte multilingüe según la model card, sin enumeración de idiomas.
- Procesamiento de contextos de hasta 8192 tokens.
- Procesamiento por lotes de tamaño ocho con comprobaciones de límite y recuperación.
- Conservación de la API pública del modelo original.
- Restricción de memoria operativa a seis GiB.
- Verificación de integridad mediante manifiestos y sumas SHA256.

## Casos de uso

- Despliegue en robótica de borde: ejecutar EmbeddingGemma 2 sobre un Jetson AGX Orin integrado en un robot móvil para generar embeddings de instrucciones y percepciones sensoriales en tiempo real, aprovechando el límite de seis GiB y el runtime nativo de vLLM.
- Búsqueda semántica en dispositivos aislados: indexar documentación local en un AGX Thor sin conectividad a la nube, usando el contexto de 8192 tokens para fragmentos largos y el soporte multilingüe para corpus en varios idiomas.
- Procesamiento de vídeo en el borde: extraer embeddings de fotogramas o clips de vigilancia en una cámara inteligente con Jetson, apoyándose en el alcance de vídeo declarado y en el procesamiento por lotes de tamaño ocho.
- Transcripción y análisis de audio embebido: generar representaciones vectoriales de audio en un dispositivo de campo para tareas de clasificación o recuperación, sin enviar datos a servidores externos.
- Servicio de inferencia contenerizado: arrancar el runtime vLLM como servicio dentro de un AI Pod y exponer la API pública del modelo a aplicaciones internas, con verificación de integridad mediante SHA256SUMS.
- Validación de pipelines de despliegue: usar los manifiestos de runtime para auditar versiones y hashes en un proceso de CI/CD que promocione artefactos entre entornos de desarrollo y producción en hardware Jetson.
- Prototipado de sistemas multimodales en investigación: combinar texto, imagen y audio en un único endpoint embebido para experimentos de recuperación multimodal con recursos energéticos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que las imágenes fuente superaron las métricas de rendimiento de inferencia y las pruebas de calidad y uso de PyTorch canónico, sin cifras concretas.

## Requisitos de hardware

- Plataformas objetivo: NVIDIA Jetson AGX Thor y Jetson AGX Orin.
- Memoria: límite operativo declarado de seis GiB para el runtime.
- Tamaño del repositorio: 28,9 GB, que incluye archivos de runtime y código de compilador, no los checkpoints del modelo.
- GPU de escritorio: no se documenta soporte para A100, H100 ni RTX 4090; el artefacto está orientado específicamente a módulos Jetson.
- Despliegue: vLLM nativo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: la aceptación final del LPK del modelo instalado y del LPK de AI Pod está pendiente, por lo que no debe asumirse un estado de release estable.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (runtimes de embeddings multimodales para Jetson) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene los checkpoints del modelo ni las salidas de inferencia; es necesario obtener EmbeddingGemma 2 por otra vía.
- La versión es un candidato 0.2.0: la aceptación final del LPK del modelo y del AI Pod está pendiente y no constituye una release de aplicación oficial.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas específicas.
- El alcance declarado es multilingüe, pero no se enumeran los idiomas soportados ni su cobertura real.
- El soporte de hardware está restringido a AGX Thor y AGX Orin; no se garantiza funcionamiento en otras GPU.
- El límite de seis GiB puede condicionar el tamaño de lote y la longitud efectiva de contexto en cargas concurrentes.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base EmbeddingGemma 2 por separado.
- Las identidades de runtime deben validarse con `runtime-manifests.json` y `SHA256SUMS` antes de desplegar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/manateelazycat/EmbeddingGemma-2-Jetson-Runtime
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
