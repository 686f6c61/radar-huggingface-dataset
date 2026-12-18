# Mr-J-369/HyperSpire-V5-SD1.5-qnn2.28

## Resumen

HyperSpire-V5-SD1.5-qnn2.28 es una conversión a formato Qualcomm QNN (Qualcomm Neural Network, versión 2.28) del modelo de difusión HyperSpire v5, derivado a su vez de Stable Diffusion 1.5, publicada por el usuario Mr-J-369. No se trata de un modelo de lenguaje, sino de un modelo de generación de imágenes texto-a-imagen empaquetado específicamente para ejecutarse en la NPU (unidad de procesamiento neuronal) de los SoC Snapdragon de Qualcomm. El objetivo es permitir inferencia local en dispositivos móviles Android sin depender de la nube.

El repositorio distribuye ficheros comprimidos (zips) con variantes optimizadas por generación de chip: `min` (compatibilidad amplia, chips no insignia como 7 Gen 1 o 8s Gen 3), `8gen1` (Snapdragon 8 Gen 1 y superiores) y `8gen2` (Snapdragon 8 Gen 2 y superiores, con mayor rendimiento). Las imágenes de ejemplo de la model card se generaron con 10 pasos, CFG 4 y resolución 512x768 usando el sampler DPM.

Es relevante porque muestra el patrón actual de despliegue de modelos generativos en el borde (edge): conversión de pesos a un runtime propietario de NPU, cuantización agresiva y empaquetado por familia de hardware. La licencia declarada es Apache 2.0, aunque el modelo base proviene de Civitai con sus propias condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet, derivada de Stable Diffusion 1.5) convertida a QNN 2.28 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantización | no disponible (formato QNN para NPU; variantes min, 8gen1 y 8gen2) |
| Idiomas soportados | no disponible (prompts en texto; el autor no declara idiomas) |
| Licencia | Apache 2.0 (declarada en el repo) |
| Formato de pesos | Zips con artefactos QNN 2.28 para NPU de Qualcomm (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo subyacente es HyperSpire v5, un checkpoint de Stable Diffusion 1.5 publicado en Civitai (ID 548439), que el autor del repo toma como fuente de los pesos safetensors y de la guía de uso. Stable Diffusion 1.5 emplea una arquitectura de difusión latente con un autoencoder VAE, un UNet con bloques de atención y un codificador de texto CLIP; el proceso de muestreo denoising se ejecuta en el espacio latente y se decodifica a píxeles con el VAE.

La contribución de este repositorio es la conversión de esos pesos al runtime QNN 2.28 de Qualcomm, con variantes optimizadas por generación de SoC. No se proporcionan datos sobre el dataset de entrenamiento de HyperSpire v5, el número de tokens o imágenes vistas, ni si hubo ajuste fino con RLHF/DPO (no aplicable en un modelo de difusión en el sentido habitual). Tampoco se detalla el esquema de cuantización (por ejemplo, int8/int16 o mixta) ni el método de calibración empleado en la conversión.

## Capacidades

- Generación de imágenes texto-a-imagen en resolución 512x768 y 768x512 (según las variantes 8gen1 y 8gen2).
- Inferencia local en NPU de Qualcomm Snapdragon, sin conexión a la nube.
- Compatibilidad con las aplicaciones Android Local Dream y LaylaAI, que consumen los ficheros QNN.
- Muestreo con scheduler DPM y parámetros de ejemplo: 10 pasos y CFG 4.
- Variantes de compatibilidad escalonada por chip: `min`, `8gen1` y `8gen2`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas (es un modelo de imagen, no de lenguaje).

## Casos de uso

- Generación de imágenes en aplicaciones Android sin conexión: el modelo se integra en apps como Local Dream o LaylaAI para producir ilustraciones a partir de un prompt directamente en la NPU del teléfono, evitando latencia de red y costes de API.
- Prototipado de experiencias creativas en móvil: desarrolladores que quieran ofrecer un generador de imágenes integrado en una app pueden empaquetar los zips QNN y seleccionar la variante según el SoC objetivo.
- Personalización de fondos y avatares en el dispositivo: con resoluciones 512x768 y 768x512 y 10 pasos, es viable generar variantes de una imagen en segundos en chips 8 Gen 2 o superiores.
- Demostraciones de IA en el borde para investigación: permite estudiar el rendimiento real de un modelo de difusión cuantizado en NPU frente a GPU, útil para publicaciones sobre eficiencia energética y latencia.
- Integración en flujos de trabajo de apps de edición fotográfica: la generación local sirve como paso de relleno o variación de contenido sin subir datos del usuario a servidores externos, lo que ayuda con la privacidad.
- Evaluación de pipelines de conversión QNN: el repositorio sirve como referencia práctica de cómo empaquetar un checkpoint SD 1.5 en artefactos QNN 2.28 con variantes por generación de chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de SoC Qualcomm Snapdragon. La variante `min` está pensada para chips no insignia como 7 Gen 1 y 8s Gen 3; `8gen1` para Snapdragon 8 Gen 1 y superiores (8 Gen 1/2/3/4); `8gen2` para Snapdragon 8 Gen 2 y superiores (8 Gen 2/3/4/5), con mayor velocidad en 8 Gen 2 o superior.
- VRAM/RAM: no disponible. El tamaño del repositorio es de 3,7 GB, lo que da una cota aproximada del espacio de almacenamiento necesario para los artefactos.
- GPU de escritorio: no aplica; el formato QNN está orientado a NPU de Qualcomm, no a CUDA ni a GPUs de consumo convencionales.
- Opciones de despliegue: aplicaciones Android Local Dream y LaylaAI, además de la app Fancy AI del propio autor en Google Play.
- Latencia y throughput: no disponibles. Las imágenes de ejemplo se generaron con 10 pasos, CFG 4, resolución 512x768 y sampler DPM, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperSpire-V5-SD1.5-qnn2.28 | Difusión latente SD 1.5 en QNN | 512x768 / 768x512 | Zips QNN 2.28 | Apache 2.0 (declarada) | Hugging Face |
| HyperSpire v5 (original) | Difusión latente SD 1.5 | no disponible | Safetensors (según la model card) | Condiciones de Civitai | Civitai |
| Stable Diffusion 1.5 | Difusión latente | 512x512 (nativa) | Safetensors, CKPT | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está acoplado al runtime QNN 2.28 y a NPUs de Qualcomm; no es portable a GPU NVIDIA, AMD ni a CPU sin una reconversión.
- La variante seleccionada condiciona la compatibilidad: usar `8gen2` en un chip 8 Gen 1 o inferior puede fallar o degradar el rendimiento.
- La licencia Apache 2.0 se declara en el repositorio, pero el modelo base HyperSpire v5 proviene de Civitai y puede arrastrar condiciones adicionales; conviene revisar los términos del checkpoint original antes de uso comercial.
- No se documentan sesgos, composición del dataset de entrenamiento ni evaluación de calidad o seguridad de las imágenes generadas.
- Riesgo de alucinación visual y artefactos propios de SD 1.5 en resoluciones superiores a las nativas o con prompts poco habituales.
- El repositorio tiene 0 descargas y 6 likes en el momento de la consulta, por lo que la validación comunitaria es escasa.
- No se especifican idiomas soportados ni calidad de seguimiento de prompts en idiomas distintos del inglés.
- La fecha de actualización registrada (2026-12-17) es posterior a la de creación (2025-10-04); conviene verificar el contenido actual del repositorio antes de desplegarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mr-J-369/HyperSpire-V5-SD1.5-qnn2.28
- Modelo base HyperSpire v5 en Civitai: https://civitai.red/models/548439/hyperspire
- Aplicación Local Dream (GitHub): https://github.com/xororz/local-dream
- LaylaAI: https://www.layla-network.ai/
- Fancy AI en Google Play: https://play.google.com/store/apps/details?id=com.fancyai
- Apoyo al autor (Ko-fi): https://ko-fi.com/mrj369
