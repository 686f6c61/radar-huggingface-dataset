# alspinu/lumen-cutout-onnx

## Resumen

Lumen Cutout ONNX es la exportación a formato ONNX de Lumen Cutout, un modelo de segmentación de imagen especializado en eliminación de fondos (background removal) desarrollado por el autor alspinu a partir del modelo base `subhashhhhhh/lumen-cutout`. Se trata de una destilación de BiRefNet-lite orientada a dispositivos móviles, pensada para ejecutarse en el navegador mediante onnxruntime-web.

El repositorio ofrece dos variantes del mismo grafo: una en float32 completo (`lumen_fp32.onnx`, 180 MB) destinada al backend WebGPU, y otra con las multiplicaciones de matrices cuantizadas a int8 (`lumen_int8_matmul.onnx`, 98 MB) para el backend WebAssembly. La entrada es una imagen RGB de 1.024 × 1.024 sin normalizar y la salida es una máscara de probabilidad del primer plano entre 0 y 1.

Su relevancia radica en que permite eliminar fondos de imágenes completamente en el cliente, sin enviar datos a servidores, con un tamaño de repositorio de 0,3 GB y licencia MIT, lo que facilita su integración en aplicaciones web y móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-lite destilado (segmentación de imagen), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija de 1.024 × 1.024 píxeles) |
| Tipos de cuantizacion | float32 y int8 (dynamic quantization de onnxruntime, `MatMulInteger` en pesos; convoluciones en float32) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`lumen_fp32.onnx` y `lumen_int8_matmul.onnx`) |

## Arquitectura y entrenamiento

El modelo deriva de Lumen Cutout, una destilación de BiRefNet-lite orientada a teléfonos. El grafo exportado incorpora varias reescrituras del conversor original: convoluciones 7 × 7 planas con dilatación 2 en lugar de las deformables, atención dividida por cabeza, backbone a 640 × 640 y las reescrituras v4 `two,slim,global4,nohalf`. La copia de 640 × 640 del backbone se genera dentro del propio grafo a partir de la entrada de 1.024 × 1.024.

La exportación a float32 se realizó con torch 2.15.0 (CPU), onnx 1.23.2, onnx-ir 1.1.0 y onnxscript 0.7.2 sobre Linux x86-64 con Python 3.12. La variante int8 se obtuvo con onnxruntime 1.32.0 aplicando cuantización dinámica a las multiplicaciones de matrices. No se proporcionan datos sobre el número de tokens, la composición del dataset de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Eliminación de fondos y segmentación de primer plano a partir de una imagen RGB.
- Generación de una máscara de probabilidad float32 de 1 × 1 × 1.024 × 1.024 con valores entre 0 y 1.
- Ejecución en navegador mediante onnxruntime-web, con backend WebGPU (variante float32) y WebAssembly (variante int8).
- Redimensionado interno antialias de 1.024 → 640 para el backbone, integrado en el grafo.
- En la variante float32 para WebGPU, el nodo `node__upsample_bilinear2d_aa` se delega a WebAssembly porque onnxruntime-web 1.30 no dispone de kernel WebGPU para él.
- No dispone de capacidades de texto, tool calling, agentes ni multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Eliminación de fondos en aplicaciones web: el modelo se ejecuta en el cliente con onnxruntime-web, procesando imágenes de 1.024 × 1.024 sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Edición de fotos en el navegador: integración en herramientas de recorte y composición que necesitan una máscara de primer plano en tiempo real, usando la variante int8 para entornos sin WebGPU.
- Generación de miniaturas y avatares: extracción automática del sujeto para perfiles, catálogos o tarjetas de producto en pipelines de procesamiento por lotes en el dispositivo.
- Aplicaciones móviles híbridas: al estar destilado para teléfonos y ocupar 98 MB en int8, encaja en apps que necesitan segmentación offline sin conexión.
- Procesamiento de documentos escaneados: separación de objetos o firmas del fondo en flujos de digitalización ejecutados localmente.
- Privacidad en el tratamiento de imágenes médicas o personales: al no requerir subida a la nube, facilita el cumplimiento de requisitos de protección de datos en aplicaciones de recorte de fotos.
- Integración en editores colaborativos: la máscara de probabilidad permite aplicar efectos de fondo, desenfoque o reemplazo en tiempo real sobre la imagen original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño de los ficheros (180 MB en float32 y 98 MB en int8) da una referencia del espacio en memoria necesario para los pesos.
- GPU recomendadas: no se indican GPU concretas; el modelo está pensado para ejecutarse en navegador con WebGPU o WebAssembly.
- Compatibilidad con GPU de consumo: al estar orientado a teléfonos y navegador, es apto para hardware de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: onnxruntime-web (WebGPU y WebAssembly), y en general cualquier runtime compatible con ONNX como onnxruntime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumen Cutout ONNX (este) | no disponible | 1.024 × 1.024 | no disponible | MIT | Hugging Face (ONNX) |
| Lumen Cutout (`subhashhhhhh/lumen-cutout`) | no disponible | no disponible | no disponible | MIT | Hugging Face (PyTorch) |
| BiRefNet-lite (`ZhengPeng7/BiRefNet_lite`) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de parámetros ni de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (IoU, precisión de máscara) ni benchmarks, por lo que el rendimiento real no está verificado en la información disponible.
- La entrada está fijada a 1.024 × 1.024 píxeles en RGB 0–255 sin normalizar; imágenes de otras resoluciones requieren preprocesado externo.
- La variante float32 para WebGPU depende de onnxruntime-web 1.30 y delega un nodo a WebAssembly, lo que puede afectar al rendimiento según el entorno.
- Los ficheros son inmutables: cualquier nueva exportación genera un nombre de fichero distinto, lo que complica el versionado automático.
- La cuantización int8 solo afecta a las multiplicaciones de matrices; las convoluciones permanecen en float32, por lo que la reducción de tamaño es parcial.
- No se especifican sesgos conocidos ni riesgos de alucinación, aunque al ser un modelo de segmentación estos conceptos no aplican del mismo modo que en modelos de lenguaje.
- La licencia MIT permite uso comercial, pero se recomienda revisar los avisos de Lumen Cutout y BiRefNet incluidos en `LICENSE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alspinu/lumen-cutout-onnx
- Modelo base: https://huggingface.co/subhashhhhhh/lumen-cutout
- Repositorio GitHub del conversor: https://github.com/subhashhhhhh/lumen-cutout
- BiRefNet-lite: https://huggingface.co/ZhengPeng7/BiRefNet_lite
