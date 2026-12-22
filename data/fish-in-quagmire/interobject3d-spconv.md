# Fish-in-Quagmire/interobject3d-spconv

## Resumen

`Fish-in-Quagmire/interobject3d-spconv` es una reproducción en Pointcept de la tarea de segmentación interactiva binaria de objetos 3D del proyecto InterObject3D, reimplementada sobre la biblioteca spconv. El modelo recibe características por punto (RGB y normales) junto con canales de clic positivo y negativo, y devuelve logits por punto que indican la probabilidad de pertenecer al objeto objetivo. El autor es Fish-in-Quagmire y el repositorio se publica bajo licencia MIT.

La relevancia principal del trabajo es metodológica: demuestra que el peso oficial de InterObject3D, entrenado sobre recortes centrados en el objeto de 5 × 5 m con vóxeles de 5 cm, sufre una caída drástica al evaluarse en escena completa con vóxeles de 2 cm (mIoU en el primer clic de 0,0473 frente a 0,6465 de esta reproducción). La reproducción entrena directamente en el protocolo de escena completa y alcanza 0,7914 de mIoU medio con 1 a 20 clics sobre ScanNet v2 val, con 4364 objetivos.

El repositorio incluye tres checkpoints en formato Pointcept: el peso de la reproducción (470 MB), el peso oficial convertido de MinkUNet34C a spconv (152 MB) y el backbone de segmentación semántica ScanNet usado como inicialización (314 MB). No es un modelo de lenguaje: no dispone de pipeline de texto ni de parámetros de transformer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpUNet-v1m1 (backbone 3D con convoluciones dispersas spconv); peso oficial convertido: MinkUNet34C |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo 3D sobre nubes de puntos; ventana espacial de escena completa o recorte 5 × 5 m) |
| Tipos de cuantizacion | no disponible (pesos en punto flotante, formato `.pth`) |
| Idiomas soportados | no aplica (modelo de visión 3D, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `.pth` en formato Pointcept (`{"state_dict": ..., "epoch": ...}`) |

## Arquitectura y entrenamiento

El modelo se basa en una U-Net 3D con convoluciones dispersas (SpUNet-v1m1 en la reproducción; MinkUNet34C en el peso oficial convertido). La entrada combina 6 canales de características por punto (RGB y normales) con 2 canales adicionales de clics positivos y negativos. La reproducción añade en la última etapa una característica de 96 dimensiones y una cabeza de máscara lineal que produce un logit de primer plano por punto. El backbone se inicializa desde un peso de segmentación semántica de ScanNet (`semseg-spunet-v1m1-0-base.pth`), con los canales de clic inicializados a cero.

El entrenamiento de la reproducción se realiza en el protocolo de escena completa con vóxeles de 2 cm sobre ScanNet v2, y la evaluación sigue el esquema de interacción por objetivo con hasta 20 clics, midiendo mIoU medio a 1-20 clics, mIoU en el clic 1 y clic 20, y NoC@0,80 (número de clics necesario para alcanzar 0,80 de mIoU). El número de tokens o épocas de entrenamiento, la composición exacta del dataset y si se empleó algún esquema de refuerzo no están disponibles en la información proporcionada. La conversión del peso oficial de MinkUNet34C a spconv se realizó tensor a tensor (374 tensores) sin modificar valores numéricos, y carga con `strict=True`.

## Capacidades

- Segmentación interactiva binaria de objetos 3D a partir de nubes de puntos: devuelve logits por punto para el objeto seleccionado.
- Consumo de clics positivos y negativos como señal de interacción, con soporte para múltiples clics sucesivos (hasta 20 en la evaluación).
- Entrada multimodal a nivel de punto: color RGB y normales de superficie, más los canales de clic.
- Funcionamiento en escena completa, sin necesidad de recortes centrados en el objeto.
- Evaluación con métricas de interacción: mIoU@1, mIoU@20, mIoU_avg@1-20 y NoC@0,80.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Anotación asistida de datasets 3D: el modelo permite a un anotador señalar un objeto con uno o dos clics y obtener una máscara por punto, reduciendo el coste de etiquetado en escenas de interior tipo ScanNet.
- Segmentación de objetos en escaneos de interiores para robótica: un robot móvil puede aislar un objeto concreto (una silla, una mesa) a partir de una indicación puntual sobre la nube de puntos reconstruida.
- Edición y limpieza de mallas o nubes de puntos en herramientas de diseño 3D: selección interactiva de componentes para borrado, aislamiento o exportación.
- Pipelines de visión por computador en realidad aumentada: selección de objetos físicos en el entorno para anclaje de contenido virtual mediante clics sobre la reconstrucción.
- Investigación en segmentación interactiva 3D: banco de pruebas reproducible para comparar estrategias de clics (centroide, corrección de falsos positivos y negativos) sobre el protocolo de escena completa.
- Preetiquetado en producción de datasets de robótica y conducción: generación de máscaras iniciales que luego se refinan manualmente, aprovechando que el modelo funciona en escena completa sin recortes.
- Análisis de inventario en interiores: identificación de objetos individuales en escaneos de habitaciones para conteo o catalogación.

## Benchmarks y rendimiento

Resultados sobre ScanNet v2 val según la model card (tres configuraciones, no estrictamente comparables entre sí):

| Configuracion | Objetivos | Dominio de entrada | mIoU_avg@1-20 | mIoU@1 | mIoU@20 | NoC@0.80 |
|---|---:|---|---:|---:|---:|---:|
| Oficial publicada (Seen sin wall/floor) | 4331 | recorte 5 × 5 m / 5 cm | 0.7723 | 0.4262 | 0.8412 | 7.86 |
| Peso oficial portado | 4364 | escena completa / 2 cm | 0.4110 | 0.0473 | 0.6337 | 17.12 |
| Esta reproduccion | 4364 | escena completa / 2 cm | 0.7914 | 0.6465 | 0.8069 | 6.37 |

La model card advierte de que las filas no son comparables punto por punto: en el protocolo oficial, `mIoU@1` corresponde a predicción con 0 clics más una simulación del primer clic (mIoU en el clic 0 de 0,005), mientras que en la reproducción se emplea un warmup por centroide y corrección de falsos positivos y negativos. La comparación válida es la del mismo peso oficial evaluado en dos dominios de entrada, donde el mIoU en el primer clic cae de 0,4262 a 0,0473 y el número de clics necesarios para 0,80 sube de 7,86 a 17,12.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints ocupan 470 MB (reproducción), 152 MB (oficial convertido) y 314 MB (backbone semántico), por lo que la inferencia en escena completa con vóxeles de 2 cm depende principalmente del tamaño de la nube de puntos y de la memoria de las convoluciones dispersas.
- GPU recomendadas: no disponible; el modelo requiere una GPU con soporte de spconv (CUDA), sin que la información proporcione modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de los pesos (menos de 0,5 GB) sugiere que es viable en GPUs de consumo con suficiente memoria para la nube de puntos, pero no hay datos de VRAM medidos.
- Opciones de despliegue: Pointcept con spconv; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| InterObject3D (oficial, MinkUNet34C) | Segmentacion interactiva 3D | no disponible | recorte 5 × 5 m / 5 cm | mIoU_avg@1-20 0.7723 (protocolo oficial) | segun repositorio oficial | GitHub doraemonkeys/InterObject3D |
| InterObject3D peso convertido a spconv | Segmentacion interactiva 3D | no disponible | escena completa / 2 cm | mIoU_avg@1-20 0.4110 | MIT (repo) | Hugging Face Fish-in-Quagmire/interobject3d-spconv |
| Esta reproduccion (SpUNet-v1m1) | Segmentacion interactiva 3D | no disponible | escena completa / 2 cm | mIoU_avg@1-20 0.7914 | MIT | Hugging Face Fish-in-Quagmire/interobject3d-spconv |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en segmentación binaria interactiva de objetos 3D; no es un modelo de lenguaje ni admite tareas de texto, código o razonamiento.
- La comparación entre los tres resultados de la model card no es homogénea: difieren en dominio de entrada, número de objetivos y definición del primer clic; solo es válida la comparación del mismo peso entre dominios.
- El peso oficial convertido rinde mal en escena completa (mIoU@1 de 0,0473) porque fue entrenado con recortes centrados en el objeto y vóxeles de 5 cm; usarlo fuera de ese dominio produce predicciones sobredimensionadas (el área predicha llega a ser unas 8,7 veces la real).
- El entrenamiento y la evaluación se limitan a ScanNet v2; no hay datos sobre generalización a otros datasets o dominios.
- La licencia del peso oficial convertido depende del repositorio original de InterObject3D; el uso del dataset ScanNet está sujeto a su licencia oficial.
- No se proporcionan datos de sesgos, tasas de error por clase, ni comportamiento en objetos pequeños o nubes de puntos dispersas.
- La información disponible no incluye requisitos de VRAM medidos, latencia ni throughput, lo que dificulta dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Fish-in-Quagmire/interobject3d-spconv
- Repositorio original InterObject3D: https://github.com/doraemonkeys/InterObject3D
- Pointcept: https://github.com/Pointcept/Pointcept
