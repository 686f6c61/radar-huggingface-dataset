# mradermacher/rootformer-omni-v25-arabic-code-27b-GGUF

## Resumen

Rootformer Omni v25 Arabic Code 27B es un modelo de lenguaje bilingüe (árabe-inglés) orientado a traducción automática, gramática del árabe clásico y generación de código para ingeniería de software. Lo desarrolla el autor `enver` en Hugging Face y esta ficha documenta la versión cuantizada en GGUF publicada por `mradermacher`. El modelo base cuenta con 27.320.697.856 parámetros (unos 27,3 mil millones) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia del modelo radica en su doble especialización: por un lado, cubre tareas de software engineering y agentic coding (los tags mencionan SWE-bench y SWE-bench Verified, así como un benchmark propio denominado "khalilswe"); por otro, incorpora capacidades específicas para árabe clásico, traducción árabe-inglés y gramática árabe clásica, un nicho poco cubierto por los modelos generalistas. Los tags también referencian arquitecturas `qwen3_5` y `qwen3.8`, lo que sugiere una base derivada de la familia Qwen 3, aunque no se detalla la arquitectura exacta en la información disponible.

El repositorio GGUF incluye cuantizaciones estáticas desde Q2_K hasta Q8_0, además de un módulo multimodal (mmproj) en Q8_0 y f16, lo que indica que el modelo base incorpora capacidades de visión. El tamaño total del repositorio es de 176,9 GB, y la versión original en bfloat16 está pensada para su uso con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de la familia Qwen 3 (tags `qwen3_5`, `qwen3.8`); detalles exactos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS (según tags), mmproj Q8_0 y f16 |
| Idiomas soportados | árabe (ar), inglés (en), código (code) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors/bfloat16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de los tags `qwen3_5` y `qwen3.8`, que apuntan a una base derivada de la familia Qwen 3. El modelo se distribuye con pesos en bfloat16 y es compatible con vLLM, lo que sugiere una arquitectura transformer estándar con atención completa. No se especifica si emplea mezcla de expertos (MoE), atención lineal u otras innovaciones. El tag `orthogonal-merge` podría referirse a una técnica de fusión de modelos o de pesos, pero no se aporta documentación al respecto.

En cuanto al entrenamiento, no se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Los tags indican especialización en árabe clásico, traducción árabe-inglés, gramática árabe clásica y tareas de ingeniería de software (SWE-bench, agentic coding), lo que sugiere un ajuste fino orientado a estos dominios, pero los detalles concretos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en árabe e inglés, con especial atención al árabe clásico.
- Traducción automática árabe-inglés.
- Razonamiento sobre gramática del árabe clásico.
- Generación de código y tareas de ingeniería de software (tags `code`, `coding`, `software-engineering`).
- Capacidades agenticas y de razonamiento multi-paso (tag `agentic`).
- Evaluación orientada a SWE-bench y SWE-bench Verified (según tags).
- Capacidades multimodales: el repositorio incluye módulos mmproj, lo que indica soporte de visión en el modelo base.
- Conversacional (tag `conversational`).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Traducción automática árabe-inglés en producción: el modelo está especializado en este par de idiomas y puede integrarse en pipelines de traducción documental, con la ventaja de cubrir registro clásico que los modelos generalistas suelen descuidar.
- Procesamiento de textos del árabe clásico: análisis gramatical, normalización y anotación de corpus históricos o religiosos, aprovechando el ajuste específico en gramática árabe clásica.
- Asistencia a desarrolladores en regiones arabófonas: generación y revisión de código con explicaciones en árabe, útil para equipos que trabajan en ambos idiomas.
- Resolución automática de incidencias de software: los tags de SWE-bench y agentic sugieren uso en pipelines de reparación de bugs y generación de parches dentro de flujos de CI/CD.
- Atención al cliente bilingüe: conversaciones multi-turno en árabe e inglés, con la salvedad de que la longitud de contexto no está documentada y debe validarse empíricamente.
- Documentación técnica bilingüe: generación de documentación y comentarios de código en árabe a partir de fuentes en inglés, o viceversa.
- Investigación en lingüística computacional del árabe: evaluación de modelos especializados frente a generalistas en tareas de gramática y traducción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los tags mencionan SWE-bench, SWE-bench Verified y un benchmark denominado "khalilswe", pero no se aportan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización (solo pesos, sin overhead de contexto):
  - Q2_K: ~11,4 GB.
  - Q3_K_S: ~12,4 GB; Q3_K_M: ~13,8 GB; Q3_K_L: ~15,1 GB.
  - Q4_K_S: ~16,0 GB; Q4_K_M: ~17,1 GB.
  - Q5_K_S: ~19,1 GB; Q5_K_M: tamaño no listado explícitamente pero en torno a 20 GB.
  - Q6_K: ~22,6 GB.
  - Q8_0: ~29,2 GB.
- El modelo base en bfloat16 requiere aproximadamente 55 GB solo para pesos, por lo que necesita GPU de 80 GB (A100, H100) o múltiples GPU.
- En GPU de consumo: las cuantizaciones Q4_K_M (~17 GB) caben en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado; Q6_K y Q8_0 requieren 24 GB o más y dejan poco margen para el KV cache.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM para el modelo base en bfloat16 (el tag `vllm` lo confirma).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado benchmarks; el rendimiento real en SWE-bench o traducción no está verificado de forma independiente.
- La longitud de contexto no está documentada, lo que impide planificar cargas de trabajo con contextos largos sin validación previa.
- El modelo está especializado en árabe e inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en tareas de gramática o traducción de textos especializados.
- Los sesgos concretos no están documentados; cabe esperar sesgos derivados de los datos de entrenamiento, no publicados.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) pueden degradar notablemente la calidad, especialmente en tareas de código y gramática.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base `enver/rootformer-omni-v25-arabic-code-27b` antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/rootformer-omni-v25-arabic-code-27b-GGUF
- Modelo base: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Página de resumen del cuantizador: https://hf.tst.eu/model#rootformer-omni-v25-arabic-code-27b-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
