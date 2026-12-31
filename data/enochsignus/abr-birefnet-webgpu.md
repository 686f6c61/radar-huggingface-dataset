# EnochSignus/abr-birefnet-webgpu

## Resumen

`EnochSignus/abr-birefnet-webgpu` es una conversión de BiRefNet (modelo de segmentación de imagen binaria de alta resolución) adaptada para ejecutarse en el navegador mediante ONNX Runtime Web sobre WebGPU. La desarrolla EnochSignus como artefacto del proyecto ABR - Auto BG Remover, y los pesos derivan de `onnx-community/BiRefNet-ONNX` en la revisión `534d3c82d3bb8b2f0867db6dfbc3a525b8e42f67`.

El modelo resuelve la separación de primer plano y fondo (matting/segmentación binaria) sobre imágenes generales, y su relevancia radica en que hace viable la inferencia local en cliente sin servidor: el repositorio aplica reescrituras de grafo para respetar el límite de 8 storage buffers de WebGPU por nodo y el límite de 4 GB de memoria de WebAssembly. Se distribuye bajo licencia MIT, con librería `transformers.js` y pipeline `image-segmentation`.

El repositorio ocupa 1,5 GB e incluye varios ficheros ONNX de versiones anteriores de ABR que la aplicación ya no carga. No se especifican idiomas soportados (la tarea es de imagen, no de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet con backbone Swin-L (embedding width 192) |
| Parametros totales | no disponible (la model card no los cifra) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de segmentación de imagen sin contexto textual) |
| Tipos de cuantizacion | fp16 nativo (`model_fp16.onnx`) y pesos fp16 con aritmética fp32 (`model_mixed.onnx`) |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2024 ZhengPeng) |
| Formato de pesos | ONNX (`model_mixed.onnx`, `model_fp16.onnx`, más ficheros ONNX de versiones anteriores) |

## Arquitectura y entrenamiento

BiRefNet es una arquitectura de segmentación binaria basada en un backbone Swin-L con embedding width de 192, orientada a generar máscaras de alta resolución de objetos frente a fondo. En esta conversión no se han modificado ni los datos de entrenamiento ni la naturaleza del modelo; lo que cambia es la estructura del grafo ONNX para hacerla ejecutable en WebGPU y WebAssembly.

Las reescrituras documentadas por el autor son tres: los Concat con más de 6 entradas se convierten en un árbol de nodos Concat; los Split con más de 6 salidas se sustituyen por un Slice por cada salida; y cada convolución deformable (que originalmente usa 4 nodos GatherND, una suma ponderada y una Conv) se ejecuta en mosaicos de filas de salida, empleando Gather, índices int32 y nodos Add en lugar de Sum. En `model_mixed.onnx` los pesos son fp16 pero toda la aritmética se ejecuta en fp32, porque según el autor las sumas a partir de un fichero fp16 pierden precisión en la GPU; en `model_fp16.onnx` se mantienen pesos y aritmética sin cambios. No se reporta información sobre RLHF, DPO ni composición del dataset.

## Capacidades

- Segmentación binaria de imagen (pipeline `image-segmentation`): separación de objeto y fondo, orientada a eliminación automática de fondo.
- Convoluciones deformables, que permiten modelar geometrías de objeto no rígidas.
- Inferencia en navegador vía ONNX Runtime Web con backend WebGPU y fallback a WebAssembly.
- Integración con `transformers.js` para su uso en aplicaciones web del lado del cliente.
- Capacidad de procesar imágenes de varias resoluciones sin API remota (funciona en local).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio o vídeo.

## Casos de uso

