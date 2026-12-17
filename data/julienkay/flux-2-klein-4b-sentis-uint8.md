# julienkay/FLUX.2-klein-4B-sentis-uint8

## Resumen

FLUX.2-klein-4B-sentis-uint8 es una conversión no oficial del modelo de generación de imágenes FLUX.2 [klein] 4B de Black Forest Labs, realizada por el usuario julienkay para el Unity Inference Engine (anteriormente Sentis) y el paquete de Unity tools.doji.diffusers. El modelo original es un text-to-image de 4.000 millones de parámetros, y esta versión lo empaqueta en el formato propietario `.sentis` con pesos cuantizados a uint8 para su ejecución dentro del motor de inferencia de Unity.

La relevancia de esta conversión radica en que permite ejecutar un modelo de difusión de última generación dentro de proyectos Unity sin depender de infraestructura externa, con un peso en disco de 6,6 GiB para los ficheros `.sentis` (frente a los 17,2 GB del repositorio completo, que incluye otros artefactos). La licencia Apache 2.0 del modelo base se mantiene.

Al tratarse de una conversión de terceros y no de un modelo entrenado desde cero, las capacidades, arquitectura y rendimiento son los del FLUX.2 [klein] 4B original; esta ficha se centra en lo que la model card documenta sobre la conversión y en las características conocidas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (FLUX.2 [klein] 4B de Black Forest Labs); detalles internos de la arquitectura no disponibles en la informacion proporcionada |
| Parametros totales | 4B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | uint8 (pesos de rango >= 2 leidos por MatMul, Gemm, Conv, ConvTranspose y Gather); resto de pesos en float32; una escala y un zero point por tensor |
| Idiomas soportados | No disponibles (prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.sentis` (Unity Inference Engine 2.6); versiones alternativas en ONNX y `.sentis` float16 |

## Arquitectura y entrenamiento

El modelo base FLUX.2 [klein] 4B es un modelo de difusion text-to-image de 4.000 millones de parámetros desarrollado por Black Forest Labs. La model card de esta conversión no documenta la arquitectura interna del modelo original (tipo de backbone, mecanismo de atención, schedule de difusión), por lo que esos detalles deben consultarse en la ficha del modelo base.

La conversión se realizó a partir del export ONNX de julienkay/FLUX.2-klein-4B-onnx. Cada componente se cargó con `tools.doji.onnx-model-loader` mediante `OnnxModelLoader.Load(onnxPath, QuantizationType.Uint8)` y se guardó con `ModelWriter.Save`. El loader cuantiza los pesos uno a uno durante la carga, de modo que nunca mantiene en memoria todos los pesos float32 simultáneamente. Los pesos de rango 2 o superior leídos por capas MatMul, Gemm, Conv, ConvTranspose y Gather se almacenan como uint8; el resto (biases, pesos de normalización) permanecen en float32. En el dispositivo, los pesos uint8 se descomprimen a float32 justo antes de la capa que los lee por primera vez, con una escala y un zero point por tensor. Los ficheros se guardaron con Inference Engine 2.6, y versiones posteriores del motor podrían requerir reconvertirlos desde los ONNX.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante el pipeline `Flux2KleinPipeline` del paquete tools.doji.diffusers.
- Inferencia local dentro de Unity mediante Unity Inference Engine, sin dependencia de servicios en la nube.
- Generación con pocos pasos de inferencia: el ejemplo de la model card usa 4 pasos con guidance scale 1 y seed 42 a 512 × 512.
- Control de parámetros de generación: prompt, anchura, altura, número de pasos, guidance scale y seed.
- Salida como `Texture2D` de Unity, con guardado a PNG (`SaveAsPng`).
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no aplica (es un modelo text-to-image).

## Casos de uso

- Generación de imágenes en tiempo de ejecución dentro de videojuegos Unity: el modelo se integra como recurso del proyecto vía `Window > AI Model Hub` y se invoca con `Flux2KleinPipeline.FromPretrainedAsync`, permitiendo generar texturas o ilustraciones dinámicamente a partir de prompts del jugador o del diseñador.
- Herramientas de autoría en el editor de Unity: generación de assets conceptuales, placeholders o variaciones de arte a 512 × 512 con 4 pasos, útiles para prototipado rápido sin salir del editor.
- Aplicaciones de escritorio o móviles con requisito de privacidad: al ejecutarse localmente con Unity Inference Engine, los prompts no salen del dispositivo, lo que encaja en escenarios con datos sensibles o sin conectividad.
- Demos y prototipos de investigación en Unity: el formato `.sentis` con pesos uint8 reduce el peso en disco a 6,6 GiB, facilitando distribuir demos de difusión en entornos con espacio limitado.
- Integración en pipelines de contenido procedural: combinando el pipeline con seeds controladas se pueden generar variaciones reproducibles de un mismo prompt para catálogos de assets.
- Evaluación comparativa de cuantización: al existir versiones ONNX, `.sentis` float16 y `.sentis` uint8 del mismo modelo, sirve para medir el impacto de la cuantización uint8 en calidad y velocidad dentro de Unity.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye un ejemplo cualitativo: una imagen de un zorro rojo en un bosque nevado generada en Unity con 4 pasos, guidance scale 1, seed 42 y resolución 512 × 512. No se reportan métricas cuantitativas (FID, CLIP score, latencia ni throughput).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Los ficheros `.sentis` ocupan 6,6 GiB en disco; al descomprimirse los pesos uint8 a float32 capa a capa, el pico de memoria en dispositivo es superior al tamaño de los pesos cuantizados, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El modelo está pensado para ejecutarse mediante Unity Inference Engine, por lo que el hardware depende de las plataformas que soporte el motor (GPU de escritorio, consolas o móviles compatibles con Unity).
- Cabe en GPU de consumo: no disponible; no se especifica un mínimo de VRAM.
- Opciones de despliegue: Unity Inference Engine 2.6 (formato `.sentis`) con el paquete tools.doji.diffusers; versiones alternativas en ONNX (julienkay/FLUX.2-klein-4B-onnx) y `.sentis` float16 (julienkay/FLUX.2-klein-4B-sentis-float16). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión en este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-sentis-uint8 (este) | 4B | No disponible | `.sentis` uint8 | Apache 2.0 | Conversion no oficial para Unity Inference Engine; 6,6 GiB en disco |
| FLUX.2-klein-4B-sentis-float16 | 4B | No disponible | `.sentis` float16 | Apache 2.0 | Misma conversion con pesos float16; mayor precision, mayor tamano |
| FLUX.2-klein-4B-onnx | 4B | No disponible | ONNX | Apache 2.0 | Export ONNX del que derivan las versiones Sentis |
| FLUX.2 [klein] 4B (original) | 4B | No disponible | Pesos originales de Black Forest Labs | Apache 2.0 | Modelo base oficial; formato y requisitos no detallados en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: los ficheros son versiones modificadas de los pesos originales; el autor no es Black Forest Labs y no hay garantía de equivalencia numérica con el modelo base.
- Dependencia de versión del motor: los ficheros se guardaron con Inference Engine 2.6; versiones posteriores pueden requerir reconvertirlos desde los ONNX.
- Cuantización uint8: la cuantización de pesos a uint8 con una escala y un zero point por tensor puede degradar la calidad de imagen frente a float16 o float32; no se documenta una evaluación cuantitativa de esa degradación.
- Sesgos y alucinaciones: no documentados en la información proporcionada; al ser un modelo text-to-image, el riesgo relevante es la generación de contenido sesgado o no fiel al prompt, no la alucinación textual.
- Idiomas: no se especifican idiomas soportados; los ejemplos de la model card usan prompts en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben conservarse los términos de la licencia original (ver LICENSE.md en el repositorio).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación ni soporte.
- El repositorio ocupa 17,2 GB, aunque los ficheros `.sentis` son 6,6 GiB; hay que prever espacio para los artefactos adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/julienkay/FLUX.2-klein-4B-sentis-uint8
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Versión ONNX: https://huggingface.co/julienkay/FLUX.2-klein-4B-onnx
- Versión Sentis float16: https://huggingface.co/julienkay/FLUX.2-klein-4B-sentis-float16
- Paquete tools.doji.diffusers: https://github.com/julienkay/tools.doji.diffusers
- Documentación de tools.doji.diffusers: https://docs.doji-tech.com/tools.doji.diffusers/
- Loader ONNX: https://github.com/julienkay/tools.doji.onnx-model-loader
- Documentación de Unity Inference Engine: https://docs.unity3d.com/Packages/com.unity.ai.inference@latest
