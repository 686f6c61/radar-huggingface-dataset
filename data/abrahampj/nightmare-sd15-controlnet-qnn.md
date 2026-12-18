# AbrahamPJ/nightmare-sd15-controlnet-qnn

## Resumen

`AbrahamPJ/nightmare-sd15-controlnet-qnn` es un repositorio de binarios de contexto QNN (Qualcomm Neural Network) que empaquetan los ControlNets v1.1 de Stable Diffusion 1.5 (depth, openpose y canny) compilados para ejecutarse en la NPU Hexagon de los SoC Snapdragon. Lo publica AbrahamPJ como componente del proyecto Nightmare Mobile, una aplicación móvil de generación de imágenes que emplea checkpoints SD 1.5 convertidos con la herramienta npuforge en un formato propio denominado "SD1.5 Swap", cuyo UNet acepta los residuos del ControlNet como entradas.

El interés técnico radica en que no se trata de pesos en safetensors o GGUF, sino de grafos compilados con QAIRT 2.49 en cuantización w8a16, resolución fija 512×512 y layout NHWC, siguiendo el contrato de E/S de ControlNet de Qualcomm AI Hub: cuatro entradas (`latent`, `timestep`, `text_emb`, `image_cond`) y trece salidas (`down_block_0..11` y `mid_block`). Se ofrecen variantes por arquitectura de Hexagon (v73, v69 y v68) para cubrir desde Snapdragon 888 hasta Snapdragon 8 Elite Gen 5, además de builds experimentales para 8s Gen 4.

El repositorio ocupa 4,5 GB y se distribuye bajo licencia CreativeML OpenRAIL-M, heredada de los pesos originales de lllyasviel. No es un modelo de lenguaje ni un modelo generativo completo: es un acelerador de condicionamiento espacial para pipelines de difusión en dispositivo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ControlNet v1.1 (red de condicionamiento espacial para SD 1.5) compilada a contexto QNN para NPU Hexagon |
| Parámetros totales | no disponible (derivado de los ControlNets v1.1 de lllyasviel, sin recuento publicado en la model card) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolución fija de 512×512 píxeles |
| Tipos de cuantización | w8a16 (pesos 8 bits, activaciones 16 bits); fp16 en NPU para los tiers 8gen2 y 8gen1 |
| Idiomas soportados | no aplica (modelo de imagen; los prompts dependen del pipeline SD 1.5) |
| Licencia | CreativeML OpenRAIL-M (etiquetada como openrail en Hugging Face) |
| Formato de pesos | binarios de contexto QNN (`.bin`) generados con QAIRT 2.49; no safetensors ni GGUF |

## Arquitectura y entrenamiento

Cada binario corresponde a un ControlNet v1.1 de lllyasviel (`control_v11f1p_sd15_depth`, `control_v11p_sd15_openpose`, `control_v11p_sd15_canny`) convertido a grafo QNN sin reentrenamiento. La conversión la realiza npuforge, que produce checkpoints "SD1.5 Swap" cuyo UNet recibe los residuos del ControlNet como entradas adicionales. El grafo compilado expone el contrato de E/S de Qualcomm AI Hub: `latent`, `timestep`, `text_emb` e `image_cond` (el mapa de pista normalizado en 0..1) como entradas, y `down_block_0..11` más `mid_block` como trece salidas residuales.

Los tiers se diferencian por la versión de arquitectura Hexagon y la memoria VTCM disponible: `8gen2` apunta a Hexagon v73 (Snapdragon 8 Gen 2 y posteriores, incluidos 8 Gen 3, 8 Elite y 8 Elite Gen 5); `8gen1` a v69 con 8 MB de VTCM (Snapdragon 8 Gen 1 y 8+ Gen 1); `min` a v68 con 2 MB de VTCM (Snapdragon 888, más lento). Los chips más nuevos pueden cargar contextos de arquitecturas anteriores. Existen además builds `8sgen4` para el Snapdragon 8s Gen 4 (SM8735), cuya NPU carece de fp16, compilados con QAIRT 2.28 y aún no confirmados en ese chip. Los ficheros `8gen2` y `8gen1` solicitan fp16 en la NPU al cargarse, capacidad ausente en SM8735 y SM8635.

## Capacidades

- Condicionamiento espacial de generación de imágenes SD 1.5 mediante tres tipos de pista: profundidad, pose (OpenPose) y bordes (Canny).
- Pista de profundidad calibrada para mapas estilo Depth Anything V2 Small o MiDaS, con criterio "cercano = blanco".
- Pista de pose basada en esqueletos OpenPose sobre fondo negro.
- Pista de bordes calibrada con `Canny(img, 100, 200)` de OpenCV, bordes blancos sobre negro.
- Ejecución en NPU Hexagon de Qualcomm con cuantización w8a16 y resolución fija 512×512.
- Integración con checkpoints "SD1.5 Swap" de Nightmare Mobile: cualquier modelo Swap es compatible con estos binarios.
- Selección automática del tier por parte de la aplicación según el SoC del dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües propias: es un componente de un pipeline de difusión.

## Casos de uso

