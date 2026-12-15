# argela-tr/Pasban-Bilge

## Resumen

Pasban-Bilge es un modelo de lenguaje de ~9.000 millones de parámetros desarrollado por Argela, un fine-tune de Bilge-9B-Base (TÜBİTAK BİLGEM) orientado a turco como idioma principal. Emplea una arquitectura Qwen3 densa con atención de consultas agrupadas (GQA) y ofrece razonamiento híbrido: el usuario decide por petición si el modelo responde directamente o si razona paso a paso, con tres niveles de esfuerzo de razonamiento (`low`, `medium`, `high`).

Su rasgo diferencial es una ventana de contexto de 163.840 tokens obtenida mediante YaRN (factor 4 sobre los 40.960 nativos), lo que lo hace adecuado para documentos largos en turco. Es relevante porque cubre un hueco poco atendido: asistentes conversacionales de alta calidad centrados en turco, con soporte de inglés cuando se le pregunta en inglés, y publicado bajo licencia comunitaria Bilge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3, decoder denso con GQA |
| Parámetros totales | ~9B (9.031.693.312 según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 163.840 tokens (YaRN ×4 sobre 40.960 nativos) |
| Tipos de cuantización | no disponible (pesos en bfloat16; existe versión FP8: Pasban-Bilge-FP8) |
| Idiomas soportados | turco (principal) e inglés |
| Licencia | bilge-community-1.0 (Bilge Community License) |
| Formato de pesos | safetensors (transformers) |

Datos adicionales de arquitectura: 36 capas, 32 cabezas de atención Q y 8 KV, tamaño oculto 4096, vocabulario de 144.000 tokens, precisión bfloat16.

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa de la familia Qwen3, con GQA para reducir el coste de la caché KV en contextos largos. El modelo base es Bilge-9B-Base, desarrollado por TÜBİTAK BİLGEM; Argela lo ha afinado para comportamiento conversacional y razonamiento híbrido. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

La innovación técnica destacable es la extensión de contexto con YaRN a 163.840 tokens y el sistema de razonamiento configurable: `enable_thinking` activa o desactiva el razonamiento por petición, y `reasoning_effort` inyecta una línea `Düşünme eforu: <level>` en el turno de sistema para modular la longitud del razonamiento. El chat template elimina automáticamente el razonamiento de turnos anteriores en conversaciones multiturno.

## Capacidades

- Generación de texto conversacional multiturno en turco e inglés.
- Razonamiento híbrido con etiquetas think: el modelo puede responder directamente o razonar antes de contestar.
- Tres niveles de esfuerzo de razonamiento (`low`, `medium`, `high`).
- Contexto largo de 163.840 tokens para documentos extensos.
- Codificación y matemáticas: no se documenta explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, vía modo thinking; no se documenta uso agéntico.
- Capacidades multilingües: turco como idioma principal, inglés como secundario.
- Integración con text-generation-inference y endpoints compatibles con OpenAI.

## Casos de uso

- Asistencia conversacional en turco: el modelo gestiona diálogos multiturno con contexto de 163.840 tokens, adecuado para atención al cliente en turco donde el historial de conversación puede ser extenso.
- Análisis de documentos largos en turco: contratos, informes o expedientes de decenas de miles de tokens caben en una sola ventana gracias a YaRN ×4, sin necesidad de trocear el texto.
- Razonamiento matemático y lógico en turco: con `enable_thinking=True` y `reasoning_effort="high"` el modelo produce cadenas de razonamiento más largas y cuidadosas para problemas complejos.
- Respuestas rápidas de baja latencia: con `enable_thinking=False` se obtienen respuestas directas sin cadena de razonamiento, útil en chat interactivo donde prima la velocidad.
- Despliegue en producción con vLLM: el modelo se sirve con `--reasoning-parser qwen3`, que separa razonamiento y respuesta final, facilitando integrarlo en APIs compatibles con OpenAI.
- Generación de contenido en turco con control de calidad: el ajuste por niveles de esfuerzo permite usar `low` para borradores rápidos y `high` para revisión final.
- Fine-tuning posterior: al ser un modelo de ~9B con pesos safetensors y licencia comunitaria, sirve como base para ajustes específicos de dominio en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~18 GB de pesos, más caché KV; con contexto de 163.840 tokens la caché KV crece de forma significativa (36 capas, 8 cabezas KV), por lo que se recomienda GPU con 40-80 GB para contextos muy largos.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para contexto completo; RTX 4090 24 GB para contextos moderados en bfloat16.
- Versión FP8 (Pasban-Bilge-FP8) reduce el requisito de memoria a aproximadamente la mitad, más adecuada para GPUs de 24 GB.
- Cabe en GPU de consumo (RTX 4090) siempre que se limite la longitud de contexto o se use cuantización.
- Opciones de despliegue: vLLM (recomendado, con `--reasoning-parser qwen3`), Transformers, text-generation-inference (tag `text-generation-inference` en el Hub). No se documenta soporte GGUF/Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia |
|---|---|---|---|---|
| Pasban-Bilge | ~9B | 163.840 | tr, en | bilge-community-1.0 |
| Bilge-9B-Base | ~9B | no disponible | tr, en | bilge-community-1.0 |
| Qwen3-8B | ~8B | 40.960 nativos (extensible) | multilingüe | Apache 2.0 |

Pasban-Bilge se diferencia de Bilge-9B-Base por el ajuste conversacional, el razonamiento híbrido configurable y la extensión de contexto con YaRN. Frente a Qwen3-8B, comparte arquitectura pero está especializado en turco y bajo licencia comunitaria en lugar de Apache 2.0.

## Limitaciones y advertencias

- Licencia `bilge-community-1.0`: no es una licencia permisiva estándar; es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial.
- "Tübitak Bilge" es marca de TÜBİTAK BİLGEM; Pasban-Bilge no es una publicación oficial ni está respaldado por TÜBİTAK BİLGEM.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como modelo de 9B, puede generar contenido incorrecto en dominios especializados.
- En modo thinking se desaconseja la decodificación greedy (temperatura 0), que puede provocar repeticiones; se recomienda temperature 0.6, top_p 0.95, top_k 20.
- El razonamiento de turnos anteriores se descarta en el chat template; en multiturno hay que reenviar solo las respuestas finales en el historial.
- Soporte limitado a turco e inglés; el rendimiento en otros idiomas no está documentado.
- Sesgos conocidos: no disponible.
- En contextos muy largos (163.840 tokens) la caché KV exige hardware de gama alta; sin cuantización FP8 o limitación de contexto puede no caber en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/argela-tr/Pasban-Bilge
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
