# EnochSignus/abr-birefnet-lite-webgpu

## Resumen
abr-birefnet-lite-webgpu es un paquete de pesos ONNX de BiRefNet lite, un modelo de segmentación de imagen de primer plano orientado a la eliminación automática de fondos. Lo publica el usuario EnochSignus como artefacto para su aplicación ABR (Auto BG Remover) y deriva directamente de onnx-community/BiRefNet_lite-ONNX, cuyo backbone es un Swin-T con anchura de embedding de 96.

El problema técnico que resuelve no es el de la arquitectura en sí, sino el de la portabilidad de la inferencia: los grafos originales exceden los límites de ONNX Runtime Web, en concreto el máximo de 8 storage buffers por nodo en WebGPU y la ventana de memoria de 4 GB de WebAssembly. Para ello reescribe las operaciones conflictivas (Concat con más de 6 entradas, Split con más de 6 salidas y convoluciones deformables) en forma de árboles y teselas compatibles con el backend web.

Es relevante para desarrolladores que quieran ejecutar segmentación de primer plano de alta calidad en el navegador, sin servidor, con licencia MIT y verificando fidelidad numérica frente al modelo fuente mediante una comparación de máscaras con IoU mínimo de 0,99960.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Swin-T, anchura de embedding 96); grafos ONNX reestructurados para WebGPU/WebAssembly |
| Parametros totales | no disponible (el repo pesa 0,8 GB, incluidas varias versiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; el tamaño de entrada se define por la imagen/resolución) |
| Tipos de cuantizacion | FP16 y mixto: `model_fp16.onnx` (pesos y aritmética en fp16) y `model_mixed.onnx` (pesos fp16, aritmética fp32) |
| Idiomas soportados | no disponible (sin texto; etiquetas e indentificación en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_fp16.onnx`, `model_mixed.onnx` y otros ONNX de versiones anteriores de ABR) |

## Arquitectura y entrenamiento
El modelo es BiRefNet lite con backbone Swin-T (anchura de embedding 96), exportado a ONNX y publicado bajo transformers.js para la tarea de image-segmentation. El autor no entrena el modelo: importa los pesos de onnx-community/BiRefNet_lite-ONNX (revisión `de15b22ba131738a16dff04aab8bdf8dc32e3ac1`) y modifica el grafo de datos para cumplir las restricciones del runtime web.

Los cambios concretos son tres: cada Concat con más de 6 entradas se convierte en un árbol de Concat; cada Split con más de 6 salidas se sustituye por un Slice por salida; y cada convolución deformable (4 nodos GatherND, una suma ponderada y una Conv) se ejecuta en teselas de filas de salida, usando Gather, índices int32 y Add en lugar de Sum. El archivo `model_mixed.onnx` conserva los pesos fp16 del origen pero opera en fp32, porque las sumas de un archivo fp16 pierden precisión en GPU; `model_fp16.onnx` mantiene pesos y aritmética sin cambios. No hay información sobre dataset de entrenamiento, tokens ni etapas de RLHF/DPO.

## Capacidades
- Segmentación de imagen de primer plano (saliency/máscara de objeto principal) orientada a eliminación automática de fondo.
- Ejecución en navegador mediante ONNX Runtime Web sobre WebGPU y WebAssembly.
- Integración con transformers.js (pipeline `image-segmentation`).
- Dos variantes de precisión: fp16 puro y mixto (pesos fp16 + cómputo fp32) para equilibrar tamaño y exactitud en GPU.
- Grafo compatible con el límite de 8 storage buffers por nodo de WebGPU y con la ventana de 4 GB de memoria de WebAssembly.
- Sin capacidades de texto, lenguaje, tool calling, agentes ni visión multimodal.

## Casos de uso
- Eliminación de fondos en el navegador: la app carga `model_mixed.onnx` en WebGPU y devuelve una máscara por imagen sin enviar datos a un servidor, lo que permite uso offline y con privacidad total.
- Editores de imagen web (tipo PhotoRoom o herramientas de catálogo): genera máscaras de primer plano para recortes, fotorretolización y composición en cliente, aprovechando que no hay dependencia de backend.
- Generación de miniaturas y fondos transparentes en plataformas de e-commerce: el modelo segmenta productos sobre fondos variados y produce máscaras aptas para sustituir el fondo en una CDN.
- Videollamadas y streaming en el navegador: integrado en un pipeline de WebGPU, permite recortar al sujeto de forma local y aplicar fondos virtuales sin subir el vídeo.
- Herramientas de accesibilidad y captura: segmentación local de capturas o fotos para resaltar el sujeto antes de describirlas o comprimirlas.
- Prototipado y demos de investigación: el repo sirve como referencia de cómo reescribir grafos ONNX para límites de WebGPU (árboles de Concat, Slice en lugar de Split, teselado de convoluciones deformables), replicable en otros modelos de segmentación.
- Aplicaciones móviles/PWA: el formato ONNX y la licencia MIT permiten empaquetar el modelo en una PWA y ejecutar la segmentación en WebAssembly cuando no hay WebGPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye una verificación numérica de fidelidad (M-01) frente al modelo fuente, ejecutada en CPU de ONNX Runtime con optimizaciones de grafo desactivadas:

| Archivo | Entradas | Mayor diferencia absoluta | Menor IoU |
|---|---|---|---|
| `model_mixed.onnx` | 15 | 0.0 | 0.99960 |
| `model_fp16.onnx` | 15 | 0.0 | no aplica |

La última columna compara las máscaras de 12 fotos con las máscaras del archivo fp32 del origen.

## Requisitos de hardware
- El objetivo declarado es WebGPU y WebAssembly en el navegador; el grafo se ajusta a 4 GB de memoria de WebAssembly.
- VRAM estimada para inferencia: no disponible en la información proporcionada (el repo completo pesa 0,8 GB e incluye varios archivos ONNX).
- GPU recomendadas: no disponible; por diseño apunta a GPU con soporte de WebGPU (navegadores Chromium/Firefox/Safari recientes), no a aceleradores de centro de datos.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el interés del autor es precisamente ejecutarlo en el cliente, pero no se publican cifras de VRAM por archivo.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly), transformers.js; el autor no documenta vLLM, llama.cpp, Ollama ni TGI, que además no son el destino natural de un modelo de segmentación.
- Latencia y throughput: no disponible.
- Telecomendación práctica derivada de la model card: usar `model_mixed.onnx` en GPU (aritmética fp32 con pesos fp16) para evitar pérdida de precisión y `model_fp16.onnx` cuando se busque exactitud idéntica al origen en fp16.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abr-birefnet-lite-webgpu (este) | no disponible (repo 0,8 GB) | imagen; sin límite documentado | IoU mínimo 0,99960 frente al fp32 de origen en 12 fotos | MIT | Hugging Face (68 descargas, 1 like) |
| onnx-community/BiRefNet_lite-ONNX (origen) | no disponible | imagen | referencia de fidelidad del repo | no disponible en la información | Hugging Face |
| BiRefNet (ZhengPeng, repo original) | no disponible en la información | imagen | referencia del proyecto | MIT | GitHub |
| Otros segmentadores Swin/transformers.js | no disponible | imagen | no disponible | no disponible | no disponible |

No hay datos comparativos de precisión (por ejemplo, mIoU sobre DIS o COCO) en la información facilitada; la única métrica disponible es la fidelidad frente al modelo fuente.

## Limitaciones y advertencias
- El modelo no está entrenado por este autor: es una reexportación de BiRefNet lite; cualquier sesgo o limitación del modelo original aplica aquí.
- Sin información sobre sesgos, composición del dataset de entrenamiento ni idiomas (no aplica texto, pero sí las escenas y objetos presentes en las fotos de entrenamiento).
- Riesgo de alucinación en el sentido de máscaras erróneas: en escenas con varios sujetos, fondos complejos o baja separación figura-fondo, la segmentación puede incluir o excluir objetos incorrectamente; no se documentan métricas de fallo.
- El repo contiene archivos ONNX de versiones anteriores de ABR que la aplicación no carga; conviene seleccionar explícitamente `model_mixed.onnx` o `model_fp16.onnx` para evitar cargar artefactos obsoletos.
- En GPU, las sumas en fp16 pierden precisión; la model card recomienda `model_mixed.onnx` para trabajo en GPU.
- La licencia es MIT con copyright de ZhengPeng (2024); no se observan restricciones adicionales, pero hay que conservar el aviso de licencia y la atribución.
- Dependencia de soporte WebGPU del navegador y de los límites de memoria de WebAssembly (4 GB); en entornos sin WebGPU se cae a WebAssembly con latencia probablemente mayor (sin cifras publicadas).
- Ventana de entrada y resolución máxima no documentadas; imágenes grandes pueden requerir redimensionado y afectar a la calidad de la máscara.

## Enlaces
- Hugging Face: https://huggingface.co/EnochSignus/abr-birefnet-lite-webgpu
- Modelo fuente: https://huggingface.co/onnx-community/BiRefNet_lite-ONNX
- Repositorio BiRefNet (ZhengPeng): https://github.com/ZhengPeng7/BiRefNet
- Licencia referenciada: archivo `LICENSE` del repositorio de BiRefNet
- Revisión del modelo fuente citada en la model card: `de15b22ba131738a16dff04aab8bdf8dc32e3ac1`
