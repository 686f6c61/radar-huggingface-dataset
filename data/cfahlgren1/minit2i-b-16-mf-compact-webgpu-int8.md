# cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8

## Resumen

MiniT2I-B-16-MF-compact-webgpu-int8 es una conversión a ONNX del modelo de generación de imágenes texto-a-imagen MiniT2I, en su variante compacta y con pesos cuantizados a int8, preparada específicamente para ejecutarse en el navegador mediante onnxruntime-web y WebGPU. El autor de esta conversión es cfahlgren1, mientras que el modelo original MiniT2I procede de un trabajo de investigación de Xianbang Wang, Hanhong Zhao, Yiyang Lu, Kangyang Zhou, Linrui Ma y Kaiming He, y la versión compacta fue realizada por lox9973.

El modelo resuelve el problema de ejecutar generación de imágenes de 512 × 512 píxeles completamente en cliente, sin servidor, con un único grafo ONNX que incluye tanto el codificador de texto (T5) como los cuatro pasos del sampler Mean Flow. La relevancia actual radica en que permite inferencia de texto-a-imagen en el navegador con WebGPU a aproximadamente 0,55 segundos por imagen en un Apple M3 Max con Chrome, con un repositorio de solo 0,3 GB gracias a la cuantización int8 de los pesos.

La arquitectura combina un codificador T5 con un transformer de imagen que opera en fp16, con pesos almacenados en int8 y desquantizados a fp16 dentro del grafo. La licencia es MIT, lo que facilita su reutilización comercial y su integración en aplicaciones web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (Mean Flow) con codificador de texto T5 y transformer de imagen |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada de texto (T5, rellenado con 0) |
| Tipos de cuantizacion | int8 para pesos (escala por columna de salida), desquantizacion a fp16 en el grafo; T5 en fp32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (grafo único con datos externos en `minit2i.onnx.data`) |
| Resolucion de salida | 512 × 512 |
| Pasos de muestreo | 4 pasos (Mean Flow) |
| Guidance scale | 12 (intervalo [0.2, 0.8]) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es una conversión a ONNX de MiniT2I-B-16-MF-compact, que emplea un esquema Mean Flow para generar imágenes en cuatro pasos de muestreo. El grafo exportado integra el codificador T5 y el transformer de imagen en una única unidad ejecutable, de modo que la entrada es un tensor de tokens T5 (int64, forma [1, 256]) con su máscara de atención y un tensor de ruido (float32, forma [1, 3, 512, 512], normal estándar multiplicada por 2), y la salida es la imagen final. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

Las innovaciones técnicas destacables de esta conversión incluyen: cuantización int8 de todos los pesos de matmul y de la tabla de embeddings de T5 con una escala por columna de salida, seguida de `DequantizeLinear` y conversión a fp16; precisión mixta con T5 en fp32 (sus estados ocultos alcanzan aproximadamente 286.000, por encima del límite de 65.504 de fp16) y el transformer de imagen en fp16 con RMSNorm a prueba de desbordamiento; tablas precomputadas de ángulos RoPE, embeddings de posición, sesgo de posición de T5 y tokens fijos de timestep y guidance; y ajustes fijos de guidance scale 12, intervalo [0.2, 0.8] y cuatro pasos. La precisión respecto al pipeline PyTorch en fp32 difiere entre 8 y 13 unidades sobre 255 por píxel en Chrome WebGPU, y la cuantización int8 añade 2,9 de media.

## Capacidades

- Generación de imágenes texto-a-imagen a 512 × 512 píxeles a partir de una descripción textual.
- Ejecución completa en el navegador mediante onnxruntime-web con el backend WebGPU.
- Inferencia en un único grafo ONNX que incluye codificador de texto y sampler, sin dependencias de servidor.
- Muestreo en cuatro pasos (Mean Flow), con guidance scale y ventana de guidance fijas.
- Salida determinista para una misma combinación de prompt y semilla (ruido de entrada).
- Capacidad de cuantización int8 con degradación mínima (2,9/255 de media frente a fp16).
- No dispone de tool calling, capacidades de agente, visión de entrada ni modo de razonamiento.

## Casos de uso

