# m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4

## Resumen

Apertus v1.5 8B MLX MXFP4 es una conversión cuantizada a 4 bits (MXFP4) del modelo multimodal Apertus v1.5 8B, desarrollado por la Swiss AI Initiative (EPFL, ETH Zurich y CSCS), publicada por el usuario m1rkocasu. Se trata de un modelo de 8,84 mil millones de parámetros que combina un decodificador de lenguaje con torres de visión y audio en precisión float32, empaquetado en el formato MLX para su ejecución local en Apple Silicon mediante mlx-vlm y oMLX.

El modelo resuelve la necesidad de ejecutar un modelo multimodal multilingüe de calidad en hardware de consumo de Apple, reduciendo el tamaño del repositorio a 5,5 GB (5,14 GiB) gracias a la cuantización MXFP4 calibrada del decodificador. Incluye deliberación habilitada por defecto y soporte nativo de tool calling, con una ventana de contexto configurable de hasta 32.768 tokens.

Su relevancia radica en que permite inferencia local de un modelo de la familia Apertus (open source, licencia Apache 2.0) con capacidades de texto, imagen, audio y razonamiento en equipos con chips M-series de Apple, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Apertus (apertus1p5): decodificador de lenguaje + torres de visión y audio |
| Parametros totales | 8.837.630.960 (8,84B), incluyendo decodificador y ambas torres |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens (configurable) |
| Tipos de cuantizacion | MXFP4 (4 bits) con GPTQ; decodificador cuantizado, torres de visión y audio en float32 |
| Idiomas soportados | no disponible (etiquetado como multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La arquitectura apertus1p5 combina un decodificador de lenguaje (reutilizado de mlx-lm) con dos torres de modalidad: visión y audio, ambas mantenidas en float32 durante la conversión. El decodificador ha sido cuantizado a MXFP4 mediante un proceso calibrado con GPTQ. El pipeline es image-text-to-text, aunque el modelo también procesa audio según la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de esta conversión es el registro de la arquitectura apertus1p5 dentro de mlx-vlm mediante un script de instalación (`install.py`) que utiliza un finder `.pth` sin modificar los archivos del paquete, y la habilitación por defecto de la deliberación (modo de razonamiento) con desactivación automática cuando se pasan herramientas.

## Capacidades

- Generación de texto y razonamiento con modo de deliberación (etiquetas think), habilitado por defecto.
- Procesamiento de imagen (image-text-to-text) mediante torre de visión en float32.
- Procesamiento de audio (transcripción y comprensión) mediante torre de audio en float32.
- Soporte de tool calling / function calling nativo.
- Razonamiento multi-paso y uso en agentes.
- Capacidades multilingües (etiquetado como multilingual, sin lista de idiomas disponible).
- API compatible con OpenAI a través de oMLX, con streaming y separación de `reasoning_content` y `content`.
- Deliberación desactivada automáticamente al pasar herramientas, siguiendo la recomendación upstream.

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede analizar imágenes y audio junto con texto en un equipo Apple Silicon, gracias a sus torres de visión y audio y su ventana de 32.768 tokens, sin enviar datos a la nube.
- Transcripción y análisis de audio: la torre de audio permite transcribir clips y responder preguntas sobre ellos, útil para actas de reuniones o accesibilidad en aplicaciones de escritorio.
- Atención al cliente automatizada: gestiona conversaciones multi-turno con contexto largo (hasta 32.768 tokens) y tool calling para consultar sistemas internos mediante la API compatible con OpenAI de oMLX.
- Generación de código asistida: el soporte de tool calling y razonamiento multi-paso permite integrarlo en flujos de desarrollo local con agentes que ejecutan funciones y razonan sobre resultados.
- Análisis de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados en aplicaciones de escritorio.
- Prototipado de agentes con razonamiento: la deliberación habilitada por defecto y la separación de `reasoning_content` facilitan depurar y auditar el razonamiento del modelo en pipelines de agentes.
- Investigación en IA open source: al ser Apache 2.0 y ejecutable localmente, sirve para experimentar con modelos multilingües multimodales sin coste de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 5,14 GiB de pesos (repositorio de 5,5 GB); el prefill de imágenes grandes puede aumentar el uso de memoria y activar los límites de oMLX.
- GPU recomendadas: Apple Silicon (chips M-series), requisito del formato MLX; no aplica a GPU NVIDIA/AMD.
- Cabe en hardware de consumo Apple: sí, en equipos Apple Silicon con memoria unificada suficiente (se recomienda margen adicional sobre 5,14 GiB para contexto y prefill).
- Opciones de despliegue: mlx-vlm (CLI `mlx_vlm.generate`), oMLX (API compatible con OpenAI), con dependencia de mlx-lm; probado con mlx-vlm 0.8.5 y mlx-lm 0.32.2. LM Studio no soporta aún la arquitectura multimodal apertus1p5 (existe una build solo texto de 4,28 GB).
- Latencia y throughput: no disponible.
- Nota: si el prefill de una imagen grande hace que oMLX rechace la petición, hay que elevar `iogpu.wired_limit_mb` o reducir el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus v1.5 8B MLX MXFP4 (este) | 8,84B | hasta 32.768 | texto, imagen, audio | Apache 2.0 | MLX (Apple Silicon) |
| Apertus v1.5 8B (base) | 8,84B | no disponible | texto, imagen, audio | Apache 2.0 | Hugging Face (formato original) |
| Apertus v1.5 8B text MLX MXFP4 | no disponible | no disponible | solo texto | Apache 2.0 | MLX (Apple Silicon), 4,28 GB |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no se han publicado evaluaciones; como modelo de 8B cuantizado a 4 bits, es esperable degradación respecto al modelo base en tareas sensibles a precisión.
- Limitaciones de contexto o idioma: la lista de idiomas no está disponible; el contexto máximo configurado en oMLX es de 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los componentes de visión y audio.
- Caveats de producción: la conversión es independiente del lanzamiento oficial de Apertus; requiere ejecutar `install.py` para registrar la arquitectura en mlx-vlm y reinstalarlo tras actualizar mlx-vlm u oMLX hasta que apertus1p5 llegue upstream; es necesario instalar mlx-lm explícitamente; LM Studio no carga la arquitectura multimodal; la deliberación está activada por defecto en esta build (a diferencia del upstream) y debe desactivarse por petición si se requiere; el prefill de imágenes grandes puede agotar la memoria y provocar rechazo o limitación en oMLX.

## Enlaces

- Hugging Face: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-MLX-mxfp4
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.5-8B
- Build solo texto: https://huggingface.co/m1rkocasu/Apertus-v1.5-8B-text-MLX-mxfp4
- Informe técnico: https://arxiv.org/abs/2610.15542
- Swiss AI Initiative / Apertus: https://apertus-ai.org/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- oMLX: https://github.com/jundot/omlx
