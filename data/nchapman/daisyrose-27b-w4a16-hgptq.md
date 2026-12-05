# nchapman/DaisyRose-27B-W4A16-HGPTQ

## Resumen

DaisyRose-27B-W4A16-HGPTQ es una cuantización de 4 bits del modelo multimodal RadixArk/DaisyRose-27B, un modelo de razonamiento con capacidades de imagen a texto construido sobre Qwen3.8-27B y entrenado con refuerzo puro (RL). La cuantización la firma nchapman y emplea GPTQ con rotación de Hadamard en formato W4A16 (pesos de 4 bits, activaciones de 16 bits), empaquetada con compressed-tensors y orientada a su ejecución en vLLM y en el runtime propio warp34.

El interés de esta ficha es doble. Por un lado, demuestra que un modelo de 29.105 millones de parámetros con torre de visión y cabecera de predicción multi-token (MTP) puede comprimirse hasta 16,14 GiB en disco, lo que permite servirlo en una única GPU de 24 GB como una RTX 3090 o RTX 4090. Por otro, el autor reporta que la cuantización preserva el 99,0 % del top-1 de visión aislada y el 96,3 % de la concordancia de borrador MTP respecto al modelo base en BF16, lo que la convierte en una opción práctica para despliegues con recursos limitados.

El modelo hereda la licencia Apache 2.0 del modelo base y se distribuye en safetensors con código personalizado, lo que exige `--trust-remote-code` en vLLM 0.34 o superior. Es relevante ahora porque combina tres tendencias: cuantización de extremo a extremo (incluida la torre de visión y el borrador especulativo), decodificación especulativa integrada mediante MTP y despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de visión y cabecera MTP; derivada de Qwen3.8-27B |
| Parámetros totales | 29.105.255.152 (≈29,1 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W4A16 (GPTQ con rotación de Hadamard, compressed-tensors); cabecera de salida en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, GPTQ) |

## Arquitectura y entrenamiento