- Generación de imágenes en aplicaciones web sin backend: el modelo se carga como grafo ONNX en el navegador del usuario y produce imágenes de 512 × 512 en aproximadamente 0,55 s en hardware con WebGPU, eliminando costes de servidor y problemas de privacidad de datos.
- Prototipado rápido de prompts en herramientas de diseño: al ejecutarse localmente, permite iterar sobre descripciones textuales con latencia baja y sin cuotas de API.
- Demos interactivas y espacios de Hugging Face: el modelo está pensado para el Space `cfahlgren1/imagine`, donde el usuario escribe un prompt y ve la imagen generada en tiempo real.
- Generación de miniaturas y assets en editores web: con 0,3 GB de descarga y salida de 512 × 512, es adecuado para generar ilustraciones o fondos dentro de una aplicación de edición en el navegador.
- Aplicaciones educativas y de investigación sobre difusión: al ser un grafo único con pesos int8 y Mean Flow de cuatro pasos, sirve para estudiar el funcionamiento de modelos de difusión compactos en el cliente.
- Integración en extensiones de navegador o PWA: el modelo puede empaquetarse o descargarse bajo demanda para ofrecer generación de imágenes offline una vez cacheado.
- Evaluación comparativa de cuantización int8 en WebGPU: el repositorio incluye comparativas fp16 frente a int8 con los mismos prompts y semillas, útil para medir el impacto de la cuantización en pipelines de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Tiempo por imagen (Chrome, Apple M3 Max, WebGPU) | ~0,55 s |
| Diferencia de precision vs. PyTorch fp32 (Chrome WebGPU) | 8-13 / 255 por pixel |
| Diferencia adicional por cuantizacion int8 | 2,9 / 255 de media |
| Tamano del repositorio | 0,3 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,3 GB en disco y los pesos se almacenan en int8, por lo que la huella en memoria es reducida en comparación con modelos de difusión de mayor tamaño.
- GPU recomendadas: el modelo está diseñado para WebGPU, por lo que requiere un navegador compatible (Chrome) y una GPU con soporte WebGPU; el dato de rendimiento publicado corresponde a un Apple M3 Max.
- Cabe en GPU de consumo: sí, siempre que el navegador y la GPU soporten WebGPU; no se especifican modelos concretos de GPU de consumo.
- Opciones de despliegue: onnxruntime-web con execution provider `webgpu`; también puede ejecutarse con ONNX Runtime en otros entornos, aunque la conversión está optimizada para el navegador.
- Latencia y throughput estimados: aproximadamente 0,55 s por imagen en Chrome sobre Apple M3 Max con WebGPU; no se han publicado datos de throughput para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniT2I-B-16-MF-compact-webgpu-int8 (este) | no disponible | 256 tokens T5 | 512 × 512 | MIT | ONNX para WebGPU, 0,3 GB |
| lox9973/MiniT2I-B-16-MF-compact | no disponible | 256 tokens T5 | 512 × 512 | MIT (según modelo base) | Modelo compacto original |
| MiniT2I (original) | no disponible | no disponible | no disponible | MIT | Paper y proyecto MiniT2I |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La resolución de salida está fija en 512 × 512 y no se indica soporte para otras resoluciones.
- Los ajustes de muestreo están fijados en el grafo: guidance scale 12, intervalo [0.2, 0.8] y cuatro pasos, sin posibilidad de modificarlos sin reexportar el modelo.
- La entrada de texto está limitada a 256 tokens T5 rellenados con 0; prompts más largos se truncarán.
- La cuantización int8 introduce un error medio de 2,9 sobre 255 por píxel frente a fp16, y la diferencia total frente a PyTorch fp32 es de 8-13 sobre 255.
- El modelo requiere un navegador y una GPU con soporte WebGPU; no funcionará en entornos sin WebGPU.
- No se dispone de información sobre sesgos del modelo, idiomas soportados ni riesgos de alucinación visual.
- La licencia MIT permite uso comercial, pero debe conservarse el aviso de licencia original en `LICENSE-MiniT2I.txt`.
- No se han publicado benchmarks estandarizados (FID, CLIP score, etc.) que permitan evaluar la calidad objetiva frente a otros modelos texto-a-imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8
- Modelo compacto base: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Paper de MiniT2I: https://peppaking8.github.io/minit2i/
- Demo en el navegador (Space): https://huggingface.co/spaces/cfahlgren1/imagine
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
