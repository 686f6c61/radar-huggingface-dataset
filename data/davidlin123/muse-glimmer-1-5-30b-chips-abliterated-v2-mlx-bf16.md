# davidlin123/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-MLX-BF16

## Resumen

Muse Glimmer 1.5 30B CHiPS Abliterated V2 MLX BF16 es un checkpoint completo en formato MLX BF16 del modelo vision-lenguaje Muse Glimmer 1.5 30B de Meta, publicado por el usuario davidlin123. La pieza de lenguaje procede de la variante "abliterated" CHiPS de Kujirachan, que elimina selectivamente direcciones de rechazo mediante la técnica Causal Head-isolated Projection Steering, mientras que la torre de visión se mantiene sin cambios respecto al checkpoint original de Meta.

El modelo tiene 29.776.626.688 parámetros (aproximadamente 30B) y se distribuye en 12 shards safetensors con un total de 59.553.253.376 bytes (~59,6 GB), lo que corresponde a pesos BF16 sin cuantizar. Su pipeline es image-text-to-text (modelo vision-lenguaje conversacional) y está pensado para su ejecución en Apple Silicon mediante MLX, sin necesidad de adaptadores LoRA.

Es relevante porque ofrece una conversión MLX fiel y verificada tensorialmente (1.436 tensores comprobados sin discrepancias de valor ni de dtype) de un modelo de 30B multimodal abliterated, una combinación poco frecuente en el ecosistema MLX, bajo licencia Apache-2.0. No obstante, el repositorio no incluye información sobre longitud de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (torre de visión Meta + pila de lenguaje); arquitectura interna no disponible |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (sin cuantizar); el modelo base dispone de GGUF en el repo de unsloth, no aplicable a este checkpoint MLX |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (12 shards, 59,6 GB), BF16 |

## Arquitectura y entrenamiento

El checkpoint es una conversión de precisión completa a MLX BF16. Incluye 627 tensores de lenguaje procedentes del GGUF BF16 publicado por la variante CHiPS Abliterated V2 de Kujirachan, y 809 tensores de visión copiados sin modificar del checkpoint BF16 original de Meta, dado que el método CHiPS no altera el stack de visión. Durante la conversión se aplicaron las transformaciones de layout exigidas por MLX: normalización por capa centrada e inversión de la permutación RoPE en Q/K. No hubo truncamiento de LoRA ni recuantización. La validación reporta 1.436 tensores comprobados sin discrepancias de valor ni de dtype frente a las fuentes transformadas, más 71 tensores comparados semánticamente contra los originales de Meta sin discrepancias. El SHA-256 del BF16 de origen es bb75a531971e860d750e41cac14a88822f36944d81829ccedd2b1a16690935fb, y el repo CHiPS tiene una rama main que ya contiene una actualización V3.

