# AbrahamPJ/nightmare-sd15-swap-models

## Resumen

`AbrahamPJ/nightmare-sd15-swap-models` es un repositorio de conversiones de checkpoints de Stable Diffusion 1.5 empaquetadas para ejecutarse sobre la NPU Hexagon de Qualcomm (formato QNN) mediante la herramienta npuforge. No se trata de un modelo entrenado desde cero, sino de conversiones sin reentrenamiento de checkpoints conocidos (AbsoluteReality v1.8.1, CuteYukiMix Adorable y Anything V5) a un UNet "Swap" en el que los residuos de LoRA (rango 64, 160 targets) y de ControlNet son entradas del grafo, de modo que pueden seleccionarse por render sin reconvertir el modelo.

La variante Swap v2 (npuforge 1.0.7) añade además soporte de IP-Adapter: las claves y valores de imagen-prompt de cada capa de cross-attention pasan a ser entradas del UNet, con lo que una imagen de referencia guía la generación (IP-Adapter Plus / Plus Face, calculado en la CPU del teléfono). También amplía la ventana de cuantización del latente de ±4.5 a ±8.

El interés del repositorio es de despliegue: permite ejecutar SD 1.5 con LoRA, ControlNet e IP-Adapter en móviles Snapdragon de forma local, sin reconversiones por cada combinación de adaptadores. Los binarios `_v79` están compilados para Hexagon v79 y superiores (Snapdragon 8 Elite y 8 Elite Gen 5), con contextos QAIRT 2.50 y resolución 512×512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 1.5 convertido a QNN, con LoRA y ControlNet como entradas del grafo (Swap); Swap v2 añade IP-Adapter como entradas de cross-attention |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion de imagen, 512×512) |
| Tipos de cuantizacion | Cuantizacion QNN (contextos QAIRT 2.50); ventana de cuantizacion del latente ±4.5 en Swap v1 y ±8 en Swap v2 |
| Idiomas soportados | no disponibles (prompts de texto en ingles, segun los checkpoints base) |
| Licencia | openrail (CreativeML OpenRAIL-M y restricciones de uso de cada checkpoint) |
| Formato de pesos | Contextos QNN (`unet.bin`, `vae_encoder.bin`, `vae_decoder.bin`), `clip_v2.mnn` + embeddings + `tokenizer.json`, `lora_targets.json`, `ip_targets.json` |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: son conversiones de checkpoints SD 1.5 mediante npuforge ("Convert as → SD1.5 Swap"). La innovación es de grafo: en lugar de hornear LoRA y ControlNet en el UNet, sus residuos se exponen como entradas del grafo QNN (160 targets LoRA de rango 64, más los residuos de ControlNet), de forma que la aplicación puede elegir adaptadores por render sin reconvertir. La variante Swap v2 incorpora IP-Adapter añadiendo las K y V de imagen-prompt de cada capa de cross-attention como entradas del UNet (16 capas IP-Adapter), con un coste declarado de +3% por paso cuando no se usa.

Los ficheros se distribuyen como zip plano con `unet.bin`, `vae_encoder.bin`, `vae_decoder.bin` (contextos QNN), el codificador de texto en CPU (`clip_v2.mnn`, embeddings y `tokenizer.json`), `lora_targets.json` (orden de las 160 entradas LoRA, que además marca la carpeta como Swap) y, en v2, `ip_targets.json`. Los builds `_v79` se compilaron en un Snapdragon 8 Elite y cargan en Hexagon v79 o superior; hay builds planificados para v73 (8 Gen 2 / 8 Gen 3) y v68 (888 / 8 Gen 1).

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 con checkpoints SD 1.5 (realista y anime).
- Aplicación de LoRA por render sin reconversión (160 targets de rango 64).
- Aplicación de ControlNet por render (modelos en el repositorio hermano `nightmare-sd15-controlnet-qnn`).
- Guiado por imagen de referencia mediante IP-Adapter Plus / Plus Face en Swap v2, calculado en CPU.
- Ejecución local en NPU Hexagon (QNN) de dispositivos Snapdragon.
- Integración con la app Nightmare Mobile, que descarga e instala estos modelos desde su pestaña Models.
- No dispone de tool calling, agentes ni capacidades multilingües declaradas.

## Casos de uso

