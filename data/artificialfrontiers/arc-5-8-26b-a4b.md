# ArtificialFrontiers/Arc-5.8-26B-A4B

## Resumen

Arc 5.8 26B-A4B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y 4.000 millones activos por token, desarrollado mediante post-entrenamiento y fine-tuning por Brink Intelligence sobre el modelo base `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`, derivado a su vez de la arquitectura Gemma 4. Se distribuye en formato GGUF con cuantización Q4_K_M (16,8 GB) y está orientado a generación de código, auditoría de seguridad autorizada, razonamiento, ciencia y scripting de modelado 3D.

El modelo resuelve el compromiso entre velocidad y capacidad: al activar solo 4B parámetros por token, ofrece la latencia de un modelo pequeño con el conocimiento de uno de 26B. Incorpora niveles de esfuerzo configurables (presupuestos de razonamiento desde 0 hasta 16.384 tokens) y está post-entrenado para emitir bloques de tool calling estructurados en el contexto de flujos de agentes locales.

Es relevante ahora porque combina un tamaño manejable en GPUs de consumo de gama alta (24 GB+ de VRAM) con capacidades de agente y tool calling que hasta hace poco requerían modelos considerablemente mayores. La fecha de publicación (diciembre de 2026) y su actualización reciente lo sitúan como una opción activa dentro del ecosistema local de inferencia con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en Gemma 4 |
| Parametros totales | 26B (25.233.142.046 según metadatos del Hub) |
| Parametros activos | 4B por token |
| Longitud de contexto | No disponible en la documentación (ejemplo oficial con `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | Inglés (en) |
| Licencia | Google Gemma Terms of Use (`gemma`) |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts derivada de la familia Gemma 4: 26B parámetros totales con 4B activos por token, lo que reduce el coste computacional por paso frente a un modelo denso de tamaño equivalente. La modalidad original de la arquitectura base es multimodal (texto + visión), pero la exportación GGUF publicada en este repositorio es solo de texto, ya que no incluye el proyector `mmproj` necesario para visión.

El post-entrenamiento fue realizado por Brink Intelligence mediante fine-tuning con LoRA en BF16 fusionada sobre `TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Se menciona explícitamente que el ajuste busca salidas concisas, técnicas y sin relleno, así como tool calling estructurado. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto técnico y conciso, con énfasis en respuestas directas y sin relleno.
- Generación y refactorización de código en múltiples lenguajes (el ejemplo oficial usa Python).
- Razonamiento configurable mediante niveles de esfuerzo: `auto` (sin límite), `none` (0 tokens), `low` (512), `medium` (2048), `high` (4096), `extra` (8192) y `max` (16384) tokens de presupuesto.
- Tool calling estructurado con bloques cercados específicos: `tool:bash`, `tool:list`, `tool:read`, `tool:write` y `tool:search`, orientados a agentes locales.
- Auditoría de seguridad autorizada y análisis de ciberseguridad.
- Scripting y generación de código para modelado 3D (Blender, OpenSCAD, Three.js, GLSL).
- Razonamiento matemático y científico.
- Capacidad multilingüe limitada al inglés según los metadatos.
- Compatible con flujos conversacionales multi-turno mediante plantillas de chat (pipeline `text-generation`).

## Casos de uso

- Autocompletado y generación de código en editor local: el modelo emite código en Python y otros lenguajes con estilo conciso; sus 4B parámetros activos permiten respuestas rápidas en GPUs de 24 GB con cuantización Q4_K_M.
- Agentes locales de edición de repositorio: gracias a los bloques estructurados `tool:read`, `tool:list`, `tool:write` y `tool:bash`, puede integrarse en un bucle agente (por ejemplo, sobre la CLI de Brink Intelligence) para leer, modificar y ejecutar comandos sobre un proyecto local.
- Análisis de seguridad defensiva en entornos aislados: uso en tareas de auditoría de código, revisión de configuraciones y generación de scripts de detección; los niveles de esfuerzo `high` y `extra` aportan trazas de razonamiento más largas en análisis complejos.
- Depuración asistida con presupuestos ajustables: el nivel `medium` (2048 tokens) está orientado a depuración cotidiana; los niveles `extra` y `max` sirven para rastrear fallos en arquitecturas grandes con trazas de verificación extensas.
- Scripting procedural 3D: generación de código para Blender, OpenSCAD, Three.js y shaders GLSL en pipelines de creación de contenido, aprovechando el enfoque declarado del post-entrenamiento en modelado 3D.
- Asistente de documentación técnica y ciencia: explicaciones concisas de conceptos científicos con presupuesto de razonamiento configurable según la profundidad deseada.
- Despliegue de API local compatible con OpenAI: mediante `llama-server` puede exponerse como endpoint para aplicaciones locales sin dependencia de la nube (ejemplo oficial con `--port 8080 -c 16384`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 17-18 GB con la cuantización Q4_K_M (16,8 GB de pesos) más espacio para caché KV y contexto; la documentación recomienda 24 GB o más de VRAM.
- GPU recomendadas: GPUs de 24 GB o superior (por ejemplo, RTX 4090, A5000, L40S, A100, H100). No se documentan cifras específicas por GPU.
- Cabe en consumer GPU: sí, en tarjetas de 24 GB con Q4_K_M; también se indica compatibilidad con Macs de memoria unificada de 32-48 GB (chips M-series Pro y Max).
- Opciones de despliegue: `llama.cpp` (llama-cli, llama-server), Ollama (mediante Modelfile) y cualquier backend compatible con GGUF; el repositorio se marca como `endpoints_compatible`.
- Latencia y throughput estimados: no se publican cifras concretas; la model card indica que la activación de 4B parámetros por token da velocidades "dramáticamente más rápidas" que un modelo denso de 26-30B, pero no aporta valores numéricos.

## Comparativa con modelos similares

Dentro de la propia línea Arc 5.8 del autor se dispone de los siguientes datos:

| Modelo | Parámetros | Arquitectura | GGUF Q4_K_M | Modalidad del GGUF | Licencia |
|---|---|---|---|---|---|
| Arc 5.8 26B-A4B | 26B (4B activos) | MoE | 16,8 GB | Texto | Gemma |
| Arc 5.8 Ultra 30B | ~29,6B | Dense | 16,9 GB | Texto | Apache 2.0 |
| Arc 5.8 9B | 9B | Dense | 5,68 GB | Texto | Apache 2.0 |
| Arc 5.8 1B | 1B | Dense | 0,81 GB | Texto | Llama 3.2 |

Comparado con Arc 5.8 Ultra 30B, el modelo MoE 26B-A4B ocupa prácticamente el mismo espacio en disco (16,8 GB frente a 16,9 GB) pero activa solo 4B parámetros por token en lugar de ~29,6B de un modelo denso, con la contrapartida de una licencia Gemma en lugar de Apache 2.0. No se dispone de resultados de benchmarks que permitan comparar rendimiento con otros modelos de tamaño o tarea equivalentes.

## Limitaciones y advertencias

- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar código o afirmaciones plausibles pero incorrectas; la model card no reporta tasas de alucinación ni estudios de evaluación.
- Idioma: los metadatos declaran únicamente inglés; el rendimiento en español no está documentado.
- Contexto: la longitud máxima de contexto no está especificada; el ejemplo oficial configura 16.384 tokens, pero no se garantiza un máximo superior.
- Licencia: Google Gemma Terms of Use, con implicaciones específicas para uso comercial y redistribución; deben revisarse los términos antes de producción.
- Visión: aunque la arquitectura base de Gemma 4 es multimodal, la exportación GGUF de este repositorio no incluye proyector vision, por lo que no admite entrada de imágenes en esta forma.
- Tool calling propietario: los bloques `tool:bash`, `tool:list`, `tool:read`, `tool:write` y `tool:search` responden a un formato específico del autor; su integración con APIs de function calling estándar requiere capa de adaptación.
- Sesgos: no se documentan análisis de sesgos ni carta de impacto del post-entrenamiento de Brink Intelligence.
- Producción: no hay datos publicados de latencia, throughput, estabilidad en contextos largos ni resultados de seguridad; las afirmaciones de velocidad son cualitativas y proceden del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-26B-A4B
- Modelo base: https://huggingface.co/TeichAI/gemma-4-26B-A4B-it-Claude-Opus-Distill-v2
- Arc 5.8 1B: https://huggingface.co/BrinkIntelligence/Arc-5.8-1B
- Arc 5.8 9B: https://huggingface.co/BrinkIntelligence/Arc-5.8-9B
- Arc 5.8 26B-A4B (org. Brink Intelligence): https://huggingface.co/BrinkIntelligence/Arc-5.8-26B-A4B
- Arc 5.8 Ultra 30B: https://huggingface.co/BrinkIntelligence/Arc-5.8-Ultra-30B
