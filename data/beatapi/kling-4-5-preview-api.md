# beatapi/Kling-4.5-Preview-API

## Resumen
Kling 4.5 Preview (`kling-v4.5-preview`) es un modelo comercial de generación de vídeo desarrollado por Kuaishou, orientado a la producción de clips de 4 a 45 segundos en resolución 1080p con audio nativo sincronizado. Su rasgo diferencial es el flujo de trabajo de borrador a vídeo final: permite iterar en 480p (movimiento de cámara, interpretación, sincronía labial) y promocionar la toma elegida a 1080p manteniendo el bloqueo de movimiento, gracias al identificador `draft_task_id` con validez de siete días y un solo uso.

El repositorio de Hugging Face con identificador `beatapi/Kling-4.5-Preview-API` no contiene pesos del modelo: es un paquete de integración mantenido por BeatAPI que reúne guías REST, un subconjunto de OpenAPI 3.1 (`openapi_kling_4_5.json`) y configuraciones de cliente MCP remoto (`mcp_config.json`). El modelo es de pesos cerrados y se consume únicamente a través de una API alojada (`POST https://api.beatapi.io/v1/videos/tasks` o el MCP remoto en `https://beatapi.io/mcp`).

La relevancia actual del modelo radica en su posicionamiento en la arena ciega de diciembre de 2026: primer puesto en la categoría de animación con 1174 Elo y una tasa de victoria del 72,7%, además de precios de API competitivos (0,1576 USD por segundo en 1080p y 0,049 USD por segundo en borrador 480p) y soporte de seis relaciones de aspecto. La información sobre arquitectura, número de parámetros y datos de entrenamiento no está disponible públicamente.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (modelo de pesos cerrados; no hay checkpoints públicos) |
| Idiomas soportados | Inglés (`en`), chino (`zh`), japonés (`ja`), coreano (`ko`) |
| Licencia | MIT (aplicable al repositorio de integración; el modelo en sí es comercial y de pesos cerrados) |
| Formato de pesos | No disponible. No hay archivos `.safetensors` ni artefactos de entrenamiento; el repositorio contiene JSON de OpenAPI y configuración MCP |

## Arquitectura y entrenamiento
No se ha publicado información sobre la arquitectura interna del modelo (tipo de red, mecanismos de atención, compresión temporal ni módulo de generación de audio). Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos, ni si se emplearon técnicas de ajuste como RLHF o DPO. La model card solo describe capacidades observables: generación de vídeo de 4 a 45 segundos en una sola toma, audio nativo sincronizado, soporte de texto a vídeo, imagen a vídeo y vídeo a partir de fotogramas iniciales y finales, y promoción de borrador 480p a 1080p con movimiento bloqueado.

La innovación técnica documentada es el flujo de trabajo de promoción bloqueada: el usuario genera un borrador a 480p con `draft: true`, itera la toma y después promociona exactamente esa toma a 1080p mediante `draft_task_id` dentro de un plazo de siete días. Según las cifras del autor, este esquema reduce los costes de múltiples tomas entre un 18,9% y un 43,9% frente a la generación directa en 1080p, y hasta un 55,1% frente a la generación directa en los precios oficiales o de fal.ai. El modelo incluye además validación previa al cobro mediante HTTP 400 (coste cero) y reembolsos automáticos del 100% en tareas fallidas.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video) en duraciones de 4 a 45 segundos en una sola toma, hasta 1080p.
- Generación de vídeo a partir de imagen (image-to-video), incluido el anclaje de movimiento a una primera imagen de referencia (`@image_1`).
- Generación entre fotograma inicial y fotograma final, con sincronía labial en diálogos hablados.
- Audio nativo sincronizado con la imagen, incluido sin coste adicional según el autor.
- Seis relaciones de aspecto: `16:9`, `9:16`, `1:1`, `4:3`, `3:4` y `21:9`.
- Flujo de borrador 480p a 1080p con movimiento bloqueado (`draft: true` y `draft_task_id`).
- Integración mediante API REST (un único endpoint `POST /v1/videos/tasks`) y mediante MCP remoto, con soporte de herramientas para agentes.
- Idiomas admitidos en las indicaciones: inglés, chino, japonés y coreano.
- No se documentan capacidades de razonamiento textual, generación de código o visión general fuera del dominio de vídeo.

## Casos de uso
- Publicidad y microcontenido vertical: generación de clips de 4 a 45 segundos en `9:16` para redes sociales, con audio sincronizado incluido y coste de 0,1576 USD por segundo en 1080p.
- Iteración creativa con presupuesto controlado: generación de borradores en 480p a 0,049 USD por segundo para ajustar cámara e interpretación, y promoción de la mejor toma a 1080p mediante `draft_task_id` sin volver a renderizar.
- Sincronía labial para doblaje y formación: uso del modo de fotograma inicial y final para producir diálogos hablados con sincronía labial en inglés, chino, japonés o coreano.
- Documental de primera toma: anclaje del movimiento mecánico a una imagen de referencia (`@image_1`) para mantener coherencia física en planos de objetos o maquinaria, como se muestra en el ejemplo del fuelle de órgano.
- Animación y efectos visuales: categoría en la que el modelo lidera la arena ciega (1174 Elo en animación, 76% en movimiento y 74% en VFX), adecuado para secuencias coreografiadas y planos con movimiento rítmico.
- Integración en agentes y automatizaciones: llamada al endpoint REST o al MCP remoto desde un agente que genere vídeos bajo demanda, con validación HTTP 400 previa al cobro para evitar tareas mal formadas.
- Prototipado de vídeo en pipelines de CI: uso del subconjunto OpenAPI 3.1 del repositorio para generar clientes y pruebas de contrato antes de integrar la API en producción.

