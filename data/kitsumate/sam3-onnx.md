# KitsuMate/sam3-onnx

## Resumen

SAM 3 ONNX es una exportación a formato ONNX del modelo de segmentación `facebook/sam3` de Meta, publicada por el usuario KitsuMate para el proyecto Novelka. El modelo resuelve tareas de segmentación de imágenes guiada por prompts (texto o puntos), y esta versión concreta se centra en ofrecer grafos ONNX optimizados y cuantizados listos para ejecutarse en CPU, GPU (CUDA/WebGPU) o dispositivos móviles sin necesidad de PyTorch.

El repositorio empaqueta tres variantes (int8, fp16 y q4) con entradas de imagen de 1008x1008 y prompts de texto de 32 tokens, con tamaños que van de los ~596 MB de la variante q4 a los ~1,7 GB de la fp16. La relevancia de esta ficha radica en que permite desplegar SAM 3 en entornos de producción ligeros (navegador, móvil, CPU de escritorio) manteniendo una fidelidad de segmentación muy alta respecto al modelo FP32 original (IoU de 0,996 a 0,9999 según la variante).

No se dispone de información sobre la arquitectura interna detallada ni del proceso de entrenamiento en la documentación proporcionada; esta ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: facebook/sam3, segmentación) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens de prompt de texto; entrada de imagen 1008x1008 |
| Tipos de cuantizacion | INT8 dinámico (visión y decoder), Q4 block-wise (block_size=32), FP16 |
| Idiomas soportados | No disponible |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | ONNX (grafos vision_encoder, text_encoder y decoder) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base `facebook/sam3` ni los datos de entrenamiento utilizados por Meta. Lo que sí se detalla es la estructura de la exportación ONNX: cada variante se compone de tres grafos independientes (vision_encoder, text_encoder y decoder) con entradas y salidas en float32, entradas de imagen de 1008x1008 y prompts de texto de 32 tokens.

Las innovaciones técnicas documentadas son propias de la cuantización y exportación: la variante int8 aplica cuantización dinámica INT8 al vision encoder y al decoder, y Q4 con block_size=32 al text encoder; la variante fp16 se trazó en CUDA con nodos `Range` en FP32 compatibles con opset 18; y la variante q4 aplica cuantización de 4 bits block-wise sobre operaciones `MatMul` y `Gather` en los tres grafos. Según la model card, la fidelidad medida frente al modelo FP32 es de 0,996 IoU (int8 y q4) y 0,9999 IoU (fp16).

## Capacidades

- Segmentación de imágenes guiada por prompts de texto (hasta 32 tokens) y por puntos, heredada de SAM 3.
- Ejecución en CPU, GPU (CUDA/WebGPU) y dispositivos móviles según la variante elegida.
- Tres niveles de compromiso tamaño/fidelidad: q4 (~596 MB), int8 (~773 MB) y fp16 (~1,7 GB).
- Inferencia sin dependencia de PyTorch, mediante grafos ONNX con entradas y salidas en float32.
- Integración con el proyecto Novelka mediante el layout unificado `onnx/`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multilingüismo.

## Casos de uso

- Segmentación interactiva en navegador: la variante fp16 con WebGPU permite seleccionar objetos en una imagen desde una aplicación web sin backend, manteniendo 0,9999 IoU respecto a FP32.
- Edición de imágenes en escritorio: la variante int8 procesa aproximadamente 5 s por imagen en CPU de escritorio, adecuada para herramientas de recorte o borrado de objetos sin GPU dedicada.
- Aplicaciones móviles de segmentación: la variante q4 (~596 MB) está pensada para dispositivos compactos donde el espacio de almacenamiento y la memoria son limitados.
- Automatización de flujos de anotación: integración en pipelines de etiquetado de datasets donde se segmentan objetos a partir de prompts de texto de hasta 32 tokens.
- Procesamiento por lotes en servidores sin GPU: la variante int8 permite ejecutar segmentación en infraestructura CPU, con un coste de ~5 s/imagen.
- Prototipado en el ecosistema Novelka: el layout `onnx/` unificado facilita cargar cualquiera de las tres variantes en el mismo runtime sin cambios de código.
- Análisis de imágenes en entornos con requisitos de privacidad: al ejecutarse localmente en el dispositivo, evita enviar imágenes a servicios externos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son las métricas de fidelidad frente a FP32 y el tiempo de inferencia en CPU:

| Variante | Tamano | Fidelidad vs FP32 (IoU) | Objetivo | Notas |
|---|---|---|---|---|
| int8 | ~773 MB | 0,996 | CPU | ~5 s/imagen en CPU de escritorio |
| fp16 | ~1.702 MB | 0,9999 | GPU (WebGPU/CUDA) | Trazado en CUDA, opset 18 |
| q4 | ~596 MB | 0,996 | Movil / compacto | Cuantizacion 4 bits block_size=32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de segmentación y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM/RAM estimada: ~596 MB para q4, ~773 MB para int8 y ~1,7 GB para fp16 (tamaño de los pesos; el pico de memoria en inferencia será algo superior).
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU para la variante fp16; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la documentación.
- Compatibilidad con GPU de consumo: la variante fp16 (~1,7 GB) cabe en GPUs de consumo con WebGPU o CUDA; las variantes int8 y q4 están orientadas a CPU y móvil respectivamente.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) con backend CPU, CUDA o WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: ~5 s/imagen en CPU de escritorio para la variante int8; no se publican cifras de latencia para GPU ni para las variantes fp16 y q4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAM 3 ONNX (este) | No disponible | Imagen 1008x1008, prompt 32 tokens | 0,996-0,9999 IoU vs FP32; ~5 s/imagen en CPU (int8) | SAM License | Hugging Face (KitsuMate/sam3-onnx) |
| facebook/sam3 (original) | No disponible | No disponible | Referencia FP32 | SAM License | Hugging Face (facebook/sam3) |
| Otras exportaciones ONNX de SAM | No disponible | No disponible | No disponible | No disponible | No disponible |

La única alternativa directamente comparable documentada es el modelo base `facebook/sam3` en formato original (PyTorch), del que esta exportación deriva. No se dispone de información sobre otras exportaciones ONNX de SAM 3 ni sobre modelos de segmentación comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base ni del proceso de exportación.
- Riesgo de alucinación en segmentación: no evaluado en la documentación; las métricas de IoU publicadas solo miden fidelidad frente a FP32, no precisión absoluta sobre imágenes reales.
- Limitación de prompt: los prompts de texto están limitados a 32 tokens, lo que restringe descripciones complejas.
- Restricciones de licencia: el modelo se distribuye bajo la SAM License de Meta; es necesario revisar el texto completo en `LICENSE` antes de cualquier uso comercial, ya que la licencia se etiqueta como `other`.
- Caveat de producción: las variantes int8 y q4 pierden ~0,004 IoU frente a FP32, lo que puede ser relevante en tareas de segmentación de precisión fina.
- No se documentan idiomas soportados para los prompts de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KitsuMate/sam3-onnx
- Modelo base: https://huggingface.co/facebook/sam3
- Proyecto Novelka: https://github.com/KitsuMate/Novelka
