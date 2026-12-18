# irhamtri/ddcolor-onnx

## Resumen

DDColor ONNX es una exportación a formato ONNX de los modelos DDColor (Kang y otros, ICCV 2023), una familia de redes neuronales dedicadas a la colorización automática de imágenes en escala de grises. El repositorio, publicado por el usuario irhamtri, empaqueta dos variantes del modelo original de piddnad (DDColor-T y DDColor-L) en grafos ONNX optimizados para su ejecución en navegador mediante onnxruntime-web con aceleración WebGPU.

La relevancia de esta ficha radica en que permite desplegar colorización de imágenes de alta calidad completamente en el cliente (navegador), sin necesidad de servidores GPU. El modelo recibe una imagen de 512×512 píxeles en formato RGB gris (canal de luminosidad CIE Lab con a=b=0) y devuelve los canales de cromaticidad a y b predichos, que deben reescalarse y fusionarse con la luminosidad a resolución completa.

Los pesos se almacenan en float16 con una selección de operaciones críticas mantenidas en float32 para evitar artefactos de color en WebGPU, lo que supone una innovación práctica respecto a la exportación ingenua a float16. El repositorio ocupa 0,6 GB e incluye el script de exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para colorización de imágenes (DDColor, ICCV 2023); detalles internos no disponibles en la información proporcionada |
| Parametros totales | No disponible (el tamaño de los ficheros ONNX es de 123 MB para DDColor-T y 470 MB para DDColor-L) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada fija de 512×512 píxeles) |
| Tipos de cuantizacion | Pesos en float16 con operaciones críticas en float32 (grafo mixto); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (float16 mixto con float32 selectivo) |

## Arquitectura y entrenamiento

DDColor es una arquitectura de colorización de imágenes presentada en ICCV 2023 por Kang y colaboradores. El repositorio exporta dos variantes: DDColor-T (tiny, 123 MB) y DDColor-L (large, 470 MB), ambas con entrada de 512×512 píxeles. La entrada es una imagen RGB en escala de grises construida a partir del canal de luminosidad CIE Lab con a=b=0, convertida de vuelta a sRGB. La salida son los canales a y b predichos en espacio Lab (iluminante D65) con forma 1×2×512×512.

Los modelos originales fueron entrenados sobre ImageNet según la model card. La exportación a ONNX se realizó con el script `export.py` incluido en el repositorio. La innovación técnica principal es el uso de un grafo mixto: los pesos se almacenan en float16, pero las operaciones ReduceMean, Pow, Sqrt, LayerNormalization, Softmax, Erf, Div y Sub se mantienen en float32. Según la model card, un grafo completamente float16 produce errores de color de entre 14 y 27 niveles de gris respecto a PyTorch en onnxruntime-web 1.22 y 1.31, mientras que el grafo mixto se mantiene dentro de un nivel de gris. Además, los nodos Split se reescribieron como nodos Slice para mejorar la compatibilidad.

## Capacidades

- Colorización automática de imágenes en escala de grises a color, con predicción de los canales de cromaticidad a y b en espacio CIE Lab.
- Procesamiento de imágenes de 512×512 píxeles como entrada fija.
- Ejecución en navegador mediante onnxruntime-web con aceleración WebGPU.
- Dos niveles de calidad/rendimiento: variante tiny (123 MB) y variante large (470 MB).
- Salida en canales Lab separados, lo que permite fusionar la cromaticidad predicha con la luminosidad a resolución completa para obtener la imagen final.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo exclusivamente de imagen).

## Casos de uso

- Colorización de fotografías históricas en aplicaciones web: el modelo puede ejecutarse íntegramente en el navegador del usuario mediante WebGPU, sin enviar imágenes a servidores externos, lo que preserva la privacidad y elimina costes de infraestructura GPU.
- Restauración de archivos fotográficos en blanco y negro: la variante large (470 MB) ofrece mayor fidelidad de color para digitalizaciones de alta calidad, mientras que la tiny (123 MB) es adecuada para procesamiento masivo rápido.
- Integración en editores de imagen basados en navegador: al recibir la luminosidad original y devolver los canales a y b, el modelo permite fusionar la cromaticidad predicha con la luminosidad a resolución completa, manteniendo el detalle original de la imagen.
- Aplicaciones de demostración educativa sobre colorización con IA: el repositorio incluye el script de exportación y grafos optimizados, lo que facilita reproducir el pipeline y estudiar las diferencias entre grafos float16 puros y mixtos.
- Procesamiento por lotes en el cliente para aplicaciones de escaneo de documentos o álbumes familiares: al no requerir backend, puede integrarse en aplicaciones de escritorio o PWA con WebGPU.
- Prototipado de funcionalidades de colorización en productos web (por ejemplo, el proyecto Xenkio AI Photo Colorizer mencionado en la model card): sirve como referencia de integración con onnxruntime-web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una métrica de fidelidad de la exportación: el grafo mixto float16/float32 se mantiene dentro de un nivel de gris de error medio respecto a PyTorch, frente a los 14-27 niveles de gris de error de un grafo completamente float16 en onnxruntime-web 1.22 y 1.31.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los ficheros, la variante tiny (123 MB) y la large (470 MB) son compatibles con GPUs de consumo, aunque el modelo está diseñado para ejecutarse en navegador con WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para ejecución en navegador; no se documentan GPU de servidor específicas.
- Cabe en GPU de consumo: sí, ambas variantes por su reducido tamaño de pesos.
- Opciones de despliegue: onnxruntime-web con WebGPU (objetivo principal); también es posible usar onnxruntime en Python u otros entornos compatibles con ONNX, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DDColor ONNX (este repo) | 123 MB (tiny) / 470 MB (large) | 512×512 píxeles | Apache-2.0 | Hugging Face, ONNX para WebGPU |
| DDColor original (piddnad/DDColor-models) | Pesos PyTorch (.pth), tamano no disponible | 512×512 píxeles | Apache-2.0 | Hugging Face, PyTorch |
| Alternativas de colorización (p. ej. DeOldify, Zhang et al.) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

La comparativa con otras familias de colorización no puede completarse con rigor porque la información proporcionada no incluye datos de modelos alternativos. La diferencia principal respecto al DDColor original es el formato (ONNX mixto float16/float32 frente a PyTorch) y el objetivo de despliegue (navegador con WebGPU frente a servidor con PyTorch).

## Limitaciones y advertencias

- La entrada está fijada a 512×512 píxeles; las imágenes de mayor resolución deben redimensionarse y la cromaticidad predicha debe reescalarse antes de fusionarla con la luminosidad a resolución completa.
- La colorización es intrínsecamente ambigua: el modelo predice colores plausibles, no necesariamente los reales de la escena original, por lo que puede producir resultados incorrectos en objetos cuyo color no puede inferirse de la luminosidad.
- El grafo completamente float16 produce errores de color significativos en WebGPU (14-27 niveles de gris); es imprescindible usar el grafo mixto incluido en este repositorio.
- Los modelos fueron entrenados sobre ImageNet, lo que puede introducir sesgos en la distribución de colores y escenas representadas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del código y pesos originales de DDColor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se documentan idiomas ni capacidades de texto; el modelo es exclusivamente de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/irhamtri/ddcolor-onnx
- Repositorio original DDColor (GitHub): https://github.com/piddnad/DDColor
- Pesos originales DDColor: https://huggingface.co/piddnad/DDColor-models
- Modelo base tiny: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Modelo base large: https://huggingface.co/piddnad/ddcolor_modelscope
