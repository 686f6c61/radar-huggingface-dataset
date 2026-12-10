# EnochSignus/abr-birefnet-webgpu

## Resumen

BiRefNet es un modelo de segmentación de imágenes de alta resolución especializado en la extracción de primer plano (dichotomous image segmentation, DIS), es decir, separar un objeto o sujeto del fondo con bordes finos y alta fidelidad. Este repositorio concreto, `EnochSignus/abr-birefnet-webgpu`, no es un modelo entrenado desde cero, sino una conversión y parcheado del BiRefNet completo (variante Swin-L con anchura de embedding 192) para que pueda ejecutarse en navegador mediante ONNX Runtime Web sobre el backend WebGPU, dentro del proyecto ABR (Auto BG Remover).

El autor parte de los pesos oficiales de `onnx-community/BiRefNet-ONNX` (revisión `534d3c82d3bb8b2f0867db6dfbc3a525b8e42f67`) y no modifica ni los pesos ni la aritmética del modelo. Lo único que cambia es la topología de tres tipos de nodos (Concat, Split y GatherND) para que cada nodo respete el límite de 8 storage buffers impuesto por WebGPU. La verificación reportada indica una diferencia absoluta máxima de 0.0 frente al fichero origen ejecutado en CPU con optimizaciones desactivadas.

La relevancia de este artefacto es de despliegue, no de investigación: permite llevar un modelo de segmentación de gama alta a entornos sin servidor GPU, como aplicaciones web que eliminan fondos en el cliente. El repositorio ocupa 0.5 GB, usa la librería transformers.js y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (basada en Swin Transformer-L, anchura de embedding 192) para segmentación de imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantizacion | el fichero incluido es `model_fp16.onnx` (FP16); no se documentan otras variantes en este repo |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_fp16.onnx`), orientado a ONNX Runtime Web / WebGPU |

## Arquitectura y entrenamiento

BiRefNet es una red de segmentación de imágenes construida sobre un backbone Swin Transformer (en esta variante, Swin-L con anchura de embedding 192). Su diseño original combina módulos de extracción de características multiescala con mecanismos de supervisión intermedia orientados a preservar bordes finos, lo que la hace adecuada para tareas de segmentación dicotómica (sujeto frente a fondo) y de alta resolución. El modelo base es obra de ZhengPeng (repositorio `ZhengPeng7/BiRefNet`), con copyright de 2024.

Este repositorio no aporta información sobre el entrenamiento: no se detallan tokens, composición del dataset ni si hubo RLHF o DPO (no aplica a un modelo de visión). La contribución técnica del autor es exclusivamente de compatibilidad con WebGPU: cada Concat con más de 6 entradas se reescribe como un árbol de Concat, cada Split con más de 6 salidas se sustituye por un Slice por salida, y cada GatherND con batch size 1 se transforma en Reshape más Gather con índices int32. El objetivo es que ningún nodo supere el límite de 8 storage buffers de WebGPU. La verificación M-01 confirma equivalencia numérica exacta (diferencia máxima 0.0) frente al fichero origen en CPU.

## Capacidades

- Segmentación de imágenes: genera máscaras de primer plano (sujeto frente a fondo) con preservación de bordes finos.
- Extracción de sujeto de alta fidelidad, orientada a tareas de eliminación de fondo.
- Ejecución en navegador mediante ONNX Runtime Web sobre WebGPU (transformers.js).
- Inferencia en cliente sin necesidad de servidor GPU.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües, de texto, audio ni vídeo.
- No dispone de modo thinking ni de generación de texto.

## Casos de uso

- Eliminación de fondo en aplicaciones web: el modelo se ejecuta en el navegador del usuario vía WebGPU, de modo que la imagen no se envía a un servidor y se reducen requisitos de infraestructura.
- Herramientas de edición fotográfica en cliente: integración en editores web que necesitan recortar sujetos con bordes precisos (pelo, ropa, objetos finos) sin subir imágenes a la nube.
- Generación de máscaras para composición gráfica: producción de alfa para montajes, catálogos o creatividades publicitarias directamente en el navegador.
- Preprocesado en pipelines de visión: uso como paso de segmentación previo a otras tareas (reconocimiento, recorte, aumentación) en entornos sin backend GPU.
- Aplicaciones de privacidad: procesamiento de imágenes sensibles (documentos, retratos) sin salir del dispositivo del usuario.
- Prototipado rápido y demos: al ser un ONNX compatible con transformers.js, permite desplegar demos de segmentación en páginas estáticas sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la verificación de equivalencia numérica (M-01): diferencia absoluta máxima de 0.0 entre el fichero parcheado y el origen ejecutados en CPU con optimizaciones desactivadas, con 15 entradas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0.5 GB y el fichero es FP16, por lo que el peso en memoria es del orden de cientos de MB, aunque el consumo real depende del tamaño de entrada y del backend.
- GPU recomendadas: cualquier GPU con soporte WebGPU en navegador (no se especifican modelos concretos en la información disponible).
- Cabe en GPU de consumo: sí, siempre que el navegador exponga WebGPU; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU (transformers.js); también puede ejecutarse en backend CPU de ONNX Runtime, según la verificación reportada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abr-birefnet-webgpu (este) | BiRefNet Swin-L, ONNX para WebGPU | no disponible | no aplica | MIT | Hugging Face, transformers.js |
| onnx-community/BiRefNet-ONNX | BiRefNet ONNX (origen) | no disponible | no aplica | no disponible en la información | Hugging Face |
| ZhengPeng7/BiRefNet (original) | BiRefNet en PyTorch | no disponible | no aplica | MIT | GitHub |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling; cualquier uso en esos términos sería incorrecto.
- El parcheo está orientado exclusivamente a WebGPU; en otros backends el comportamiento puede diferir.
- La verificación de equivalencia se realizó en CPU con optimizaciones desactivadas; no se documenta validación en WebGPU real más allá de la compatibilidad estructural.
- No se detallan sesgos del modelo base ni tasas de error en segmentación; se desconoce su comportamiento en dominios alejados del entrenamiento original.
- Licencia MIT, que permite uso comercial, pero se recomienda revisar la licencia del modelo base y del repositorio original (`ZhengPeng7/BiRefNet`).
- El repositorio tiene muy poca tracción (18 descargas, 1 like) y fue creado recientemente; no hay garantías de mantenimiento.
- El tamaño de entrada y la resolución soportada no se documentan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnochSignus/abr-birefnet-webgpu
- Modelo base en Hugging Face: https://huggingface.co/onnx-community/BiRefNet-ONNX
- Repositorio original de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
