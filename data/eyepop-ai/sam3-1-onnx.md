# eyepop-ai/sam3.1-onnx

## Resumen

SAM 3.1 ONNX es la exportación a formato ONNX del detector de imágenes SAM 3.1 de Meta, publicada por eyepop-ai. No se trata de un modelo nuevo ni de un reentrenamiento: los pesos son los originales de Meta (`sam3.1_multiplex.pt`), redondeados a float16 y convertidos con `torch.onnx.export` (opset 19) para que puedan ejecutarse en runtimes de inferencia como ONNX Runtime o TensorRT. El objetivo es ofrecer una vía de despliegue portable del modelo de segmentación y detección de vocabulario abierto de Meta, sin dependencia de PyTorch en producción.

La exportación se descompone en cuatro grafos independientes: un codificador de imagen, un codificador de lenguaje, un decodificador de detección y un decodificador de segmentación. Esta separación permite cachear el codificador de imagen y ejecutar múltiples consultas de texto sobre la misma imagen, lo que encaja con flujos de detección guiada por prompts. Es relevante para desarrolladores que necesitan integrar SAM 3.1 en pipelines de visión por computador con aceleración por hardware sin reescribir la lógica del modelo.

El repositorio ocupa 4,0 GB e incluye el tokenizador CLIP BPE necesario para el codificador de lenguaje. La licencia es la SAM License de Meta, no una licencia permisiva tipo Apache o MIT, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de imagen + codificador de lenguaje CLIP BPE + decodificadores de detección y segmentación), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1008x1008; prompts de texto de 32 tokens) |
| Tipos de cuantizacion | Pesos en float16 con Cast a float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | SAM License (license_name: sam-license) |
| Formato de pesos | ONNX (opset 19); tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SAM 3.1 de Meta: un codificador de imagen que produce tres niveles de features FPN (`backbone_fpn_0..2`), un codificador de lenguaje basado en CLIP BPE que transforma hasta Q prompts de 32 tokens en features de 256 dimensiones, y dos decodificadores que comparten la lógica de atención. El decodificador de detección devuelve puntuaciones, cajas en coordenadas normalizadas (x1, y1, x2, y2 en 0..1) e índice de prompt; el de segmentación añade máscaras uint8 de 288x288 sobre el fotograma completo. La puntuación de cada detección se calcula como `sigmoid(logit) * sigmoid(presence logit)`, igual que en el `Sam3Processor` de Meta.

No hubo reentrenamiento ni ajuste fino: los pesos son los de Meta redondeados a float16. La exportación aplica varias transformaciones que cambian la forma de escribir las operaciones, no su resultado, y cada una se verificó contra el código original: el `addmm_act` bf16 fusionado se ejecuta como `activation(linear(x))` en fp32; RoPE se calcula en aritmética real; el prompt geométrico vacío codifica solo su token CLS; la atención del decodificador se ejecuta en bloques de 648 consultas para acotar memoria; y el codificador de imagen usa una posición absoluta precalculada para la entrada fija de 1008x1008. Las detecciones coinciden con la referencia PyTorch con IoU de caja >= 0,998 y delta de puntuación <= 0,0004 en CUDA.

## Capacidades

- Detección de objetos de vocabulario abierto guiada por prompts de texto.
- Segmentación de instancias con máscaras de 288x288 sobre el fotograma completo.
- Procesamiento de hasta 8 prompts de texto en una sola ejecución (límite configurado por EyePop).
- Codificador de imagen cacheable, reutilizable para múltiples consultas sobre la misma imagen.
- Entrada de imagen de tamaño fijo 1008x1008 en RGB, escalada para rellenar el lienzo.
- Tokenización CLIP BPE incluida en el repositorio.
- Ejecución portable en ONNX Runtime y TensorRT, con cómputo en float32 en todos los proveedores de ejecución.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes; es un modelo exclusivamente de visión.

## Casos de uso