## Benchmarks y rendimiento
Los datos proceden de la instantánea de la arena ciega del 15 de diciembre de 2026, con 196.765 votos totales, publicada por el autor del repositorio.

| Métrica | Resultado |
|---|---|
| Categoría animación | Puesto 1, 1174 Elo, 72,7% de tasa de victoria (+81 sobre HappyWan) |
| Puntuación de movimiento | 76% |
| Puntuación de VFX | 74% |
| Puntuación de interpretación (acting) | 69% |
| Consistencia | 67% |
| Seguimiento de instrucciones (prompt following) | 67% |
| Realismo | 61% |

| Comparación cara a cara | Tasa de victoria de Kling 4.5 Preview |
|---|---|
| Frente a HappyWan | 55% |
| Frente a Seedance 2.5 | 65% |
| Frente a MAGI-2 | 71% |
| Frente a Kling 4.0 | 77% |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K ni métricas de texto en la información disponible, dado que el modelo es exclusivamente de generación de vídeo. No se proporcionan cifras de latencia ni de rendimiento en tareas por segundo.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El modelo no se distribuye en pesos abiertos y solo se accede mediante API alojada, por lo que no requiere hardware local.
- GPU recomendadas: no aplica para el usuario final; la inferencia se ejecuta en la infraestructura del proveedor.
- Ejecución en GPU de consumo: no es posible localmente al no existir checkpoints públicos (`.safetensors`, GGUF u otros).
- Opciones de despliegue: API REST (`POST https://api.beatapi.io/v1/videos/tasks`) o MCP remoto (`https://beatapi.io/mcp`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. Sí se documenta que la validación previa devuelve HTTP 400 antes de facturar y que las tareas fallidas se reembolsan automáticamente al 100%.

## Comparativa con modelos similares
| Modelo / plataforma | Duración y resolución | Precio 1080p (USD/s) | Borrador bloqueado a 1080p | Licencia / disponibilidad |
|---|---|---|---|---|
| Kling 4.5 Preview (BeatAPI) | 4–45 s, 1080p | 0,1576 | Sí (`draft_task_id`, 7 días, un uso) | Comercial, pesos cerrados vía API |
| Kling 4.5 Preview (Kling AI oficial promoción / fal.ai) | 4–45 s, 1080p | 0,197 | Sí (`draft-to-video`) | Comercial, pesos cerrados vía API |
| Kling 4.5 Preview (Replicate) | 4–45 s, 1080p | 0,197 | No (el render 1080p crea una toma nueva) | Comercial, pesos cerrados vía API |
| Kling 4.5 Preview (Runware) | 4–45 s, 1080p | 0,197 | Sí (`inputs.draftId`) | Comercial, pesos cerrados vía API |
| Seedance 2.5 | No disponible | No disponible | No disponible | No disponible |
| HappyWan | No disponible | No disponible | No disponible | No disponible |
| MAGI-2 | No disponible | No disponible | No disponible | No disponible |

En la comparativa de rendimiento de la arena ciega, Kling 4.5 Preview supera a HappyWan (55%), Seedance 2.5 (65%), MAGI-2 (71%) y Kling 4.0 (77%). No hay datos públicos de parámetros, ventana de contexto ni licencia de esos tres modelos en la información disponible.

## Limitaciones y advertencias
- El modelo es de pesos cerrados: no hay checkpoints públicos ni posibilidad de ejecución local o ajuste fino; el repositorio de Hugging Face solo contiene guías de integración, un subconjunto OpenAPI 3.1 y configuración MCP.
- La licencia MIT del repositorio cubre el material de integración, no el modelo subyacente, cuyo uso está sujeto a los términos comerciales del proveedor de la API.
- No se dispone de información sobre sesgos, composición del conjunto de entrenamiento ni tasas de alucinación o artefactos visuales; el rendimiento en realismo es la dimensión más baja (61%) en la arena ciega.
- El soporte de idiomas se limita a inglés, chino, japonés y coreano; no se documenta castellano ni otros idiomas.
- La duración máxima es de 45 segundos por toma; no se documentan capacidades de vídeo de mayor duración ni de extensión de clips.
- La promoción de borrador a 1080p tiene un plazo de siete días y un solo uso por `draft_task_id`; fuera de ese plazo o tras el uso, debe generarse una toma nueva.
- Las cifras de benchmarks y precios proceden del propio autor del repositorio (BeatAPI) y de una instantánea de la arena ciega de diciembre de 2026; conviene verificarlas de forma independiente antes de decisiones de producción.
- El repositorio registra 0 descargas y 1 me gusta en el momento de la ficha, con creación el 20 de diciembre de 2026 y última actualización el 30 de diciembre de 2026, lo que indica un proyecto muy reciente y sin adopción consolidada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/beatapi/Kling-4.5-Preview-API
- Página de la API: https://beatapi.io/kling-4.5-api
- Referencia de la API: https://beatapi.io/docs/api-reference/video-api/kling-v4-5-preview
- Endpoint MCP remoto: https://beatapi.io/mcp
- Space de demostración: https://huggingface.co/spaces/beatapi/Kling-4.5-Preview-API-Studio
- Conjunto de datos de benchmarks: https://huggingface.co/datasets/beatapi/kling-4-5-api-benchmarks
