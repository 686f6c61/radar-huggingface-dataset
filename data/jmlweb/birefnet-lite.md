# jmlweb/birefnet-lite

## Resumen

BiRefNet Lite es un modelo de segmentación de imagen orientado a la eliminación de fondos (matting) basado en la arquitectura BiRefNet, publicado originalmente por ZhengPeng7 y reempaquetado por jmlweb como copia ONNX lista para su uso con Transformers.js en el navegador. El repositorio reproduce sin modificaciones el fichero fp32 del export de CoderViking y lo organiza en la disposición de carpetas que espera Transformers.js, lo que permite ejecutar la inferencia en cliente (WebGPU/WebAssembly) sin backend adicional.

El modelo procesa entradas RGB de tamaño fijo 1024x1024 con normalización ImageNet y devuelve logits de máscara de la misma resolución, sobre los que se aplica una sigmoide. Su interés actual radica en que permite eliminar fondos en aplicaciones web —editores de imagen, e-commerce, herramientas de recorte— sin enviar datos a servidores externos ni depender de API de terceros. El repositorio ocupa aproximadamente 0,2 GB y la licencia es MIT.

La información disponible es escasa: el autor no documenta número de parámetros, contexto (no aplica a un modelo de visión), benchmarks ni detalles de entrenamiento propios, puesto que se limita a redistribuir un export de un tercero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin (tag del repositorio), modelo base BiRefNet (según etiqueta base_model) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 1024x1024) |
| Tipos de cuantizacion | fp32 (único fichero incluido en el repositorio) |
| Idiomas soportados | no disponible (modelo de visión, sin idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`) |
| Entrada | `input_image`, float32, `[1, 3, 1024, 1024]`, RGB con normalización ImageNet |
| Salida | `output_image`, float32, `[1, 1, 1024, 1024]` logits (aplicar sigmoide) |
| SHA-256 de `onnx/model.onnx` | `50a57872cc739192446da2a934159f957c81af8b5a161dfda8e3daa51660ca67` |
| Modelo base | ZhengPeng7/BiRefNet_lite |
| Export original | CoderViking/birefnet-lite-onnx (revisión `dc06453148f01ef4131f17e9b791345e32e8ee78`) |
| Librería declarada | transformers.js |
| Pipeline | image-segmentation |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: es una redistribución sin modificaciones del ONNX fp32 generado por CoderViking mediante el script `export_birefnet_lite.py`, a partir del modelo original ZhengPeng7/BiRefNet_lite (licencia MIT). Las etiquetas del repositorio indican arquitectura Swin y el modelo base BiRefNet, una familia concebida para matting de imagen de alta resolución (bilateral reference network). No se detallan en la información disponible datos de entrenamiento (tokens, dataset, fases de RLHF/DPO u otros), ni innovaciones técnicas específicas, ni el número de parámetros del modelo.

Operativamente, la exportación expone una única firma ONNX con entrada `input_image` de forma fija `[1, 3, 1024, 1024]` normalizada con parámetros de ImageNet y salida `output_image` de forma `[1, 1, 1024, 1024]` en logits. La máscara final se obtiene aplicando una sigmoide sobre esos logits, lo que produce una probabilidad por píxel utilizable como canal alfa.

## Capacidades

- Segmentación de imagen y eliminación de fondo: genera una máscara binaria/alfa a 1024x1024 a partir de una imagen RGB.
- Inferencia en el navegador mediante Transformers.js con backend ONNX Runtime (WebGPU o WebAssembly).
- Ejecución completamente en cliente, sin envío de imágenes a servidores externos.
- Procesamiento de una sola imagen por llamada (batch fijo a 1 en la firma exportada).
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión generativa: es exclusivamente un modelo de segmentación.
- Multilingüismo: no aplica (modelo de visión).

## Casos de uso

- Eliminación de fondo en editores de imagen web: se carga el ONNX con Transformers.js y se ejecuta en WebGPU, devolviendo una máscara a 1024x1024 que se compone como canal alfa sobre la imagen original sin salir del navegador.
- Fichas de producto en e-commerce: procesado por lotes en un pipeline de servidor con ONNX Runtime para recortar fondos de fotografías de catálogo antes de generar miniaturas o composiciones de marketing.
- Herramientas de videollamada o retoque en cliente: integración en aplicaciones de escritorio o navegador (p. ej. mediante Electron o PWA) para sustituir fondos en fotogramas capturados por cámara, gracias a la ejecución local sin dependencias de red.
- Recorte automático para generación de avatares y fotos de perfil: aplicar la máscara sigmoide y recortar al bounding box resultante para obtener retratos limpios a partir de fotografías de usuario.
- Preprocesado en pipelines de visión por computador: usar la máscara de primer plano como paso previo a clasificación, detección de objetos o modelos generativos, reduciendo el ruido de fondo en datasets de entrenamiento propios.
- Privacidad en aplicaciones sanitarias o de documentos: eliminar fondos de fotografías de usuarios (identificación, documentación) antes del almacenamiento, manteniendo la imagen completamente en el dispositivo del cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de segmentación (IoU, Dice, MAE) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 0,2 GB en fp32, lo que da una cota inferior del tamaño del fichero, pero no se documenta el pico de memoria de ejecución a 1024x1024.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible. Es plausible que funcione en GPU de gama media dado el tamaño del ONNX, pero no hay confirmación del autor.
- Opciones de despliegue: Transformers.js (declarado) sobre ONNX Runtime, con backend WebGPU o WebAssembly en navegador. También es posible ejecutar el ONNX directamente con onnxruntime en Python o en otros entornos compatibles, aunque no se documenta por el autor.
- Latencia y throughput estimados: no disponibles. La entrada es fija a 1024x1024, por lo que la latencia dependerá del backend (WebGPU frente a Wasm) y del hardware del dispositivo.

## Comparativa con modelos similares

| Modelo | Arquitectura / base | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| jmlweb/birefnet-lite | Exports ONNX de BiRefNet_lite (Swin) | 1024x1024 RGB | MIT | ONNX (fp32) | Hugging Face, Transformers.js |
| ZhengPeng7/BiRefNet_lite | BiRefNet_lite original | 1024x1024 RGB | MIT | PyTorch | Hugging Face |
| CoderViking/birefnet-lite-onnx | Export ONNX de BiRefNet_lite | 1024x1024 RGB | MIT (heredada) | ONNX | Hugging Face |
| Otros modelos de matting de la familia BiRefNet (versiones completas) | BiRefNet (Swin más grande) | 1024x1024 RGB | MIT | PyTorch | Hugging Face |

Los tres primeros comparten pesos y arquitectura: la diferencia entre ellos es el formato y el empaquetado. El modelo de jmlweb se distingue por la disposición de carpetas compatible con Transformers.js y por estar pensado para ejecución en navegador.

## Limitaciones y advertencias

- No se documentan sesgos, errores de rendimiento ni métricas de calidad; no hay validación publicada por el autor del reempaquetado.
- Riesgo de alucinación como tal no aplica, pero sí de máscaras erróneas en escenas complejas: el modelo no tiene documentación sobre límites de precisión.
- La entrada está fijada a 1024x1024 RGB con normalización ImageNet; no acepta otras resoluciones sin redimensionar y la salida debe tratarse con sigmoide.
- La exportación se ha hecho sin modificaciones respecto a la fuente (CoderViking/birefnet-lite-onnx), por lo que cualquier error del export original se hereda.
- El repositorio no incluye ficheros cuantizados (solo fp32); para entornos con poca memoria habrá que cuantizar por cuenta propia, sin garantía de fidelidad.
- Licencia MIT en el repositorio; la del modelo base ZhengPeng7/BiRefNet_lite también es MIT según las etiquetas, pero conviene verificar la licencia exacta del pertinente proyecto antes de uso comercial en producción.
- No se ofrece soporte ni mantenimiento declarado; el autor no publica información de contacto ni hoja de ruta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmlweb/birefnet-lite
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Export ONNX de origen: https://huggingface.co/CoderViking/birefnet-lite-onnx (revisión `dc06453148f01ef4131f17e9b791345e32e8ee78`)
- Script de exportación: `export_birefnet_lite.py` (en el repositorio de CoderViking)
- Transformers.js: https://github.com/huggingface/transformers.js