- Detección de objetos por descripción textual en catálogos de imágenes: el codificador de imagen se ejecuta una vez y se lanzan varias consultas de texto sobre las features cacheadas, lo que reduce el coste por etiqueta en flujos de etiquetado masivo.
- Segmentación para edición y recorte automatizado: el decodificador de segmentación devuelve máscaras sobre el fotograma completo, útiles para pipelines de eliminación de fondo o recorte preciso de producto.
- Moderación de contenido visual: detección de elementos concretos descritos por prompt en imágenes subidas por usuarios, con cajas y puntuaciones listas para umbralizar.
- Analítica de vídeo o imagen industrial: integración en `eyepop-pipeline` para inspección de piezas o detección de defectos descritos mediante texto, sin reentrenar el modelo.
- Despliegue en entornos con TensorRT: los grafos están ajustados para que TensorRT 10.16 calcule correctamente en fp16, lo que permite aceleración en GPU en producción.
- Automatización de anotación para datasets: generación de propuestas de cajas y máscaras que luego revisa un humano, aprovechando la coincidencia con la referencia PyTorch (IoU >= 0,998).
- Sistemas de búsqueda visual: indexar regiones de imagen a partir de descripciones en lenguaje natural combinando el codificador de lenguaje con el de imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la fidelidad de la exportación frente a la referencia PyTorch: IoU de caja >= 0,998 y delta de puntuación <= 0,0004 en CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 4,0 GB y los pesos se almacenan en float16 pero se computan en float32, por lo que el consumo en memoria supera el tamaño del repo.
- GPU recomendadas: no disponibles en la información proporcionada; la model card menciona validación en CUDA y compatibilidad con TensorRT 10.16.
- GPU de consumo: no confirmado; el tamaño de 4,0 GB y el cómputo en float32 sugieren que puede requerir más VRAM que una GPU de gama media, pero no hay datos para afirmarlo.
- Despliegue: ONNX Runtime (versión 1.27 mencionada) y TensorRT 10.16; también se integra en `eyepop-pipeline`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| eyepop-ai/sam3.1-onnx | no disponible | imagen 1008x1008, prompts de 32 tokens | SAM License | ONNX | Hugging Face, 0 descargas |
| facebook/sam3.1 | no disponible | no disponible | SAM License | PyTorch (pesos originales) | Referencia original de Meta |
| SAM 2 (Meta) | no disponible | no disponible | Apache 2.0 (versiones previas) | PyTorch | Disponible en Meta AI |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia SAM License no es permisiva; el uso comercial está sujeto a los términos del archivo `LICENSE` incluido en el repositorio, que reproduce la licencia original de Meta.
- Al ser una exportación sin reentrenamiento, hereda todos los sesgos y limitaciones del SAM 3.1 original, que no se detallan en la model card.
- Riesgo de alucinación de detecciones: las puntuaciones se basan en sigmoid de logits y presencia, por lo que conviene aplicar umbrales calibrados por caso de uso.
- El tamaño de entrada está fijado a 1008x1008; imágenes de otras proporciones deben escalarse para rellenar el lienzo, lo que puede afectar a objetos pequeños o muy alargados.
- Los prompts de texto están limitados a 32 tokens y a un máximo de 8 consultas por ejecución según la configuración de EyePop.
- El cómputo se realiza en float32 aunque los pesos se almacenen en float16, lo que incrementa los requisitos de memoria frente a una inferencia fp16 pura.
- No hay información sobre idiomas soportados en los prompts de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- [Hugging Face: eyepop-ai/sam3.1-onnx](https://huggingface.co/eyepop-ai/sam3.1-onnx)
- [Repositorio original de SAM 3 / SAM 3.1 de Meta](https://github.com/facebookresearch/sam3)
- [eyepop-pipeline (script de exportación `export_sam3.py`)](https://github.com/eyepop-ai/eyepop-pipeline)
- [Modelo base: facebook/sam3.1](https://huggingface.co/facebook/sam3.1)
