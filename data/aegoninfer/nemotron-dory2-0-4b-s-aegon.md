# AegonInfer/Nemotron-Dory2.0-4B-S-aegon

## Resumen

Nemotron-Dory2.0-4B-S-aegon es un archivo preempaquetado en formato `.aegon` v1 de la versión cuantizada a 2,5 bits del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por AegonInfer. El paquete está pensado para Aegon, un motor de inferencia de LLM on-device para Android sin SDK, y reduce el peso del modelo original de 2,28 GB (cuantización Q4) a 1,49 GB, un 35% menos.

La cuantización empleada, denominada «2.50 bpw healed Dense FITQ 2.0», está orientada a desbloquear la ejecución en la NPU Hexagon de teléfonos Snapdragon 888 y 8+ Gen 1 con 6-8 GB de RAM, además de Snapdragon 8 Gen 3, GPU Vulkan (Adreno) y CPU. El modelo conserva la arquitectura «looped» (recurrencia latente configurable de 1 a 4 bucles por token, por defecto 2) del modelo base de NVIDIA.

Es relevante ahora porque demuestra un empaquetado de bajo consumo de memoria (zero-copy) para inferencia local en móviles de gama alta de generaciones anteriores, un nicho donde la ventana de memoria disponible es muy restrictiva. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y una licencia OpenMDW-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer «looped» con recurrencia latente configurable (1-4 bucles por token, por defecto 2); modelo base NVIDIA Nemotron-Dory2.0-4B |
| Parametros totales | 4B (según el nombre del modelo base); no se desglosa el número exacto en la ficha |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,50 bpw «healed Dense FITQ 2.0» (Tier S); existe versión hermana Tier M a 4 bits (2,28 GB) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta `other` en Hugging Face, `license_name: openmdw-1.1`) |
| Formato de pesos | `.aegon` v1 (archivo único de 1.489.152.768 bytes) y `manifest.json` con metadatos y checksums |

## Arquitectura y entrenamiento

El modelo base es un transformer de 4B parámetros con una innovación denominada «looped» o elastic loops: cada token puede procesarse a través de 1 a 4 iteraciones de recurrencia latente configurables en tiempo de inferencia, con 2 como valor por defecto. El paquete de AegonInfer es una cuantización a 2,50 bits por peso (FITQ 2.0) obtenida a partir de los safetensors BF16 oficiales de NVIDIA; no se ha entrenado ni ajustado el modelo, solo recomprimido.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento. Tampoco se detalla la arquitectura interna de la capa de recurrencia. El empaquetado `.aegon` v1 es de tipo zero-copy y está vinculado a la versión 0.3.1 o posterior del motor Aegon para soportar Dense FITQ 2.0 con Nemotron-Dory2.0.

## Capacidades

- Generación de texto autoregresiva con pipeline `text-generation`.
- Recurrencia latente ajustable en tiempo de inferencia (1-4 bucles por token), un mecanismo de «razonamiento» iterativo a nivel de capa que permite intercambiar latencia por calidad.
- Ejecución en dispositivo mediante tres backends: Qualcomm Hexagon NPU (versiones v68, v69, v73 y v75), GPU Adreno vía Vulkan y CPU.
- No se documenta soporte de tool calling, function calling, agentes o capacidades multimodales (visión, audio) en la información disponible.
- Capacidades multilingües: no disponibles.
- No se mencionan modos especiales de pensamiento ni etiquetas think.

## Casos de uso

