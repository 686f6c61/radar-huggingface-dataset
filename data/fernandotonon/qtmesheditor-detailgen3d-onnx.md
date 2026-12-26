# fernandotonon/QtMeshEditor-detailgen3d-onnx

## Resumen

DetailGen3D-detailgen3d-onnx es la exportación a ONNX Runtime del modelo DetailGen3D de VAST-AI Research, un modelo generativo de mejora de detalle para mallas 3D. Partiendo de una malla gruesa (coarse mesh) y una imagen de referencia, devuelve la misma geometría con un detalle superficial mucho mayor: corrige resultados "blobosos" propios de pipelines de image-to-3D (clase TripoSR) y añade detalle a geometrías capturadas o de fotogrametría.

El modelo está construido sobre la arquitectura de TripoSG: un VAE de forma propio, un DiT de 24 capas y anchura 768, y un codificador de imagen DINOv2-large. A diferencia de un modelo de difusión convencional, el flujo parte del latente del VAE de la malla gruesa (flujo dependiente de datos), por lo que la malla es una entrada obligatoria.

La relevancia práctica de esta exportación es que permite ejecutar la inferencia completa sin Python, con ONNX Runtime nativo, integrada en la aplicación de escritorio QtMeshEditor mediante los comandos `qtmesh enhance`, una herramienta MCP (`enhance_mesh`) y un botón en el Inspector. Todos los grafos están en fp32 y opset 18, con verificación numérica frente a PyTorch.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (24 capas, anchura 768) + VAE de forma (encoder/decoder) + codificador de imagen DINOv2-large; flujo rectificado dependiente de datos (data-dependent flow) |
| Parametros totales | No disponible (el repo ocupa 3.7 GB en fp32; el DiT step es de 1.5 GB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo 3D generativo; latentes de forma `[2048, 64]`, embeddings de imagen `[257, 1024]`) |
| Tipos de cuantizacion | No incluida en esta exportación (todos los grafos en fp32); la cuantización ONNX es posible pero no está publicada |
| Idiomas soportados | No disponible (modelo multimodal imagen/geometría, sin entrada de texto) |
| Licencia | MIT (código y pesos originales de VAST-AI Research; DINOv2-large upstream Apache-2.0) |
| Formato de pesos | ONNX (opset 18, fp32), 5 grafos: encoder de imagen, DiT step, VAE encoder, VAE latents, VAE decoder |

## Arquitectura y entrenamiento

DetailGen3D se apoya en el diseño de TripoSG: un VAE que codifica nubes de puntos de superficie en un latente de forma de `[2048, 64]`, un DiT de 24 capas con anchura 768 que modela el flujo, y un codificador de imagen `facebook/dinov2-large` ajustado por los autores que produce embeddings `[1, 257, 1024]`. La innovación principal es que el flujo rectificado arranca del latente del VAE de la malla gruesa en lugar de ruido gaussiano; por eso la inferencia requiere una malla de entrada y no solo una imagen.

