# facebook/VGGT-1B-Commercial

## Resumen

VGGT-1B-Commercial es un modelo de vision por computador desarrollado por Meta (publicado bajo el identificador `facebook`) que resuelve la tarea de reconstruccion 3D a partir de imagenes (image-to-3D). Concretamente, VGGT (Visual Geometry Grounded Transformer) estima geometria 3D —profundidad, nubes de puntos, camaras y mapas de correspondencia— directamente a partir de una o varias imagenes de entrada, sin necesidad de un pipeline multi-etapa clasico de Structure-from-Motion.

El modelo tiene aproximadamente 1.256 millones de parametros (1B) y se distribuye en formato safetensors con un peso de repositorio de 10,1 GB. Esta variante "Commercial" se publica bajo la licencia `vggt-aup-license` (VGGT Acceptable Use Policy) y requiere acceso restringido (gated) en Hugging Face, lo que implica aceptar condiciones de uso antes de la descarga.

Es relevante ahora porque propone un enfoque de transformer unificado para percepcion 3D que sustituye componentes heuristicos por un modelo aprendido extremo a extremo, con aplicaciones directas en reconstruccion 3D, realidad aumentada, robotica y generacion de contenido 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (VGGT, Visual Geometry Grounded Transformer) |
| Parametros totales | 1.256.537.516 (~1,26 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma del Hub; el modelo es de vision, no de texto) |
| Licencia | vggt-aup-license (VGGT Acceptable Use Policy) |
| Formato de pesos | safetensors |
| Pipeline | image-to-3d |
| Tamano del repositorio | 10,1 GB |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

VGGT es un transformer de vision disenado para predecir geometria 3D de forma directa a partir de imagenes. El modelo procesa una o varias vistas y produce, en una sola pasada, representaciones geometricas como mapas de profundidad, poses de camara, nubes de puntos y correspondencias entre pixeles. El articulo asociado es arXiv:2503.11651.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de alineamiento como RLHF o DPO, ya que se trata de un modelo de vision y no de lenguaje. Tampoco se especifican innovaciones de decodificacion o atencion lineal. Cualquier detalle adicional sobre el entrenamiento debe consultarse en el paper referenciado.

## Capacidades

- Reconstruccion 3D a partir de imagenes (image-to-3D): estimacion de geometria 3D desde una o varias vistas.
- Prediccion de mapas de profundidad y poses de camara.
- Generacion de nubes de puntos y mapas de correspondencia entre imagenes.
- Procesamiento de multiples vistas de forma conjunta en un unico modelo.
- Inferencia extremo a extremo sin pipeline heuristico de Structure-from-Motion.
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento textual.
- Capacidades multilingues: no aplica (modelo de vision; etiqueta de idioma "en" en el Hub).

## Casos de uso

- Reconstruccion 3D de escenas: a partir de un conjunto de fotos de un objeto o entorno, el modelo estima profundidad y poses para generar una representacion 3D utilizable en visores o motores de render.
- Realidad aumentada y mixta: integracion de objetos virtuales en escenas reales requiere estimar la geometria y la pose de la camara; VGGT proporciona estas estimaciones directamente desde imagenes.
- Robotica y navegacion: percepcion 3D para planificacion de movimiento y manipulacion, usando la reconstruccion de profundidad y nubes de puntos como entrada para el sistema de control.
- Digitalizacion de patrimonio y objetos: captura de modelos 3D de objetos fisicos a partir de fotografias, con un pipeline simplificado respecto a SfM clasico.
- Generacion de contenido 3D para videojuegos y efectos visuales: creacion de activos 3D iniciales a partir de referencias fotograficas, que luego se refinan en herramientas de modelado.
- Vision por computador en investigacion: uso como backbone o modulo de percepcion geometrica en experimentos de reconstruccion multi-vista y correspondencia.
- E-commerce y catalogos: generacion de vistas 3D o modelos de producto a partir de fotografias para visualizacion interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~1,26 B de parametros en precision completa (fp32) se situaria en torno a 5 GB solo de pesos, y en fp16/bf16 alrededor de 2,5 GB, mas memoria para activaciones y las imagenes de entrada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer de gama alta (por ejemplo, RTX 3090/4090 con 24 GB) y en GPUs de datacenter (A100, H100) para lotes mayores.
- Cabe en GPU consumer: previsiblemente si, en GPUs con suficiente VRAM (el dato exacto no esta disponible).
- Opciones de despliegue: no disponible en la informacion proporcionada (el modelo se distribuye en safetensors para PyTorch; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento o licencia de alternativas). No disponible.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated en Hugging Face y requiere aceptar las condiciones de la licencia `vggt-aup-license` antes de la descarga.
- Licencia con politica de uso aceptable: el uso comercial esta sujeto a la VGGT Acceptable Use Policy; es necesario revisar sus restricciones antes de desplegar en produccion.
- Modelo de vision, no de lenguaje: no debe esperarse generacion de texto, codigo ni razonamiento textual.
- Riesgo de alucinacion geometrica: como modelo aprendido, puede producir reconstrucciones 3D plausibles pero incorrectas en escenas ambiguas, con oclusiones severas o texturas repetitivas; conviene validar la salida en aplicaciones criticas.
- Idioma: la etiqueta del Hub indica "en"; no hay informacion sobre robustez frente a otro tipo de entradas o dominios.
- No se dispone de informacion sobre sesgos, limites de contexto ni caveats adicionales de produccion en la documentacion proporcionada.
- El tamano del repositorio (10,1 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/facebook/VGGT-1B-Commercial
- Paper (arXiv): https://arxiv.org/abs/2503.11651
