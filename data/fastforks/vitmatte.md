# fastforks/vitmatte

## Resumen

ViTMatte es un modelo de *matting* de imagen natural (extracción del canal alfa) desarrollado originalmente por Yao et al. en la Universidad HUST y publicado en Information Fusion (2024). Resuelve el problema de separar el primer plano del fondo con precisión de píxel, produciendo una máscara alfa continua en lugar de una segmentación binaria. A diferencia de los modelos de segmentación saliente, ViTMatte está guiado por *trimap*: recibe la imagen RGB junto con un mapa de tres valores (0 fondo, 128 desconocido, 255 primer plano) y refina la zona desconocida.

El repositorio `fastforks/vitmatte` no aloja pesos: es una *model card* que actúa como manifiesto de descarga y verificación. La librería fastforks descarga los pesos originales de los repositorios del autor (hustvl) y los valida contra hashes SHA-256 registrados en `card.toml`. Ofrece dos variantes, `vitmatte-b` (base) y `vitmatte-s` (small), ambas entrenadas sobre Composition-1k de Adobe Deep Image Matting y con licencia de pesos Apache-2.0.

La relevancia actual reside en su rendimiento en GPU de consumo: la variante base procesa una imagen de 1080x1920 en 146 ms con el backend de kernels y un pico de memoria de 747 MiB, lo que la hace viable para pipelines de eliminación de fondo en producción sobre hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT tipo ViTDet (atención ventaneada con posiciones relativas y cuatro bloques globales con convoluciones residuales) más decodificador convolucional de captura de detalle a resolución completa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada H x W >= 32, múltiplo de 32) |
| Tipos de cuantizacion | fp16 y fp32 en los benchmarks; no se documentan cuantizaciones de 8 o 4 bits |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | Apache-2.0 (pesos y código); datos de entrenamiento Composition-1k con restricciones de investigación |
| Formato de pesos | `.bin` (PyTorch) para `vitmatte-b`; `.safetensors` para `vitmatte-s` |

## Arquitectura y entrenamiento

ViTMatte emplea un Vision Transformer plano con el diseño ViTDet: atención ventaneada con codificaciones posicionales relativas y cuatro bloques globales que incorporan convoluciones residuales. La imagen RGB y el trimap se concatenan como una entrada de cuatro canales, de modo que el modelo ve simultáneamente la escena y la guía de incertidumbre. Un decodificador convolucional ligero fusiona las características del ViT con un flujo convolucional a resolución completa para producir el alfa final en el tamaño de entrada.

El entrenamiento se realizó sobre Composition-1k (Adobe Deep Image Matting), un conjunto compuesto de objetos recortados sobre fondos sintéticos. La model card no detalla el número de tokens ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de visión. La innovación principal es la fusión trimap-ViT en una sola entrada de cuatro canales, que evita arquitecturas de dos ramas y simplifica el despliegue.

## Capacidades

- Extracción de canal alfa (matting) guiada por trimap, con salida `[H, W]` en rango [0, 1].
- Eliminación de fondo y segmentación dicotómica de objetos salientes.
- Procesamiento de imágenes de cualquier tamaño H x W >= 32, con relleno a múltiplo de 32; probado hasta 3000x4000.
- Ejecución en dos backends: `portable` (PyTorch puro) y `kernels` (kernels optimizados de fastforks).
- Compatibilidad con `torch.compile` y exportación a ONNX/TensorRT.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Eliminación de fondo en fotografía de producto: se genera un trimap aproximado (por ejemplo con un segmentador saliente) y ViTMatte refina el alfa para obtener bordes limpios en pelo, cristal o tejidos; la variante base a 1080x1920 en 146 ms permite lotes grandes en una sola GPU de consumo.
- Edición de vídeo y composición: el bajo pico de memoria (747 MiB en `vitmatte-b` con kernels) permite procesar fotogramas secuenciales en una RTX 5060 Ti sin agotar VRAM, integrable en pipelines de postproducción.
- Recorte automático para e-commerce: dado un catálogo de imágenes con fondo uniforme, un trimap trivial (borde erosionado como desconocido) basta para producir alfa de calidad comercial.
- Preprocesado para modelos generativos: máscaras alfa precisas para inpainting, outpainting o sustitución de fondo en flujos de difusión.
- Segmentación de objetos salientes en investigación: la salida alfa continua sirve como *ground truth* blando para evaluar otros segmentadores.
- Despliegue en edge o servidores modestos: la variante small a 1080x1920 consume 1305 MiB con kernels y 84 ms, adecuada para servicios con GPUs de 8 GB.
- Verificación de integridad en MLOps: el manifiesto SHA-256 del repositorio permite auditar que los pesos descargados coinciden con los publicados por el autor.

