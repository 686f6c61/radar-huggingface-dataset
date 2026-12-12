# mradermacher/QVan-30B-GGUF

## Resumen

QVan-30B-GGUF es un repositorio de cuantizaciones estáticas en formato GGUF del modelo base QVan-30B, publicado por el usuario mradermacher en Hugging Face. El modelo original lo desarrolla el autor identificado como vantbhp (según la referencia del README a `vantbhp/QVan-30B`). Este repositorio no introduce un modelo nuevo, sino que distribuye el mismo modelo en múltiples niveles de cuantización para facilitar su ejecución en hardware con recursos limitados.

El modelo cuenta con 27.016.584.704 parámetros (aproximadamente 27.000 millones, comercializado como "30B"), lo que lo sitúa en la categoría de modelos de gran tamaño que requieren cuantización agresiva para caber en GPUs de consumo. El repositorio ocupa 79,4 GB e incluye cuantizaciones que van desde Q2_K hasta Q8_0, además de F16, lo que permite elegir el equilibrio entre calidad y requisitos de memoria.

La relevancia de este repositorio reside en que hace accesible un modelo de ~27B en entornos locales mediante llama.cpp y herramientas compatibles con GGUF. Sin embargo, la información pública disponible es muy escasa: no se especifican licencia, idiomas, arquitectura detallada ni datos de entrenamiento, lo que limita la evaluación rigurosa del modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 27.016.584.704 (~27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas desde safetensors del modelo original) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base QVan-30B en la documentación proporcionada. El nombre y el tamaño (~27B parámetros) son compatibles con un transformer denso de gran escala, pero no se confirma si emplea atención estándar, atención lineal, arquitectura híbrida o mezcla de expertos (MoE). Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o SFT.

Lo único verificable es el proceso de cuantización: el repositorio se generó con la herramienta de mradermacher (etiquetas `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), partiendo de los pesos en formato Hugging Face del modelo original y produciendo cuantizaciones estáticas en GGUF con distintos niveles de precisión. No se documentan innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas.
- Razonamiento y código: no confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse mediante infraestructura de inferencia compatible con GGUF, pero no se especifica cuál.

## Casos de uso

- Inferencia local en estaciones de trabajo: al distribuirse en GGUF, el modelo puede ejecutarse con llama.cpp u Ollama en equipos con suficiente RAM o VRAM, usando cuantizaciones Q4_K_M o Q5_K_M para equilibrar calidad y memoria.
- Despliegue en servidores con GPU de 24 GB: la cuantización Q2_K o IQ4_XS podría permitir cargar el modelo en una RTX 4090, aunque con pérdida de calidad frente a F16.
- Prototipado de chatbots conversacionales: la orientación conversacional del modelo permite experimentar con asistentes multi-turno en entornos de desarrollo antes de escalar a producción.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece 12 niveles de cuantización, útil para medir el impacto de la compresión en la calidad de las respuestas sobre el mismo modelo base.
- Investigación sobre degradación por cuantización: permite estudiar cómo afectan Q2_K, Q3_K o Q4_K_M a tareas de generación y razonamiento en un modelo de ~27B.
- Integración en pipelines de inferencia offline: al no requerir conexión a servicios en la nube, encaja en entornos con requisitos de privacidad o sin acceso a internet, siempre que se validen previamente las capacidades reales del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en F16: aproximadamente 54 GB solo para pesos (27B × 2 bytes), más overhead de contexto y KV cache; requiere GPUs de 80 GB (A100, H100) o múltiples GPUs.
- VRAM estimada en Q8_0: ~27 GB para pesos; no cabe en una RTX 4090 de 24 GB sin offloading.
- VRAM estimada en Q4_K_M: ~16-17 GB para pesos; cabe en una RTX 4090 (24 GB) o RTX 3090 con margen para contexto moderado.
- VRAM estimada en Q2_K: ~10-11 GB para pesos; cabe en GPUs consumer de 12-16 GB (RTX 4070 Ti, RTX 4080) con contexto limitado.
- GPUs recomendadas: A100 80 GB o H100 para F16/Q8_0; RTX 4090/3090 para Q4_K_M; RTX 4080/4070 Ti para Q2_K/IQ4_XS.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles; dependen del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| QVan-30B-GGUF (este) | ~27B | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Qwen3-30B-A3B-abliterated-GGUF | ~30B (MoE, ~3B activos) | no disponible | no disponible | GGUF | Hugging Face (mradermacher) |
| Modelos densos de ~27-30B en GGUF (categoría general) | ~27-30B | variable | variable | GGUF | Hugging Face |

La comparación directa con alternativas concretas no es posible con rigor porque no se dispone de benchmarks ni de especificaciones del modelo base. El modelo más cercano identificado en la búsqueda es Qwen3-30B-A3B-abliterated-GGUF, también cuantizado por mradermacher, pero se trata de una arquitectura MoE con ~3B parámetros activos, por lo que el perfil de rendimiento y requisitos de memoria no es directamente equiparable.

## Limitaciones y advertencias

- Información insuficiente: no se documentan licencia, idiomas, arquitectura ni datos de entrenamiento, lo que impide evaluar su idoneidad para uso comercial o en dominios regulados.
- Licencia desconocida: al no especificarse, no se puede asumir permiso para uso comercial; es necesario contactar con el autor del modelo base (vantbhp) antes de desplegarlo en producción.
- Riesgo de alucinación: no cuantificado; como en cualquier modelo generativo, se recomienda validación humana en aplicaciones críticas.
- Degradación por cuantización: las versiones Q2_K y Q3_K pueden perder calidad notablemente en razonamiento y código; se recomienda Q4_K_M o superior para tareas exigentes.
- Sesgos: no documentados; sin información sobre el dataset de entrenamiento no es posible evaluar sesgos de género, idioma o dominio.
- Contexto limitado o desconocido: no se especifica la ventana de contexto, por lo que no se debe asumir soporte para documentos largos.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.
- Modelo base de origen no verificado: la referencia a `vantbhp/QVan-30B` no se ha podido contrastar con documentación adicional en la búsqueda realizada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/QVan-30B-GGUF
- Modelo base referenciado: https://huggingface.co/vantbhp/QVan-30B
- Perfil del autor de las cuantizaciones: https://huggingface.co/mradermacher
- GitHub del autor: https://github.com/mradermacher
- Repositorio de peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- Ejemplo de cuantización similar del mismo autor: https://huggingface.co/mradermacher/Qwen3-30B-A3B-abliterated-GGUF
- Perfil del autor en aimodels.fyi: https://www.aimodels.fyi/creators/huggingFace/mradermacher
