# 0x3/span-02

## Resumen

Span-02 es un modelo de decisión de tipo frontier desarrollado por 0x3 (publicado bajo la organización respanai), consistente en un fine-tune del modelo multimodal google/gemma-4-26B-A4B-it. A diferencia de los modelos generativos convencionales, Span-02 no produce texto libre: recibe un estado (texto o JSON, más hasta 4 imágenes) y un conjunto de preguntas tipadas, y devuelve distribuciones de probabilidad calibradas para cada respuesta. Los tipos de respuesta soportados son elección entre opciones (choice), sí/no (noul), puntuación en escala (score) y número (number).

El modelo emplea una arquitectura MoE heredada de Gemma 4, con aproximadamente 26B parámetros totales de los que unos 4B están activos por token, y se distribuye cuantizado en NVFP4/FP8 con un tamaño de repositorio de 16,4 GB. Su propuesta diferencial es la eficiencia en latencia: la mayoría de peticiones se resuelven en decenas de milisegundos mediante un único forward pass que lee directamente las probabilidades de las etiquetas de las opciones, recurriendo a un breve razonamiento (con presupuesto temporal, 700 ms por defecto) solo cuando la confianza de la respuesta principal cae por debajo de 0,8.

La relevancia actual del modelo radica en su enfoque de "decisiones tipadas" para pipelines de producción: elimina el parseo de texto libre, ofrece salidas calibradas y se sirve con un motor propio en Rust/CUDA incluido en el repositorio, pensado para ejecutarse en una sola GPU Blackwell (RTX PRO 6000 o RTX 5090). En el Decision Index oficial reporta una puntuación de 62,6 (puesto 4, empatado con otros 4 modelos) con una latencia mediana de 33 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Gemma 4 26B-A4B) con cabezas de lectura de etiquetas para salidas tipadas |
| Parametros totales | 15.815.134.090 (~15,8B según safetensors; la model card indica ~26B del base con ~4B activos) |
| Parametros activos | ~4B (MoE, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 y FP8 (pesos distribuidos en 16,4 GB); 8-bit según tags |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con enlace a Gemma 4 License) |
| Formato de pesos | safetensors, cuantizado NVFP4/FP8; requiere motor propio (no transformers ni vLLM) |

## Arquitectura y entrenamiento

Span-02 es un fine-tune del modelo multimodal Gemma 4 26B-A4B-it, que emplea una arquitectura Mixture-of-Experts con aproximadamente 26B parámetros totales y unos 4B activos por token. El fine-tune transforma el modelo generativo en un modelo de decisión: en lugar de generar texto, realiza un forward pass por pregunta que lee las probabilidades de las etiquetas de las opciones disponibles (hasta 679 opciones en preguntas de tipo choice). El estado compartido se computa una sola vez por petición y se reutiliza para todas las preguntas.

El proceso de inferencia incorpora un mecanismo de razonamiento condicional: si la respuesta principal tiene probabilidad inferior a 0,8, el modelo genera un pensamiento breve (con presupuesto temporal configurable, 700 ms por defecto), vuelve a leer y promedia ambas distribuciones. Este razonamiento utiliza decodificación especulativa para mantenerse dentro del presupuesto de latencia. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el fine-tune.

## Capacidades

- Salidas tipadas calibradas: choice (1-679 opciones con probabilidades), noul (probabilidad de verdadero en preguntas sí/no), score (escala ordenada de 2-10 niveles con valor esperado) y number (valor numérico con texto y confianza).
- Procesamiento multimodal de entrada: acepta hasta 4 imágenes en formato PNG o JPG codificadas en base64, además de estado en texto o JSON.
- Razonamiento condicional con presupuesto temporal: modo auto, on u off, con budget_ms configurable entre 0 y 600.000 ms y traza opcional.
- Clasificación y enrutamiento: asignación de categorías con distribución de probabilidad completa, útil para triaje y routing.
- Extracción de valores numéricos y puntuaciones a partir de estado estructurado o texto.
- Compatibilidad de API con System One API de TypeSafe, lo que permite reutilizar clientes existentes.
- No soporta generación de texto libre ni tool calling ni agentes multi-paso; su interfaz es exclusivamente de preguntas tipadas.
- Capacidades multilingües: no disponible.

## Casos de uso

