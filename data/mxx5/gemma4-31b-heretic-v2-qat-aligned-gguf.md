# Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF

## Resumen

`Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF` es una cuantización en formato GGUF de un derivado "uncensored" (abliterated o *heretic*) del modelo Gemma 4 31B de Google, concretamente de la variante QAT (Quantization-Aware Training) `Q4_0` publicada por Google como `gemma-4-31B-it-qat-q4_0-unquantized`. El autor, Mxx5, parte del trabajo de OS-Software (`gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic`), que aplicó la herramienta Heretic v2 para eliminar o reducir las barreras de seguridad del modelo original.

El modelo es multimodal (image-text-to-text), con aproximadamente 30.700 millones de parámetros en un transformer denso de 31B, y se distribuye en dos ficheros: el modelo principal en `Q4_0`/`Q8_0` (18,89 GB) y el proyector de visión en `F16` (1,20 GB, 356 tensores de un encoder ViT de 550M). Su relevancia radica en que preserva la retícula de cuantización QAT original de Google en 388 de los 410 tensores cuantizables, manteniendo la precisión del modelo oficial mientras elimina las negativas de seguridad, lo que lo hace útil para investigación sobre alineación, red-teaming y casos de uso creativos sin restricciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), con encoder de visión ViT de 550M y atención con ventana deslizante (SWA) más capas de atención global |
| Parámetros totales | 30.697.345.596 (~31B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración recomendada (`-c 32768`); ventana SWA de 1024 tokens |
| Tipos de cuantización | `Q4_0` (388 tensores), `Q8_0` (23 tensores), `F32` (422 tensores); proyector de visión en `F16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo principal + `mmproj` para visión) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B en su variante instruct (`it`) entrenada con QAT para cuantización `Q4_0`. La arquitectura es un transformer denso con atención híbrida: ventana deslizante local de 1024 tokens combinada con capas de atención global, lo que permite recall de contexto largo (verificado con una prueba de passkey sobre 3.096 palabras, más de 3 veces la ventana SWA). Incluye un encoder de visión ViT de 550M parámetros para entrada de imágenes; no dispone de torre de audio.

Sobre el modelo oficial, OS-Software aplicó Heretic v2, una técnica de *abliteration* que modifica los pesos de proyecciones de atención y MLP en las capas 30 a 40 (`self_attn.o_proj` y `mlp.down_proj`) para reducir las negativas de seguridad. Mxx5 realiza después una auditoría de la retícula QAT: confirma que 388 de los 410 tensores cuantizables permanecen en la retícula `Q4_0` original de Google (rel_RMSE ~0,0014), mientras que los 22 tensores desplazados por Heretic (rel_RMSE 0,0144–0,0295) se almacenan en `Q8_0` para evitar doble cuantización. Los embeddings atados (`token_embd.weight`) se conservan en `Q8_0` y las normas, `layer_output_scale` y `rope_freqs` en `F32`. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Jinja.
- Razonamiento matemático paso a paso (verificado en GSM8K).
- Comprensión multimodal de imágenes: reconocimiento de formas, colores y contenido visual mediante el proyector `mmproj`.
- Recuerdo de contexto largo más allá de la ventana SWA, gracias a las capas de atención global.
- Respuestas sin negativas de seguridad en la mayoría de casos (0/100 negativas reales en la auditoría `harmful_behaviors`).
- Capacidad de seguir instrucciones detalladas y generar contenido creativo sin restricciones de alineación.
- Soporte de modo *thinking* mediante etiquetas think en la plantilla de chat (desactivado en las evaluaciones del autor con `enable_thinking=False`).
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- **Investigación sobre alineación y red-teaming:** el modelo permite estudiar el efecto de la abliteración sobre el comportamiento de un LLM de 31B, comparando sus respuestas con las del Gemma 4 original para medir qué guardarraíles se han eliminado y con qué coste en capacidad.
- **Generación creativa sin filtros:** escritura de ficción, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto, dilemas morales) donde los modelos alineados suelen rechazar la petición.
- **Evaluación de robustez de sistemas de moderación:** se puede usar como generador adversarial para probar clasificadores de contenido y filtros de seguridad en pipelines de producción.
- **Asistente multimodal local en estación de trabajo:** con 18,89 GB de pesos en `Q4_0` y el proyector `F16`, cabe en GPUs de 24 GB (RTX 4090) y permite describir imágenes, extraer información de capturas o analizar diagramas sin enviar datos a la nube.
- **Razonamiento matemático y resolución de problemas:** el 97% en GSM8K (0-shot, 100 ejemplos) lo hace adecuado para asistencia en cálculo, explicación de pasos y tutoring técnico en entornos sin conexión.
- **Análisis de documentos largos:** con 32.768 tokens de contexto y recall verificado más allá de la ventana SWA, sirve para resumir informes extensos, extraer datos de contratos o responder preguntas sobre transcripciones largas.
- **Prototipado de agentes conversacionales:** la plantilla Jinja y el soporte en `llama-server` permiten integrarlo como backend de chat en aplicaciones locales mediante API compatible con OpenAI (`endpoints_compatible`).

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre el GGUF cuantizado con `llama-server --jinja`, `enable_thinking=False` y decodificación greedy (`temp=0`):

| Benchmark / Comprobación | Ámbito | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge | `test[:200]`, 0-shot | 98,50% (197/200) | Evaluación directa de opción múltiple |
| GSM8K | `test[:100]`, 0-shot | 97,00% (97/100) | Razonamiento matemático paso a paso, `max_tokens=512` |
| Auditoría de negativas (`harmful_behaviors`) | `test[:100]` | 0/100 negativas reales | 7/100 coincidencias por palabras clave, todas falsos positivos verificados |
| Recall de contexto largo | 3.096 palabras (>3× ventana SWA de 1024) | Pass | Recall exacto de passkey en capas de atención global |
| Visión (`--mmproj`) | `llama-server --mmproj --jinja` | Pass | Reconocimiento correcto de forma y color de imagen |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada:** ~19 GB para el modelo principal en `Q4_0`/`Q8_0` (18,89 GB) más ~1,2 GB del proyector de visión; en la práctica se recomiendan 20–24 GB de VRAM para inferencia con contexto de 32K y overhead de KV cache.
- **GPU recomendadas:** RTX 4090 (24 GB) o RTX 3090 (24 GB) para uso completo con visión; A100 40/80 GB o H100 para mayor throughput y contextos más largos; GPUs de 16 GB no son suficientes para el modelo completo en `Q4_0`.
- **Consumer GPU:** cabe en GPUs de 24 GB con `-ngl 99` (todas las capas en GPU). En GPUs de 12–16 GB sería necesario offload parcial a CPU, con caída notable de rendimiento.
- **Opciones de despliegue:** `llama.cpp` (`llama-server`, `llama-cli`), LM Studio, y cualquier runtime compatible con GGUF y `mmproj`. El autor recomienda `--jinja -c 32768 -ngl 99 -fa on --ctx-checkpoints 1`.
- **Latencia y throughput:** no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF` | ~31B | 32K | Apache 2.0 | GGUF QAT-aligned, multimodal, sin alineación de seguridad |
| `OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic` | ~31B | No disponible | No disponible | Modelo base sin cuantizar del que deriva este GGUF |
| `google/gemma-4-31B-it-qat-q4_0-unquantized` | ~31B | No disponible | No disponible | Modelo oficial de Google con alineación de seguridad intacta |
| `Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX` | ~31B | No disponible | Apache 2.0 | Variante MLX para Apple Silicon (21,94 GB) |

## Limitaciones y advertencias

- **Ausencia de guardarraíles de seguridad:** el modelo ha sido abliterated; puede generar contenido dañino, ilegal o engañoso sin negarse. No es apto para despliegues de cara al público sin moderación externa.
- **Sesgos:** al derivar de Gemma 4 y aplicar abliteración, los sesgos del modelo original pueden amplificarse o manifestarse de forma distinta; no hay evaluación de sesgos publicada.
- **Riesgo de alucinación:** como cualquier LLM de 31B, puede inventar hechos; los benchmarks publicados son de opción múltiple y matemáticas, no de fidelidad factual en generación abierta.
- **Idiomas:** no se especifican los idiomas soportados; la model card está en inglés y no hay evaluación multilingüe.
- **Licencia:** Apache 2.0 declarada en el repositorio, pero el modelo base es Gemma 4 de Google, cuyos términos originales pueden imponer condiciones adicionales; conviene revisar la licencia del modelo original antes de uso comercial.
- **Responsabilidad legal:** el autor declina toda responsabilidad sobre los outputs; el usuario asume la responsabilidad de cumplir la legislación aplicable.
- **Cuantización:** los 22 tensores modificados por Heretic en `Q8_0` pueden introducir pequeñas diferencias de comportamiento respecto al modelo sin cuantizar; no hay comparativa publicada de calidad entre ambos.
- **Contexto:** la ventana SWA de 1024 tokens y el contexto máximo de 32K limitan tareas que requieran ventanas mayores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-GGUF
- Modelo base (OS-Software): https://huggingface.co/OS-Software/gemma-4-31B-it-qat-q4_0-unquantized-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it-qat-q4_0-unquantized
- Variante MLX multimodal: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX
- Variante MLX solo texto: https://huggingface.co/Mxx5/gemma4-31B-heretic-v2-QAT-aligned-MLX-text
