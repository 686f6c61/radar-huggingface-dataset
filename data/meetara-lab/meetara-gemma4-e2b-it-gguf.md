# meetara-lab/meetara-gemma4-e2b-it-gguf

## Resumen

meetara-gemma4-e2b-it-gguf es una exportación en formato GGUF de la familia meeTARA, un proyecto de empaquetado que redistribuye el checkpoint oficial de Gemma 4 E2B instruction-tuned de Google DeepMind. El modelo se publica bajo licencia Apache 2.0 y está orientado a generación de texto conversacional en inglés, con soporte para formateo nativo de turnos de Gemma (etiquetas `<|turn|>`), tool calling y modos de razonamiento. El autor, meetara-lab, mantiene además una familia de modelos relacionados (MedGemma 2, EmbeddingGemma 2, EmbeddingGemma for Biomedicine) y una aplicación asociada.

El checkpoint cuenta con 4.647.450.147 parámetros según los metadatos del Hub y un repositorio de 11,3 GB, lo que indica que incluye múltiples cuantizaciones GGUF. La propuesta de valor no es un entrenamiento nuevo, sino un empaquetado listo para `llama.cpp` con un system prompt opcional (`meetara_default_system_en.txt`) que inyecta un comportamiento conversacional estructurado de bienvenida y respuesta cuando la aplicación no proporciona un mensaje de sistema explícito.

Es relevante ahora porque facilita el despliegue local de un modelo instruction-tuned de tamaño medio (en el rango de 4-5 mil millones de parámetros) con cuantizaciones GGUF, sin necesidad de conversión manual desde el checkpoint original, y preservando la compatibilidad con el formato de chat nativo de Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, instruction-tuned); detalles internos no disponibles |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (cuantizaciones estándar de llama.cpp; el repo incluye Q4_K_M según el ejemplo de build; catálogo completo no disponible) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con opción de proyector multimodal `--mmproj` para visión/audio) |

## Arquitectura y entrenamiento

El modelo es una exportación GGUF de un checkpoint instruction-tuned de Gemma 4 (identificado como `google/gemma-4-E2B-it` en los enlaces de la model card, aunque el campo `base_model` aparece como `unknown`). La arquitectura subyacente es la de Gemma 4 de Google DeepMind, un transformer con formateo de turnos nativo mediante etiquetas `<|turn|>` y tokens especiales propios. El proyecto meeTARA no realiza un fine-tune nuevo: preserva el formato nativo de Gemma e inyecta un comportamiento de sistema por defecto únicamente cuando el llamante no proporciona un mensaje `system`, de modo que el formateo multimodal, el tool calling y los modos de razonamiento siguen siendo compatibles con Transformers y los conversores actuales de `llama.cpp`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que la model card no los detalla. Como innovación destacable del empaquetado, se ofrece un script de conversión (`convert_to_gguf_meetara_v3_enhanced.py`) que evita inyectar plantillas ChatML al estilo Qwen —incompatibles con Gemma 4— y opta por mantener la plantilla nativa de Gemma junto con un fichero de system prompt en texto plano (`meetara_default_system_en.txt`). También se documenta la generación opcional de un proyector multimodal (`--mmproj`) para visión y audio.

## Capacidades

