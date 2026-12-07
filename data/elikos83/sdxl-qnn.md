# Elikos83/SDXL-QNN

## Resumen

SDXL-QNN (publicado bajo el nombre CelesteImperia) es una conversión del modelo de difusión Stability AI SDXL Base 1.0 a formato nativo para la NPU Hexagon de Qualcomm (plataforma Snapdragon X Elite y posteriores), empaquetado como grafos serializados QNN (`.bin`) junto con el text encoder CLIP y el VAE en formato MNN. Lo desarrolla el usuario Elikos83, un autor independiente centrado en portar modelos open source a hardware móvil y NPU. El modelo resuelve el problema de ejecutar generación de imágenes de alta calidad en dispositivos Snapdragon sin depender de GPU ni de la nube, aprovechando la aceleración dedicada de la NPU.

La propuesta técnica se basa en cuantización INT8 per-canal mejorada que reduce los pesos maestros de 10,3 GB a 2,39 GB, con formas fijas de 1024x1024 píxeles (latente 1x4x128x128) para maximizar la utilización de bloques hardware. El repositorio ocupa 2,6 GB y no incluye pipeline de Hugging Face ni resultados de benchmarks publicados.

Es relevante ahora porque la inferencia de difusión en dispositivos (on-device) con NPU dedicada es un nicho en expansión: permite privacidad total, latencia baja sin red y funcionamiento offline. Sin embargo, el modelo está muy especializado en una única familia de hardware y su ecosistema de herramientas es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión (SDXL Base 1.0) convertido a grafo QNN; text encoder CLIP y VAE en formato MNN |
| Parametros totales | no disponible (pesos maestros originales de 10,3 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión de imagen); entrada latente fija 1x4x128x128 |
| Tipos de cuantizacion | INT8 per-canal mejorada (Enhanced Per-Channel INT8) |
| Idiomas soportados | en (inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | QNN serializado (`.bin`), MNN (`.mnn` para CLIP y VAE) |

## Arquitectura y entrenamiento

El modelo no entrena desde cero: es una conversión y cuantización del checkpoint `stabilityai/stable-diffusion-xl-base-1.0`, un modelo de difusión latente con UNet, text encoder CLIP y VAE. La conversión se realiza mediante el Qualcomm AI Stack (QNN/SNPE), que serializa el grafo del UNet a un binario `.bin` compilado para la NPU Hexagon. El text encoder y el VAE se exportan en formato MNN, presumiblemente para ejecutarse en CPU/GPU del dispositivo mientras el UNet se delega a la NPU.

La innovación principal es la cuantización INT8 per-canal "mejorada" que comprime los pesos de 10,3 GB a 2,39 GB, junto con la fijación de formas de entrada (1024x1024) para que el compilador QNN pueda mapear las operaciones a bloques hardware de forma óptima. No se documentan datos de entrenamiento adicionales, fine-tuning, RLHF ni composición del dataset; el autor solo indica el modelo base y el proceso de forja para NPU. No hay información sobre decodificación especulativa ni técnicas de atención alternativas.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución fija de 1024x1024 píxeles.
- Inferencia acelerada en NPU Hexagon (Qualcomm Snapdragon X Elite y, según la model card, dispositivos Snapdragon 8 Gen 1+ mediante la app Local Dream).
- Ejecución on-device sin conexión a red, con privacidad de datos.
- Compatibilidad con el ecosistema Local Dream (Android) para importar modelos personalizados y seleccionar backend NPU (QNN).
- Soporte de prompts en inglés (único idioma declarado).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM).
- No dispone de modo thinking, visión, audio ni capacidades multimodales de entrada más allá del prompt textual.

## Casos de uso

