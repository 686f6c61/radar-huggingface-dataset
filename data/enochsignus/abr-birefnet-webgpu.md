# EnochSignus/abr-birefnet-webgpu

## Resumen

`EnochSignus/abr-birefnet-webgpu` es una conversión del modelo de segmentación de imagen BiRefNet (variante completa con backbone Swin-L de ancho de embedding 192) empaquetada como ONNX para ejecutarse en navegador con ONNX Runtime Web sobre WebGPU. Lo publica el usuario EnochSignus como parte del proyecto ABR (Auto BG Remover), y los pesos proceden de `onnx-community/BiRefNet-ONNX` en la revisión `534d3c82d3bb8b2f0867db6dfbc3a525b8e42f67`.

El interés de esta ficha no está en el modelo en sí, sino en el trabajo de reescritura del grafo: los pesos y la aritmética son idénticos a los del original, pero se reorganiza el movimiento de datos para respetar el límite de 8 storage buffers por nodo del backend WebGPU y para caber en los 4 GB de memoria lineal de WebAssembly. Los ratios de Concat con más de 6 entradas se transforman en árboles de Concat, los Split con más de 6 salidas se sustituyen por Slice por salida, y las convoluciones deformables se ejecutan por mosaicos de filas de salida con Gather, índices int32 y Add en lugar de Sum.

El resultado es un repositorio de 1,0 GB, etiquetado con `transformers.js`, `onnx`, `birefnet`, `image-segmentation` y licencia MIT, pensado para inferencia de segmentación de primer plano (matting) directamente en el cliente sin enviar la imagen a un servidor. El pipeline declarado en Hugging Face es `image-segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet (segmentación binaria de primer plano con backbone Swin-L, ancho de embedding 192), formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen) |
| Tipos de cuantizacion | variantes ONNX del repositorio base; el autor cita `model_fp16.onnx` como archivo verificado |
| Idiomas soportados | no disponible |
| Licencia | MIT (Copyright (c) 2024 ZhengPeng) |
| Formato de pesos | ONNX (con artefactos para ONNX Runtime Web / WebGPU y transformers.js) |

## Arquitectura y entrenamiento

El modelo base BiRefNet está orientado a segmentación de alta precisión mediante predicción dicotómica (foreground/background). El repositorio emplea here la variante completa con backbone Swin-L y ancho de embedding 192, exportada a ONNX y posteriormente parcheada para los límites de ejecución en navegador. Los pesos y las operaciones matemáticas no se modifican; solo se reescribe el grafo: los Concat de más de 6 entradas se convierten en árboles binarios de Concat, los Split de más de 6 salidas se reemplazan por Slice individuales, y las convoluciones deformables (que en el original son 4 nodos GatherND, una suma ponderada y un Conv) se ejecutan en mosaicos de filas de salida usando Gather, índices int32 y nodos Add en lugar de Sum.

No hay información disponible en la documentación sobre datos de entrenamiento, número de tokens, composición del dataset ni sobre etapas de RLHF/DPO. La verificación publicada por el autor compara el archivo parcheado con el archivo origen ejecutados ambos sobre ONNX Runtime con backend CPU y optimizaciones de grafo desactivadas: con 15 entradas, la mayor diferencia absoluta reportada fue 0,0 y el resultado fue `pass`. No se reporta equivalencia numérica en el backend WebGPU, solo en CPU.

## Capacidades

- Segmentación binaria de imagen (foreground/background) de alta precisión, en la línea de BiRefNet.
- Inferencia en cliente con ONNX Runtime Web sobre WebGPU, sin dependencia de backend servidor.
- Compatibilidad declarada con `transformers.js` para integrarse en flujos JavaScript/TypeScript.
- Modelo solo de visión: entradas de imagen, salida de máscara; no es un modelo de texto.
- Ejecución limitada por el diseño a 8 storage buffers por nodo y 4 GB de memoria WebAssembly.
- No se documenta soporte de tool calling, agentes, multimodalidad de texto, audio ni razonamiento multi-paso.

## Casos de uso

- Eliminación de fondo interactiva en el navegador: la aplicación llama a ONNX Runtime Web y aplica la máscara generada sobre la imagen en un canvas, sin que la imagen salga del dispositivo.
- Editor de fotos web con vista previa en tiempo real y consentimiento de privacidad por diseño: al no requerir subida a servidor, se evita exponer contenido sensible del usuario.
- Recorte automático de productos en catálogos de comercio electrónico: el pipeline `image-segmentation` produce una máscara binaria reutilizable para fondos blancos o transparentes en procesos batch desde el cliente.
- Preprocesado para modelos aguas abajo de reconocimiento o clasificación: la máscara de primer plano se usa para aislar el objeto y reducir ruido de fondo antes de alimentar otro modelo.
- Aplicaciones offline o PWA de tratamiento de imagen: al empaquetar todo el grafo ONNX en el cliente, la herramienta funciona sin red una vez cargados los 1,0 GB del repositorio.
- Herramientas de videoconferencia o avatares en web: la segmentación por frame se puede integrar con el resto de la aplicación web, aunque el coste de mantener los pesos en memoria del navegador es alto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato verificable publicado por el autor es la comparación de equivalencia frente al modelo origen en ONNX Runtime CPU (mayor diferencia absoluta 0,0 con 15 entradas, resultado `pass`), que no es un benchmark de calidad de segmentación.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; el repositorio ocupa 1,0 GB en disco, y el autor indica que el modelo se ha ajustado para caber en los 4 GB de memoria lineal de WebAssembly.
- GPU recomendadas para el backend previsto: cualquier GPU con soporte de WebGPU (`navigator.gpu`), en navegadores compatibles (Chromium reciente y detectoresequivalentes).
- Cabida en GPU consumer: no disponible; no se publican pruebas de latencia ni de consumo de memoria por dispositivo.
- Opciones de despliegue: ONNX Runtime Web sobre WebGPU (objetivo del parcheo), `transformers.js`, y de forma indirecta ONNX Runtime CPU (usado para la verificación del autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `EnochSignus/abr-birefnet-webgpu` | no disponible | imagen, ventana no aplica | benchmark no disponible | MIT | Hugging Face, 29 descargas, 1 like |
| `onnx-community/BiRefNet-ONNX` (origen) | no disponible | imagen | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| `ZhengPeng7/BiRefNet` (original) | no disponible | imagen | no disponible en la informacion proporcionada | MIT (referido por el autor) | Hugging Face / GitHub |

No se dispone de datos de rendimiento ni de número de parámetros de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es una versión parcheada del grafo: la equivalencia numérica solo se verificó en ONNX Runtime CPU, no se reporta validación en WebGPU.
- El límite de 8 storage buffers y 4 GB de memoria WebAssembly condiciona el rendimiento y puede provocar fallos de asignación en navegadores con restricciones adicionales.
- El tamaño del repositorio (1,0 GB) implica una descarga inicial muy elevada para aplicaciones web, incluso si se usan variantes cuantizadas.
- No hay datos sobre sesgos del modelo ni evaluación de calidad de segmentación en el repositorio.
- La licencia MIT viene heredada del modelo original (`Copyright (c) 2024 ZhengPeng`) y debe mantenerse; el autor remite a `LICENSE` y a https://github.com/ZhengPeng7/BiRefNet.
- Dependencia de las capacidades de WebGPU del navegador y del controlador gráfico del usuario; no se documentan fallbacks.
- Modelo solo de segmentación de imagen binaria; no se debe usar como modelo de texto, razonamiento ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EnochSignus/abr-birefnet-webgpu
- Modelo base: https://huggingface.co/onnx-community/BiRefNet-ONNX
- Reposo de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