- Generación de imágenes guiada por profundidad en móvil: el binario `depth/` permite condicionar una difusión SD 1.5 con un mapa de profundidad calculado en el dispositivo, manteniendo la composición espacial de la escena sin salir de la NPU.
- Transferencia de pose para retratos y figuras humanas: con `openpose/` y un esqueleto extraído localmente, la aplicación puede generar variaciones de una persona respetando exactamente la postura original.
- Edición controlada por bordes: `canny/` permite reestilizar una fotografía conservando su estructura de contornos, útil en filtros de cámara o edición rápida en galería.
- Aplicaciones de creación de contenido en Android de gama alta: los tiers v73 y v69 cubren Snapdragon 8 Gen 1 en adelante, lo que habilita funciones de generación en dispositivos de 2022-2025 sin depender de la nube.
- Reducción de coste de inferencia en backend móvil: al ejecutar el ControlNet en la NPU en lugar de la GPU o CPU, se libera el resto del SoC para el UNet y el VAE, reduciendo latencia y consumo energético.
- Prototipado de pipelines de difusión en dispositivo: el contrato de E/S de Qualcomm AI Hub facilita integrar estos binarios en aplicaciones propias que ya usen el runtime QNN.
- Evaluación comparativa de tiers: los builds `min` frente a `8gen1`/`8gen2` permiten medir el impacto de la VTCM y la versión de Hexagon en el rendimiento real del condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm Snapdragon. No está pensado para GPU de escritorio ni para CPU.
- Tiers y SoC compatibles:
  - `8gen2`: Hexagon v73, Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5.
  - `8gen1`: Hexagon v69 con 8 MB de VTCM, Snapdragon 8 Gen 1 y 8+ Gen 1.
  - `min`: Hexagon v68 con 2 MB de VTCM, Snapdragon 888 (más lento).
  - `8sgen4`: builds para Snapdragon 8s Gen 4 (SM8735), sin fp16 en NPU, no confirmados en ese chip.
- VRAM: no aplica; el modelo se ejecuta en la NPU con memoria compartida del SoC. El repositorio completo ocupa 4,5 GB, pero cada dispositivo descarga únicamente el binario de su tier.
- No cabe en GPU consumer ni en CPU de forma nativa: los `.bin` son contextos QNN específicos de Hexagon.
- Opciones de despliegue: runtime QNN de Qualcomm dentro de la app Nightmare Mobile; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la model card; el tier `min` se describe explícitamente como "más lento" que los demás.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AbrahamPJ/nightmare-sd15-controlnet-qnn` | ControlNet v1.1 SD 1.5 para NPU Hexagon | 512×512 | Contexto QNN (`.bin`), w8a16 | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| `lllyasviel/control_v11f1p_sd15_depth` | ControlNet v1.1 SD 1.5 original | 512×512 configurable | Safetensors/diffusers | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| `lllyasviel/control_v11p_sd15_openpose` | ControlNet v1.1 SD 1.5 original | 512×512 configurable | Safetensors/diffusers | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |
| `lllyasviel/control_v11p_sd15_canny` | ControlNet v1.1 SD 1.5 original | 512×512 configurable | Safetensors/diffusers | CreativeML OpenRAIL-M | Hugging Face, ampliamente usado |

La diferencia principal frente a los originales de lllyasviel es el destino de ejecución: los pesos originales corren en GPU o CPU con PyTorch/diffusers, mientras que estos binarios solo funcionan en NPU Hexagon mediante QNN. No se dispone de comparativas de rendimiento publicadas entre ambos formatos.

## Limitaciones y advertencias

- Los binarios están acoplados a la arquitectura Hexagon y al runtime QNN: no son portables a GPU, CPU ni a otros fabricantes de NPU.
- Resolución fija de 512×512 y layout NHWC; no se documenta soporte para otras resoluciones.
- Los ficheros `8gen2` y `8gen1` requieren fp16 en la NPU, ausente en Snapdragon 8s Gen 4 (SM8735) y 8s Gen 3 (SM8635).
- Los builds `8sgen4` no están confirmados en el chip objetivo, por lo que su uso en producción es arriesgado.
- Las pistas deben generarse exactamente como se indica (Depth Anything V2 Small o MiDaS, OpenPose sobre negro, `Canny(img, 100, 200)`); otras calibraciones degradan el resultado.
- Licencia CreativeML OpenRAIL-M: impone restricciones de uso basadas en el caso de uso que se heredan a estos derivados y a cualquier redistribución.
- Repositorio sin descargas ni likes y con fecha de creación futura en los metadatos (2026-09-29): no hay evidencia pública de validación por terceros.
- No se documentan sesgos, tasas de alucinación ni evaluaciones cualitativas; al ser un derivado sin reentrenamiento, hereda los sesgos y limitaciones de SD 1.5 y de los ControlNets originales.
- El proyecto depende de Nightmare Mobile y de npuforge; fuera de ese ecosistema la integración no está soportada.

## Enlaces

- Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-sd15-controlnet-qnn
- Repositorio Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Herramienta npuforge: https://github.com/AbrahamPaulJ/npuforge
- ControlNet depth original: https://huggingface.co/lllyasviel/control_v11f1p_sd15_depth
- ControlNet openpose original: https://huggingface.co/lllyasviel/control_v11p_sd15_openpose
- ControlNet canny original: https://huggingface.co/lllyasviel/control_v11p_sd15_canny
