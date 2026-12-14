# julienkay/FLUX.2-klein-4B-onnx

## Resumen

FLUX.2 [klein] 4B (ONNX) es una conversión no oficial del modelo de generación de imágenes texto-a-imagen FLUX.2 [klein] 4B, desarrollado originalmente por Black Forest Labs. Esta versión, publicada por el usuario julienkay, convierte los pesos originales a formato ONNX en precisión float32 para su uso con Unity Inference Engine (anteriormente Sentis) y el paquete de Unity tools.doji.diffusers. El objetivo es permitir la inferencia de un modelo de difusión de última generación dentro del ecosistema Unity, sin depender de Python ni de frameworks externos.

El modelo base FLUX.2 [klein] 4B pertenece a la familia FLUX.2 de Black Forest Labs, orientada a la generación de imágenes de alta calidad con un tamaño de 4.000 millones de parámetros, lo que lo sitúa en un rango manejable para despliegue en entornos con recursos limitados. La conversión mantiene la licencia Apache 2.0 del modelo original y se distribuye como tres componentes ONNX separados: codificador de texto, transformer (UNet/difusión) y decodificador VAE.

La relevancia de esta ficha radica en que permite a desarrolladores de videojuegos y aplicaciones interactivas integrar generación de imágenes por difusión directamente en Unity, con pesos que ocupan 26 GiB en float32 y la posibilidad de cuantizar a uint8 en el momento de la importación para reducir el consumo de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer) con codificador de texto y VAE decoder, exportado a ONNX |
| Parámetros totales | 4B (modelo base FLUX.2 [klein] 4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo texto-a-imagen; la secuencia de texto es dinámica) |
| Tipos de cuantización | float32 (pesos ONNX); uint8 en importación (según model card); versiones Sentis float16 y uint8 disponibles por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (tres partes: text encoder, transformer, VAE decoder) |

## Arquitectura y entrenamiento

El modelo base FLUX.2 [klein] 4B es un modelo de difusión texto-a-imagen de 4.000 millones de parámetros. La conversión a ONNX divide el modelo en tres componentes: un codificador de texto que produce `prompt_embeds` de dimensión 7680 a partir de los hidden states de las capas 9, 18 y 27 apiladas; un transformer que recibe latentes de imagen (`hidden_states` de 128 canales), embeddings de texto, timestep e identificadores de posición (`img_ids`, `txt_ids` de 4 dimensiones); y un decodificador VAE que revierte la normalización por lotes de los latentes y los desparchea para producir una imagen RGB de 3 canales con factor de escala 16.

La exportación se realizó con `torch.onnx.export(dynamo=True)` y se optimizó con onnxscript, leyendo los pesos tensor a tensor para no cargar el modelo completo en RAM. El codificador de texto no incluye guarda NaN tras el softmax de atención porque la máscara de atención utiliza el valor float32 más bajo en lugar de −inf, evitando filas completamente enmascaradas. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts en lenguaje natural.
- Inferencia en Unity mediante Unity Inference Engine y el paquete tools.doji.diffusers.
- Pipeline con parámetros configurables: prompt, ancho, alto, número de pasos de inferencia, guidance scale y semilla.
- Generación rápida con pocos pasos (el ejemplo de la model card usa 4 pasos con guidance scale 1).
- Salida como `Texture2D` de Unity, con guardado a PNG.
- Dimensiones dinámicas para batch y secuencia en las tres partes del modelo.
- Cuantización a uint8 en el momento de la importación para reducir uso de memoria.
- No se documentan capacidades de tool calling, agentes, multilingüismo explícito ni modos de razonamiento (no aplica a un modelo texto-a-imagen).

## Casos de uso

