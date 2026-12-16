# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe. Se trata de un modelo de 14 mil millones de parametros basado en la arquitectura Qwen3 con el post-entrenamiento de la familia Hermes 4 de NousResearch, al que se le ha aplicado una tecnica de "abliteration" (proyeccion de la direccion de rechazo) para eliminar los rechazos preventivos ante peticiones benignas pero controvertidas. La cuantizacion 4-bit en MLX reduce el peso en disco a unos 8,3 GB, lo que permite ejecutarlo en Macs con 16 GB de memoria unificada.

El modelo hereda el tokenizador, la plantilla de chat y la ventana de contexto de 40.960 tokens de Hermes 4 14B, y esta optimizado para inferencia local en Apple Silicon mediante mlx-lm. Es relevante para desarrolladores que quieren ejecutar un modelo de instrucciones con soporte de tool calling y salida estructurada sin depender de la nube, sin claves de API y sin telemetria, en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 con post-entrenamiento Hermes 4 |
| Parametros totales | 14 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (dos shards: 5,35 GB + 2,95 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de Babsie/Hermes-4-14B-BF16-abliterated, que a su vez deriva de Hermes 4 14B de NousResearch construido sobre Qwen3. La arquitectura es un transformer denso de 14B parametros con el tokenizador y la plantilla de chat de Qwen3, pero con el post-entrenamiento de Hermes 4 orientado a uso de herramientas, salida estructurada y seguimiento de instrucciones. La abliteracion aplica proyeccion de la direccion de rechazo (Arditi et al., 2024) sobre los pesos BF16, suprimiendo la tendencia del modelo a rechazar peticiones benignas pero controvertidas sin eliminar capacidades generales. La conversion a 4-bit MLX se realizo con mlx-lm 0.31.2.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seguimiento de instrucciones y salida estructurada (heredado del post-entrenamiento Hermes 4).
- Soporte de tool calling y function calling.
- Razonamiento multi-paso y uso en flujos de agentes.
- Ejecucion local en Apple Silicon mediante MLX, con servidor compatible con la API de OpenAI.
- Comportamiento sin rechazos preventivos ante peticiones benignas pero controvertidas (efecto de la abliteration).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede servir como backend de herramientas tipo Claude Code mediante el servidor MLX compatible con la API de Anthropic, ejecutandose integramente en el dispositivo sin conexion a la nube.
- Atencion al cliente automatizada: con 40.960 tokens de contexto puede gestionar conversaciones multi-turno largas y mantener el hilo de una incidencia compleja sin perder informacion previa.
- Generacion de codigo en pipelines de CI/CD: su soporte de tool calling y salida estructurada permite integrarlo en flujos automatizados de revision o generacion de parches en entornos sin acceso a APIs externas.
- Procesamiento de documentos confidenciales: al ejecutarse en local y sin telemetria, es adecuado para flujos con NDA, datos legales o sanitarios donde no se permite enviar informacion a servicios en la nube.
- Prototipado de agentes multi-paso: el modelo puede encadenar llamadas a herramientas y razonamiento intermedio en entornos de desarrollo sobre un MacBook de 16 GB.
- Experimentacion con modelos sin censura: util para investigadores que estudian el comportamiento de modelos abliterated y comparan respuestas frente a las versiones originales con rechazos.
- Servidor local compatible con OpenAI: mediante `mlx_lm.server` se expone un endpoint `/v1/chat/completions` que cualquier SDK de OpenAI puede consumir sin coste por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 8,3 GB en disco para los pesos en 4-bit; en la practica requiere al menos 16 GB de memoria unificada en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card indica que funciona comodamente en un Mac de 16 GB y con mayor fluidez en equipos de 32 GB o mas; en maquinas de 64 GB o mas se pueden cargar varios modelos simultaneamente.
- Compatibilidad con GPU consumer NVIDIA: no disponible; el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: mlx-lm (Python), `mlx_lm.server` para endpoint compatible con OpenAI, y el stack claude-code-local para clientes de la API de Anthropic.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14 B | 40.960 | MLX 4-bit | Apache 2.0 | ~8 GB en disco, orientado a Mac de 16 GB |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 71 B | no disponible | MLX 8-bit | no disponible | ~75 GB en disco, para Mac de 96 GB o mas |
| gemma-4-31b-it-abliterated-4bit-mlx | 31 B | no disponible | MLX 4-bit | no disponible | ~16 GB en disco, para Mac de 32 GB o mas |
| Babsie/Hermes-4-14B-BF16-abliterated | 14 B | 40.960 | safetensors BF16 | Apache 2.0 | ~28 GB, version sin cuantizar del mismo modelo |

## Limitaciones y advertencias

- La abliteration suprime los rechazos preventivos; el modelo puede responder a peticiones que las versiones originales declinarian, por lo que la moderacion recae en el usuario.
- Riesgo de alucinacion inherente a los modelos de 14B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- El modelo esta entrenado y documentado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La cuantizacion a 4 bits puede degradar ligeramente la calidad frente a la version BF16 de 28 GB, aunque la model card no cuantifica la perdida.
- La licencia Apache 2.0 se hereda de Hermes 4 / Qwen3, pero el uso comercial debe respetar tambien las condiciones de los modelos upstream.
- El formato MLX limita su despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 con CUDA.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; el tamano de 14B procede de la model card y del nombre del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- NousResearch en Hugging Face: https://huggingface.co/NousResearch
- Qwen en Hugging Face: https://huggingface.co/Qwen
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
