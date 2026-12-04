# moinen/toonout-onnx

## Resumen

ToonOut ONNX es una exportacion del modelo ToonOut, un segmentador de imagenes especializado en eliminar el fondo de ilustraciones de anime y comic. El modelo original, desarrollado por joelseytre, se basa en BiRefNet con un backbone Swin-L (Swin Transformer Large) afinado especificamente para arte 2D estilizado, un dominio donde los segmentadores genericos entrenados con fotografias rinden peor. Esta version, publicada por el usuario moinen, no modifica los pesos: solo cambia el formato y divide el grafo en segmentos para poder ejecutarlo en el navegador con onnxruntime-web sobre WebGPU.

La relevancia de esta ficha no esta en un avance arquitectonico nuevo, sino en el empaquetado: el repositorio incluye un grafo de segmentos (`toonout.segments.json`), un fichero de pesos compartidos (`toonout.weights.bin`) y 151 segmentos ONNX (`toonout.s00.onnx` a `toonout.s150.onnx`). Esta fragmentacion permite cargar y ejecutar el modelo por partes en entornos con memoria limitada, como una pestana de navegador, sin necesidad de un servidor con GPU dedicada. El pipeline declarado en Hugging Face es `image-segmentation` y el tamano total del repositorio es de aproximadamente 0,5 GB.

