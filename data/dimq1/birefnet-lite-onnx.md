# DimQ1/birefnet-lite-onnx

## Resumen

BiRefNet lite ONNX es una exportación optimizada del modelo BiRefNet_lite de ZhengPeng7, centrada en la eliminación de fondos y la generación de máscaras binarias de sujeto sobre imágenes. La variante publicada por DimQ1 sustituye las convoluciones deformables desplegadas del export convencional por nodos `DeformConv` nativos de ONNX, lo que reduce el uso de memoria en CPU de 6-9 GB a aproximadamente 1,4 GB y mejora la velocidad en unas 2,5 veces. El repositorio ocupa 0,2 GB y el archivo `model.onnx` mide 98.665.616 bytes.

El modelo trabaja con entradas de 1024x1024 píxeles RGB en formato float32 con normalización ImageNet y devuelve logits también float32 de 1x1x1024x1024, donde los valores positivos corresponden al sujeto. Requiere ONNX opset 19 con kernel de CPU para `DeformConv` y se ha validado con ONNX Runtime 1.32.

Es relevante para desarrolladores que necesitan segmentación de sujeto local en aplicaciones de escritorio o entornos sin GPU: la combinación de un archivo ONNX autocontenido, una huella SHA-256 publicada y etiquetas versionadas permite integraciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet lite (red de segmentación binaria de sujeto basada en convoluciones deformables) exportada a ONNX |
| Parametros totales | no disponible (pesos almacenados en float16; archivo ONNX de 98.665.616 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 1x3x1024x1024 píxeles |
| Tipos de cuantizacion | pesos en float16 con cómputo en float32; no se listan otras cuantizaciones |
| Idiomas soportados | no aplica (modelo de visión; no se declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, opset 19) |

## Arquitectura y entrenamiento

El modelo base es BiRefNet_lite, referenciado en el paper arXiv:2401.03407, una red de segmentación de sujeto con convoluciones deformables. Esta publicación no reentrena el modelo: parte del export ONNX de `ZhengPeng7/BiRefNet_lite` y aplica dos transformaciones mediante scripts.

La primera, `slim_birefnet.py`, pliega cada una de las 20 capas deformables desplegadas en un único nodo `DeformConv` y mantiene el cálculo en float32 con pesos almacenados en float16. La segunda, `fold_onnx.py`, desde la versión v1.1.0, reduce el particionado en parches a una única transposición y precomputa las operaciones independientes de la imagen: el grafo pasa de 14.623 a 2.151 nodos y el tiempo de apertura baja de 1,4 s a 0,6 s. Sobre una foto de prueba, 8 de 1.048.576 píxeles de máscara cambiaron de lado respecto al export original.

No se dispone de datos sobre número de tokens, composición del dataset de entrenamiento ni fases de ajuste (RLHF/DPO) en la información disponible, al tratarse de un modelo de visión y de una exportación derivada.

## Capacidades

- Segmentación binaria de sujeto frente a fondo en imágenes RGB.
- Generación de máscaras de resolución 1024x1024 a partir de logits float32 (valores positivos = sujeto).
- Ejecución en CPU con requisitos de memoria reducidos (~1,4 GB frente a 6-9 GB del export convencional).
- Compatibilidad con ONNX Runtime y, en la versión v1.1.0, con el plugin ONNX Runtime WebGPU 0.6.0 (el nodo `DeformConv` permanece en CPU).
- No se declaran capacidades de generación de texto, tool calling, agentes, razonamiento multimodal ni multilingüismo.

## Casos de uso

- Eliminación de fondos en aplicaciones de escritorio: el autor indica que una app descarga este archivo para recortar fondos complejos en el equipo del usuario; el requisito de ~1,4 GB de memoria en CPU encaja con portátiles sin GPU dedicada.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en CPU y con un grafo de 2.151 nodos, es adecuado para pipelines de clasificación o archivado de imágenes con presupuesto de memoria limitado.
- Preprocesado para comercio electrónico: generar máscaras de producto para composición sobre fondos neutros antes de subir catálogos.
- Edición fotográfica local en navegador: la compatibilidad con ONNX Runtime WebGPU permite ejecutar la inferencia en cliente, manteniendo la imagen del usuario en su dispositivo.
- Herramientas de privacidad y anonimización: separar sujetos para aplicar desenfoque selectivo o retirar elementos de fondo antes de compartir capturas.
- Integración en CI para pruebas visuales: verificar regresiones de segmentación comparando máscaras frente a una referencia, aprovechando que cada versión está etiquetada y con SHA-256 publicada para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta métricas de eficiencia: reducción de memoria de 6-9 GB a ~1,4 GB en CPU, aceleración de ~2,5x, reducción del grafo de 14.623 a 2.151 nodos, apertura de 0,6 s frente a 1,4 s y una diferencia de 8 píxeles de máscara sobre 1.048.576 en una foto de prueba.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,4 GB de memoria en CPU según el autor; no se detalla requisito de VRAM en GPU.
- GPU recomendadas: no disponibles; la versión v1.1.0 puede ejecutarse con el plugin ONNX Runtime WebGPU 0.6.0, pero `DeformConv` se mantiene en CPU.
- Cabe en hardware consumer: sí, en CPU con ~1,4 GB de memoria; el rendimiento exacto en GPU consumer no está documentado.
- Opciones de despliegue: ONNX Runtime (validado con 1.32), ONNX Runtime WebGPU 0.6.0; requiere opset 19 con kernel de CPU para `DeformConv`.
- Latencia y throughput: no disponibles; solo se indica que el export original es ~2,5 veces más lento y que la apertura del modelo baja de 1,4 s a 0,6 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet lite ONNX (DimQ1) | no disponible | 1x3x1024x1024 | ~1,4 GB RAM en CPU, ~2,5x más rápido que el export convencional | MIT | Hugging Face, tags v1.0.0 y v1.1.0 |
| BiRefNet_lite (ZhengPeng7) | no disponible | 1x3x1024x1024 | export ONNX convencional con 6-9 GB de memoria en CPU | MIT (según el repo derivado) | Hugging Face |
| BiRefNet (versión completa, ZhengPeng7) | no disponible | no disponible | no disponible | MIT | Hugging Face |

No se dispone de comparativas cuantitativas adicionales en la información proporcionada.

## Limitaciones y advertencias

- No es una versión oficial del proyecto upstream; es una copia modificada de un export existente, según se indica en `NOTICE.md`. Para producción conviene validar el comportamiento frente al modelo original.
- Requiere ONNX opset 19 con kernel de CPU para `DeformConv`; entornos o versiones de ONNX Runtime sin soporte para ese operador no podrán ejecutarlo.
- La entrada es fija a 1024x1024 RGB con normalización ImageNet; no se documentan opciones de resolución variable.
- En WebGPU, `DeformConv` se ejecuta en CPU, por lo que la aceleración gráfica es parcial.
- No se publican benchmarks de calidad (IoU, Dice) ni evaluación de sesgos o alucinaciones de máscara; la única referencia de fidelidad es la diferencia de 8 píxeles en una foto de prueba.
- La licencia MIT permite uso comercial, pero se solicita citar el paper de BiRefNet (arXiv:2401.03407).
- Se recomienda fijar una etiqueta de versión o un hash de commit y verificar el SHA-256 de `model.onnx` (`1ed11f1430777a2d1b48c908ed9c64cc5d9b1ead3ce85690208af8aa1187ac54`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DimQ1/birefnet-lite-onnx
- Archivo fijado a versión: https://huggingface.co/DimQ1/birefnet-lite-onnx/resolve/v1.1.0/model.onnx
- Modelo base: https://huggingface.co/ZhengPeng7/BiRefNet_lite
- Paper: https://arxiv.org/abs/2401.03407
