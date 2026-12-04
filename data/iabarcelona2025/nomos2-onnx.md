# iabarcelona2025/nomos2-onnx

## Resumen

Nomos2-onnx es la conversión a formato ONNX del modelo 4xNomos2_hq_atd, un modelo de superresolución de imágenes con factor de escala 4x desarrollado originalmente por Philip Hofmann (helaman) y publicado bajo el identificador Phips/4xNomos2_hq_atd. Esta variante concreta ha sido convertida de PyTorch a ONNX (fp32, opset 17) por bigger.pics sin modificar los pesos, con el objetivo de permitir inferencia directamente en el navegador mediante ONNX Runtime Web.

El modelo resuelve la tarea de reescalado de imágenes por un factor de 4, es decir, aumenta la resolución de una imagen de entrada multiplicando sus dimensiones por cuatro en cada eje. La conversión a ONNX con precisión fp32 y opset 17 lo hace adecuado para entornos web y aplicaciones donde no se dispone de una GPU dedicada o se prefiere ejecutar la inferencia en el cliente.

La relevancia de esta ficha radica en que se trata de un artefacto de despliegue (una conversión de formato) más que de un modelo de lenguaje o multimodal de propósito general. El repositorio ocupa 0,1 GB y no cuenta con descargas ni interacciones registradas en el momento de la consulta. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de superresolución de imágenes, conversión ONNX de 4xNomos2_hq_atd) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32 (única variante publicada en este repo) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 17, fp32) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo original 4xNomos2_hq_atd en la información proporcionada. Por el identificador y la tarea declarada (superresolución 4x), se trata de una red de superresolución de imágenes, pero no se especifica si emplea una arquitectura basada en transformers, CNN o híbrida.

Tampoco se detallan los datos de entrenamiento (número de imágenes, composición del dataset, técnicas de aumento de datos) ni si se aplicaron procesos de ajuste fino o preferencias. La única información técnica concreta es que la conversión se realizó de PyTorch a ONNX en precisión fp32 con opset 17, sin modificar los pesos originales, y que está pensada para inferencia en navegador con ONNX Runtime Web.

## Capacidades

- Superresolución de imágenes con factor de escala 4x: aumenta la resolución de una imagen de entrada multiplicando por cuatro sus dimensiones en cada eje.
- Inferencia en navegador: al estar en formato ONNX fp32 con opset 17, puede ejecutarse con ONNX Runtime Web en el cliente.
- Procesamiento de imágenes de alta calidad: el sufijo "hq" del modelo original sugiere un enfoque orientado a calidad, aunque no se detallan métricas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, ya que no es un modelo de lenguaje.
- No se documentan capacidades de visión más allá del reescalado (no hay detección, segmentación ni captioning).

## Casos de uso

- Mejora de imágenes en aplicaciones web: el modelo puede integrarse en una aplicación web que reciba una imagen del usuario y devuelva una versión con el cuádruple de resolución, ejecutando la inferencia en el navegador gracias al formato ONNX.
- Restauración de fotografías antiguas o de baja resolución: útil para aumentar el tamaño de imágenes históricas o escaneadas antes de imprimirlas o archivarlas.
- Preparación de imágenes para impresión: al multiplicar por cuatro las dimensiones, permite obtener archivos con mayor resolución para impresión sin depender de servidores externos.
- Procesamiento por lotes en el cliente: en aplicaciones de escritorio o web que necesiten reescalar muchas imágenes sin enviar datos a la nube, la versión ONNX puede ejecutarse localmente.
- Integración en pipelines de edición fotográfica: como paso previo o posterior a otras operaciones de edición, para aumentar la resolución de recortes o detalles.
- Demostraciones y prototipos de superresolución en el navegador: al ser una conversión ONNX ligera (repo de 0,1 GB), sirve para probar flujos de inferencia web con ONNX Runtime Web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser fp32 y un modelo de superresolución, el consumo depende del tamaño de la imagen de entrada y de la arquitectura interna, que no se detalla.
- GPU recomendadas: no disponible; al estar orientado a ONNX Runtime Web, puede ejecutarse en CPU del navegador o con aceleración WebGPU si el entorno lo soporta.
- ¿Cabe en GPU de consumo? No disponible; el repositorio ocupa 0,1 GB, lo que sugiere un modelo relativamente pequeño, pero no se confirma.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (escritorio/servidor), potencialmente otras herramientas compatibles con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos de superresolución comparables en la información recibida.

## Limitaciones y advertencias

- La información sobre arquitectura, entrenamiento y rendimiento es muy limitada; no se puede evaluar la calidad de la superresolución sin benchmarks publicados.
- Al ser una conversión de formato, hereda las limitaciones del modelo original 4xNomos2_hq_atd, que no se detallan en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial y modificaciones siempre que se atribuya la autoría; es necesario citar al autor original y la conversión.
- El modelo está pensado para inferencia en navegador; el rendimiento en ese entorno puede variar según el dispositivo y el soporte de WebGPU/WebAssembly.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- No hay información sobre el tamaño máximo de imagen de entrada ni sobre posibles artefactos en la salida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iabarcelona2025/nomos2-onnx
- Modelo original: https://huggingface.co/Phips/4xNomos2_hq_atd
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
