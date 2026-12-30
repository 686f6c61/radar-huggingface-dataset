# latentdivergence/fastwan22-ti2v-5b-i2v-npu-8elitegen5-49f

## Resumen

FastWan2.2-TI2V-5B i2v NPU 8 Elite Gen 5 49f es una conversion experimental del modelo de generacion de video imagen-a-video FastWan2.2-TI2V-5B de FastVideo, empaquetada como 11 subgrafos ONNX con binarios de contexto QNN para ejecutarse en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 en dispositivos Android. El modelo original es una destilacion DMD en 3 pasos del Wan2.2-TI2V-5B de Wan-AI, con aproximadamente 5.000 millones de parametros.

La relevancia de esta ficha radica en que representa un intento de llevar la generacion de video por difusion a un telefono movil mediante aceleracion hardware dedicada (QNN EP con QAIRT 2.51), fijando la salida en 480x480 y 49 fotogramas (2 segundos a 24 fps) a partir de una imagen y un prompt de movimiento corto. El estado actual es experimental: los 11 componentes se han ejecutado individualmente en un dispositivo real via Qualcomm AI Hub, pero no se ha generado aun un clip completo de principio a fin ni se han medido velocidad ni memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion transformer (DiT) con destilacion DMD, convertida a ONNX + QNN context binaries |
| Parametros totales | Aproximadamente 5.000 millones (derivado de Wan2.2-TI2V-5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | w8a16 en los componentes exportados; bf16 como referencia de comparacion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) envolviendo binarios de contexto QNN (`model.bin`); sin safetensors ni GGUF |

| Parametro adicional | Valor |
|---|---|
| Chip objetivo | Snapdragon 8 Elite Gen 5 (Hexagon v81), binarios especificos de chip |
| Resolucion de salida | 480x480 |
| Fotogramas | 49 (2 s a 24 fps) |
| Pasos de muestreo | 3 (timesteps 1000, 757, 522; schedule shift-5), sin guidance |
| Runtime | ONNX Runtime con QNN EP, compilado con QAIRT 2.51 |
| Tamano del repo | 6,6 GB |
| Estructura | `dit/p0` (embeddings de tiempo y texto), `dit/c0` a `dit/c9` (3 bloques transformer cada uno, `c9` incluye la cabeza de salida), `dit/shape.json`, `kind.txt` |

## Arquitectura y entrenamiento

El modelo subyacente es un diffusion transformer de Wan-AI (Wan2.2-TI2V-5B) destilado con DMD (Distribution Matching Distillation) en 3 pasos por FastVideo (FastWan2.2-TI2V-5B-FullAttn-Diffusers). Esta conversion de latentdivergence no entrena pesos: parte de los mismos componentes exportados y cuantizados en w8a16 que las builds para Snapdragon 8 Gen 3 y 8 Elite, y los compila para el 8 Elite Gen 5 en Qualcomm AI Hub con QAIRT 2.51.

La innovacion tecnica de esta conversion es el particionado en 11 subgrafos ONNX independientes (p0 mas c0-c9), cada uno de los cuales envuelve su propio binario de contexto QNN, lo que permite cargar y ejecutar los bloques por partes en la NPU. El text encoder y el autoencoder no estan en este repositorio: se ejecutan en CPU y son comunes a todas las builds (disponibles en las carpetas `text/` y `tae/` de la build para Snapdragon 8 Gen 3). Los timesteps y el numero de pasos estan fijados en `dit/shape.json`: `{"latent_frames": 13, "dmd_steps": [1000, 757, 522]}`.

## Capacidades

- Generacion de video imagen-a-video: produce 49 fotogramas a 480x480 (2 s a 24 fps) a partir de una foto y un prompt corto de movimiento.
- Inferencia en dispositivo movil sobre NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 mediante ONNX Runtime con QNN EP.
- Muestreo fijo en 3 pasos DMD con schedule shift-5 y sin guidance, lo que reduce el coste computacional frente al modelo base de 10 pasos.
- Ejecucion por bloques: los 11 subgrafos pueden cargarse y ejecutarse secuencialmente.
- No soporta otras resoluciones, otras duraciones ni texto-a-video: la forma es fija.
- Soporte de tool calling, agentes, razonamiento multilingue o vision: no disponible (modelo de generacion de video, no de lenguaje).

## Casos de uso