El modelo base DaisyRose-27B es un modelo multimodal de razonamiento entrenado con refuerzo puro sobre Qwen3.8-27B, según la model card. Conserva la comprensión de imágenes completa y una cabecera integrada de Multi-Token Prediction (MTP), que actúa como borrador para decodificación especulativa. La cuantización W4A16 se aplica de forma integral: columna vertebral de texto, codificador de visión y borrador MTP se calibran y cuantizan conjuntamente, con una cabeza de salida en 8 bits. La rotación de Hadamard se usa para mejorar la fidelidad de la cuantización y permitir que los kernels CUDA de warp34 funcionen a plena velocidad sin flags adicionales.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el esquema exacto de RL (por ejemplo, si hubo RLHF, DPO o RL con verificación). El autor remite a un informe técnico (`TECHNICAL.md`) y al repositorio `warp34-quant-lab` para benchmarks, recibos de evaluación y detalles de cuantización, pero esos datos no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredado del modelo base entrenado con RL.
- Comprensión de imágenes (image-text-to-text): el codificador de visión se mantiene y se cuantiza, no se elimina.
- Decodificación especulativa integrada mediante la cabecera MTP, con un 96,3 % de concordancia de borrador respecto al modelo de 16 bits.
- OCR y comprensión de interfaces de usuario: el autor reporta un 98,5 % de retención en la guarda UI/OCR.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base está descrito como de razonamiento, pero no se detallan capacidades de agente.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en una sola GPU de 24 GB: el modelo ocupa 16,14 GiB en disco, por lo que cabe en una RTX 3090 o 4090 junto con contexto largo e imágenes, ideal para prototipos y demos locales de image-text-to-text.
- Procesamiento de documentos con OCR: la retención del 98,5 % en la guarda UI/OCR permite extraer texto de capturas, formularios e interfaces con una fidelidad cercana al modelo de 16 bits.
- Razonamiento sobre capturas de pantalla: útil para automatización de pruebas de UI, soporte técnico o análisis de paneles, aprovechando la torre de visión cuantizada.
- Servicio de inferencia con vLLM: se despliega con `vllm serve ... --trust-remote-code` en vLLM 0.34 o superior, lo que facilita integrarlo en pipelines existentes con batching continuo.
- Despliegue de bajo coste con warp34: el runtime propio del autor ejecuta kernels CUDA a plena velocidad sin flags extra, adecuado para entornos donde no se quiere gestionar configuraciones de cuantización.
- Aceleración mediante decodificación especulativa: la cabecera MTP integrada permite reducir la latencia de generación en cargas interactivas sin necesidad de un modelo borrador separado.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de fidelidad de W4A16 frente a BF16 en tareas de visión y razonamiento.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de retención de la cuantización frente al modelo base en BF16, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Métrica | Resultado |
|---|---|
| Retención de top-1 de visión aislada | 99,0 % |
| Retención en guarda UI/OCR | 98,5 % |
| Concordancia de borrador MTP | 96,3 % |
| Tamaño en disco | 16,14 GiB (frente a 51,75 GiB en BF16, 3,2× menor) |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo ocupa 16,14 GiB en disco en W4A16; se recomienda una GPU de 24 GB para dejar margen a contexto largo, entradas de visión y decodificación especulativa.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) son el objetivo declarado del runtime warp34; para mayor throughput, A100 o H100 con vLLM.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 de 24 GB.
- Opciones de despliegue: warp34 (`warp34 serve nchapman/DaisyRose-27B-W4A16-HGPTQ`) y vLLM 0.34 o superior con `--trust-remote-code`.
- Latencia y throughput estimados: no disponibles; el autor solo indica que warp34 ejecuta kernels CUDA a plena velocidad y que la MTP reduce la latencia de decodificación, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DaisyRose-27B-W4A16-HGPTQ | ≈29,1 B | no disponible | W4A16 GPTQ | Apache 2.0 | Hugging Face (140 descargas) |
| RadixArk/DaisyRose-27B (base) | ≈29,1 B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-W4A16-HGPTQ | no disponible | no disponible | W4A16 GPTQ | no disponible | Hugging Face |

La comparación con alternativas de la misma categoría (modelos multimodales de ~27-30 B) no está disponible en la información proporcionada; no se aportan datos de rendimiento de terceros.

## Limitaciones y advertencias

- La cuantización W4A16 introduce una pérdida de fidelidad medible: 1,0 % en top-1 de visión aislada y 3,7 % en concordancia de borrador MTP respecto al modelo base en BF16.
- No se han publicado datos sobre sesgos, tasas de alucinación ni comportamiento en idiomas distintos del inglés; la lista de idiomas no está disponible.
- El modelo requiere `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio; conviene auditar el código personalizado antes de usarlo en producción.
- El runtime warp34 es un proyecto del propio autor; su madurez y soporte a largo plazo no están documentados en la información disponible.
- Aunque la licencia es Apache 2.0, se remite a la licencia del modelo base; conviene verificar los términos exactos en el repositorio de RadixArk/DaisyRose-27B antes de un uso comercial.
- El número de descargas (140) y la ausencia de likes sugieren una adopción todavía muy limitada; no hay evidencia comunitaria de robustez en producción.
- El contexto máximo no está documentado, por lo que no se puede garantizar el comportamiento en conversaciones o documentos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/DaisyRose-27B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/RadixArk/DaisyRose-27B
- Licencia del modelo base: https://huggingface.co/RadixArk/DaisyRose-27B/blob/main/LICENSE
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantización: https://github.com/nchapman/warp34-quant-lab
- Variante del modelo Qwen3.8-27B: https://huggingface.co/nchapman/Qwen3.8-27B-W4A16-HGPTQ
- Informe técnico: `TECHNICAL.md` en el repositorio del modelo
