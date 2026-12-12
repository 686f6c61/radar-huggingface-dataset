# longchps/Qwen3.8-27B-Uncensored-IQ4R-RAD

## Resumen

Qwen3.8-27B-Uncensored-IQ4R-RAD es una cuantizacion de 4 bits del modelo abliterado Qwen3.8-27B-Uncensored, publicada por el usuario longchps. Se trata de un derivado del Qwen3.8-27B original de Qwen, al que se le ha eliminado sustancialmente la alineacion de seguridad mediante abliteracion (ortogonalizacion de la direccion de rechazo en el flujo residual) y que posteriormente se ha cuantizado a IQ4R (linaje V4) para reducir su huella en disco y memoria.

El artefacto se distribuye en formato radiance v2 nativo (contenedor `.rad`, version de formato 2), no en safetensors ni GGUF, por lo que requiere el runtime de inferencia radiance v2 para su uso. El fichero de pesos ocupa 17,6 GB (17.599.782.912 bytes) y el repositorio completo 17,7 GB. La model card lo etiqueta como vision-language y image-text-to-text, con soporte declarado de function calling y razonamiento, aunque no se detallan especificaciones de arquitectura ni de entrenamiento.

Es relevante por dos motivos: por un lado, ofrece una variante sin filtros de rechazo de un modelo de 27B con capacidades multimodales declaradas; por otro, emplea un formato de pesos poco comun (radiance v2) que lo ata a un runtime especifico. La licencia es Apache-2.0, heredada del modelo fuente. No se han publicado resultados de benchmarks ni detalles de la composicion del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; transformer presumiblemente, sin confirmar) |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R (4 bits, linaje V4) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | radiance v2 (`.rad`, contenedor RAD1, version de formato 2); no safetensors ni GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.8-27B en la informacion proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones ocultas o cabezas de atencion. La model card unicamente indica que el modelo fuente es una build BF16 abliterada de Qwen/Qwen3.8-27B, es decir, que se partio de los pesos en precision completa y se les aplico abliteracion para eliminar la direccion de rechazo del flujo residual.

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Lo unico verificable es el proceso de cuantizacion: IQ4R en linaje V4, empaquetado en radiance v2. El modelo fuente es multimodal (pipeline image-text-to-text), pero la model card no describe el codificador visual ni como se integra en la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento: la model card etiqueta el modelo con `reasoning`, aunque no se detalla el modo de razonamiento ni si emplea etiquetas think.
- Capacidades de vision: pipeline image-text-to-text, lo que implica entrada de imagen y texto y salida de texto.
- Function calling: etiqueta `function-calling` presente en la model card.
- Multilingue limitado: solo ingles y chino declarados.
- Sin filtros de rechazo: la abliteracion hace que el modelo cumpla con peticiones que el Qwen3.8-27B original rechazaria.
- No se documentan capacidades de audio, agentes multi-paso ni tool calling mas alla de la etiqueta generica.

## Casos de uso

- Investigacion sobre alineacion y abliteracion: el modelo permite estudiar empiricamente como cambia el comportamiento de un 27B al eliminar la direccion de rechazo, comparando respuestas con el Qwen3.8-27B original en el mismo conjunto de prompts.
- Red teaming y evaluacion de seguridad: util como modelo adversario para probar clasificadores de contenido, filtros de salida y sistemas de moderacion en pipelines de produccion.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede emplearse para extraer texto y describir figuras en documentos escaneados, aunque la cuantizacion de 4 bits puede degradar la fidelidad en tareas visuales finas.
- Generacion de codigo asistida: la etiqueta function-calling sugiere uso en entornos de desarrollo con llamadas a herramientas, aunque no hay benchmarks que confirmen su calidad en HumanEval o similares.
- Experimentacion con el runtime radiance v2: el modelo sirve como banco de pruebas para validar el formato `.rad` y el runtime en cargas de 27B cuantizados a 4 bits.
- Despliegue en hardware con VRAM limitada: con 17,6 GB de pesos, es viable en GPUs de 24 GB (RTX 4090, A10G) alli donde el BF16 completo no cabria, siempre que el runtime radiance v2 este disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 17,6 GB solo para los pesos; con overhead de contexto y cache KV, se recomienda un minimo de 20-24 GB de VRAM.
- GPU consumer: cabe en RTX 4090 (24 GB) y potencialmente en RTX 3090 (24 GB); no cabe en GPUs de 16 GB o menos.
- GPU profesional: A100 40/80 GB, H100, L40S y A10G (24 GB) son opciones holgadas.
- Opciones de despliegue: exclusivamente el runtime radiance v2, dado el formato `.rad`. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-IQ4R-RAD | 27B | no disponible | radiance v2 (.rad) | Apache-2.0 | Hugging Face, runtime radiance v2 |
| Qwen3.8-27B-Uncensored-GGUF | 27B | no disponible | GGUF | Apache-2.0 | Hugging Face, llama.cpp |
| Qwen3.8-27B-Uncensored-FP8 | 27B | no disponible | block-FP8 | Apache-2.0 | Hugging Face, vLLM |
| Qwen3.8-27B-Uncensored-MLX | 27B | no disponible | MLX | Apache-2.0 | Hugging Face, Apple Silicon |

Las tres alternativas proceden del mismo modelo fuente (orcarouter/Qwen3.8-27B-Uncensored) y se diferencian unicamente en el formato y el ecosistema de inferencia. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada: la abliteracion hace que el modelo cumpla peticiones que el Qwen3.8-27B original rechazaria; no es apto para aplicaciones orientadas al usuario sin moderacion adicional.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion a 4 bits puede incrementar la degradacion en tareas de razonamiento largo.
- Formato propietario de facto: el contenedor `.rad` requiere el runtime radiance v2, lo que limita la portabilidad y el soporte de herramientas del ecosistema (vLLM, llama.cpp, TGI).
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta documentado.
- Sin benchmarks: no hay datos publicados de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, lo que impide comparar su calidad de forma objetiva.
- Licencia: Apache-2.0 permite uso comercial, pero el autor advierte de que se revisen las salidas en contextos sensibles de seguridad.
- Fecha de creacion futura (2026-11-16) en los metadatos: conviene verificar la procedencia y autenticidad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/longchps/Qwen3.8-27B-Uncensored-IQ4R-RAD
- Fichero de pesos: https://huggingface.co/longchps/Qwen3.8-27B-Uncensored-IQ4R-RAD/resolve/main/qwen3.8-27b-uncensored-iq4r-v4.rad
- Modelo fuente abliterado: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante FP8: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-FP8
- Variante GGUF: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-GGUF
- Variante MLX: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored-MLX
