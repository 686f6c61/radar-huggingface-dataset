# goodmai/Qwen3.8-27B-4bit

## Resumen

Qwen3.8-27B-4bit es una cuantizacion a 4 bits en formato MLX del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario goodmai y derivada de la conversion original de mlx-community. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con arquitectura transformer y 27.356.728.560 parametros totales, y esta orientado a tareas image-text-to-text (vision y lenguaje) con soporte conversacional.

El paquete resuelve el problema de ejecutar un modelo multimodal de ~27B parametros en hardware Apple Silicon, donde el ecosistema MLX permite aprovechar la memoria unificada de los chips M-series. Al estar cuantizado a 4 bits, el repositorio ocupa 16,1 GB, lo que lo hace viable en equipos con 24-32 GB de RAM unificada, algo impensable con los pesos en bf16.

Es relevante ahora porque combina tres factores poco frecuentes en un solo artefacto: licencia Apache 2.0 (uso comercial sin restricciones adicionales), pipeline multimodal y un runtime nativo para macOS sin dependencia de Python en produccion (a traves de la herramienta Basalt del propio autor). No obstante, la model card es practicamente un stub: no documenta composicion del dataset, contexto, idiomas ni resultados de benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (unica variante publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx, mlx-vlm 0.6.8) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, de la familia Qwen3.5, con arquitectura transformer densa de aproximadamente 27,36 mil millones de parametros y capacidad multimodal de entrada (imagenes y texto). La model card disponible no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron fases de RLHF, DPO o similares; toda esa informacion debe consultarse en la model card del modelo original de Qwen, que no forma parte de los datos proporcionados.

La innovacion tecnica de este artefacto concreto no esta en el modelo sino en el pipeline de conversion y despliegue: la cuantizacion a 4 bits realizada con mlx-vlm 0.6.8 preserva los pesos en safetensors compatibles con MLX, y el autor distribuye ademas Basalt v0.11.0, un runtime en Swift 6.4 para macOS 27+ que permite servir el modelo via REST sin Python (`basalt serve --model goodmai/Qwen3.8-27B-4bit --rest`). No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Capacidad de razonamiento y codigo heredada del modelo base Qwen3.8-27B (no verificada con benchmarks en este repo).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no documentadas; los idiomas figuran como no disponibles.
- Modo thinking (etiquetas think): no documentado en este artefacto.
- Ejecucion nativa en Apple Silicon mediante MLX y el runtime Basalt (macOS, Swift, sin Python).

## Casos de uso

- Asistente visual local en macOS: un desarrollador puede lanzar `basalt serve` y consultar imagenes (capturas, diagramas, fotos) desde una app Swift sin enviar datos a la nube, gracias a la cuantizacion 4-bit que cabe en memoria unificada de 24-32 GB.
- Prototipado rapido de producto multimodal: equipos que desarrollan en Mac pueden iterar sobre prompts y flujos image-text-to-text con `mlx_vlm.generate` antes de decidir el despliegue en servidor.
- Procesamiento por lotes de documentos escaneados en local: descripcion y extraccion de informacion de imagenes de documentos en un portatil Apple Silicon, sin coste de API.
- Evaluacion comparativa de cuantizaciones: investigadores que miden la degradacion de calidad entre bf16 y 4-bit en tareas de vision-lenguaje usando el mismo modelo base.
- Integracion en pipelines de CI para macOS: validar regresiones de calidad de un asistente visual en runners Apple Silicon con un modelo de 16,1 GB de pesos.
- Demostraciones y docencia: desplegar un asistente multimodal en un aula o taller con hardware consumer, dado que la licencia Apache 2.0 permite redistribucion sin friccion legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, ni comparaciones con el modelo base en bf16 para medir la perdida por cuantizacion a 4 bits.

## Requisitos de hardware

- VRAM/RAM estimada: ~16,1 GB solo para pesos; con overhead de contexto y cache KV, prever 20-24 GB de memoria unificada para uso comodo.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada; MLX no esta pensado para GPU NVIDIA.
- Cabe en consumer: si, en Mac con 24 GB o mas de memoria unificada; en equipos de 16 GB el margen es muy ajustado y probablemente insuficiente para contextos largos.
- Despliegue: mlx-vlm 0.6.8 (Python) o Basalt v0.11.0 (Swift, macOS 27+, servidor REST).
- GPU NVIDIA (A100, H100, RTX 4090): no soportado de forma nativa por este artefacto MLX; requeriria conversion a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| goodmai/Qwen3.8-27B-4bit | ~27,36 B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Objeto de esta ficha; runtime Apple Silicon |
| mlx-community/Qwen3.8-27B-4bit | ~27,36 B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Conversion upstream de la que deriva este repo |
| Qwen/Qwen3.8-27B (base) | ~27,36 B | no disponible | safetensors (bf16) | Apache 2.0 | Modelo original; requiere ~55 GB en bf16 |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card es un stub: no documenta dataset, contexto, idiomas ni evaluaciones; la trazabilidad tecnica es minima.
- La cuantizacion a 4 bits introduce degradacion de calidad respecto al modelo base en bf16, especialmente en tareas de razonamiento y vision fina; no se han publicado mediciones de esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en tareas visuales con imagenes de baja calidad o fuera de distribucion.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento aceptable en castellano sin evaluacion previa.
- Soporte de tool calling y agentes no confirmado; no asumir su disponibilidad en produccion.
- Dependencia de hardware Apple Silicon: MLX no es portable a CUDA, lo que limita el despliegue en infraestructura cloud convencional.
- Requiere macOS 27+ y Swift 6.4 si se usa el runtime Basalt; versiones anteriores necesitaran la ruta Python con mlx-vlm.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el integrador.
- Repositorio con solo 105 descargas y 0 likes: ecosistema de validacion practicamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-4bit
- Conversion upstream: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime Basalt (release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Demo de lanzamiento (Hugging Face Spaces): https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-4bit&role=chat
- Libreria mlx-vlm: no disponible como enlace directo en la informacion proporcionada
