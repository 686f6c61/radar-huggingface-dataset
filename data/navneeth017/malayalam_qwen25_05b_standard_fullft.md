# Navneeth017/Malayalam_qwen25_05b_standard_fullft

## Resumen

Malayalam_qwen25_05b_standard_fullft es un ajuste fino completo (full fine-tuning, sin adaptadores LoRA) del modelo Qwen2.5-0.5B sobre un corpus de instrucciones centrado en la cultura de Kerala en malabar (malayalam). Lo desarrolla Navneeth017 y forma parte de un estudio academico publicado en SPELLL 2026 sobre modelos de lenguaje en malabar mediante supervised fine-tuning, centrado en fluidez, estilo y conocimiento cultural.

El modelo tiene 494 millones de parametros, usa tokenizador Byte-BPE con una ratio de 1,35 tokens por caracter malabar y se distribuye bajo licencia Apache-2.0 en formato safetensors para la libreria transformers. Su relevancia radica en que documenta de forma rigurosa un resultado negativo importante: el SFT instala estilo, pureza de escritura y registro en malabar, pero apenas mejora el conocimiento cultural factual, lo que lo convierte en una referencia metodologica para evaluar SFT en idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 (0,49B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (longitud de secuencia de entrenamiento: 1.536 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Malabar (ml) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only denso con tokenizador Byte-BPE. El ajuste fino fue completo (todos los pesos actualizados, sin adaptadores), con learning rate 1e-5, decaimiento coseno, 3% de warm-up, 2 epocas, batch efectivo de 16, longitud de secuencia de 1.536 tokens, perdida con mascara de prompt (completion-only loss), precision bf16, AdamW de 8 bits y semilla 42.

El corpus de entrenamiento contiene 75.239 ejemplos de entrenamiento, 4.044 de validacion y 4.197 de test, repartidos en diez dominios culturales de Kerala: cocina, festivales, artes escenicas, arquitectura, ecologia, agricultura, religion, lengua y refranes, historia y ayurveda. La misma receta se aplico a los nueve modelos del estudio. El modelo incluye un `chat_template.jinja` propio para el formato conversacional.

## Capacidades

- Generacion de texto conversacional en malabar con formato de chat (system/user/assistant).
- Instalacion de estilo, pureza de escritura malabar y registro adecuado, segun las metricas automaticas del estudio (ΔAdherencia +0,45).
- Generacion de respuestas sobre temas culturales de Kerala, aunque con calidad factual limitada (ver limitaciones).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al malabar; no se reporta rendimiento en otros idiomas.

## Casos de uso

- Investigacion en SFT para idiomas de bajos recursos: el modelo sirve como punto de comparacion reproducible (receta, semilla y corpus documentados) para medir el efecto del ajuste fino completo frente a otras tecnicas como LoRA o DPO en malabar.
- Generacion de texto en malabar con estilo nativo: util en aplicaciones donde prima la fluidez y la pureza de escritura sobre la exactitud factual, como borradores, plantillas o ejercicios de redaccion.
- Prototipado de asistentes conversacionales en malabar: su tamano (0,49B) permite ejecutarlo en hardware modesto para validar pipelines de chat, tokenizacion y plantillas antes de escalar a modelos mayores.
- Evaluacion de sesgos y alucinacion en modelos pequenos: el estudio proporciona 96 sondas de estilo y 33 sondas culturales que pueden reutilizarse como banco de pruebas.
- Fine-tuning posterior o destilacion: al ser un checkpoint pequeno con licencia Apache-2.0, puede servir de base para experimentos de adaptacion adicional en dominios concretos.
- Educacion y demostracion: permite ilustrar en docencia o talleres el efecto real del SFT sobre conocimiento cultural frente a estilo, con metricas publicadas.

## Benchmarks y rendimiento

Resultados del articulo (puntuacion humana ciega de contenido 0-3 y usabilidad en 33 sondas especificas de Kerala, base → SFT):

| Metrica | Base → SFT | Δ [IC 95%] | p de Holm |
|---|---|---|---|
| Puntuacion de contenido | 0,00 → 0,06 | +0,06 [0,00, 0,15] | 0,75 |
| Usable (%) | 0 → 0 | — | — |

Deltas automaticos de estilo (base → SFT) en la bateria de 96 sondas:

| ΔPureza | ΔCoherencia | ΔAdherencia | ΔBPC |
|---|---|---|---|
| +0,02 | +0,03 | +0,45 | −0,09 |

El hallazgo principal del estudio es que el SFT instala de forma fiable estilo, pureza de escritura y registro en malabar, pero solo produce ganancias parciales de conocimiento cultural: incluso el mejor modelo del estudio promedia 1,18/3 y la mayoria de salidas no son utilizables como respuestas factuales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en bf16/fp16 para los 494M de parametros; alrededor de 0,3-0,5 GB en cuantizacion de 4 bits.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier RTX o GTX moderna, e incluso en portatiles integrados con cuantizacion.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag endpoints_compatible), y potencialmente llama.cpp, Ollama o vLLM si se generan conversiones GGUF o se usa el checkpoint safetensors directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Malayalam_qwen25_05b_standard_fullft | 0,49B | No disponible | SFT completo en malabar (cultura de Kerala) | Apache-2.0 |
| Qwen2.5-0.5B (base) | 0,49B | 32.768 tokens (segun especificaciones publicas de Qwen2.5) | Modelo generalista multilingue | Apache-2.0 |
| Otros modelos del estudio SPELLL 2026 | No disponible | No disponible | Misma receta sobre otras bases | No disponible |

Comparado con su base Qwen2.5-0.5B, este checkpoint mejora la adherencia al estilo malabar (+0,45) a costa de una ligera perdida en BPC (−0,09), sin ganancias significativas en conocimiento cultural. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinacion factual: el propio autor advierte explicitamente de no usar el modelo para informacion factual; la puntuacion de contenido cultural es 0,06/3 y el 0% de las salidas resulto usable como respuesta factual.
- Sesgos: el corpus se limita a diez dominios culturales de Kerala, lo que puede sesgar las respuestas hacia esa perspectiva y dejar fuera otras regiones o variantes del malabar.
- Idioma: solo se documenta malabar; el rendimiento en otros idiomas no esta evaluado y probablemente sea pobre.
- Contexto: la longitud de contexto nativa no esta documentada; el entrenamiento uso 1.536 tokens, por lo que secuencias mas largas pueden degradar la calidad.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo fue modificado mediante SFT completo y el autor recomienda citar el articulo asociado.
- Uso en produccion: no apto para tareas que requieran exactitud factual sin verificacion externa; adecuado solo para generacion estilistica o como base de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/Navneeth017/Malayalam_qwen25_05b_standard_fullft
- Articulo (SPELLL 2026, Springer): https://doi.org/10.1007/978-3-032-47180-2_47