- Eliminación automática de fondo en herramientas web: el modelo se carga en el navegador del usuario vía WebGPU y devuelve una máscara binaria; es adecuado porque evita subir fotos a un servidor, y el reempaquetado del grafo permite que las convoluciones deformables encajen en los límites de memoria de WebGPU.
- Edición de producto para comercio electrónico: se aplica sobre fotos de catálogo para retirar el fondo antes de componerlas sobre plantillas, aprovechando que el modelo está entrenado para matting de alta resolución.
- Privacidad en procesamiento de imágenes personales: al ejecutarse 100 % en cliente, es apto para aplicaciones de retoque, visores de fotos o vídeo-calls que no pueden enviar material sensible a terceros.
- Integración en PWA o aplicación de escritorio con Electron/WebView: el paquete ONNX y `transformers.js` permiten distribuir la funcionalidad como activo estático, sin backend de inferencia.
- Aumento de datos en pipelines de investigación de visión: el modelo puede generar máscaras sobre bancos de imágenes para preentrenar o evaluar modelos de segmentación, siempre que se ejecute en ONNX Runtime (web o local).
- Prototipado rápido de segmentación sin GPU dedicada: el backend WebAssembly garantiza funcionamiento en equipos sin aceleración por GPU, y `model_mixed.onnx` está calibrado para no exceder los 4 GB de memoria de WebAssembly.
- Comparativa de calidad en investigación de matting: la verificación documentada de `model_mixed.onnx` frente al modelo fp32 de origen (diferencia absoluta máxima 0,0 y IoU mínimo 0,99897 sobre 12 fotos) permite usarlo como referencia sin pérdida apreciable de máscara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de segmentación (por ejemplo DUTS, DIS5K o HRSOD) en la información disponible. La única métrica publicada es la verificación numérica de la conversión, ejecutada en el backend CPU de ONNX Runtime con optimizaciones de grafo desactivadas:

| Fichero | Entradas | Diferencia absoluta máxima | IoU mínimo |
|---|---|---|---|
| `model_mixed.onnx` | 15 | 0.0 | 0.99897 |

Dicha comparación se hizo frente al grafo fp32 de origen con los pesos fp16 de origen, con weight repacking desactivado en ambos lados, y compara las máscaras de 12 fotos frente a las del fichero fp32 del origen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el grafo se ha ajustado para caber en los 4 GB de memoria de WebAssembly y para respetar el límite de 8 storage buffers por nodo de WebGPU.
- GPU recomendadas: no disponibles en la información proporcionada; para WebGPU hace falta un navegador con WebGPU activo (Chrome/Edge recientes).
- Compatibilidad con GPU de consumo: no se indica; el modelo también puede ejecutarse en CPU mediante ONNX Runtime (fue validado en backend CPU).
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly) dentro de `transformers.js`; no hay indicaciones de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EnochSignus/abr-birefnet-webgpu` | BiRefNet (Swin-L, width 192), ONNX | no aplica | Dif. máx. 0,0 e IoU mín. 0,99897 frente al fp32 de origen (12 fotos) | MIT | Hugging Face, 62 descargas, 1 like |
| `onnx-community/BiRefNet-ONNX` | BiRefNet (Swin-L) en ONNX | no aplica | Es la referencia frente a la que se valida esta conversión | no indicada en la información | Hugging Face (modelo base declarado) |
| BiRefNet original (ZhengPeng7/BiRefNet) | BiRefNet en PyTorch | no aplica | No disponible en esta información | MIT (Copyright 2024 ZhengPeng) | GitHub y Hugging Face |

## Limitaciones y advertencias

- El repositorio contiene ficheros ONNX de versiones anteriores de ABR que la aplicación no carga; conviene verificar qué fichero se usa en producción para evitar resultados inconsistentes.
- La validación publicada se limita a 12 fotos en backend CPU; no hay medición de calidad general ni de latencia en GPU.
- `model_fp16.onnx` mantiene la aritmética original en fp16, lo que según el autor puede sufrir pérdidas de precisión en GPU; para resultados comparables al origen debe preferirse `model_mixed.onnx`.
- Al ser un modelo de segmentación binaria no describe la escena ni responde a texto; no sirve para tareas de comprensión de imagen o descripción.
- Riesgo de sesgo y de alucinación: no disponible; no hay documentación sobre sesgos del dataset ni sobre fallos en objetos ambiguos o fondos complejos.
- Restricciones de licencia: MIT, permite uso comercial con atribución (Copyright (c) 2024 ZhengPeng); es necesario conservar el fichero LICENSE y los avisos de copyright.
- Depende de la disponibilidad de WebGPU en el navegador; en entornos sin WebGPU el rendimiento recae en WebAssembly, con una latencia no documentada.
- No se declaran idiomas ni datos de entrenamiento en la model card, por lo que no se puede evaluar su comportamiento en dominios muy concretos (médico, satélite, etc.) sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/EnochSignus/abr-birefnet-webgpu
- Modelo base: https://huggingface.co/onnx-community/BiRefNet-ONNX
- Repositorio original BiRefNet: https://github.com/ZhengPeng7/BiRefNet
- Licencia del repositorio: fichero `LICENSE` del propio repositorio