- Generación de assets en videojuegos: integración en el editor de Unity para crear texturas, fondos o concept art a partir de prompts, usando el pipeline `Flux2KleinPipeline` y guardando el resultado como `Texture2D` o PNG.
- Prototipado rápido de conceptos visuales: con 4 pasos de inferencia y guidance scale 1, permite iterar sobre ideas visuales en segundos dentro del entorno de Unity, sin salir del motor.
- Herramientas de autoría para diseñadores: el paquete tools.doji.diffusers expone parámetros de generación que permiten a artistas técnicos construir interfaces de generación de imágenes dentro del editor.
- Aplicaciones interactivas en tiempo de ejecución: al ejecutarse con Unity Inference Engine, el modelo puede desplegarse en aplicaciones Unity que generen imágenes bajo demanda, siempre que el hardware lo permita (26 GiB en float32, reducible con uint8).
- Generación de variaciones controladas por semilla: el parámetro `Seed` permite reproducibilidad, útil para pipelines de generación determinista en producción de contenido.
- Investigación en despliegue de difusión en motores de juego: sirve como referencia para estudiar la conversión ONNX de modelos FLUX.2 y su ejecución en Unity Inference Engine con cuantización en importación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 26 GiB, por lo que la inferencia en float32 requiere al menos ~26 GiB de memoria (GPU o RAM según el backend). La cuantización a uint8 en importación reduce el consumo, aunque no se especifica el valor exacto.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño de pesos, una GPU consumer de 24 GB (RTX 4090) no podría alojar los pesos float32 completos; se requeriría cuantización o GPUs de mayor memoria (A100 40/80 GB, H100).
- ¿Cabe en GPU consumer? En float32 no cabe en GPUs de 24 GB o menos. Con cuantización uint8 podría ser viable, pero no se confirma en la model card.
- Opciones de despliegue: Unity Inference Engine (Sentis) y el paquete tools.doji.diffusers; también es posible usar los archivos ONNX con otros runtimes ONNX, aunque no se documenta.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa 4 pasos de inferencia a 512×512, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2 [klein] 4B (ONNX, esta ficha) | 4B | Resolución dinámica (ejemplo 512×512) | Apache 2.0 | ONNX (float32) | Hugging Face (julienkay) |
| FLUX.2 [klein] 4B (original) | 4B | No disponible | Apache 2.0 | Safetensors (presumiblemente) | Hugging Face (black-forest-labs) |
| FLUX.2-klein-4B-sentis-float16 | 4B | No disponible | Apache 2.0 | Sentis float16 | Hugging Face (julienkay) |
| FLUX.2-klein-4B-sentis-uint8 | 4B | No disponible | Apache 2.0 | Sentis uint8 | Hugging Face (julienkay) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada por Black Forest Labs; la calidad y fidelidad respecto al modelo original no están garantizadas más allá de lo indicado por el autor.
- Pesos en float32 de 26 GiB: el despliegue en float32 requiere hardware con memoria abundante; la cuantización uint8 en importación es necesaria para entornos con menos memoria, pero puede afectar a la calidad.
- Sin datos de benchmarks ni evaluación de calidad objetiva en la model card.
- Idiomas soportados no documentados; el comportamiento multilingüe del codificador de texto no se especifica.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión; no se documentan mitigaciones.
- La licencia Apache 2.0 permite uso comercial, pero al ser una conversión de pesos originales, se deben respetar los términos del modelo base.
- Dependencia del ecosistema Unity: el uso principal está ligado a Unity Inference Engine y tools.doji.diffusers; otros runtimes ONNX no están documentados.
- El codificador de texto omite la guarda NaN tras el softmax; aunque el autor justifica que no es necesaria por el uso del valor float32 más bajo en la máscara, es un detalle técnico a considerar en producción.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/julienkay/FLUX.2-klein-4B-onnx
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Versión Sentis float16: https://huggingface.co/julienkay/FLUX.2-klein-4B-sentis-float16
- Versión Sentis uint8: https://huggingface.co/julienkay/FLUX.2-klein-4B-sentis-uint8
- Repositorio tools.doji.diffusers: https://github.com/julienkay/tools.doji.diffusers
- Documentación de tools.doji.diffusers: https://docs.doji-tech.com/tools.doji.diffusers/
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