- Generación de arte devocional o temático (vedic art) en dispositivo: el modelo está pensado para prompts como deidades y escenas cósmicas; útil para creadores que quieren generar ilustraciones sin subir datos a la nube.
- Prototipado de apps Android de generación de imágenes: integrándolo en Local Dream o en una app propia con QNN SDK, se puede ofrecer texto-a-imagen offline en teléfonos Snapdragon 8 Gen 1+.
- Demos de NPU en portátiles Snapdragon X Elite: sirve para mostrar el rendimiento de la Hexagon NPU en tareas de difusión frente a CPU/GPU integrada.
- Investigación en cuantización INT8 para difusión: el checkpoint permite estudiar la pérdida de calidad al comprimir de 10,3 GB a 2,39 GB y comparar con el SDXL original.
- Generación de assets para juegos o contenido editorial en movilidad: al ser offline y de resolución fija 1024x1024, encaja en flujos de trabajo sin conectividad.
- Evaluación de pipelines QNN/MNN: investigadores de despliegue pueden usar el repo como referencia de cómo serializar UNet, CLIP y VAE para hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: Qualcomm Hexagon (Snapdragon X Elite de forma nativa; Snapdragon 8 Gen 1+ vía Local Dream según la model card).
- Almacenamiento: el repositorio ocupa 2,6 GB; los pesos cuantizados del UNet son de 2,39 GB, más CLIP y VAE en MNN.
- VRAM/RAM: no disponible de forma explícita; al ejecutarse en NPU, el requisito principal es memoria unificada del SoC y espacio de almacenamiento.
- GPU: no aplica como requisito principal; el modelo está compilado para NPU, no para CUDA. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en hardware consumer móvil (smartphones y portátiles Snapdragon), no en GPU de escritorio convencionales sin recompilación.
- Opciones de despliegue: Qualcomm AI Stack (QNN/SNPE) con script `inference_qnn.py`; app Local Dream en Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SDXL-QNN (este) | no disponible (2,39 GB INT8) | 1024x1024 fijo | QNN `.bin` + MNN | creativeml-openrail-m | Hugging Face, 0 descargas |
| stabilityai/stable-diffusion-xl-base-1.0 | ~3,5B (UNet+CLIP+VAE) | 1024x1024 | safetensors/diffusers | creativeml-openrail-m | Hugging Face, ampliamente usado |
| SDXL en ONNX Runtime | ~3,5B | 1024x1024 | ONNX | creativeml-openrail-m | Múltiples repos comunitarios |
| SDXL-Turbo | ~3,5B | 512x512/1024x1024 | safetensors | creativeml-openrail-m | Hugging Face, muy popular |

No se dispone de datos de rendimiento comparativo (latencia, FID, throughput) en la información proporcionada; la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Altamente específico de hardware: solo funciona en NPU Hexagon con Qualcomm AI Stack; no es portable a GPU NVIDIA/AMD sin recompilación.
- Formas fijas 1024x1024: no admite otras resoluciones ni aspect ratios sin recompilar el grafo.
- Solo inglés: los prompts en otros idiomas no están soportados oficialmente.
- Riesgo de degradación por cuantización INT8: no hay métricas publicadas de calidad (FID, CLIP score) frente al SDXL original.
- Repositorio sin descargas ni likes y creado recientemente: ecosistema y validación comunitaria inexistentes; el script `inference_qnn.py` de la model card es un esqueleto con salida de imagen dummy, no una implementación funcional completa.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (prohibiciones de contenido dañino, obligación de incluir la licencia y sus restricciones aguas abajo); revisar los términos antes de producción.
- Dependencia de la app de terceros Local Dream para el flujo Android; no hay garantía de mantenimiento.
- Riesgo de alucinación visual y sesgos heredados del dataset de entrenamiento de SDXL (sesgos de representación, estereotipos culturales), no evaluados en esta conversión.
- La model card incluye enlaces de donación y contenido promocional; no constituyen aval técnico del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Elikos83/SDXL-QNN
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Local Dream (app Android): https://github.com/xororz/local-dream
- Qualcomm AI Stack / QNN: no disponible enlace directo en la información proporcionada
- Paper SDXL: no disponible enlace en la información proporcionada
