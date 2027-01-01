# hletrd/gemma-4-12B-it-Uncensored-MLX-4bit

## Resumen

Gemma-4-12B-it-Uncensored-MLX-4bit es una version cuantizada a 4 bits en formato MLX del modelo google/gemma-4-12B-it, publicada por el usuario hletrd. Se trata de un derivado "abliterated" y "uncensored": se han eliminado o reducido los mecanismos de rechazo del modelo base para permitir respuestas sin las restricciones de seguridad habituales del modelo original.

El modelo conserva la arquitectura multimodal "any-to-any" del gemma-4 original (etiqueta gemma4_unified) y esta empaquetado para ejecucion en Apple Silicon mediante la libreria MLX y mlx-vlm. Con alrededor de 12B parametros en el nombre del modelo y un repositorio de 7,8 GB, esta pensado para inferencia local en hardware Apple con cuantizacion de 4 bits.

Su relevancia es acotada: se publica bajo licencia Apache 2.0, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. Ademas, al tratarse de una modificacion no oficial sobre un modelo de Google, no cuenta con validacion de benchmark publicada ni garantias de calidad o seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (multimodal any-to-any, base google/gemma-4-12B-it) |
| Parametros totales | no disponible (el nombre indica 12B, recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX quantized) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |
| Libreria de inferencia | mlx / mlx-vlm |
| Modificacion | abliterated / uncensored sobre el modelo base |
| Tamano del repositorio | 7,8 GB |
| Acceso | restringido (gated) |
| Descargas | 326 |
| Likes | 0 |
| Creado / actualizado | 2026-12-18 / 2026-12-29 |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, del que hereda una arquitectura unificada multimodal de tipo any-to-any (etiqueta gemma4_unified) que, segun la informacion disponible, acepta y genera contenido en multiples modalidades mediante mlx-vlm. El detalle interno de la arquitectura (atencion, capas, mecanismos de fusion multimodal) no esta documentado en la informacion proporcionada.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el uso de RLHF/DPO ni las tecnicas de alineacion del modelo base. La modificacion "abliterated / uncensored" aplicada por el autor se realizo presumiblemente mediante tecnicas de edicion de pesos o direcciones de rechazo, pero no se detalla el metodo, los datos ni la evaluacion posterior. Tampoco se describe el proceso de cuantizacion a 4 bits en MLX. No hay paper ni blog asociado en la informacion disponible (solo una referencia arXiv no accesible en el contexto).

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base instruct.
- Capacidad multimodal any-to-any (entrada y salida en multiples modalidades) indicada por la etiqueta del pipeline, aunque las modalidades exactas no estan detalladas.
- Comportamiento "uncensored": responde sin los filtros de seguridad habituales del modelo original.
- soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no listados).
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Apple Silicon: el formato MLX 4-bit permite cargar el modelo en Macs con memoria unificada suficiente (por ejemplo, Mac Studio o MacBook Pro de gama alta) usando mlx-vlm, sin depender de la nube.
- Investigacion sobre alineacion y seguridad: util para estudiar como cambia el comportamiento de un modelo abliterated respecto al base, comparando respuestas con y sin el filtro de rechazo.
- Prototipado de aplicaciones conversacionales sin restricciones tematicas: util en entornos internos de investigacion donde no se requieren las salvaguardas del modelo original.
- Pruebas de jailbreak y red-teaming: sirve como referencia de un modelo sin censura para evaluar defensas en otros sistemas.
- Evaluacion de cuantizacion 4-bit en calidad de respuesta: comparar la salida del modelo 4-bit frente al modelo base en tareas de generacion.
- Generacion multimodal en local: al conservar el pipeline any-to-any, permite experimentar con entrada de imagen y texto en dispositivos Apple.
- No recomendado para produccion orientada a usuarios finales debido a la ausencia de filtros de seguridad y de benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 7,8 GB, lo que sugiere un requisito de memoria aproximado de 8-10 GB para cargar los pesos en funcionamiento (estimacion; el tamano exacto de los pesos no esta verificado).
- Formato MLX: disenado para Apple Silicon (M1/M2/M3/M4 y superiores) con memoria unificada; no es compatible directamente con CUDA.
- Cabe en Mac con 16 GB de memoria unificada o superior, segun el espacio adicional para el runtime y el contexto.
- En GPUs NVIDIA no hay soporte nativo de MLX; para ejecutarlo seria necesario convertir los pesos a otro formato (no documentado en la informacion disponible).
- Opciones de despliegue: mlx y mlx-vlm. Otros servidores (vLLM, llama.cpp, Ollama, TGI) no estan documentados para este repositorio.
- Latencia y throughput: no disponibles.
- El modelo base es de 12B parametros; la inferencia 4-bit reduce el consumo de memoria, pero la velocidad depende del chip Apple utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-12B-it-Uncensored-MLX-4bit | ~12B (sin verificar) | no disponible | 4-bit MLX | Apache 2.0 | Gated en HF |
| google/gemma-4-12B-it (base) | 12B | no disponible | FP16/BF16 original | Apache 2.0 | Oficial Google |
| Otras variantes abliterated de Gemma 4 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |
| Modelos similares de 12B en MLX 4-bit | no disponible | no disponible | 4-bit MLX | Apache 2.0 | no disponible |

La comparativa detallada con alternativas de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de filtros ("uncensored") implica que el modelo puede generar contenido inapropiado, danino o ilegal; debe usarse con control en entornos de investigacion.
- Ausencia de benchmarks publicados: no hay evidencia verificada de que la cuantizacion 4-bit o la abliteracion no degraden la calidad en tareas concretas.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de la etiqueta "12B".
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Compatibilidad limitada: el formato MLX esta orientado a Apple Silicon; no se documenta soporte para CUDA ni para otros runtimes.
- Idiomas y contexto no especificados; no se puede garantizar el rendimiento multilingue ni la longitud maxima de contexto.
- Es un derivado no oficial de Google; las condiciones del modelo base y las obligaciones de atribucion deben revisarse, aunque la licencia indicada sea Apache 2.0.
- Publicado por un usuario individual con 0 likes y 326 descargas; sin revision de la comunidad ni mantenimiento garantizado.
- Riesgo de alucinacion propio de los modelos de 12B en tareas complejas, agravado potencialmente por la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/gemma-4-12B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Referencia arXiv indicada en las etiquetas: https://arxiv.org/abs/2607.02770 (no verificada en la informacion proporcionada)
- Libreria MLX: https://github.com/ml-explore/mlx
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