- Triaje de tickets de atención al cliente: el modelo recibe el texto del ticket como estado y preguntas de tipo choice para asignar departamento (returns, shipping, billing), con distribución de probabilidad que permite umbrales de derivación a humanos cuando la confianza es baja.
- Detección de intención de reembolso o cancelación: mediante preguntas noul se obtiene la probabilidad de que el cliente solicite un reembolso, integrable en flujos de automatización con reglas de negocio.
- Enrutamiento de leads y scoring comercial: preguntas de tipo score sobre una escala ordenada permiten puntuar prospectos y ordenar colas de ventas con un valor esperado y su distribución.
- Moderación y clasificación de contenido: clasificación multietiqueta con probabilidades calibradas sobre categorías de política, aprovechando la latencia de decenas de milisegundos para filtrado en tiempo real.
- Extracción de campos numéricos de documentos: preguntas de tipo number sobre estados JSON (por ejemplo, importes, cantidades o fechas normalizadas) con salida directa sin parseo de texto.
- Verificación visual en control de calidad: con hasta 4 imágenes por petición, el modelo puede responder preguntas sí/no o de elección sobre el estado de un producto o embalaje en líneas de inspección.
- Decisión en agentes y sistemas de recomendación: como componente de decisión de baja latencia dentro de pipelines mayores, sustituyendo llamadas a LLM generativos por consultas tipadas con salida estructurada.

## Benchmarks y rendimiento

| Benchmark (1 × RTX PRO 6000) | Resultado |
|---|---|
| Decision Index (puntuación completa) | 62,6 (puesto 4, empatado con 4 modelos) |
| Latencia mediana | 33 ms |
| Latencia p95 | 822 ms |
| Tasa de respuesta | 100% (110.201 de 110.201 peticiones) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- GPU: una sola GPU Blackwell, concretamente RTX PRO 6000 o RTX 5090, según la model card.
- VRAM estimada: el repositorio ocupa 16,4 GB en NVFP4/FP8, por lo que se requiere una GPU con al menos ~17-20 GB de VRAM libre para pesos y overhead del motor.
- No cabe en GPUs consumer de generaciones anteriores (Ada o Ampere) según la indicación explícita de Blackwell; no se confirma compatibilidad con otras arquitecturas.
- Controladores: NVIDIA driver con soporte CUDA 12.9 (Docker) o CUDA 12.8+ para compilar el motor desde fuente con cargo.
- Despliegue: exclusivamente mediante el motor propio incluido (engine/, Rust/CUDA); no es compatible con transformers ni vLLM. Se ofrece imagen Docker con arranque en ~20 s y endpoint GET /health.
- Latencia: mediana de 33 ms y p95 de 822 ms por petición en RTX PRO 6000, con razonamiento limitado a 700 ms por defecto.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Span-02 (0x3) | ~15,8B (MoE, ~4B activos) | no disponible | Decisiones tipadas con probabilidades calibradas | Apache-2.0 | Hugging Face, motor propio |
| Gemma 4 26B-A4B-it (Google) | ~26B (MoE, ~4B activos) | no disponible | Generación multimodal texto/imagen | Gemma 4 License | Hugging Face |
| Modelos LLM generativos de tamaño similar | variable | variable | Generación de texto libre | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparativa se limita a arquitectura, licencia y formato de despliegue.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, por lo que no sirve para tareas de redacción, resumen o diálogo abierto.
- Dependencia total del motor propio: los pesos no funcionan con transformers ni vLLM, lo que limita la portabilidad y obliga a usar Docker o compilar Rust/CUDA.
- Requiere hardware Blackwell específico (RTX PRO 6000 o RTX 5090); no se documenta compatibilidad con A100, H100 u otras GPUs.
- La licencia Apache-2.0 convive con un enlace a la Gemma 4 License del modelo base; conviene revisar las condiciones de uso comercial derivadas del base antes de producción.
- Riesgo de calibración deficiente fuera de distribución: las probabilidades son calibradas por el modelo, pero no se documentan evaluaciones de calibración en dominios distintos al Decision Index.
- El razonamiento condicional tiene un presupuesto temporal limitado (700 ms por defecto), lo que puede degradar la precisión en preguntas complejas si no se amplía el budget_ms.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme en castellano u otras lenguas.
- Sin datos publicados sobre sesgos, alucinación en extracción numérica ni comportamiento con imágenes fuera de dominio.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere validación externa limitada.

## Enlaces

- Hugging Face: https://huggingface.co/0x3/span-02
- Blog de presentación: https://www.respan.ai/blog/introducing-span-2
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Documentación de System One API (TypeSafe): https://docs.typesafe.ai/api
