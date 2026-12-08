# brainworkup/LFM2.5-VL-3B-MLX-oQ8e

## Resumen

LFM2.5-VL-3B-MLX-oQ8e es una cuantización mixta del modelo multimodal LFM2.5-VL-3B de Liquid AI, publicada por el usuario brainworkup. Se distribuye en formato MLX (Apple Silicon) y emplea la herramienta oQ (oMLX v0.7.3) para aplicar cuantización de precisión mixta: la mayor parte de los pesos (86,344 %) se almacena en 8 bits afín con grupo de 64, mientras que el 13,656 % restante se mantiene en BF16 para preservar la fidelidad de las capas más sensibles. El resultado es un checkpoint de 3.123.483.888 parámetros con un promedio efectivo de 9,524 bits por peso y un almacenamiento total de 3,463 GiB.

El modelo combina un componente de lenguaje de 2.697B parámetros con un codificador visual de 0.426B, lo que lo sitúa en la categoría de modelos visión-lenguaje compactos. Su interés práctico radica en que permite ejecutar inferencia multimodal en hardware Apple Silicon con un consumo de memoria moderado, algo relevante para desarrolladores que trabajan en local sin acceso a GPUs de datacenter.

No obstante, conviene subrayar que esta ficha describe una cuantización de terceros, no el modelo original. La model card publicada es extremadamente escueta: no incluye información sobre arquitectura interna, datos de entrenamiento, benchmarks, licencia ni idiomas soportados. Todo lo que no aparece en la información proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | lfm2_vl (modelo visión-lenguaje; detalle interno no disponible) |
| Parametros totales | 3.123.483.888 (3,123B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit afín grupo 64 (86,344 % de los pesos) + BF16 (13,656 %); promedio efectivo 9,524 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización oQ |
| Tamano del repo | 7,5 GB |
| Almacenamiento del checkpoint | 3,463 GiB (3,719 GB) |
| Desglose: modelo de lenguaje | 2,697B parámetros, 2,669 GiB |
| Desglose: visión | 0,426B parámetros, 0,794 GiB |
| Libreria | mlx |
| Herramienta de cuantizacion | oQ (oMLX v0.7.3) |

## Arquitectura y entrenamiento

La información disponible identifica el tag de arquitectura `lfm2_vl`, lo que indica un modelo multimodal que acopla un backbone de lenguaje con un codificador visual. El desglose de pesos confirma esta separación: 2.697B parámetros corresponden al modelo de lenguaje y 0.426B al componente de visión. No se dispone de detalles sobre el tipo de transformer, el mecanismo de atención, la estrategia de fusión multimodal ni la resolución de imagen soportada.

Respecto al entrenamiento, la model card no documenta el número de tokens, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se indica qué parte del checkpoint original se mantuvo en BF16 durante la cuantización ni el criterio de selección de capas sensibles aplicado por oQ. La única innovación técnica documentada es el propio esquema de cuantización mixta: asignar 8 bits a la mayoría de tensores y preservar BF16 en un subconjunto reducido para limitar la degradación de calidad.

## Capacidades

- Procesamiento de imagen y texto de forma conjunta, según el tag de arquitectura `lfm2_vl` y la presencia de un módulo visual de 0.426B parámetros.
- Generación de texto condicionada por entrada visual (descripción de imágenes, respuesta a preguntas sobre contenido gráfico), aunque no se detallan capacidades específicas en la model card.
- Ejecución en Apple Silicon mediante MLX, con soporte nativo de pesos cuantizados.
- Capacidades de tool calling, agentes, razonamiento multi-paso, matemáticas o código: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Análisis de documentos escaneados en local: el modelo puede recibir una imagen de página y generar texto descriptivo o extractivo, ejecutándose íntegramente en un Mac sin enviar datos a servicios externos, lo que resulta adecuado para material confidencial.
- Asistencia visual en entornos de desarrollo: integrado en un IDE o script de MLX, permite describir capturas de pantalla, diagramas de arquitectura o gráficos de resultados para acelerar la revisión de documentación técnica.
- Prototipado rápido de aplicaciones multimodal en Apple Silicon: al ocupar 3,463 GiB, cabe en la memoria unificada de un MacBook con 16 GB y permite iterar sobre pipelines de visión-lenguaje sin infraestructura cloud.
- Etiquetado semiautomático de imágenes: generación de descripciones y metadatos para conjuntos de datos de entrenamiento, con la ventaja de que el proceso corre en la máquina del investigador y facilita el cumplimiento de requisitos de privacidad.
- Verificación de contenido gráfico en flujos de publicación: comprobación de que una imagen coincide con el texto que la acompaña antes de publicar, usando el modelo como filtro local de bajo coste.
- Educación y accesibilidad: generación de descripciones alternativas de imágenes para lectores de pantalla, desplegable en un equipo de sobremesa con GPU integrada de Apple.
- Investigación sobre cuantización: este checkpoint sirve como caso de estudio para medir el impacto de la cuantización mixta 8-bit/BF16 en tareas visión-lenguaje, comparándolo con el modelo original en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 3,463 GiB solo para los pesos; con overhead de ejecución (KV cache, buffers de activación, procesamiento de imagen) es razonable reservar entre 5 y 7 GB.
- Hardware objetivo: Apple Silicon con MLX. Cabe en equipos con 16 GB de memoria unificada; con 8 GB el margen es muy ajustado y depende de la resolución de imagen y la longitud de contexto.
- GPUs NVIDIA (A100, H100, RTX 4090): no aplicables directamente, ya que el checkpoint está en formato MLX y no en safetensors estándar de PyTorch ni GGUF.
- Opciones de despliegue: `mlx-lm` y el ecosistema oMLX. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-VL-3B-MLX-oQ8e (este) | 3,123B | no disponible | MLX safetensors cuantizado | no disponible | Cuantización de terceros, 9,524 bits/peso efectivos |
| LFM2.5-VL-3B (original) | 3,123B (presumiblemente) | no disponible | no disponible | no disponible | Modelo base de Liquid AI; datos no verificados en esta búsqueda |
| Alternativas de ~3B visión-lenguaje | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para establecer una comparación rigurosa |

No se dispone de información suficiente para comparar parámetros, contexto, rendimiento o licencia con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La model card no especifica licencia. No se puede asumir uso comercial permitido; es imprescindible consultar la licencia del modelo original LFM2.5-VL-3B de Liquid AI antes de cualquier despliegue en producción.
- Se trata de una cuantización de terceros con 43 descargas y 0 likes: no hay validación comunitaria ni evidencia publicada de que la calidad se mantenga respecto al checkpoint en BF16.
- El esquema mixto deja un 13,656 % de los pesos en BF16, pero no se documenta qué capas se preservaron ni si el módulo visual sufrió degradación, algo crítico en tareas de percepción fina (OCR, lectura de gráficos).
- Riesgo de alucinación: no cuantificado. En modelos visión-lenguaje pequeños es habitual que se inventen detalles de imágenes poco nítidas o con texto denso.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento aceptable en castellano.
- Longitud de contexto desconocida, lo que impide planificar casos de uso con documentos largos o conversaciones multi-turno extensas.
- Formato MLX exclusivo: no es portable a GPUs NVIDIA ni a entornos de servidor convencionales sin reconversión.
- El repositorio ocupa 7,5 GB frente a los 3,463 GiB del checkpoint, probablemente por artefactos adicionales; conviene revisar los archivos antes de descargar.
- Ausencia total de benchmarks: cualquier decisión de adopción debería acompañarse de una evaluación propia sobre el caso de uso concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brainworkup/LFM2.5-VL-3B-MLX-oQ8e
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
- Modelo base LFM2.5-VL-3B de Liquid AI: no disponible en la información proporcionada
- Paper, blog o demo oficial: no disponible en la información proporcionada