- Generación de texto conversacional en inglés con formateo de turnos nativo de Gemma.
- Razonamiento y modo de pensamiento (thinking modes), según la model card.
- Tool calling y function calling compatibles con el formato de Gemma.
- Soporte de formateo multimodal y proyector opcional para visión y audio (vía `--mmproj`).
- Comportamiento de sistema inyectado por defecto (bienvenida y respuesta estructurada) cuando no se pasa mensaje `system`.
- Compatibilidad con endpoints y pipelines de `text-generation`.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Asistente conversacional local en inglés: el modelo puede gestionar diálogos multi-turno con el formato nativo de Gemma, integrándose en aplicaciones de escritorio o servidores domésticos mediante `llama.cpp` u Ollama sin conversión adicional.
- Automatización de atención al cliente en inglés: al inyectar el system prompt de meeTARA por defecto, se obtiene una estructura de bienvenida y respuesta consistente en aplicaciones donde no se define un mensaje de sistema explícito.
- Integración en pipelines de agentes con tool calling: el soporte de function calling y el formateo nativo permiten encadenar llamadas a herramientas en flujos multi-paso.
- Prototipado de asistentes con razonamiento extendido: los modos de pensamiento permiten activar cadenas de razonamiento en tareas de análisis o resolución de problemas.
- Despliegue en entornos con recursos limitados: las cuantizaciones GGUF (por ejemplo Q4_K_M) permiten ejecutar el modelo en GPU de consumo o incluso en CPU, facilitando pruebas de concepto sin infraestructura dedicada.
- Evaluación comparativa de la familia meeTARA: el repositorio sirve como punto de partida para probar el ecosistema meeTARA (MedGemma 2, EmbeddingGemma 2) en tareas de recuperación y generación aumentada.
- Aplicaciones multimodales experimentales: mediante el proyector `--mmproj` se pueden explorar casos de visión y audio, aunque la model card no detalla el alcance real de estas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.647 millones de parámetros, una cuantización Q4_K_M rondaría los 2,5-3 GB de pesos, más overhead de contexto y KV cache (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPU de consumo como RTX 3060/4060/4090 con cuantizaciones bajas, y en A100/H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente sí con cuantizaciones GGUF de 4 bits, aunque el autor no lo confirma.
- Opciones de despliegue: `llama.cpp` (conversión documentada con `convert_hf_to_gguf.py`), Ollama y otros runtimes compatibles con GGUF; también Transformers para el checkpoint original.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| meetara-gemma4-e2b-it-gguf | 4.647.450.147 | no disponible | Apache 2.0 | GGUF | Hugging Face (295 descargas) |
| google/gemma-4-E2B-it | no disponible en la información | no disponible | Apache 2.0 (según la model card) | checkpoint original | Hugging Face (referenciado) |
| meeTARA MedGemma 2 E4B IT GGUF | no disponible | no disponible | no disponible | GGUF | Hugging Face (familia meeTARA) |
| meeTARA EmbeddingGemma 2 | no disponible | no disponible | no disponible | GGUF | Hugging Face (familia meeTARA) |

La comparativa directa con modelos de la misma categoría (4-5B instruction-tuned en inglés) no está disponible en la información proporcionada; el modelo base original de Google es la referencia más cercana, pero sus especificaciones completas no se detallan en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una exportación del checkpoint de Gemma 4, hereda los sesgos del modelo original, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo instruction-tuned, presenta riesgo en tareas factuales.
- Limitación de idioma: el campo `language` solo declara inglés (`en`), por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que la licencia es "la misma que Gemma 4 upstream"; conviene verificar los términos exactos del checkpoint original de Google antes de producción.
- El campo `base_model` aparece como `unknown`, lo que dificulta la trazabilidad exacta del checkpoint de origen.
- La inyección automática del system prompt de meeTARA puede alterar el comportamiento esperado si la aplicación ya define su propio mensaje de sistema; debe revisarse en producción.
- El modelo es un empaquetado, no un fine-tune: no se documentan mejoras de rendimiento respecto al checkpoint original.
- No se proporcionan datos de contexto máximo, benchmarks ni requisitos de hardware verificados, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/meetara-lab/meetara-gemma4-e2b-it-gguf
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- Búsqueda de modelos Gemma: https://huggingface.co/models?search=gemma
- meeTARA MedGemma 2: https://huggingface.co/meetara-lab/meetara-medgemma-2-e4b-it-gguf
- meeTARA EmbeddingGemma 2: https://huggingface.co/meetara-lab/meetara-embeddinggemma-2-gguf
- meeTARA EmbeddingGemma for Biomedicine: https://huggingface.co/meetara-lab/meetara-embeddinggemma-biomed-gguf
- Aplicación meeTARA: https://github.com/rbasina/meetara
- Space meeTARA: https://huggingface.co/spaces/meetara-lab/meetara
