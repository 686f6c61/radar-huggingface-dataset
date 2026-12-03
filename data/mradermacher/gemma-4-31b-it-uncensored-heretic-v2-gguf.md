# mradermacher/gemma-4-31B-it-uncensored-heretic-v2-GGUF

## Resumen

Esta ficha describe la cuantización GGUF del modelo `gemma-4-31B-it-uncensored-heretic-v2`, publicada por el usuario mradermacher. Se trata de una variante "abliterated"/"decensored" del modelo Gemma 4 de 31B parámetros en su versión instruction-tuned, en la que se han eliminado o atenuado los mecanismos de rechazo (refusals) del modelo original. El autor de la cuantización no es el autor del modelo base: mradermacher se limita a generar los ficheros GGUF estáticos a partir del modelo `llmfan46/gemma-4-31B-it-uncensored-heretic-v2`.

El modelo base cuenta con 30.697.345.596 parámetros reales (según los safetensors del repositorio) y está pensado para inferencia local mediante llama.cpp y derivados (Ollama, LM Studio, etc.). La cuantización incluye además ficheros `mmproj` (multi-modal projection), lo que indica que el modelo subyacente conserva capacidades de visión. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a la licencia propia de Gemma 4 de Google, lo que genera una ambigüedad relevante para uso comercial.

La relevancia de esta publicación es doble: por un lado, permite ejecutar un modelo de ~31B con capacidades multimodales en hardware de consumo mediante cuantizaciones de 4 bits (~18 GB); por otro, al ser una variante "uncensored", plantea consideraciones de seguridad y cumplimiento que el desarrollador debe evaluar antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredero de la familia Gemma 4), con módulo multimodal mmproj; detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (~30,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (inglés; la model card solo declara inglés) |
| Licencia | apache-2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (cuantizaciones estáticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer de la familia Gemma 4 en versión instruction-tuned (sufijo `-it`). El repositorio incluye ficheros `mmproj` (multi-modal projection), lo que confirma que el modelo base incorpora un codificador visual y es, por tanto, multimodal (texto + imagen). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación principal de esta variante es el proceso de "abliteration" o "decensoring": una modificación de los pesos orientada a eliminar la tendencia del modelo a rechazar peticiones. Los tags `heretic`, `uncensored`, `decensored`, `abliterated` y `ara` así lo indican. No se documenta la metodología exacta empleada por el autor del modelo base (`llmfan46`) para realizar esta modificación, ni el impacto que tiene sobre las capacidades generales del modelo.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Gemma 4 instruction-tuned.
- Procesamiento de imágenes (visión) gracias al módulo `mmproj` incluido en el repositorio.
- Razonamiento y respuesta a instrucciones en inglés.
- Capacidad de funcionamiento sin rechazos ante peticiones que el modelo original declinaría (comportamiento "uncensored").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente; depende del modelo base.
- Capacidades multilingües: limitadas al inglés según los metadatos (`language: en`).
- Modo "thinking" explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparándolo con el Gemma 4 original para analizar qué tipo de contenido se genera y cómo varía la calidad de las respuestas.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, drama adulto) donde el modelo original tendería a rechazar o suavizar el contenido.
- Procesamiento de documentos con imágenes en local: gracias al módulo `mmproj`, puede extraer y describir información de capturas, diagramas o documentos escaneados en un entorno sin conexión.
- Asistente personal privado: al ejecutarse en local mediante llama.cpp u Ollama, permite conversaciones sin enviar datos a servicios en la nube, útil para entornos con requisitos de privacidad.
- Red teaming y pruebas de robustez: útil para generar prompts adversarios y evaluar filtros de seguridad de otros sistemas, al disponer de un modelo que no bloquea las peticiones.
- Prototipado de chatbots en inglés sobre hardware de consumo: con la cuantización Q4_K_M (~18,8 GB) puede desplegarse en una GPU de 24 GB (RTX 3090/4090) para pruebas de concepto conversacionales.
- Análisis de contenido multimodal en pipelines de investigación: clasificación y descripción de imágenes con un modelo de ~31B ejecutado localmente, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q2_K: ~12,0 GB
  - Q3_K_M: ~15,4 GB
  - IQ4_XS: ~17,0 GB
  - Q4_K_M: ~18,8 GB
  - Q5_K_M: ~21,9 GB
  - Q6_K: ~25,3 GB
  - Q8_0: ~32,7 GB
  - Añadir ~0,9-1,3 GB si se usa el módulo multimodal `mmproj`.
- GPU recomendadas: para Q4_K_M, una RTX 3090 o RTX 4090 (24 GB) es suficiente; para Q6_K y Q8_0 se recomienda A100 40GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 y Q5 con GPUs de 24 GB; Q2_K y Q3_K_S podrían caber en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y otros motores compatibles con GGUF. Para el modelo base en safetensors, vLLM o TGI (no aplicable directamente a estos ficheros GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-uncensored-heretic-v2 (esta ficha) | ~30,7B | no disponible | apache-2.0 (con enlace a licencia Gemma) | GGUF | Variante uncensored con visión |
| Gemma 4 31B IT (original de Google) | ~31B | no disponible | Licencia Gemma | safetensors, GGUF | Modelo de referencia con filtros de seguridad |
| Otras variantes abliterated de la familia Gemma | ~27B-31B | no disponible | según autor | GGUF, safetensors | Comunidad; calidad variable |

Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica los filtros de seguridad del Gemma original, por lo que puede generar contenido ofensivo, ilegal o peligroso. No apto para aplicaciones orientadas al público sin capas adicionales de moderación.
- Riesgo de alucinación: inherente a los LLM de esta escala; no se han publicado evaluaciones específicas sobre esta variante.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia ambigua: los metadatos indican `apache-2.0`, pero el `license_link` apunta a la licencia de Gemma 4 de Google, que impone restricciones de uso (incluida la política de uso prohibido). Conviene verificar los términos aplicables antes de un uso comercial.
- La modificación "abliterated" puede degradar capacidades generales (razonamiento, coherencia) respecto al modelo original; no hay benchmarks que lo cuantifiquen.
- El autor de la cuantización no es el autor del modelo base; no se ofrece garantía sobre la integridad del proceso de modificación de pesos.
- Contexto máximo no documentado: planificar despliegues con margen y validar empíricamente.
- Tamaño del repositorio elevado (213,9 GB): requiere descargar únicamente la cuantización necesaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/gemma-4-31B-it-uncensored-heretic-v2
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/gemma-4-31B-it-uncensored-heretic-v2-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#gemma-4-31B-it-uncensored-heretic-v2-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- FAQ y peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
