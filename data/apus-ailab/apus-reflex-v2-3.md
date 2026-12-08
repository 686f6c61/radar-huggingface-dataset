# apus-ailab/APUS-Reflex-v2.3

## Resumen

APUS-Reflex-v2.3 es un modelo multimodal de tipo image-text-to-text publicado por el laboratorio apus-ailab bajo licencia Apache 2.0. El modelo, construido sobre la arquitectura Gemma 4 (según la etiqueta `gemma4` del repositorio), cuenta con 31.273.088.876 parámetros totales y un tamaño de repositorio de 62,6 GB en formato safetensors. Su propósito declarado es responder preguntas de tipo Choice, Noul y Score sobre un estado compartido a través de un endpoint HTTP `POST /v1/systemone`, lo que sugiere un diseño orientado a servir como componente de un sistema mayor más que como un chatbot conversacional convencional.

La model card es extremadamente escueta y funcional: describe una configuración de servicio con 131.072 tokens por secuencia codificada (contexto de 128K), un endpoint de salud `GET /healthz` y referencias a ficheros de despliegue (`DEPLOYMENT.md`), integridad (`DISTRIBUTION.json`) y procedencia (`PROVENANCE.md`, `NOTICE`). No se detallan datos de entrenamiento, composición del dataset, ni resultados de benchmarks.