- Generacion de clips cortos en Android: convertir una fotografia del dispositivo en un clip de 2 segundos a 480x480 enteramente en el telefono, sin subir la imagen a la nube, usando los 11 subgrafos QNN en la NPU.
- Animacion de fotos para redes sociales: generar micro-animaciones de 49 fotogramas a 24 fps a partir de retratos o paisajes con un prompt de movimiento breve, adecuado para formatos de video corto.
- Elaboracion de prototipos en Qualcomm AI Hub: validar el pipeline de 11 particiones ONNX sobre Snapdragon 8 Elite Gen 5 antes de medir latencia y memoria cuando el perfilado este resuelto.
- Integracion en aplicaciones Android via ONNX Runtime con QNN EP: despliegue embebido con una API que encadena los once binarios de contexto segun `dit/shape.json`.
- Experimentacion en investigacion sobre difusion destilada en dispositivo: comparar la calidad de la destilacion DMD de 3 pasos frente al modelo base de 10 pasos (el autor advierte de menor adherencia al prompt).
- Base para nuevas conversiones por chip: servir de plantilla para generar builds para otras variantes de Hexagon partiendo de los mismos componentes w8a16.
- No es adecuado para produccion sin validacion previa: no se ha ejecutado un clip completo en telefono ni se han publicado cifras de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una verificacion de fidelidad numerica frente a la referencia bf16: los 11 componentes se ejecutaron con cuatro entradas de validacion y la menor similitud coseno observada fue 0,99957. Con el perfilado por capas de AI Hub activado, los bloques `c0` a `c9` fallaron en el mismo dispositivo por exceso de memoria, por lo que no hay tiempos de ejecucion.

## Requisitos de hardware

- NPU requerida: Snapdragon 8 Elite Gen 5 (Hexagon v81). Los binarios de contexto son especificos de chip y no son portables a otras variantes.
- Dispositivo de prueba: familia Samsung Galaxy S26 en Qualcomm AI Hub.
- VRAM: no disponible; el consumo de memoria en telefono no se ha medido (con perfilado por capas los bloques `c0`-`c9` fallaron por falta de memoria).
- Encoders y autoencoder: el text encoder y el autoencoder (`tae/`) se ejecutan en CPU y no forman parte de este repositorio.
- Despliegue: ONNX Runtime con QNN Execution Provider compilado con QAIRT 2.51. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se han tomado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion y duracion | Pasos | Licencia | Plataforma | Estado |
|---|---|---|---|---|---|---|
| Este modelo (latentdivergence) | ~5B | 480x480, 49 fotogramas (2 s) | 3 DMD | Apache-2.0 | Snapdragon 8 Elite Gen 5 (QNN) | Experimental |
| FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers | ~5B | No disponible en la informacion | 3 DMD | Apache-2.0 | GPU (Diffusers) | Base upstream |
| Wan-AI/Wan2.2-TI2V-5B | ~5B | No disponible en la informacion | 10 (base) | Apache-2.0 | GPU | Original |
| latentdivergence/fastwan22-ti2v-5b-i2v-npu-8gen3-49f | ~5B | 480x480, 49 fotogramas | No disponible | Apache-2.0 | Snapdragon 8 Gen 3 | Build para otro chip |

## Limitaciones y advertencias

- Estado experimental: no se ha generado aun ningun clip completo de principio a fin en un telefono Snapdragon 8 Elite Gen 5.
- Forma fija: solo 480x480 y 49 fotogramas; no admite otras resoluciones ni duraciones.
- Consumo de memoria: con el perfilado por capas de AI Hub activado, los bloques `c0` a `c9` fallaron por falta de memoria.
- Sin mediciones: no hay datos de velocidad, latencia ni memoria en dispositivo.
- Adherencia al prompt: los modelos destilados siguen el prompt con menor fidelidad que el modelo base de 10 pasos.
- Alcance: solo imagen-a-video; el text encoder y el autoencoder se obtienen de otra build y corren en CPU.
- Acoplamiento hardware: los binarios de contexto son especificos del chip (Hexagon v81) y no se ejecutan en otras plataformas.
- Cero traccion publica: 0 descargas y 0 likes en el momento de consulta; sin validacion de la comunidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo `NOTICE` de creditos y la compatibilidad de la licencia upstream en cualquier derivado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentdivergence/fastwan22-ti2v-5b-i2v-npu-8elitegen5-49f
- Modelo base (FastVideo): https://huggingface.co/FastVideo/FastWan2.2-TI2V-5B-FullAttn-Diffusers
- Build para Snapdragon 8 Gen 3: https://huggingface.co/latentdivergence/fastwan22-ti2v-5b-i2v-npu-8gen3-49f
- Modelo original de Wan-AI: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
