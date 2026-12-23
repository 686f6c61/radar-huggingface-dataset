# KhangTruong/focal-v6-specialist

## Resumen

FOCAL v6 specialist es un modelo de segmentación de imagen (image-segmentation) desarrollado por KhangTruong, orientado a la localización de manipulaciones generativas (tamper localization) y tareas de inpainting. Se construye sobre el backbone DINOv3 ViT-L/16 (`timm/vit_large_patch16_dinov3.lvd1689m`) y añade adaptadores LoRA, por lo que no es un modelo de lenguaje sino un predictor de máscaras de segmentación binaria que señala qué regiones de una imagen han sido editadas de forma generativa.

El modelo forma parte de un sistema de enrutamiento junto con FOCAL v5 (`KhangTruong/focal-v5-diverse-mix`): para cada imagen se devuelve una de las dos máscaras según la ruta configurada. La relevancia actual reside en la detección de contenido sintético y la atribución de ediciones en pipelines de verificación de autenticidad de imagen, un área con creciente demanda regulatoria. El repositorio ocupa 32,3 GB e incluye checkpoints de entrenamiento a 768 px y 512 px, así como artefactos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/16 (DINOv3) con adaptadores LoRA y cabeza de segmentación tipo U-Net (`sid-unet`) |
| Parametros totales | no disponible (backbone ViT-L/16 de ~300 M; LoRA y cabeza no cuantificados en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrenamiento 512 px y 768 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | DINOv3 License (etiqueta `other`, `dinov3-license`) |
| Formato de pesos | checkpoints PyTorch (`.pt`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo emplea como encoder un Vision Transformer ViT-L/16 preentrenado con DINOv3 (`vit_large_patch16_dinov3.lvd1689m`), sobre el que se aplican adaptadores LoRA y una cabeza de segmentación del paquete `sid-unet`. El pipeline declarado es `image-segmentation`, con etiquetas adicionales de `image-manipulation-localization`, `inpainting` y `lora`. El repositorio contiene dos ejecuciones principales de ajuste (`vitl_lora_ft768` y `vitl_lora_512`), una ejecución de cribado de 1.500 pasos (`screen_vitl_lora_1500`) y un directorio `evaluation/` con mapas de probabilidad cacheados, registros de fusión y auditoría de fugas.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO (no aplicables habitualmente en segmentación). Tampoco se especifican innovaciones técnicas concretas más allá del uso de LoRA sobre DINOv3 y del esquema de enrutamiento entre FOCAL v5 y FOCAL v6.

## Capacidades

- Segmentación de imagen: genera máscaras de localización de manipulaciones generativas sobre imágenes de entrada.
- Localización de ediciones generativas (tamper localization): identifica regiones editadas o sintetizadas.
- Soporte para tareas de inpainting como dominio relacionado (etiqueta declarada).
- Enrutamiento con FOCAL v5: el sistema devuelve una de las dos máscaras por imagen según la configuración.
- Ajuste mediante LoRA sobre backbone DINOv3, lo que permite adaptación con menor coste de parámetros.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo (no aplica).

## Casos de uso

- Verificación de autenticidad de imágenes en plataformas de contenido: el modelo produce una máscara que señala las zonas probablemente editadas por generadores, útil para moderación y trazabilidad.
- Detección de deepfakes y ediciones localizadas en prensa y redes sociales: la máscara de segmentación permite señalar visualmente al usuario qué región fue manipulada.
- Auditoría forense de imágenes en flujos periciales: los mapas de probabilidad cacheados en `evaluation/` permiten revisar y reproducir decisiones sobre imágenes concretas.
- Control de calidad en pipelines de generación aumentada: detectar si una imagen de salida contiene regiones inpintadas no deseadas antes de publicarla.
- Investigación en detección de contenido sintético: el modelo sirve como componente especialista dentro de sistemas de enrutamiento junto con FOCAL v5 para comparar rutas y umbrales.
- Integración en herramientas de edición con verificación: marcar automáticamente las áreas retocadas de una imagen antes de exportarla, aportando metadatos de localización.
- Evaluación comparativa de generadores: ejecutar `sid-cross-eval` sobre conjuntos como MVSS-v1 para medir la capacidad de localización frente a distintos generadores.

## Benchmarks y rendimiento

| Benchmark | Metrica | FOCAL v6 specialist | FOCAL v5 (solo) |
|---|---|---|---|
| MVSS-v1 test (1.660 imágenes) | IoU | 0,688 | 0,445 |
| MVSS-v1 test (1.660 imágenes) | F1 | 0,760 | 0,501 |

Los resultados se obtuvieron con `sid-cross-eval` sobre el conjunto de test MVSS-v1. El autor advierte que las métricas se midieron en dominios cercanos a los datos de entrenamiento y que el rendimiento frente a generadores no vistos no está establecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 32,3 GB e incluye varios checkpoints, no un único peso de inferencia.
- GPU recomendadas: no disponible; al tratarse de un ViT-L/16 con LoRA, se espera que quepa en GPU de consumo de gama alta, pero el autor no lo confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: paquete `sid-unet` (instalación con `pip install -e ".[all]"`) y la herramienta `sid-cross-eval` para evaluación; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Backbone | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FOCAL v6 specialist | Segmentación / localización de manipulaciones | DINOv3 ViT-L/16 + LoRA | 512 px y 768 px | DINOv3 License | Hugging Face (`KhangTruong/focal-v6-specialist`) |
| FOCAL v5 (`focal-v5-diverse-mix`) | Segmentación / localización de manipulaciones | no disponible | no disponible | no disponible | Hugging Face (`KhangTruong/focal-v5-diverse-mix`) |
| Otros detectores de manipulación (p. ej. basados en U-Net o ViT) | Segmentación | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con FOCAL v5, con el que comparte sistema de enrutamiento; en MVSS-v1, FOCAL v6 obtiene IoU 0,688 frente a 0,445 de FOCAL v5. No se dispone de comparativas con modelos externos en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento no establecido en generadores no vistos: las métricas se midieron en dominios cercanos al entrenamiento.
- Licencia DINOv3: restringe el uso comercial y la redistribución según los términos de la DINOv3 License; es necesario revisar el enlace de licencia antes de usar en producción.
- No es un modelo de lenguaje: no soporta texto, código, tool calling ni agentes; cualquier uso en esos ámbitos queda fuera de su propósito.
- Riesgo de falsos positivos y negativos en la localización de ediciones, sin tasas de error publicadas en la información disponible.
- Sesgos conocidos: no disponibles.
- El repositorio es grande (32,3 GB) por incluir múltiples checkpoints y artefactos de evaluación, lo que complica su despliegue ligero.
- El modelo se usa junto con FOCAL v5 mediante enrutamiento; el comportamiento depende de la configuración `focal_dinov3.yaml` y del protocolo de evaluación.
- No se han publicado datos de latencia, throughput ni requisitos de VRAM confirmados.

## Enlaces

- Hugging Face: https://huggingface.co/KhangTruong/focal-v6-specialist
- Modelo base: https://huggingface.co/timm/vit_large_patch16_dinov3.lvd1689m
- FOCAL v5: https://huggingface.co/KhangTruong/focal-v5-diverse-mix
- Repositorio de código y documentación: https://github.com/khangtruong-ui/ai-detection-unet-gpu (PR #44, `docs/focal_v6_specialist_routing.md`)
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