El modelo resulta relevante para desarrolladores que necesiten un componente de razonamiento estructurado sobre estados compartidos con capacidad de entrada de imagen y texto y un contexto de 128K tokens, empaquetado con artefactos de despliegue y verificación de integridad. No obstante, la ausencia de documentación técnica detallada y el bajo número de descargas (18) en el momento de la consulta aconsejan tratarlo con cautela en entornos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, etiqueta `gemma4`); detalles internos no disponibles |
| Parametros totales | 31.273.088.876 (31,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens por secuencia codificada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repositorio | 62,6 GB |
| Endpoints | `POST /v1/systemone`, `GET /healthz` |

## Arquitectura y entrenamiento

La información disponible indica que el modelo se basa en la familia Gemma 4 y que procesa entradas de imagen y texto (pipeline `image-text-to-text`). Con 31,27 mil millones de parámetros y pesos en safetensors, se trata presumiblemente de un transformer denso, aunque no se especifica si emplea mezcla de expertos, atención lineal u otra innovación. La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias.

El aspecto técnico mejor documentado es la configuración de servicio: el sistema expone un endpoint `POST /v1/systemone` que responde a preguntas de tipo Choice, Noul y Score sobre un estado compartido, con un límite de 131.072 tokens por secuencia codificada. Se incluyen artefactos operativos (`DEPLOYMENT.md` para instalación y ejecución, `DISTRIBUTION.json` con sumas de verificación de ficheros, `PROVENANCE.md` y `NOTICE` para avisos de procedencia y terceros), lo que indica un empaquetado orientado a despliegue reproducible. No se detallan innovaciones de decodificación especulativa, atención lineal ni otras técnicas.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada conjunta de imagen y texto (pipeline image-text-to-text).
- Respuesta a preguntas estructuradas de tipo Choice, Noul y Score sobre un estado compartido mediante `POST /v1/systemone`.
- Gestión de contexto largo: hasta 131.072 tokens por secuencia codificada.
- Exposición como servicio HTTP con endpoint de salud (`GET /healthz`) para monitorización de disponibilidad.
- Integración con el ecosistema transformers y pesos en safetensors.
- Capacidades de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión, audio u otras capacidades especiales: solo se confirma visión (image-text-to-text); el resto no disponible.

## Casos de uso

- Clasificación y puntuación de estados compartidos: el modelo responde a preguntas Choice, Noul y Score sobre un estado común a través de `POST /v1/systemone`, lo que permite integrarlo como evaluador estructurado en sistemas de decisión o pipelines de validación.
- Procesamiento de documentos largos con imagen y texto: con 131.072 tokens de contexto, puede analizar informes extensos, contratos o expedientes que combinen páginas escaneadas y texto, respondiendo preguntas estructuradas sobre su contenido.
- Verificación de integridad en despliegues: los artefactos `DISTRIBUTION.json` y `PROVENANCE.md` permiten validar checksums y procedencia antes de desplegar el modelo en entornos regulados.
- Monitorización de servicios de IA: el endpoint `GET /healthz` facilita la integración en sistemas de observabilidad y orquestación (Kubernetes, balanceadores) para comprobar la disponibilidad del servicio.
- Extracción de información de capturas o formularios: al aceptar entrada de imagen, puede procesar pantallazos, formularios escaneados o figuras y devolver respuestas estructuradas sobre el estado representado.
- Componente de razonamiento en arquitecturas multi-servicio: al exponerse como API HTTP, encaja como microservicio especializado dentro de un sistema mayor que delegue en él consultas estructuradas sobre un estado compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 31,27 B parámetros en safetensors (probablemente bf16/fp16), se requieren aproximadamente 62,6 GB solo para los pesos; en fp16 no cabe en GPU de consumo. Con cuantización a 8 bits se estiman ~31 GB y a 4 bits ~16-18 GB, aunque no se confirman formatos de cuantización soportados.
- GPU recomendadas: para precisión completa, A100 80 GB, H100 80 GB o múltiples GPU de 24-48 GB; para cuantización 4 bits, una RTX 4090 (24 GB) podría ser suficiente para los pesos, con margen limitado para el contexto de 128K.
- Cabe en GPU de consumo: solo con cuantización agresiva (4 bits) y ventanas de contexto reducidas; el contexto completo de 131.072 tokens exige memoria adicional significativa para la caché KV.
- Opciones de despliegue: el modelo se sirve mediante un servicio HTTP propio documentado en `DEPLOYMENT.md` (endpoints `/v1/systemone` y `/healthz`); integración con transformers. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| APUS-Reflex-v2.3 | 31,27 B | 131.072 | Apache 2.0 | Multimodal image-text-to-text, servicio HTTP propio, documentación escasa |
| Gemma 2 27B | 27 B | 8.192 | Gemma license | Solo texto, contexto mucho menor, ampliamente documentado |
| Qwen2.5-VL 32B | ~32 B | 128.000 | Apache 2.0 | Multimodal, contexto comparable, benchmarks públicos y ecosistema maduro |
| Llama 3.2 90B Vision | 90 B | 128.000 | Llama license | Multimodal, mayor tamaño, requiere hardware superior |

La comparación se basa en características públicas de modelos de categoría similar; no se dispone de datos de rendimiento de APUS-Reflex-v2.3 para contrastar calidad.

## Limitaciones y advertencias

- Documentación muy escasa: la model card no detalla datos de entrenamiento, composición del dataset, sesgos conocidos ni evaluación de calidad.
- Riesgo de alucinación no cuantificado: sin benchmarks publicados no es posible estimar la fiabilidad en tareas de razonamiento o extracción.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas distintos del inglés sin validación previa.
- Contexto de 131.072 tokens: aunque amplio, exige memoria considerable para la caché KV y puede degradar la calidad en los extremos de la ventana.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse `PROVENANCE.md` y `NOTICE` por posibles obligaciones de atribución de terceros derivadas de la base Gemma 4.
- Madurez limitada: 18 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción en producción.
- Dependencia de un servicio propietario: la interfaz `POST /v1/systemone` con tipos de pregunta Choice/Noul/Score es específica y requiere adaptar la integración al contrato documentado en `DEPLOYMENT.md`.
- No se confirma soporte de cuantización ni de motores de inferencia estándar (vLLM, llama.cpp, Ollama), lo que puede limitar opciones de despliegue eficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apus-ailab/APUS-Reflex-v2.3
- Documentación de despliegue: https://huggingface.co/apus-ailab/APUS-Reflex-v2.3/blob/main/DEPLOYMENT.md
- Manifiesto de distribución y checksums: https://huggingface.co/apus-ailab/APUS-Reflex-v2.3/blob/main/DISTRIBUTION.json
- Avisos de procedencia y modificación: https://huggingface.co/apus-ailab/APUS-Reflex-v2.3/blob/main/PROVENANCE.md
- Avisos de terceros: https://huggingface.co/apus-ailab/APUS-Reflex-v2.3/blob/main/NOTICE
