# clickup/lumen-cutout-onnx

## Resumen

Lumen Cutout ONNX es la exportación a formato ONNX del modelo Lumen Cutout, un segmentador de imagen orientado a la eliminación de fondos (background removal) que deriva de BiRefNet-lite, una variante destilada de BiRefNet pensada para ejecutarse en dispositivos móviles. Lo publica la cuenta de ClickUp en Hugging Face, aunque el modelo original pertenece al usuario `subhashhhhhh`. El objetivo del artefacto es permitir la eliminación de fondos directamente en el navegador mediante onnxruntime-web, sin depender de servidores.

El repositorio incluye dos variantes: una en float32 completa, destinada al backend WebGPU, y otra con las multiplicaciones de matrices cuantizadas a int8 (cuantización dinámica de onnxruntime), pensada para el backend WebAssembly. La entrada es una imagen RGB de 1024 × 1024 píxeles en formato NCHW sin normalización, y la salida es una máscara de probabilidad de primer plano de 1024 × 1024.

Es relevante porque demuestra un flujo de despliegue de segmentación de imagen en el cliente con un modelo destilado de tamaño contenido (180 MB en float32, 98 MB en int8), lo que lo hace viable en entornos web sin infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-lite destilado (transformer con backbone Swin, según los rewrites del conversor) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 1 × 3 × 1024 × 1024) |
| Tipos de cuantizacion | float32 y int8 (MatMul dinámico, `MatMulInteger`; convoluciones en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lumen_fp32.onnx`, `lumen_int8_matmul.onnx`) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de Lumen Cutout, que a su vez es una destilación de BiRefNet-lite. La arquitectura conserva el esquema de BiRefNet con backbone Swin, pero con modificaciones orientadas a la exportación: convoluciones 7 × 7 con dilatación 2 en lugar de las convoluciones deformables originales, atención dividida por cabeza y el backbone procesando la imagen a 640 × 640. Los rewrites del conversor (`two,slim,global4,nohalf`) aplican simplificaciones adicionales para hacer el grafo compatible con ONNX.

La exportación se realizó desde los pesos float de `subhashhhhhh/lumen-cutout` en un commit fijado, con torch 2.15.0 (CPU), onnx 1.23.2, onnx-ir 1.1.0 y onnxscript 0.7.2. La cuantización int8 se aplicó después con onnxruntime 1.32.0. No se detalla en la información disponible el dataset de entrenamiento, el número de tokens (no aplica) ni si hubo fases de RLHF o DPO, ya que se trata de un modelo de segmentación de imagen.

Una particularidad técnica destacable: en la variante float32, el nodo de redimensionado bilineal antialias de 1024 → 640 (`node__upsample_bilinear2d_aa`) no tiene kernel en el backend WebGPU de onnxruntime-web 1.30, por lo que ese nodo se delega a WebAssembly mientras el resto del grafo se ejecuta en GPU.

## Capacidades

- Segmentación de imagen y eliminación de fondos: genera una máscara de probabilidad de primer plano a partir de una imagen RGB.
- Salida de máscara float32 de 1 × 1 × 1024 × 1024 con valores entre 0 y 1.
- Entrada de imagen de 1024 × 1024 en NCHW, RGB a escala 0–255 sin normalización.
- Ejecución en navegador mediante onnxruntime-web, con backend WebGPU (float32) o WebAssembly (int8).
- Redimensionado interno de la imagen a 640 × 640 para el backbone.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.

## Casos de uso

- Eliminación de fondos en aplicaciones web: el modelo se ejecuta en el navegador del usuario con onnxruntime-web, de modo que la imagen no sale del dispositivo y se evita el coste de servidores de inferencia.
- Edición de fotos en el cliente: integración en editores de imagen basados en web para recortar sujetos automáticamente antes de aplicar composiciones o cambios de fondo.
- Generación de avatares y fotos de perfil: separación del sujeto del fondo para producir imágenes con fondo transparente o uniforme en flujos de onboarding.
- Catálogos de producto: extracción automática del producto del fondo para generar fichas de e-commerce con fondo blanco o transparente de forma masiva.
- Herramientas de diseño y marketing: creación de recortes para banners, anuncios y materiales gráficos sin intervención manual.
- Procesamiento por lotes en el servidor: la variante int8 permite desplegar el modelo con onnxruntime en CPU para pipelines de segmentación a gran escala con menor huella de memoria.
- Aplicaciones móviles o de escritorio con ONNX Runtime: al ser un modelo destilado y ligero (98 MB en int8), encaja en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo float32 ocupa 180 MB en disco y el int8 98 MB, por lo que la memoria de inferencia es moderada y cabe en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante float32 en navegador; en servidor, GPUs de consumo como RTX 3060 o superiores son suficientes por el tamaño del modelo.
- Cabe en GPU de consumo: sí, tanto la variante float32 como la int8.
- Opciones de despliegue: onnxruntime-web (WebGPU y WebAssembly), ONNX Runtime en servidor, y potencialmente otros runners compatibles con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Lumen Cutout ONNX (este) | no disponible | imagen 1024 × 1024 | MIT | ONNX (fp32, int8) | Hugging Face |
| BiRefNet-lite | no disponible | imagen de alta resolución | MIT | PyTorch | Hugging Face |
| BiRefNet | no disponible | imagen de alta resolución | MIT | PyTorch | Hugging Face |

La comparación se limita a la familia BiRefNet de la que deriva el modelo; no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en segmentación de imagen; no genera texto ni procesa lenguaje.
- Entrada fija de 1024 × 1024: las imágenes de otras resoluciones deben redimensionarse antes de la inferencia.
- La variante float32 requiere WebGPU y, en onnxruntime-web 1.30, un nodo se ejecuta en WebAssembly por falta de kernel, lo que puede afectar al rendimiento.
- La cuantización int8 solo afecta a las MatMul; las convoluciones permanecen en float32, por lo que el ahorro de memoria es parcial.
- No se han publicado métricas de calidad (IoU, precisión de máscara) en la información disponible, lo que impide evaluar su precisión frente a alternativas.
- Riesgo de errores en bordes finos, pelo o transparencias, habitual en modelos de segmentación de primer plano; no verificado con datos.
- Licencia MIT, que permite uso comercial, pero se recomienda conservar los avisos de copyright de Lumen Cutout y BiRefNet incluidos en `LICENSE`.
- El repositorio no incluye información sobre sesgos demográficos ni sobre el dataset de entrenamiento, lo que limita la evaluación de equidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/clickup/lumen-cutout-onnx)
- [Modelo base Lumen Cutout](https://huggingface.co/subhashhhhhh/lumen-cutout)
- [Repositorio GitHub de Lumen Cutout](https://github.com/subhashhhhhh/lumen-cutout)
- [BiRefNet-lite en Hugging Face](https://huggingface.co/ZhengPeng7/BiRefNet_lite)
- [Sitio de ClickUp](https://clickup.com/)
