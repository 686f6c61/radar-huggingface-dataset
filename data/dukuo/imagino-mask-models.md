# dukuo/imagino-mask-models

## Resumen

`dukuo/imagino-mask-models` es un repositorio de dos modelos de segmentación de imágenes convertidos a ExecuTorch 1.6.0 con el backend XNNPACK en precisión float32, pensados para ejecutarse en teléfonos móviles. Los pesos no se han modificado: solo se ha adaptado el formato y la interfaz de entrada y salida respecto a los modelos originales. El repositorio lo publica el usuario `dukuo` bajo licencia Apache-2.0.

Los dos artefactos son `scene-1.pte`, derivado de PP-MobileSeg base entrenado sobre ADE20K (segmentación semántica de escena con dos clases: edificio y cielo), y `object-1.pte`, derivado de MobileSAM (segmentación de objetos guiada por prompts de punto o caja). Ambos modelos originales son de terceros y mantienen su licencia Apache-2.0.

Su relevancia es práctica: permite llevar segmentación de imagen a inferencia local en dispositivo sin dependencias de servidor, con un formato de pesos (`.pte`) consumible directamente por el runtime de ExecuTorch en Android e iOS. El repositorio ocupa aproximadamente 0,1 GB y no presenta descargas ni «likes» en el momento de redactar esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de segmentación de imagen (PP-MobileSeg base para `scene-1.pte`; MobileSAM, variante ligera de SAM, para `object-1.pte`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | float32 (los artefactos publicados están en float32 con backend XNNPACK) |
| Idiomas soportados | no disponible (modelos de imagen; no hay datos de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ExecuTorch `.pte` (runtime ExecuTorch 1.6.0, backend XNNPACK) |

## Arquitectura y entrenamiento

`scene-1.pte` proviene de PP-MobileSeg base, un modelo de segmentación semántica ligero de la familia PaddleSeg, exportado originalmente a ONNX y entrenado sobre ADE20K. La entrada es una imagen RGB de `[1, 3, 512, 512]` normalizada con media (123.675, 116.28, 103.53) y desviación típica (58.395, 57.12, 57.375); la salida `forward` son probabilidades de `[1, 2, 512, 512]`, con la clase edificio en el primer canal y cielo en el segundo.

`object-1.pte` proviene de MobileSAM, una variante reducida de Segment Anything Model. Expone una fase `encode` que recibe una imagen RGB de `[1, 3, 1024, 1024]` escalada para encajar en la esquina superior izquierda y rellenada con ceros, y devuelve un embedding de `[1, 256, 64, 64]`. Después, `decode2` a `decode8` decodifican el embedding junto con N prompts (puntos `[1, N, 2]` en píxeles y etiquetas `[1, N]`) para producir una máscara de `[1, 1, 256, 256]`, seleccionada donde el valor supera 0. Las etiquetas son 1 para objeto, 0 para fondo, 2 y 3 para las esquinas de una caja y -1 para prompts no usados; si no se usa caja, hay que añadir un prompt no usado.

No se dispone de información sobre el número de tokens, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. La conversión a ExecuTorch no altera los pesos, solo el formato y la adaptación de entradas y salidas.

## Capacidades

- Segmentación semántica de escena con dos clases (edificio y cielo) mediante `scene-1.pte` sobre imágenes de 512×512.
- Segmentación de objetos guiada por prompts de punto o caja mediante `object-1.pte`, con codificación de imagen a 1024×1024 y decodificación a 256×256.
- Soporte de múltiples prompts por imagen: los decodificadores `decode2` a `decode8` cubren de 2 a 8 prompts.
- Ejecución en dispositivo con ExecuTorch 1.6.0 y backend XNNPACK en float32, orientada a teléfonos móviles.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de audio.

## Casos de uso

- Segmentación de cielo y edificio en aplicaciones móviles de fotografía: `scene-1.pte` devuelve directamente las dos máscaras a 512×512, lo que permite aplicar sustituciones de cielo o retoques de fachada en el propio dispositivo sin subir la imagen a un servidor.
- Recorte interactivo de objetos en apps de edición: `object-1.pte` acepta puntos o cajas del usuario y devuelve una máscara de 256×256; el flujo típico es codificar la imagen una vez con `encode` y reutilizar el embedding para varias consultas con `decode2`–`decode8`.
- Automatización de fondos en catálogos de producto: con una caja alrededor del artículo se obtiene la máscara del objeto y se compone sobre fondo blanco o transparente, todo en local.
- Asistencia a la accesibilidad en móvil: detección de edificios y cielo para describir escenas o resaltar zonas relevantes en aplicaciones de ayuda visual, con latencia de dispositivo y sin conexión.
- Segmentación en pipelines de visión por computador en el borde: integración de los `.pte` en una app Android o iOS mediante el runtime de ExecuTorch para preprocesar imágenes antes de etapas posteriores de clasificación o detección.
- Anotación asistida en herramientas de etiquetado: el usuario coloca puntos o cajas y el modelo propone la máscara, reduciendo el tiempo de anotación manual en datasets de edificios, cielo u objetos.
- Verificación de calidad en obra o inmobiliaria: segmentación de fachadas y cielo en fotos de edificios para comprobar encuadres o generar vistas preliminares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa unos 0,1 GB en disco y los artefactos están en float32, por lo que el consumo de memoria en dispositivo es del orden de cientos de MB; no hay cifras oficiales.
- GPU recomendadas: no aplica como requisito; el objetivo declarado es la ejecución en teléfonos móviles mediante ExecuTorch y XNNPACK.
- Compatibilidad con GPU de consumo: no disponible; el formato `.pte` está orientado a runtime de dispositivo, no a servidores con GPU.
- Opciones de despliegue: runtime de ExecuTorch 1.6.0 con backend XNNPACK en Android e iOS. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dukuo/imagino-mask-models` (`scene-1.pte`) | Segmentación semántica de escena (2 clases) | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, formato `.pte` |
| PP-MobileSeg base (ADE20K) | Segmentación semántica de escena | no disponible | no aplica | no disponible | Apache-2.0 | PaddleSeg / ONNX |
| `dukuo/imagino-mask-models` (`object-1.pte`) | Segmentación de objetos con prompts | no disponible | no aplica | no disponible | Apache-2.0 | Hugging Face, formato `.pte` |
| MobileSAM | Segmentación de objetos con prompts | no disponible | no aplica | no disponible | Apache-2.0 | GitHub / pesos originales |
| SAM (original) | Segmentación de objetos con prompts | no disponible | no aplica | no disponible | Apache-2.0 | Meta / GitHub |

No se dispone de datos de parámetros ni de rendimiento de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a tipo de tarea, licencia y formato de distribución.

## Limitaciones y advertencias

- `scene-1.pte` solo produce dos clases (edificio y cielo); no es un segmentador semántico general y fallará en escenas sin esos elementos.
- `object-1.pte` requiere prompts válidos: si no se usa caja, debe añadirse un prompt no usado (etiqueta -1); un número de prompts fuera del rango 2–8 no está cubierto por los decodificadores publicados.
- Las entradas deben respetar exactamente el preprocesado indicado: RGB, normalización con media (123.675, 116.28, 103.53) y desviación (58.395, 57.12, 57.375) para `scene-1.pte`, y escalado con relleno de ceros en la esquina superior izquierda para `object-1.pte`.
- Los artefactos están en float32; no se ofrecen versiones cuantizadas, lo que limita la reducción de memoria y latencia en dispositivos de gama baja.
- Riesgo de alucinación en el sentido de máscaras incorrectas en imágenes fuera de dominio (iluminación extrema, oclusiones, clases no vistas en ADE20K); no hay métricas publicadas que acoten ese riesgo.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en dominios distintos de ADE20K.
- La licencia Apache-2.0 permite uso comercial, pero los modelos originales son de terceros (PaddlePaddle y MobileSAM) y conviene verificar sus condiciones y atribuciones al redistribuir.
- El repositorio no presenta descargas ni «likes», y la fecha de creación indicada es posterior a la fecha actual; conviene verificar la vigencia y el mantenimiento del proyecto antes de usarlo en producción.
- No se indica soporte de idiomas ni metadatos de idioma; no aplica a modelos de imagen, pero no hay información adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dukuo/imagino-mask-models
- ExecuTorch: https://github.com/pytorch/executorch
- PaddleSeg (PP-MobileSeg): https://github.com/PaddlePaddle/PaddleSeg
- Exportación ONNX de PP-MobileSeg base ADE20K: https://huggingface.co/srom5/pp-mobileseg-base-ade20k-onnx
- MobileSAM: https://github.com/ChaoningZhang/MobileSAM