- Asistentes offline en Android: el modelo se ejecuta íntegramente en el dispositivo a través de la NPU Hexagon de un Snapdragon 888 o 8+ Gen 1 con 6-8 GB de RAM, permitiendo conversaciones privadas sin conexión a la nube.
- Autocompletado y redacción en teclados móviles: los 1,49 GB del paquete caben en el almacenamiento interno de teléfonos de gama media-alta y la inferencia por Vulkan/Hexagon puede invocarse en segundo plano desde una app de escritura.
- Resumen local de notas y correos: el modelo puede procesar texto en el propio dispositivo sin exponer datos a servidores externos, útil en entornos corporativos con políticas estrictas de privacidad.
- Prototipado rápido de agentes de voz/texto en movilidad: dado que el formato `.aegon` es zero-copy y se integra con el motor Aegon sin SDK, un desarrollador puede demostrar un asistente conversacional en un dispositivo físico sin compilación extra.
- Ajuste de calidad frente a latencia: los bucles configurables (1-4) permiten usar 1 bucle en interacciones que exigen baja latencia y 4 bucles en tareas de generación creativa o resolución de problemas en las que prima la calidad.
- Comparación de cuantizaciones en móvil: como existe una variante Tier M a 4 bits (2,28 GB), el paquete Tier S sirve para evaluar empíricamente en dispositivo el compromiso entre huella de memoria (1,49 GB) y fidelidad de salida.
- Distribución de LLM en apps publicadas en tiendas: el archivo único con `manifest.json` y SHA-256 permite verificar integridad al descargarse y empaquetarse como recurso de una APK.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del archivo de pesos: 1,49 GB (1,39 GiB), frente a 2,28 GB de la variante Q4/Tier M.
- VRAM/RAM estimada: no disponible de forma explícita; el propio autor indica que la cuantización permite ejecutar el modelo en teléfonos con 6-8 GB de memoria total.
- Backends soportados: Qualcomm Hexagon NPU (v68, v69, v73, v75), GPU Adreno con Vulkan y CPU.
- Cabe en GPU de consumo: no se documenta; el foco es Android (Snapdragon 888, 8+ Gen 1 y 8 Gen 3). No se mencionan A100, H100 ni RTX 4090.
- Despliegue: motor Aegon v0.3.1 o posterior (reescritura zero-SDK). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Peso | Licencia | Backends |
|---|---|---|---|---|---|---|
| Nemotron-Dory2.0-4B-S-aegon | 4B (looped) | no disponible | 2,5 bpw FITQ 2.0 | 1,49 GB | OpenMDW-1.1 | Hexagon NPU, Vulkan GPU, CPU |
| Nemotron-Dory2.0-4B-M-aegon (Tier M) | 4B (looped) | no disponible | 4 bits | 2,28 GB | OpenMDW-1.1 | Hexagon NPU, Vulkan GPU, CPU |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B (looped) | no disponible | BF16 | no disponible en la ficha | OpenMDW-1.1 (según upstream) | Servidor/GPU estándar |

No se dispone de información de modelos de terceros comparables en la misma categoría (LLMs on-device Android empaquetados en formato propio) para elaborar la tabla.

## Limitaciones y advertencias

- La cuantización a 2,50 bits por peso (FITQ 2.0) introduce pérdida de precisión notable frente al BF16 original; se desconoce su impacto cuantitativo por falta de benchmarks.
- No hay datos sobre idiomas soportados; el modelo base es de NVIDIA y es probable que su cobertura multilingüe sea limitada, pero debe verificarse.
- Riesgo de alucinación inherente a un modelo de 4B parámetros en tareas de conocimiento factual, agravado por la cuantización agresiva.
- El uso comercial está sujeto a los términos de OpenMDW-1.1 (licencia `other` en Hugging Face); debe revisarse el texto íntegro antes de desplegar el modelo en productos.
- Requiere Aegon v0.3.1 o posterior y el formato `.aegon` v1 no es compatible con motores estándar como llama.cpp, vLLM, Ollama ni TGI.
- El soporte de NPU está restringido a las versiones Hexagon v68, v69, v73 y v75; otros SoC recurrirán a Vulkan o CPU con rendimiento previsiblemente menor.
- El repositorio presenta 0 descargas y 0 likes y no se publican benchmarks; trátese como un paquete recién publicado sin validación comunitaria.
- No se documenta cómo afecta el número de bucles (1-4) a la calidad de salida ni cuál es la longitud de contexto efectiva.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-S-aegon
- Modelo base (BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante Tier M (4 bits): https://huggingface.co/AegonInfer/Nemotron-Dory2.0-4B-M-aegon
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Motor Aegon (web): https://aegoninfer.dev
- Motor Aegon (GitHub): https://github.com/azaeldrm/aegon