Se trata, por tanto, de una pieza de infraestructura para aplicaciones web de edicion de imagen, mas que de un modelo de proposito general. No hay informacion publicada sobre idiomas, contexto o capacidades generativas porque no las tiene: es un modelo puramente discriminativo de segmentacion binaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet con backbone Swin-L (Swin Transformer Large), exportado a ONNX |
| Parametros totales | no disponible (el modelo base BiRefNet Swin-L ronda los 220 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en formato binario compartido; no se documenta cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX segmentado (`toonout.s00.onnx` a `toonout.s150.onnx`) mas `toonout.weights.bin` y grafo `toonout.segments.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es BiRefNet, un diseno de segmentacion de imagen de alta resolucion que combina un encoder Swin Transformer Large con un decodificador multi-escala y modulos de refinamiento de bordes. BiRefNet esta pensado para producir mascaras de alta calidad en objetos con contornos complejos, lo que encaja con el trazo fino y las lineas de tinta del arte anime y comic. Sobre esa base, ToonOut aplica un fine-tuning especifico sobre un dataset de arte 2D bajo licencia CC BY 4.0, cuyas fuentes se detallan en la model card del modelo original.

La contribucion de este repositorio es exclusivamente de formato: se exporta el modelo a ONNX y se parte el grafo en 151 segmentos con pesos compartidos, de modo que onnxruntime-web pueda cargarlos de forma incremental en WebGPU. No se documentan en la informacion proporcionada el numero de tokens, la composicion exacta del dataset de fine-tuning, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de segmentacion). Tampoco se especifican innovaciones de decodificacion ni tecnicas de atencion alternativa.

## Capacidades

- Segmentacion binaria de imagen para separar sujeto y fondo en ilustraciones de anime, manga y comic.
- Generacion de mascaras de alta resolucion con refinamiento de bordes, adecuada para recorte fino de lineas y contornos.
- Eliminacion de fondo en personajes y objetos estilizados 2D.
- Ejecucion en navegador mediante onnxruntime-web sobre WebGPU, gracias a la division del grafo en segmentos.
- Carga por partes para entornos con memoria limitada (segmentos de grafo mas pesos compartidos).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni modo thinking: es un modelo puramente visual y discriminativo.

## Casos de uso

- Editor de imagen en el navegador: una aplicacion web puede cargar los segmentos ONNX de forma progresiva y ejecutar la segmentacion en WebGPU sin enviar la imagen a un servidor, lo que preserva la privacidad del usuario y elimina costes de backend.
- Herramienta de recorte para artistas digitales: el modelo separa el personaje del fondo en ilustraciones de anime con trazos finos, un caso donde los segmentadores fotograficos genericos fallan en los contornos.
- Generacion de stickers y avatares: a partir de una ilustracion, se obtiene una mascara alfa que permite exportar el sujeto recortado como PNG transparente para su uso en mensajeria o redes.
- Preparacion de datasets de arte: automatizar la separacion de sujeto y fondo en grandes colecciones de ilustraciones para tareas de entrenamiento o catalogacion, ejecutando el modelo por lotes.
- Extension de navegador para edicion rapida: integrar el modelo segmentado en una extension que elimine el fondo de una imagen pegada o descargada, con inferencia local en WebGPU.
- Prototipado de pipelines de segmentacion sin GPU dedicada: usar los segmentos ONNX para validar la calidad de BiRefNet afinado en anime antes de desplegar la version completa en un servidor con vLLM u otro runtime.
- Aplicacion de movil o escritorio con recursos limitados: cargar solo los segmentos necesarios y compartir los pesos, reduciendo el pico de memoria frente a la carga del grafo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,5 GB, por lo que el pico de memoria en ejecucion sera superior al tamano de los pesos y dependera de la resolucion de entrada.
- GPU recomendadas: no disponible. Al estar orientado a WebGPU, el objetivo es ejecutarse en GPUs integradas o dedicadas accesibles desde el navegador.
- Compatibilidad con GPU de consumo: el diseno por segmentos sugiere que el modelo puede caber en GPUs de consumo y en GPUs integradas con soporte WebGPU, aunque no se documentan requisitos minimos.
- Opciones de despliegue: onnxruntime-web sobre WebGPU (objetivo principal); tambien es plausible su uso con otros runtimes compatibles con ONNX, aunque no se documenta en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ToonOut ONNX (este) | BiRefNet Swin-L, ONNX segmentado | no disponible | no aplica | sin benchmarks publicados en la informacion disponible | MIT | Hugging Face, 0 descargas |
| ToonOut (original) | BiRefNet Swin-L | no disponible | no aplica | sin benchmarks publicados en la informacion disponible | MIT | Hugging Face |
| BiRefNet | BiRefNet con backbone Swin-L | no disponible | no aplica | sin datos en la informacion proporcionada | MIT | GitHub y Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Dominio restringido: el fine-tuning esta orientado a anime y comic; el rendimiento en fotografias reales o en otros estilos artisticos no esta documentado y podria degradarse.
- Sin benchmarks publicados: no hay metricas de IoU, precision de mascara ni comparativas cuantitativas en la informacion disponible, lo que dificulta evaluar su calidad frente a alternativas.
- Sesgos: al entrenarse sobre un dataset de arte 2D con licencia CC BY 4.0, puede heredar sesgos de estilo, composicion o representacion de personajes presentes en esas fuentes.
- Riesgo de mascaras incorrectas en casos limite: ilustraciones con fondos complejos, transparencias, pelo detallado o lineas muy finas pueden producir recortes imperfectos; no se documenta comportamiento en estos escenarios.
- Dependencia de WebGPU: la ejecucion en navegador requiere un navegador y una GPU con soporte WebGPU, lo que excluye entornos antiguos o sin aceleracion.
- Fragmentacion del grafo: el uso de 151 segmentos anade complejidad de integracion y puede introducir sobrecarga de carga; no se documenta el rendimiento de esta estrategia.
- Licencia MIT: permite uso comercial y modificacion, pero se debe mantener la atribucion a ToonOut (joelseytre) y a BiRefNet (ZhengPeng7), y respetar la licencia CC BY 4.0 del dataset de fine-tuning.
- Sin soporte de texto ni idiomas: no es adecuado para tareas de generacion, razonamiento o conversacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moinen/toonout-onnx
- Modelo base ToonOut: https://huggingface.co/joelseytre/toonout
- Codigo de BiRefNet: https://github.com/ZhengPeng7/BiRefNet