- Generación de imágenes en móvil sin conexión: la app Nightmare Mobile instala estos zips y ejecuta el UNet en la NPU Hexagon, permitiendo generar a 512×512 en el propio teléfono sin enviar prompts a la nube.
- Estilización por LoRA intercambiable: al ser las LoRA entradas del grafo, un usuario puede aplicar distintos estilos (por ejemplo, realista frente a anime) por render sin reconvertir el modelo con npuforge.
- Control de composición con ControlNet: combinando el UNet Swap con los ControlNet del repositorio hermano se puede condicionar la estructura de la imagen (pose, profundidad, bordes) en el dispositivo.
- Personalización con imagen de referencia: en Swap v2, IP-Adapter permite usar una foto de referencia para guiar el render (por ejemplo, retratos o personajes consistentes) con el cálculo del adaptador en CPU.
- Prototipado de pipelines de difusión en NPU: desarrolladores que quieran evaluar el rendimiento de SD 1.5 en Hexagon pueden usar estos contextos QAIRT 2.50 como base y medir latencia por paso.
- Distribución de modelos para apps móviles: el formato zip plano con `lora_targets.json` e `ip_targets.json` sirve como plantilla para empaquetar otros checkpoints SD 1.5 convertidos con npuforge.
- Investigación sobre cuantización en NPU: la diferencia entre la ventana de latente ±4.5 (v1) y ±8 (v2) permite estudiar el impacto de la cuantización en la calidad de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU Hexagon v79 o superior (Snapdragon 8 Elite, 8 Elite Gen 5) para los builds `_v79`; builds para v73 (8 Gen 2 / 8 Gen 3) y v68 (888 / 8 Gen 1) planificados, no disponibles.
- Contextos QNN compilados con QAIRT 2.50; resolución de trabajo 512×512.
- El codificador de texto (`clip_v2.mnn`) y el cálculo de IP-Adapter se ejecutan en la CPU del dispositivo.
- Tamaño del repositorio: 6.5 GB (incluye varios checkpoints y variantes v1/v2).
- No cabe en GPU consumer convencional en este formato: los artefactos son contextos QNN para NPU, no pesos safetensors/GGUF para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato / destino | Adaptadores por render | Licencia | Disponibilidad |
|---|---|---|---|---|
| nightmare-sd15-swap-models | QNN (NPU Hexagon) | LoRA, ControlNet y, en v2, IP-Adapter como entradas del grafo | openrail (hereda la del checkpoint) | Público en Hugging Face |
| Checkpoints SD 1.5 originales (AbsoluteReality, CuteYukiMix, Anything V5) | safetensors / ckpt para GPU | LoRA y ControlNet aplicados en tiempo de carga, sin conversión a NPU | CreativeML OpenRAIL-M y términos del autor | Públicos en Hugging Face / Civitai |
| SD 1.5 en ONNX / Core ML | ONNX, Core ML (CPU/GPU/NPU de Apple) | Requiere exportar variantes o aplicar adaptadores fuera del grafo | CreativeML OpenRAIL-M | Público |
| SDXL / SD 3.5 en NPU móvil | QNN u otros | no disponible | varía | no disponible |

## Limitaciones y advertencias

- Son conversiones sin reentrenamiento: la calidad depende íntegramente de los checkpoints base y de la cuantización QNN aplicada.
- Restricciones de licencia: cada checkpoint conserva su licencia (CreativeML OpenRAIL-M y restricciones de uso basadas en el uso) y se requieren los permisos de su autor; el uso comercial está sujeto a esas condiciones.
- Compatibilidad de hardware muy limitada: los builds `_v79` solo cargan en Hexagon v79 o superior; no hay builds publicados para generaciones anteriores.
- Resolución fija de 512×512 y contextos QAIRT 2.50; no se documentan otras resoluciones.
- El repositorio no declara idiomas soportados; los prompts de texto dependen del CLIP de SD 1.5, orientado a inglés.
- Riesgo de sesgos y de contenido inapropiado inherente a los modelos de difusión y a los checkpoints base; no se documentan mitigaciones específicas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni resultados de benchmarks publicados.
- El coste de IP-Adapter en Swap v2 es de +3% por paso incluso cuando no se utiliza.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AbrahamPJ/nightmare-sd15-swap-models
- ControlNet para QNN: https://huggingface.co/AbrahamPJ/nightmare-sd15-controlnet-qnn
- IP-Adapter: https://huggingface.co/AbrahamPJ/nightmare-ip-adapter
- App Nightmare Mobile: https://github.com/AbrahamPaulJ/nightmare-mobile
- Herramienta npuforge: https://github.com/AbrahamPaulJ/npuforge
