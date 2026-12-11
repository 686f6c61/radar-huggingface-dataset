# HanzoHuang/YOLOv6-RKNN2

## Resumen

YOLOv6-RKNN2 es una colección de pesos del detector de objetos YOLOv6 convertidos al formato RKNN2 para su ejecución sobre las NPU de los SoC Rockchip RK3576 y RK3588. El repositorio lo publica el usuario HanzoHuang y deriva del Rockchip Model Zoo, que actúa como origen de los grafos y de los scripts de conversión. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: el valor está en la conversión reproducible y verificable a RKNN, no en una nueva arquitectura.

El paquete se organiza por versión de toolkit (2.5.0 y 2.3.2), tarea, variante, chip y precisión, lo que permite seleccionar el binario exacto para cada placa. Cada compilación incluye un recibo de conversión que identifica el modelo ONNX de origen y el compilador empleado, un detalle poco habitual y útil para auditar la cadena de build en producción.

Es relevante para equipos que despliegan visión artificial en dispositivos de borde con aceleración NPU, donde las alternativas en formato ONNX o PyTorch no aprovechan el hardware. El repositorio ocupa 0,7 GB, no registra descargas ni likes en el momento de la consulta y su licencia remite a los términos del artefacto de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv6 (detector de objetos de una etapa), convertido a RKNN2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (el repositorio organiza los binarios por precisión, pero no se detalla el esquema) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | other, con nombre upstream-terms-by-artifact y enlace a LICENSES.md |
| Formato de pesos | RKNN2 (compilado para NPU Rockchip); el ONNX de origen se referencia en los recibos de conversión |

## Arquitectura y entrenamiento

YOLOv6 es un detector de objetos de una sola etapa con backbone y cuello de tipo CNN y una cabeza de predicción densa, orientado a un buen equilibrio entre precisión y latencia. El repositorio no entrena el modelo: parte de los grafos publicados en el Rockchip Model Zoo y los compila con RKNN Toolkit2, en versiones 2.5.0 y 2.3.2, para las NPU de RK3576 y RK3588. La organización por variante, chip y precisión sugiere que existen builds específicos por plataforma, aunque la información disponible no detalla cuántas variantes ni qué precisiones concretas se incluyen.

El aspecto técnico diferencial es la trazabilidad: cada compilación incorpora un recibo de conversión que identifica el ONNX de origen y el compilador utilizado, y las builds de la versión 2.3.2 se probaron en su placa objetivo. No hay información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni sobre técnicas de ajuste posteriores, porque el artefacto es únicamente de despliegue.

## Capacidades

- Detección de objetos en imágenes: salida de cajas delimitadoras y clases sobre las clases del modelo YOLOv6 de origen.
- Ejecución acelerada en NPU Rockchip RK3576 y RK3588 mediante el runtime RKNN.
- Selección de build por versión de toolkit, tarea, variante, chip y precisión.
- Trazabilidad de la conversión mediante recibos que enlazan cada binario con su ONNX y su compilador.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio.
- No se documentan modos especiales como thinking, visión-lenguaje o detección abierta de vocabulario.

## Casos de uso

- Vigilancia perimetral en dispositivos de borde: el binario RKNN se ejecuta sobre la NPU de un RK3588 en cámaras o gateways, detectando intrusiones sin enviar vídeo a la nube y reduciendo el consumo energético frente a una GPU.
- Inspección industrial en línea de producción: integrado en un sistema embebido con RK3576, el detector localiza defectos o piezas en la cinta; la build verificada en placa de la versión 2.3.2 reduce el riesgo de sorpresas al desplegar.
- Análisis de aforo y tráfico: conteo de vehículos o personas en tiempo real sobre streams de vídeo, aprovechando la NPU para procesar varios canales en un único SoC de bajo consumo.
- Robótica móvil y drones: detección de obstáculos o marcadores a bordo, donde el presupuesto de vatios y la latencia determinista de la NPU son críticos.
- Automatización agrícola: recuento de frutos o detección de plagas en equipos de campo alimentados por batería o panel solar.
- Prototipado rápido de productos de visión: al estar organizado por toolkit, variante y chip, un equipo puede validar distintas configuraciones de precisión sobre la misma placa antes de fijar la versión de producción.
- Auditoría de cadena de suministro de modelos: los recibos de conversión permiten verificar qué ONNX y qué compilador generaron cada binario, útil en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU integrada en los SoC Rockchip RK3576 y RK3588; no está pensado para GPU convencional.
- VRAM estimada: no aplica; el modelo consume memoria del sistema o memoria compartida de la NPU según la plataforma.
- GPU recomendadas: no aplica para el binario RKNN. Para el modelo de origen en ONNX se podría usar cualquier GPU compatible con ONNX Runtime, pero no se documentan requisitos.
- Cabe en consumer GPU: no aplica al artefacto publicado; el despliegue previsto es en placa embebida.
- Opciones de despliegue: runtime RKNN de Rockchip con RKNN Toolkit2 (versiones 2.5.0 y 2.3.2 documentadas). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv6-RKNN2 (este) | no disponible | no aplica | RKNN2 | other (upstream-terms-by-artifact) | Hugging Face, 0 descargas |
| YOLOv6 en ONNX (origen, Rockchip Model Zoo) | no disponible | no aplica | ONNX | según el zoo de origen | Referenciado en los recibos de conversión |
| Exportaciones RKNN de Ultralytics | no disponible | no aplica | RKNN | según Ultralytics | Colección enlazada en la model card |

La comparación con alternativas de la misma categoría (otros detectores convertidos a RKNN) no puede cuantificarse porque no hay datos de precisión ni latencia publicados en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Solo funciona en las NPU de RK3576 y RK3588; no es portable a otras plataformas sin reconversión.
- La licencia es "other" y remite a los términos del artefacto de origen; es imprescindible revisar LICENSES.md antes de un uso comercial.
- No se documentan sesgos, tasas de alucinación ni métricas de precisión del detector, por lo que no se puede evaluar su calidad sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción por terceros.
- No se detallan las precisiones incluidas ni el esquema de cuantización, lo que obliga a inspeccionar el árbol de directorios para conocer las variantes reales.
- Las builds de 2.3.2 se probaron en su placa objetivo, pero no se especifica el procedimiento ni los resultados de esa validación.
- Al depender de una versión concreta de RKNN Toolkit2, actualizar el runtime puede requerir recompilar los binarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HanzoHuang/YOLOv6-RKNN2
- Términos de licencia: https://huggingface.co/HanzoHuang/YOLOv6-RKNN2/blob/main/LICENSES.md
- Builds de Toolkit 2.5.0: https://huggingface.co/HanzoHuang/YOLOv6-RKNN2/tree/main/models/v2.5.0
- Builds de Toolkit 2.3.2: https://huggingface.co/HanzoHuang/YOLOv6-RKNN2/tree/main/models/v2.3.2
- Colección de exportaciones RKNN de Ultralytics: https://huggingface.co/collections/HanzoHuang/ultralytics-rknn-exports-6af1d088ba04ccf2dcbf81c2
- Rockchip Model Zoo: no disponible como enlace en la información proporcionada
