# divinetribe/Qwen3.6-27B-abliterated-4bit-mlx

## Resumen

Qwen3.6-27B-abliterated-4bit-mlx es una cuantización a 4 bits en formato MLX del modelo huihui-ai/Huihui-Qwen3.6-27B-abliterated, que a su vez es una versión "abliterated" (con la dirección de rechazo suprimida) de un modelo de la familia Qwen3.6 de Alibaba. El trabajo de abliteración corresponde a huihui-ai; divinetribe solo realiza la conversión y cuantización para Apple Silicon mediante mlx-lm. El modelo resuelve el problema de ejecutar un LLM de ~27.000 millones de parámetros de forma local en un Mac con 32 GB de memoria unificada, sin nube ni claves de API.

Con 26.895.993.856 parámetros reales (según safetensors) y un peso de repositorio de 15,2 GB, el modelo emplea una arquitectura transformer de la familia Qwen3.6 (etiquetada internamente como `qwen3_5` en los tags). La cuantización es de 4 bits con group size 64, lo que reduce el peso a aproximadamente 15 GB y permite que quepa holgadamente en un Mac de 32 GB. Está pensado para el stack claude-code-local, un servidor local compatible con la API de Anthropic, y su relevancia actual radica en la combinación de tamaño, cuantización eficiente y ausencia de rechazos para peticiones legítimas pero "edgy".

La licencia declarada es Apache 2.0, aunque la model card advierte que el uso sigue sujeto a la licencia upstream de Qwen. El idioma declarado es únicamente inglés. No se han publicado datos de benchmarks ni de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.6, tag interno `qwen3_5`) |
| Parametros totales | 26.895.993.856 (~26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 (MLX) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (sujeta a la licencia upstream de Qwen) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de identificarla como Qwen3.6 (tag `qwen3_5`) y transformer. No se especifican número de capas, dimensión de atención, mecanismos de atención (lineal o completa), ni si incorpora innovaciones como decodificación especulativa o modos de razonamiento. Tampoco se documentan los datos de entrenamiento: número de tokens, composición del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento.

La innovación técnica documentada en esta ficha es doble: por un lado, la abliteración realizada por huihui-ai, que suprime la dirección de rechazo del modelo base para que no rechace peticiones legítimas pero controvertidas; por otro, la conversión a 4 bits con MLX (group size 64) realizada por divinetribe, que reduce el peso a ~15 GB y permite la inferencia en Apple Silicon mediante mlx-lm. La model card aclara explícitamente que la abliteración no es una mejora de capacidades, sino solo la eliminación del comportamiento de rechazo.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta multi-turno (heredado del modelo base Qwen3.6, aunque no se detallan capacidades específicas en la información disponible).
- Ejecución local en Apple Silicon mediante mlx-lm, sin nube ni API.
- Integración como backend en el stack claude-code-local, que expone una API compatible con Anthropic.
- Comportamiento sin rechazos ante peticiones legítimas pero "edgy" gracias a la abliteración.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Asistente de código local en Mac: el modelo se puede usar como backend de claude-code-local apuntando la variable `MLX_MODEL` a este repositorio, permitiendo ejecutar tareas de programación asistida 100% en el dispositivo sin enviar código a la nube.
- Agente local autónomo: al integrarse en el stack claude-code-local y en el leaderboard Agent-12, puede emplearse para tareas de agente con acceso al sistema de archivos, evaluadas por el propio filesystem.
- Prototipado de chatbots sin restricciones de contenido: útil para investigadores que necesitan estudiar respuestas del modelo ante prompts que un modelo alineado rechazaría, en un entorno controlado y local.
- Inferencia offline en entornos sin conectividad: al no requerir API key ni conexión, sirve para demos, talleres o entornos air-gapped en un Mac de 32 GB.
- Evaluación de cuantizaciones: como build 4-bit de referencia para comparar calidad frente al modelo abliterated en precisión completa o frente a otras cuantizaciones MLX.
- Desarrollo de herramientas de escritorio para macOS: al ejecutarse vía mlx-lm, se puede embeber en aplicaciones nativas de Apple Silicon que necesiten generación de texto local con ~15 GB de huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~15 GB para los pesos en 4 bits; se recomienda un Mac con 32 GB de memoria unificada para dejar margen de trabajo (la model card lo describe como el "sweet spot" para un Mac de 32 GB).
- GPU recomendadas: Apple Silicon (M-series) con 32 GB o más de memoria unificada. No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- ¿Cabe en GPU de consumo? Sí, en Macs de 32 GB; en GPUs de consumo tipo RTX 4090 (24 GB) el formato MLX no es directamente compatible.
- Opciones de despliegue: mlx-lm (comando `python -m mlx_lm.generate`), servidor MLX-native del stack claude-code-local. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-abliterated-4bit-mlx (este) | ~26,9 mil M | no disponible | 4 bits MLX | apache-2.0 | Hugging Face, formato MLX |
| huihui-ai/Huihui-Qwen3.6-27B-abliterated (base) | ~26,9 mil M | no disponible | precisión completa | apache-2.0 | Hugging Face |
| Otras cuantizaciones MLX de la colección divinetribe | no disponible | no disponible | 4 bits MLX | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina la dirección de rechazo, lo que puede aumentar el riesgo de generar contenido dañino, sesgado o inapropiado; no es una mejora de capacidades y requiere uso responsable.
- Riesgo de alucinación inherente a los LLM; no se documentan mitigaciones específicas.
- Idioma declarado únicamente inglés; el rendimiento en castellano no está garantizado ni documentado.
- Longitud de contexto no disponible; no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Licencia Apache 2.0 declarada, pero la model card advierte que el uso sigue sujeto a la licencia upstream de Qwen; conviene revisar los términos del modelo base antes de uso comercial.
- Formato MLX exclusivo para Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversión.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni modo thinking, por lo que no deben asumirse en producción.
- El repositorio tiene 0 likes y 787 descargas en el momento de la consulta; es un build reciente (creado en junio de 2026) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/Qwen3.6-27B-abliterated-4bit-mlx
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.6-27B-abliterated
- Colección Abliterated MLX for Apple Silicon: https://huggingface.co/collections/divinetribe/abliterated-mlx-for-apple-silicon-6a222fed584be7ce97633768
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- MLX: https://github.com/ml-explore/mlx
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
