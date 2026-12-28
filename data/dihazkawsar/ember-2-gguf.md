# dihazkawsar/Ember-2-GGUF

## Resumen

Ember-2-GGUF es el repositorio de cuantizaciones GGUF del modelo multimodal (visión y texto) Ember-2, publicado por el usuario dihazkawsar. El modelo base tiene aproximadamente 504 millones de parámetros de pesos completos, una arquitectura MoE (mixture of experts) según los metadatos del repositorio, y capacidades de entrada de imagen y texto (pipeline `image-text-to-text`). El foco del proyecto es la inferencia local en CPU y dispositivos de borde: el repositorio ofrece cuantizaciones desde 16 bits hasta 1,5 bits, además de un proyector de visión (`mmproj`) y borradores para decodificación especulativa DFlash2.

El modelo está pensado para escenarios de recursos limitados: el archivo de cuantización más pequeño ocupa 164,9 MiB, lo que permite ejecutar el modelo en portátiles y equipos sin GPU dedicada. El repositorio se creó el 25 de diciembre de 2026 y acumula 2.617 descargas. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

El modelo base pertenece a la serie Ember-2 y, según las etiquetas de la model card, está relacionado con la familia DeepSeek V4 (etiquetas `deepseek-v4`, `deepseek-v4.1`, `deepseek-v4.1-flash`), aunque la información disponible no detalla el proceso de destilación ni la relación exacta con dichos modelos. No se han publicado datos de benchmarks ni funciones de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer multimodal con proyector de visión (`mmproj`); detalles internos no disponibles |
| Parámetros totales | 504.076.048 (≈504 M) |
| Parámetros activos | no disponible |
| Longitud de contexto | 8.192 tokens (según los ejemplos de ejecución con `-c 8192`) |
| Tipos de cuantización | 16-bit (BF16), 8-bit (Q8_0), 6-bit (Q6_K), 5-bit (Q5_K_M), 4-bit (Q4_K_M y MXFP4_MOE), 3-bit (Q3_K_M, imatrix), 2-bit (Q2_K, IQ2_XXS), 1,75-bit (IQ1_M, experimental), 1,5-bit (IQ1_S); proyector de visión BF16/Q8_0; drafter DFlash2 BF16/Q8_0 |
| Idiomas soportados | inglés (`en`) según la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (para llama.cpp, Ollama y LM Studio) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con entrada de imagen y texto. La terminología de las etiquetas (`moe`, `multimodal`, `vision`, `vlm`) y la presencia de archivos `mmproj` confirman que integra un codificador visual con un proyector hacia el modelo de lenguaje. También aparecen etiquetas `engram` y `dflash`/`dflash2`, lo que sugiere el uso de mecanismos de memoria tipo Engram y soporte de decodificación especulativa, aunque no se documenta su implementación interna.

En este repositorio no se incluyen datos de entrenamiento: no se especifica el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste con instrucciones. La model card remite al repositorio principal (dihazkawsar/Ember-2) para los detalles de entrenamiento y antecedentes. Las cuantizaciones imatrix (Q3_K_M, Q2_K, IQ2_XXS, IQ1_M, IQ1_S) se generaron con una matriz de importancia incluida en el repositorio (`imatrix.gguf`).

## Capacidades

- Generación de texto conversacional en inglés.
- Comprensión de imagen y texto (VLM): descripción de imágenes, preguntas sobre contenido visual, chat multimodal.
- Decodificación especulativa con el borrador DFlash2 de 15 tokens, que acelera la generación en llama.cpp.
- Inferencia en CPU y dispositivos de borde (edge AI) gracias a cuantizaciones de 1,5 a 8 bits.
- Compatible con `llama.cpp` (`llama-cli` y `llama-mtmd-cli`), Ollama (`ollama run hf.co/...`) y LM Studio.
- Endpoints compatibles (`endpoints_compatible` en los metadatos del Hub).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.
- Capacidades multilingües más allá del inglés: no disponibles.

## Casos de uso

