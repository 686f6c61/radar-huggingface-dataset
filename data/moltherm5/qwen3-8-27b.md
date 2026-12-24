# moltherm5/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio de Hugging Face `moltherm5/Qwen3.8-27B` bajo licencia Apache 2.0. Según la model card, forma parte de la generación Qwen3.8 de la familia de modelos abiertos Qwen y se presenta como un modelo denso de 27 000 millones de parámetros, de despliegue compacto, con comprensión nativa de imágenes y vídeo y control flexible del modo de razonamiento.

El modelo se construye sobre la base arquitectónica de Qwen3.5 e incorpora un diseño híbrido con 64 capas que combinan Gated DeltaNet (atención lineal) y Gated Attention (atención con RoPE), además de Multi-Token Prediction (MTP) entrenado en varios pasos. La longitud de contexto nativa es de 262 144 tokens, extensible hasta 1 000 000.

Su relevancia actual radica en que combina ventana de contexto muy larga, capacidades agénticas de horizonte largo y entrada multimodal en un tamaño que cabe en una única GPU de gama alta con cuantización. El repositorio ocupa 13,5 GB y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con visión: 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)); 64 capas |
| Parametros totales | 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262 144 tokens nativos, extensible hasta 1 000 000 |
| Tipos de cuantizacion | No disponible en la documentacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face Transformers); compatible con Transformers, vLLM, SGLang y TokenSpeed |

Especificaciones adicionales de la model card: dimensión oculta de 5120; embedding de tokens de 248 320 (con padding); Gated DeltaNet con 48 cabezas lineales para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, dimensión de RoPE 64; FFN con dimensión intermedia de 17 408; salida LM de 248 320 (con padding); MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con codificador de visión y un layout híbrido de atención. Cada bloque de 4 capas intercala tres submódulos Gated DeltaNet con una Gated Attention, todos seguidos de una red feed-forward de dimensión intermedia 17 408. Gated DeltaNet emplea atención lineal con 48 cabezas para V y 16 para QK (dimensión de cabeza 128), lo que reduce el coste de atención en contextos muy largos. Gated Attention emplea 24 cabezas de consulta y 4 de clave-valor con dimensión de cabeza 256 y RoPE de dimensión 64, una configuración GQA con ratio 6:1.

El entrenamiento consta de fase de pre-entrenamiento y post-entrenamiento, sin detalle publicado sobre número de tokens, composición del dataset ni uso de RLHF o DPO en la información disponible. Se menciona Multi-Token Prediction entrenado con múltiples pasos, orientado a decodificación especulativa y a la mejora del throughput. El control del razonamiento se gestiona con etiquetas think activadas por defecto, desactivables por petición, con los parámetros `reasoning_effort` (profundidad) y `preserve_thinking` (retención de razonamiento de mensajes históricos).

## Capacidades

