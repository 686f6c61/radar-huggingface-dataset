# Crispyginger/Hy4.1-flash-IQ8R-RAD

## Resumen
Hy4.1-flash-IQ8R-RAD es una conversión cuantizada del modelo multimodal tencent/Hy4.1-flash al formato Radiance (.rad), distribuida por el usuario Crispyginger. El modelo base, desarrollado por Tencent, es un modelo MoE (mixture of experts) con arquitectura MLA (multi-head latent attention), tablas Engram, torre de visión y capacidades multimodales; esta versión pesa 225,4 GB y emplea cuantización IQ8R con expertos MoE INT8 rotados, escalas INT8 por fila en las linears del tronco y tablas Engram en E4M3, mientras mantiene en BF16 los embeddings, las normalizaciones, las proyecciones KV y la torre de visión.

La conversión está orientada a hardware AMD con ROCm, concretamente a GFX1030 (arquitectura RDNA2, como las RX 6800/6900), e incluye la receta exacta de conversión (rad-convert) y una plantilla de chat compatible con Minja. Su relevancia radica en que pone a disposición una representación cuantizada y específica para ROCm de un modelo MoE multimodal grande que de otro modo requeriría infraestructura muy superior; ahora bien, el repositorio tiene solo 2 descargas y 0 likes, por lo que la adopción es todavía muy limitada.

La información pública disponible (tarjeta del modelo) no detalla el número de parámetros del modelo base ni la longitud de contexto, por lo que esos datos figuran como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con MLA (multi-head latent attention) y tablas Engram; torre de visión multimodal |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ8R: expertos MoE INT8 rotados (i8*bf16[1x128]/fwht128); linears del tronco IQ8R (escala u8 por 256 con escala de fila bf16); tablas Engram E4M3; embeddings, normals, proyecciones KV y torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (licencia upstream de Tencent) |
| Formato de pesos | Radiance (.rad), contenedor completo de 210 GiB |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash es un transformer MoE con MLA (multi-head latent attention), tablas Engram (memoria asociativa) y un codificador de visión, etiquetado como multimodal por el autor de la conversión. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

La conversión a Radiance mantiene el bloque de visión en BF16 y los componentes críticos (embeddings, normalizaciones y proyecciones KV) sin cuantizar, mientras que los expertos MoE enrutados se cuantizan en INT8 con rotación FWHT de 128 elementos y las linears del tronco emplean IQ8R con escala u8 por 256 y escala de fila bf16. Se incluye además la receta `rad-convert` exacta usada para reproducir el contenedor, lo que permite auditoría y regeneración de la conversión.

## Capacidades
- Generación de texto y razonamiento multietapa propio de un modelo MoE de gran escala.
- Codificación de programación y matemáticas (según las características del base model; no hay benchmarks públicos en esta ficha).
- Capacidades multimodales de visión: el contenedor incluye torre de visión en BF16 y el autor lo etiqueta como "vision" y "multimodal".
- Memoria asociativa mediante tablas Engram en E4M3.
- Atención con MLA (multi-head latent attention), que reduce el coste del KV cache respecto a atención densa estándar.
- Compatible con plantilla de chat Minja para Radiance (chat_template_minja.jinja).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Inferencia multimodal local en GPUs AMD RDNA2 (GFX1030) con ROCm: la conversión está dirigida expresamente a gfx1030 y cuantización IQ8R, lo que permite ejecutar un modelo MoE grande en tarjetas como RX 6800/6900 con ~16 GiB de VRAM siempre que la carga de expertos se reparta o descargue.
- Investigación en cuantización de modelos MoE: el repositorio incluye la receta `rad-convert` y el esquema exacto de cuantización, útil para reproducir y comparar técnicas como IQ8R, rotación FWHT y tablas Engram en E4M3.
- Evaluación de formatos alternativos de pesos frente a GGUF y safetensors: permite comparar latencia y calidad del formato Radiance con respecto a cuantizaciones GGUF (Q8_0, Q4_K_M) en el mismo modelo base.
- Analizador de documentos con visión: el bloque de visión en BF16 permite extraer texto e información de imágenes y feeds de pantalla, aunque conviene validar la calidad empíricamente al no haber benchmarks publicados.
- Integración en pipelines de generación asistida de código y pruebas de razonamiento: útil como nodo de evaluación interno en entornos con GPUs AMD y ROCm.
- Prototipado de plantillas de chat con Minja: la inclusión de `chat_template_minja.jinja` permite probar conversaciones multi-turno y formatos de instrucción específicos antes de desplegar el modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el contenedor pesa 210 GiB (225,4 GB en el repositorio), por lo que en cuantización IQ8R se requiere aproximadamente ese volumen de memoria para cargarlo entero; con offloading a CPU el modelo puede ejecutarse con más demanda de RAM/VRAM respecto al tamaño descargado.
- GPUs recomendadas: el autor indica explícitamente GFX1030 (AMD RDNA2, serie RX 6800/6900) con ROCm; modelos de mayor memoria como AMD MI210/MI250 o NVIDIA A100 80 GiB y H100 80 GiB son adecuados si se dispone de un runtime compatible con Radiance.
- GPUs de consumo: no cabe íntegro en una GPU de consumo con 16-24 GiB de VRAM; podría parcialmente cargarse con descarga de expertos si Radiance lo permite (no confirmado).
- Opciones de despliegue: librería `radiance` (Radiance .rad) con ROCm; vLLM, llama.cpp, Ollama y TGI no se indican como soportados en esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Hy4.1-flash-IQ8R-RAD (este) | no disponible (MoE) | no disponible | IQ8R / INT8 / E4M3 | other | .rad | Hugging Face, 2 descargas |
| tencent/Hy4.1-flash (base) | no disponible (MoE) | no disponible | BF16 | Tencent (other) | safetensors (previsible, no confirmado) | Hugging Face |
| Otros modelos equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Modelo de autor individual (Crispyginger) con 2 descargas y 0 likes: el mantenimiento y la verificación comunitaria son inexistentes, y la conversión no ha sido validada externamente.
- La licencia "other" heredada de Tencent puede imponer restricciones de uso comercial; es obligatorio revisar el archivo LICENSE antes de cualquier despliegue.
- No hay benchmarks publicados que permitan medir la degradación de calidad tras la cuantización IQ8R/INT8 respecto al base en BF16.
- El tamaño del contenedor (210 GiB) impide su uso en GPUs de consumo sin offloading de expertos o fragmentación, con la latencia asociada.
- Dependencia del runtime Radiance y ROCm: no hay soporte confirmado en vLLM, llama.cpp, Ollama o TGI, lo que limita la integración con stacks estándar.
- La plantilla de chat Minja incluida es específica de Radiance; usarla en otros runtimes puede provocar formatos de conversación incorrectos.
- Riesgo de alucinación y sesgos propios del base model: no disponibles para esta conversión, no valorados.
- El idioma y la cobertura multilingüe no se indican; la etiqueta de idioma está vacía en la información proporcionada.

## Enlaces
- Repositorio de la conversión: https://huggingface.co/Crispyginger/Hy4.1-flash-IQ8R-RAD
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