- Asistente visual en portátil sin GPU: ejecutar `Ember-2-Q4_K_M.gguf` junto con `mmproj-Ember-2-Q8_0.gguf` mediante `llama-mtmd-cli` para describir fotos o responder preguntas sobre capturas de pantalla, con una huella total de aproximadamente 740 MiB.
- Clasificación y etiquetado de imágenes en el borde: desplegar la versión IQ1_S o IQ2_XXS (165–183 MiB) en dispositivos con RAM muy limitada para tareas de descripción o filtrado de imagen en tiempo real.
- Prototipado rápido con Ollama: `ollama run hf.co/dihazkawsar/Ember-2-GGUF:Q4_K_M` permite tener un chat multimodal local en minutos sin configuración adicional, útil para pruebas de concepto.
- Generación de texto asistida en entornos aislados (air-gapped): al ser un modelo de 504 M parámetros con licencia MIT, puede integrarse en aplicaciones de escritorio sin conexión y sin restricciones de uso comercial.
- Aceleración de inferencia local con decodificación especulativa: usar `Ember-2-DFlash2-Q8_0.gguf` (49,7 MiB) con `--spec-type draft-dflash2` para reducir la latencia de generación en CPU en flujos de chat interactivo.
- Integración en aplicaciones educativas o de accesibilidad: un modelo multimodal de menos de 1 GiB permite añadir descripción automática de imágenes en aplicaciones de bajo consumo (por ejemplo, lectores de pantalla en equipos modestos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~165 MiB (IQ1_S) hasta ~968 MiB (BF16) para el modelo de lenguaje; sumar ~425 MiB (mmproj Q8_0) o ~797 MiB (mmproj BF16) si se usa entrada de imagen; sumar ~50–89 MiB si se usa el drafter DFlash2.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en inferencia solo CPU; el caso de uso principal es CPU y edge AI.
- GPU recomendadas: no se requieren; cualquier GPU con ≥1 GB de VRAM puede alojar las versiones cuantizadas de 4 bits o menos.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), Ollama (Modelfile incluido), LM Studio; soporte de endpoints compatibles según los metadatos.
- Parámetros de muestreo sugeridos en la model card: `--temp 0.6 --top-p 0.95 --repeat-penalty 1.1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ember-2-GGUF (este) | ≈504 M | 8.192 tokens | Texto + imagen | MIT | GGUF en Hugging Face |
| SmolVLM-256M / 500M | 256 M / 500 M | no disponible en esta ficha | Texto + imagen | Apache 2.0 (según familia SmolVLM) | GGUF y safetensors |
| Qwen2-VL-2B | 2 B | no disponible en esta ficha | Texto + imagen | Apache 2.0 (según familia Qwen2-VL) | GGUF y safetensors |
| Moondream 2 | ≈1,86 B | no disponible en esta ficha | Texto + imagen | Apache 2.0 (según familia Moondream) | GGUF y safetensors |

Nota: los datos de los modelos comparables no provienen de la información proporcionada en esta ficha; se incluyen únicamente como referencia de categoría. No hay benchmarks publicados de Ember-2 en la información disponible para comparar rendimiento.

## Limitaciones y advertencias

- Solo se declara soporte de inglés (`en`); no hay información sobre otros idiomas.
- No hay benchmarks ni evaluación publicada: el rendimiento real frente a modelos comparables es desconocido.
- Las cuantizaciones de 1,5 y 1,75 bits (IQ1_S, IQ1_M) son experimentales y previsiblemente degradan la calidad; la propia model card las etiqueta como "experimental 1-bit tier" y "lower quality" para Q2_K.
- No se documentan datos de entrenamiento, sesgos conocidos ni mitigaciones; el riesgo de alucinación no está evaluado.
- El contexto de 8.192 tokens se infiere de los ejemplos de la model card; no se confirma como máximo oficial.
- La relación con DeepSeek V4 (etiquetas `deepseek-v4.1-flash`, etc.) no está explicada; no debe asumirse equivalencia funcional con esos modelos.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- La licencia MIT permite uso comercial sin restricciones, pero no exime de verificar el origen de los datos de entrenamiento del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dihazkawsar/Ember-2-GGUF
- Modelo base: https://huggingface.co/dihazkawsar/Ember-2
- Paper, blog, demo o repositorio adicionales: no disponibles en la información proporcionada.