La modificación "abliterated" proviene de CHiPS (Causal Head-isolated Projection Steering), una técnica de steering por proyección aislada en cabezas causales que suprime la tendencia al rechazo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla la arquitectura interna de la pila de lenguaje (tipo de atención, uso de MoE, etc.).

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text): el modelo recibe imágenes y prompts de texto.
- Capacidad de visión preservada del checkpoint original de Meta, con los 809 tensores de visión intactos.
- Comportamiento "abliterated": supresión parcial de direcciones de rechazo mediante CHiPS, lo que modifica el comportamiento de seguridad original.
- Ejecución nativa en Apple Silicon vía MLX (motor MLX VLM de oMLX y librería mlx-vlm).
- Tool calling, function calling, agentes, modo thinking, audio y otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local para macOS/Apple Silicon: usando mlx-vlm u oMLX se puede cargar el checkpoint BF16 y mantener diálogos con entrada de imagen, aprovechando la ejecución nativa MLX sin servidores externos.
- Prototipado de aplicaciones de visión-lenguaje en estaciones de trabajo Mac con memoria unificada amplia: el formato MLX BF16 permite cargar el modelo directamente en memoria unificada sin cuantizar, adecuado para experimentos de investigación sobre comprensión de imágenes y texto.
- Investigación sobre alineación y seguridad de modelos: la variante abliterated es útil para estudiar cómo la supresión de direcciones de rechazo afecta al comportamiento del modelo, comparándola con el checkpoint original de Meta.
- Evaluación comparativa de conversiones: dado que el repo documenta una validación tensorial exhaustiva (1.436 tensores sin discrepancias), sirve como referencia para desarrolladores que construyen pipelines de conversión GGUF a MLX y quieren verificar fidelidad numérica.
- Razónamiento sobre documentos con imágenes en entornos de privacidad: al ejecutarse localmente en Apple Silicon, permite procesar capturas, diagramas o formularios sin enviar datos a la nube.
- Integración en pipelines de I+D con oMLX: el repositorio indica que basta colocar la carpeta en el directorio de modelos de oMLX y seleccionarla en el panel, idoneo para prototipos internos de asistentes visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: el checkpoint BF16 ocupa 59,6 GB en disco (59.553.253.376 bytes); se necesita memoria suficiente para cargar todos los pesos BF16 más el overhead de activaciones, por lo que se requiere Apple Silicon con memoria unificada de al menos ~64 GB (idealmente 96 GB o más).
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (Mac Studio/MacBook Pro con 64-128 GB); no se documenta soporte para GPU CUDA en este checkpoint, que es específico de MLX.
- ¿Cabe en GPU consumer? En tarjetas NVIDIA de consumo no está soportado por el formato MLX; en Apple Silicon de gama alta sí es viable. No entra en GPUs con 24 GB ni en configuraciones con 32 GB en BF16.
- Opciones de despliegue: MLX (librería mlx-vlm), oMLX (davidlin2k/omlx, motor MLX VLM in-process). No hay conversiones GGUF en este repo (existen en los repos base de unsloth y Kujirachan).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (Meta original) | ~30B | no disponible | no disponible | Apache-2.0 (según este repo) | Hugging Face (meta-models) |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | ~30B | no disponible | no disponible | Apache-2.0 | Hugging Face, formato GGUF |
| Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF (Kujirachan) | ~30B | no disponible | no disponible | Apache-2.0 | Hugging Face, formato GGUF |
| Este modelo (MLX BF16) | 29.776.626.688 | no disponible | no disponible | Apache-2.0 | Hugging Face, formato MLX safetensors |

La diferencia principal frente a las alternativas es el formato: este repositorio es un checkpoint MLX BF16 completo con validación tensorial frente a la fuente CHiPS; unsloth y Kujirachan distribuyen GGUF, más adecuado para llama.cpp o Ollama en otros entornos.

## Limitaciones y advertencias

- Modelo abliterated: la supresión de direcciones de rechazo reduce las salvaguardas originales del modelo; puede producir contenido dañino, ofensivo o inexacto, como advierte el propio autor.
- Riesgo de alucinación: no se documenta evaluación de factibilidad ni benchmarks que lo acoten; el aviso del autor es explícito respecto a contenido inexacto.
- Longitud de contexto e idiomas: no disponibles en la información proporcionada.
- Licencia Apache-2.0, con un archivo USAGE_POLICY.md adicional; revisar las condiciones de uso en producción antes de desplegar en aplicaciones de cara al usuario.
- Requiere Apple Silicon con al menos ~64 GB de memoria unificada para cargar BF16; inviable en hardware con menos memoria o en GPUs CUDA.
- Depende del ecosistema MLX (mlx-vlm, oMLX); no es un formato portable a vLLM, TGI o llama.cpp sin reconversión.
- El repo CHiPS mantiene el nombre "V2" pero su rama main contiene una actualización V3; este upload usa un SHA-256 concreto del BF16 de origen, que puede divergir de futuras versiones del repo de Kujirachan.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario no verificado.

## Enlaces

- Hugging Face: https://huggingface.co/davidlin123/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-MLX-BF16
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Conversión GGUF de unsloth: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Fuente CHiPS Abliterated V2 GGUF: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Método CHiPS: https://balaena01.github.io/chips-steering/
- Herramienta gguf-neuron-explorer: https://github.com/balaena01/gguf-neuron-explorer
- oMLX: https://github.com/davidlin2k/omlx