- Generación de texto y razonamiento en modo think configurable por petición.
- Comprensión nativa de imágenes y vídeo: diagramas STEM, documentos y vídeos de hasta una hora.
- Programación y tareas de terminal en modo agente (el benchmark Terminal Bench 2.1 aparece en la model card).
- Planificación autónoma y manejo de retroalimentación del entorno para tareas de horizonte largo.
- Soporte de tool calling y function calling (el servicio gestionado anuncia herramientas oficiales integradas).
- Modo agéntico multi-paso con retención de contexto de razonamiento entre turnos mediante `preserve_thinking`.
- Contexto largo de 262 144 tokens nativos, escalable a 1 000 000.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.
- Decodificación con Multi-Token Prediction para reducir latencia.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: con 262 144 tokens de contexto nativo, el modelo puede mantener conversaciones multi-turno con historial extenso y documentos adjuntos sin truncar, y desactivar el modo think por petición para respuestas de baja latencia.
- Agentes de programación en terminal: el modelo está evaluado en Terminal Bench 2.1 y soporta tool calling, por lo que puede integrarse en harnesses de agentes que ejecutan comandos, leen errores del entorno y corrigen código de forma iterativa.
- Análisis de documentos técnicos con diagramas: al ser un modelo visión-lenguaje nativo, puede extraer información de figuras STEM, tablas y planos junto con el texto, lo que evita pipelines separados de OCR más LLM.
- Revisión de vídeos largos: la model card declara comprensión de vídeo de hasta una hora, adecuada para resúmenes de reuniones, auditoría de grabaciones o extracción de eventos con marcas temporales.
- Investigación asistida con corpus grandes: el contexto extensible a 1 000 000 tokens permite cargar libros técnicos completos o múltiples artículos y hacer preguntas cruzadas con `reasoning_effort` elevado.
- Automatización de CI/CD: con function calling y compatibilidad con vLLM y SGLang, puede desplegarse como servicio que revisa pull requests, propone parches y ejecuta pasos de validación.
- Análisis de documentación multimodal de producto: informes con capturas, esquemas y texto en un único prompt, útil en soporte técnico de segundo nivel.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados comparativos, pero el contenido extraído está truncado y solo muestra el encabezado de la sección de programación (fila "Agentic terminal coding / Terminal Bench 2.1 (Terminus)") sin valores numéricos legibles. Los modelos de comparación listados en el encabezado son Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max.

No se han publicado resultados de benchmarks completos en la información disponible. No se deben inferir cifras de la tabla parcial.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación proporcionada. Como referencia orientativa por tamaño, 27B en BF16 requiere del orden de 54 GB solo para pesos; en cuantizaciones de 8 bits o 4 bits el requisito baja proporcionalmente, pero no hay cifras oficiales publicadas.
- GPU recomendadas: no disponibles explícitamente. Por tamaño, un modelo denso de 27B en BF16 encaja en A100 80 GB, H100 80 GB o H200; en cuantización de 4 bits puede caber en RTX 4090 (24 GB) con contexto reducido.
- Cabe en GPU de consumo: probablemente en RTX 4090 o RTX 5090 con cuantización agresiva, aunque no confirmado por el autor.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se menciona soporte GGUF ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles. El uso de MTP y de Gated DeltaNet sugiere mejoras en contextos largos, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27B denso | 262 144 nativo, hasta 1 000 000 | Apache 2.0 | Hugging Face (repo `moltherm5/Qwen3.8-27B`) |
| Qwen3.6-27B | No disponible | No disponible | No disponible | Citado en la model card; no confirmado |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | Citado en la model card; no confirmado |
| Muse Glimmer-30B | 30B (por nombre) | No disponible | No disponible | Citado en la model card; no confirmado |
| Opus4.6 Max | No disponible | No disponible | Propietaria | Citado en la model card; no confirmado |

Los datos de rendimiento comparativo no están disponibles en la información extraída. Los competidores citados aparecen únicamente como columnas de la tabla de benchmarks de la model card, sin especificaciones verificables.

## Limitaciones y advertencias

- El repositorio pertenece a la cuenta `moltherm5`, no a la organización oficial Qwen; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card enlaza a servicios gestionados de Qwen Cloud; esos servicios no forman parte del repositorio y su disponibilidad es independiente.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinación no cuantificado: no hay resultados publicados de benchmarks de fiabilidad en el material disponible.
- El modo think está activado por defecto, lo que incrementa latencia y consumo de tokens si no se desactiva explícitamente.
- El contexto de 1 000 000 tokens es una extensión anunciada, no un valor nativo; su calidad efectiva en ese rango no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero los datos de origen del entrenamiento y las obligaciones derivadas de terceros no se detallan en la información proporcionada.
- No se menciona soporte para formatos GGUF ni para llama.cpp, lo que limita el despliegue en entornos de CPU o GPU de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moltherm5/Qwen3.8-27B
- Qwen Cloud: https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