El proceso de inferencia que implementa QtMeshEditor es: muestreo de 20480 puntos de superficie con normales sobre la malla gruesa (caja de 1.9), selección de 2048 queries por farthest-point sampling (fuera del grafo, ya que `torch_cluster.fps` no tiene lowering a ONNX), codificación al latente, reinicio de la muestra `z = mean + exp(0.5·logvar)·eps`, 10 pasos Euler de flujo rectificado con `timestep = 1000·sigma` y actualización `x += (sigma_i - sigma_{i+1})·v`, con classifier-free guidance 4 frente a embeddings de imagen a cero, y decodificación sobre rejilla con el kv-cache + grafos de query seguida de marching cubes en iso 0. Los detalles de entrenamiento (número de tokens, composición, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación y mejora de geometría 3D: recibe una malla gruesa y una imagen de referencia y devuelve la malla con detalle superficial adicional.
- Image-to-3D de refuerzo: corrige salidas de baja calidad de modelos de la clase TripoSR.
- Aumento de detalle en geometría capturada (fotogrametría, escaneos).
- Control por semilla: distintas semillas producen variaciones distintas del detalle.
- Inferencia sin Python: ejecución con ONNX Runtime nativo desde QtMeshEditor (CLI, botón del Inspector y herramienta MCP `enhance_mesh`).
- Integración MCP: soporte de tool calling en el sentido de que el modelo se expone como herramienta MCP `enhance_mesh` para agentes.
- No soporta texto, tool calling lingüístico, agentes conversacionales ni capacidades multilingües (no hay entrada o salida textual).

## Casos de uso

- Refinado de pipelines image-to-3D: pasar la malla coarse generada por un modelo tipo TripoSR junto a la foto original a DetailGen3D para obtener una malla con detalle utilizable en visualización o prototipado.
- Fotogrametría y escaneo 3D: aportar detalle geométrico adicional a mallas capturadas con ruido o baja resolución, manteniendo la forma global.
- Activos para videojuegos y AR/VR: generar variantes de una malla base cambiando la semilla y la imagen de referencia, para poblar escenas sin modelado manual.
- Edición en QtMeshEditor: usar el botón Enhance Detail del Inspector y la CLI `qtmesh enhance coarse.glb -o detailed.glb --image photo.png` para flujos de trabajo de escritorio sin dependencias de Python.
- Automatización vía agentes: exponer la herramienta MCP `enhance_mesh` para que un agente orqueste lotes de mejoras de malla dentro de un pipeline de producción de activos.
- Impresión 3D y prototipado: obtener geometría más fiel a partir de una malla coarse antes de fabricar, con un coste de cómputo contenido (10 pasos Euler de flujo rectificado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica publicada es de verificación numérica ONNX Runtime frente a PyTorch (diferencia máxima relativa): encoder de imagen 5e-6, DiT step 4e-4, VAE encoder 2e-5 (con dos valores distintos de N), VAE latents 8e-5, VAE decoder 9e-5. Una esfera de radio 0.6 codificada y decodificada sitúa el cruce por cero en r = 0.575 (paso de rejilla 0.025).

## Requisitos de hardware

- VRAM estimada para inferencia: los grafos suman del orden de 3.7 GB en fp32; el DiT step pesa 1.5 GB y el encoder de imagen 1.2 GB, por lo que se necesita espacio para los pesos más los tensores intermedios (estimación no disponible; probablemente al menos 4-6 GB en fp32).
- GPU recomendadas: no disponible en la información proporcionada. Cualquier GPU con soporte de ONNX Runtime CUDA/CPU; el formato ONNX permite ejecución en CPU.
- GPU de consumo: no confirmado; el tamaño de los grafos sugiere que puede caber en GPUs de consumo con VRAM suficiente (p. ej. 8 GB o más), pero no hay datos oficiales.
- Opciones de despliegue: ONNX Runtime (nativo en QtMeshEditor, sin Python); no está empaquetado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño / formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| fernandotonon/QtMeshEditor-detailgen3d-onnx | Mejora de detalle de malla (image-to-3D) | 3.7 GB en ONNX fp32 | MIT | Hugging Face (repo standalone + mirror en QtMeshEditor-models) |
| VAST-AI/DetailGen3D | Mejora de detalle de malla (original) | Pesos PyTorch; tamaño no disponible | MIT | Hugging Face |
| VAST-AI/TripoSG | Image-to-3D generativo base | Tamaño no disponible | No disponible | Hugging Face |
| TripoSR | Image-to-3D (referencia de la clase) | Tamaño no disponible | No disponible | Modelo de terceros |

Los datos concretos de parámetros y contexto de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación de terceros (fernandotonon), no oficial de VAST-AI; el crédito del modelo original corresponde a VAST-AI Research.
- Requiere una malla gruesa como entrada: no funciona como generador image-to-3D puro desde cero.
- La selección farthest-point sampling (2048 queries de 20480 puntos) queda fuera de los grafos ONNX, por lo que el integrador debe implementarla aparte.
- Todos los grafos están en fp32 sin cuantización publicada; el uso de memoria y VRAM es mayor que en versiones cuantizadas.
- Licencia MIT: uso comercial permitido con atribución; el codificador de imagen DINOv2-large upstream es Apache-2.0 y se distribuye con sus propias condiciones.
- No hay información sobre sesgos, riesgo de alucinación geométrica ni limitaciones de idioma (no hay entrada textual); en producción conviene validar numéricamente el resultado frente a la malla de entrada.
- Repo con 0 descargas y 0 likes en el momento de la ficha; verificar integridad con `SHA256SUMS`.

## Enlaces

- Repo Hugging Face: https://huggingface.co/fernandotonon/QtMeshEditor-detailgen3d-onnx
- Modelo base original: https://huggingface.co/VAST-AI/DetailGen3D
- TripoSG (arquitectura base): https://huggingface.co/VAST-AI/TripoSG
- Repo de modelos compartidos: https://huggingface.co/fernandotonon/QtMeshEditor-models
- Repo de la aplicación: https://github.com/fernandotonon/QtMeshEditor
