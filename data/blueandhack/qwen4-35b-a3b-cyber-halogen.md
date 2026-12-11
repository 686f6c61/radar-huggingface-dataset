# blueandhack/Qwen4-35B-A3B-Cyber-Halogen

## Resumen

Qwen4-35B-A3B-Cyber-Halogen es una codificación en formato Halogen (`.hgn`) del fine-tune `sergiogmn/Qwen4-35B-A3B-Cyber`, publicado por el usuario blueandhack. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos pensada para inferencia local rápida sobre hardware AMD Strix Halo (gfx1151). El checkpoint se ha codificado directamente desde el BF16 completo, sin pasar por GGUF intermedio, a 4,08 bits por peso.

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4-35B-A3B, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. El fine-tune intermedio está "abliterated" (se han eliminado direcciones de rechazo) y ajustado para ciberseguridad y red-teaming autorizado. La codificación Halogen conserva visión y decodificación especulativa mediante cabezas MTP (multi-token prediction).

La relevancia de esta ficha es doble: por un lado documenta un formato de cuantización poco habitual (Halogen) orientado a aceleradores integrados de AMD; por otro, ilustra un caso de fine-tune de seguridad ofensiva sobre un modelo multimodal con contexto nativo de 1M tokens. El repositorio ocupa 40,3 GB e incluye el checkpoint, una tabla n-gram para decodificación especulativa, la torre de visión y dos cabezas drafter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4-35B-A3B) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantización | Halogen `.hgn` a 4,08 bits por peso (1687 tensores, 115 modificados) |
| Idiomas soportados | en, es, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen (`.hgn`); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención multimodal (pipeline `image-text-to-text`) y ventana de contexto nativa de 1M tokens. El fine-tune `sergiogmn/Qwen4-35B-A3B-Cyber` parte de ese checkpoint y aplica un proceso de abliteration junto con ajuste orientado a tareas de ciberseguridad (análisis de exploits, threat intelligence, red-teaming autorizado). No se dispone de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el fine-tune.

La codificación Halogen se realizó con la herramienta `halogen quant` directamente desde el BF16, usando un conjunto de calibración neutro de aproximadamente 154.000 tokens. La verificación estática (`halogen verify`) devuelve PASS con 4,0824 bpw. Se incluyen además una tabla n-gram de 19,1 GiB para decodificación especulativa, la torre de visión sin modificar (851 MiB) y dos cabezas drafter MTP (54 MiB y 486 MiB) heredadas del modelo base. El motor Halogen descubre estos ficheros por nombre junto al checkpoint.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Procesamiento de imágenes: acepta imágenes en data URL o base64 como partes del mensaje (pipeline image-text-to-text).
- Decodificación especulativa mediante cabezas MTP y tabla n-gram, con ganancia de throughput frente a llama.cpp.
- Multilingüe en inglés, español y chino.
- Ajuste específico para ciberseguridad: análisis de vulnerabilidades, red-teaming y threat intelligence con menor tasa de rechazo que el modelo base (por abliteration).
- API compatible con OpenAI (`/v1/chat/completions`, `/v1/messages`) a través de `halogen-flash-server`.
- No se documenta explícitamente soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de vulnerabilidades en entornos autorizados: el modelo puede recibir capturas de pantalla de paneles o salidas de herramientas junto con el código y razonar sobre posibles fallos, aprovechando la entrada multimodal y el contexto de 1M tokens para mantener todo el material de un pentest en una sola conversación.
- Red-teaming de aplicaciones: generación de payloads y análisis de respuestas dentro de un alcance contractual definido, con menor fricción de rechazo que el modelo base gracias al ajuste abliterated.
- Threat intelligence a gran escala: ingesta de informes extensos (IOC, TTPs, advisories) en una ventana de 1M tokens para resumir y correlacionar sin trocear el documento.
- Asistente local de seguridad en estación de trabajo: despliegue sobre un equipo con AMD Strix Halo y memoria unificada de ~124 GiB, sin GPU dedicada, sirviendo a través de la API compatible con OpenAI para integrarse en scripts y herramientas internas.
- Análisis de imágenes de infraestructura: interpretación de diagramas de red o capturas de configuraciones para detectar exposiciones y malas prácticas.
- Documentación y formación interna: generación de explicaciones técnicas en inglés, español o chino sobre conceptos de seguridad, útil para equipos distribuidos.
- Prototipado de pipelines de inferencia en hardware AMD: caso de referencia para evaluar el formato Halogen frente a llama.cpp Q8_0 en cargas de código, prosa y prompts cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor solo reporta métricas de velocidad medidas en un AMD Strix Halo (gfx1151, ~124 GiB de memoria unificada):

| Carga | Halogen (esta build) | llama.cpp Q8_0 |
|---|---|---|
| Código | ~142 tok/s | ~51 tok/s |
| Prosa | ~132 tok/s | ~42 tok/s |
| Prompts cortos | ~105 tok/s | ~45 tok/s |

## Requisitos de hardware

- VRAM/memoria unificada: el checkpoint principal ocupa 17,1 GiB; con tabla n-gram, torre de visión y drafters el conjunto ronda los 37 GiB, por lo que se recomienda al menos 40-48 GiB de memoria disponible para margen.
- Hardware objetivo: AMD Strix Halo (gfx1151) con ~124 GiB de memoria unificada; es el escenario medido por el autor.
- GPU dedicadas: no se documenta compatibilidad con A100, H100 ni RTX 4090; el formato `.hgn` está orientado al motor Halogen, no a CUDA.
- Consumer GPU: no cabe en GPUs de consumo con 24 GB o menos; el checkpoint de 17,1 GiB más artefactos auxiliares supera esa cifra.
- Despliegue: `halogen-flash-server` con variables `HALOGEN_CHECKPOINT`, `HALOGEN_VISION_TOWER` y `HALOGEN_CTX`; expone API compatible con OpenAI. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: ~142 tok/s en código, ~132 tok/s en prosa y ~105 tok/s en prompts cortos sobre Strix Halo, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber-Halogen | 35B totales / ~3B activos | 1M | Apache-2.0 | Halogen `.hgn`, motor Halogen | Cuantizado a 4,08 bpw, visión y MTP incluidos |
| sergiogmn/Qwen4-35B-A3B-Cyber | 35B totales / ~3B activos | 1M | Apache-2.0 | BF16 (safetensors presumiblemente) | Fine-tune original, sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | 1M | Apache-2.0 | safetensors | Modelo base sin abliteration ni ajuste de ciberseguridad |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: se han eliminado direcciones de rechazo, lo que reduce las salvaguardas del modelo base. El uso debe limitarse a trabajo de seguridad autorizado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks; en tareas de seguridad, una alucinación puede derivar en conclusiones erróneas sobre vulnerabilidades o exploits.
- Idiomas: solo se declaran en, es y zh; el rendimiento fuera de esos idiomas no está documentado.
- Formato propietario: el checkpoint `.hgn` no es compatible con ecosistemas estándar (llama.cpp, vLLM, TGI); requiere el motor Halogen.
- Hardware: orientado a AMD Strix Halo; no hay evidencia de funcionamiento en GPUs NVIDIA.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal sobre el uso ofensivo recae en el usuario.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay validación comunitaria independiente.
- La cuantización a 4,08 bpw puede degradar ligeramente la calidad frente al BF16 original; no se han publicado comparativas de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blueandhack/Qwen4-35B-A3B-Cyber-Halogen
- Modelo base del fine-tune: https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Halogen: https://github.com/peonist-ai/halogen
