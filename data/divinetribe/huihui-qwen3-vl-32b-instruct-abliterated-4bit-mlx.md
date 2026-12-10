# divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx

## Resumen

Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx es una cuantizacion en 4 bits con formato MLX del modelo multimodal Qwen3-VL-32B-Instruct, previamente sometido a un proceso de "abliteration" por parte de huihui-ai. Lo publica divinetribe (Matt Macosko) con el objetivo de permitir inferencia vision-lenguaje completamente local en Apple Silicon, sin dependencia de la nube ni de claves de API. El modelo acepta texto e imagenes como entrada y genera texto, con una ventana de contexto de 262.144 tokens (256 K nativos).

La relevancia actual reside en dos factores: por un lado, Qwen3-VL es una de las familias abiertas de vision-lenguaje mas capaces en su rango de tamano; por otro, esta es la primera cuantizacion en formato MLX de una variante abliterated de Qwen3-VL, lo que cubre un nicho (investigacion de seguridad, moderacion de contenido, OCR de documentos sensibles) que las builds no abliterated de mlx-community y lmstudio-community no atienden.

El resultado es un artefacto de aproximadamente 17-19,6 GB en disco que cabe en un Mac con 32 GB de memoria unificada y funciona con soltura en equipos de 64 GB o mas. La licencia es Apache 2.0, heredada del modelo base original de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer denso multimodal, image-text-to-text) |
| Parametros totales | 33.357.390.064 (~33,4 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (256 K nativos) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (formato MLX) |
| Idiomas soportados | en (segun model card; el modelo base Qwen3-VL soporta mas idiomas, no detallados aqui) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (repo de 19,6 GB, ~17 GB en disco) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint BF16 `huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated`, que a su vez deriva de Qwen3-VL-32B-Instruct de Alibaba. La arquitectura es un transformer denso multimodal de 32 B parametros que procesa imagenes y texto conjuntamente. Qwen3-VL sustituyo el esquema T-RoPE del predecesor por marcas de tiempo textuales explicitas, lo que facilita el razonamiento sobre video mediante ingestion fotograma a fotograma.

El proceso de abliteration aplica proyeccion de la direccion de rechazo siguiendo el metodo de Arditi et al. (2024), suprimiendo la tendencia del modelo a rechazar consultas benignas pero potencialmente sensibles. No se trata de una mejora de capacidades, sino de una modificacion del comportamiento de rechazo. La cuantizacion a 4 bits se realizo con `mlx-vlm` 0.4.4. No se dispone de informacion detallada sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Comprension de imagen unica, multiples imagenes y video (mediante ingestion por fotogramas con marcas de tiempo textuales).
- OCR y extraccion de texto de documentos e imagenes.
- Razonamiento visual: comparacion de diagramas, resumen de capturas de pantalla multiples.
- Respuesta conversacional multi-turno con contexto largo (262 K tokens).
- Capacidad de ejecutarse como servidor local compatible con la API de OpenAI (`/v1/chat/completions`) mediante `mlx_vlm.server`.
- Comportamiento abliterated: no rechaza consultas benignas pero sensibles.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- **Atencion al cliente con vision**: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario junto con texto y responder en conversaciones multi-turno, gracias a la ventana de 262 K tokens que permite mantener historial extenso con imagenes adjuntas.
- **OCR de documentos confidenciales**: al ejecutarse en local sin telemetria, es adecuado para digitalizar y extraer texto de contratos, historiales medicos o declaraciones judiciales selladas que no pueden enviarse a APIs de vision en la nube.
- **Revision de documentos para cumplimiento normativo**: flujos que requieren analizar NDAs o documentacion legal sensible sin salida a Internet, usando el endpoint local compatible con OpenAI.
- **Investigacion de seguridad y pruebas de moderacion**: la naturaleza abliterated permite evaluar respuestas del modelo ante entradas limite sin que el andamiaje de seguridad del modelo original introduzca ruido en los resultados.
- **Analisis de video local**: ingestion fotograma a fotograma con marcas de tiempo textuales para resumir o describir contenido audiovisual en un Mac, sin subir el video a servicios externos.
- **Comparacion de diagramas tecnicos**: razonamiento multi-imagen para contrastar esquemas de arquitectura, diagramas de flujo o figuras de articulos cientificos directamente en el portatil del investigador.
- **Asistente de codigo local con contexto visual**: integrado en el stack `claude-code-local`, permite consultar capturas de errores, interfaces o documentacion visual junto con el codigo en un flujo de desarrollo completamente on-device.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM / memoria unificada estimada**: ~17-19,6 GB en disco; se recomienda un Mac con 32 GB de memoria unificada como minimo y 64 GB o mas para funcionamiento fluido.
- **GPU recomendadas**: exclusivamente Apple Silicon (M-series). El formato MLX no es compatible con GPUs NVIDIA o AMD.
- **Consumer GPU**: si, en Macs con chip Apple Silicon de 32 GB o superior (M1 Pro/Max, M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max).
- **Opciones de despliegue**: `mlx-vlm` (Python), CLI `python -m mlx_vlm.generate`, servidor local compatible con OpenAI `python -m mlx_vlm.server`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Formato | Licencia | Abliterated |
|---|---|---|---|---|---|---|
| Este modelo (divinetribe, 4-bit MLX) | ~33,4 B | 262 K | texto + imagen | MLX safetensors | Apache 2.0 | Si |
| Qwen3-VL-32B-Instruct (MLX, mlx-community / lmstudio-community) | ~32 B | 256 K | texto + imagen | MLX safetensors (3-8 bit) | Apache 2.0 | No |
| huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated (BF16) | ~32 B | 256 K | texto + imagen | safetensors BF16 | Apache 2.0 | Si |
| gemma-4-31b-it-abliterated-4bit-mlx (divinetribe) | ~31 B | no disponible | solo texto | MLX safetensors | no disponible | Si |

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados en la informacion proporcionada; el proceso de abliteration puede alterar el comportamiento ante consultas sensibles de forma no calibrada.
- **Riesgo de alucinacion**: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad para esta cuantizacion.
- **Idioma**: la model card declara unicamente `en`; el rendimiento en castellano u otros idiomas no esta verificado para esta build.
- **Licencia**: Apache 2.0 permite uso comercial, pero el usuario queda sujeto a la licencia del modelo base Qwen3-VL. La abliteration no otorga derechos adicionales.
- **Plataforma**: solo funciona en Apple Silicon; no es desplegable en infraestructura NVIDIA, AMD ni en la mayoria de servidores cloud convencionales.
- **Cuantizacion 4-bit**: puede degradar la precision en tareas de razonamiento visual fino u OCR de documentos complejos en comparacion con el checkpoint BF16.
- **Uso responsable**: la ausencia de rechazos implica que el operador debe implementar sus propias salvaguardas si el modelo se expone a usuarios finales.
- **Madurez**: publicado en 2026-05-22 con 1.390 descargas y 0 likes en el momento de la consulta; ecosistema de soporte limitado fuera de `mlx-vlm`.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/divinetribe/Huihui-Qwen3-VL-32B-Instruct-abliterated-4bit-mlx)
- [Modelo base abliterated (huihui-ai)](https://huggingface.co/huihui-ai/Huihui-Qwen3-VL-32B-Instruct-abliterated)
- [Familia Qwen en Hugging Face](https://huggingface.co/Qwen)
- [Perfil del autor en Hugging Face](https://huggingface.co/divinetribe)
- [Repositorio claude-code-local en GitHub](https://github.com/nicedreamzapp/claude-code-local)
- [Perfil de GitHub del autor](https://github.com/nicedreamzapp)
- [Paper de referencia sobre abliteration (Arditi et al., 2024)](https://arxiv.org/abs/2406.11717)
- [AirGap AI](https://nicedreamzwholesale.com/airgap/)