## Benchmarks y rendimiento

Rendimiento en matting sintético a 1080x1920 sobre RTX 5060 Ti 16 GB (sm_120):

| Modelo | Tiempo original (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico kernels (MiB) |
|---|---|---|---|---|---|
| `vitmatte-b` | 257 | 180 | 146 | 1.8x | 747 / 832 |
| `vitmatte-s` | 140 | 102 | 84.1 | 1.7x | 1305 / 1404 |

Precisión en AIM-500 con trimaps generados (SAD / MSE x 1000 en región desconocida):

| Variante | Original fp32 | Portable | Kernels |
|---|---|---|---|
| `vitmatte-s` (100 imágenes) | 13.86 / 11.727 | 13.85 / 11.726 | 13.85 / 11.723 |
| `vitmatte-b` (500 imágenes) | no disponible en el extracto | no disponible | no disponible |

Con `torch.compile` y TensorRT se obtienen tiempos de 157 ms y 108 ms respectivamente para `vitmatte-b` a 1080x1920, con costes de preparación de 32.6 s y 48.8 s.

## Requisitos de hardware

- VRAM estimada: `vitmatte-b` con kernels, 747 MiB asignados y 832 MiB reservados a 1080x1920; `vitmatte-s`, 1305 MiB asignados y 1404 MiB reservados. A 3000x4000, pico de 8.0 GiB (`vitmatte-b`) y 7.8 GiB (`vitmatte-s`) en fp16.
- GPU recomendadas: RTX 5060 Ti 16 GB (hardware de referencia de los benchmarks); cualquier GPU con >= 8 GB para resoluciones 1080p; A100/H100 para lotes grandes o resoluciones 4K.
- Cabe en GPU de consumo: sí, incluso en tarjetas de 8 GB a 1080p con la variante small.
- Opciones de despliegue: librería fastforks con backends `portable` y `kernels`; exportación a ONNX y TensorRT; `torch.compile`.
- Latencia: 84-146 ms por imagen 1080x1920 según variante y backend; 108 ms con TensorRT para la base.
- Arranque: carga de pesos entre 0.16 s y 2.85 s según variante y backend; primera llamada entre 0.20 s y 0.72 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViTMatte (este repo) | Matting guiado por trimap | no disponible | H x W >= 32, probado a 3000x4000 | Apache-2.0 (pesos) | Hugging Face (hustvl) |
| ViTMatte original (hustvl) | Matting guiado por trimap | no disponible | Igual | Apache-2.0 | Hugging Face y GitHub |
| Modelos de segmentación saliente (p. ej. U2-Net, SAM) | Segmentación binaria o de instancias | no disponible | Variable | Variable | Amplia |

La comparación con segmentadores salientes es cualitativa: ViTMatte produce alfa continuo y requiere trimap, mientras que SAM o U2-Net generan máscaras binarias sin guía. No se dispone de datos comparativos cuantitativos con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Requiere un trimap de entrada; sin él no puede operar. La calidad depende de la precisión del trimap.
- Los datos de entrenamiento (Composition-1k, Adobe Deep Image Matting) se distribuyen solo para investigación no comercial bajo solicitud; aunque la licencia de los pesos es Apache-2.0, conviene revisar las implicaciones para uso comercial.
- La model card califica el modelo como "tier: experimental".
- No se documentan sesgos específicos, pero al entrenarse con objetos compuestos puede degradarse en escenas naturales complejas, transparencias o movimientos.
- Riesgo de artefactos en bordes finos (pelo, cristal) fuera de la distribución de entrenamiento.
- No es un modelo lingüístico: no soporta idiomas, tool calling ni agentes.
- El repositorio no aloja pesos; depende de la disponibilidad de los enlaces de hustvl y de la verificación SHA-256.
- La información sobre parámetros totales y cuantizaciones de baja precisión no está disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/vitmatte
- Pesos base: https://huggingface.co/hustvl/vitmatte-base-composition-1k
- Pesos small: https://huggingface.co/hustvl/vitmatte-small-composition-1k
- Código fastforks: https://github.com/kleinicke/fastforks
- Kernels fastforks: https://huggingface.co/fastforks/kernels
- Código original ViTMatte: https://github.com/hustvl/ViTMatte
- Benchmarks: https://github.com/kleinicke/fastforks/blob/main/docs/benchmarks.md
- Manifiesto de hashes: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/matting/models/vitmatte/card.toml
- Licencia original: https://github.com/hustvl/ViTMatte/blob/8cd7ef068380977c3962c4cb733cb1fe7f2241a5/LICENSE
