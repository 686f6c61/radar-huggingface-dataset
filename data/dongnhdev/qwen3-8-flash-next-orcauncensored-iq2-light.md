# dongnhdev/Qwen3.8-Flash-Next-OrcaUncensored-IQ2-Light

## Resumen

Qwen3.8-Flash-Next-OrcaUncensored-IQ2-Light es una cuantizacion GGUF en formato IQ2 del modelo Qwen3.8-Flash-Next-Uncensored, publicada por el usuario dongnhdev en Hugging Face. Se trata de un derivado de la familia Qwen, concretamente de una variante "Flash-Next" afinada por orcarouter para eliminar los filtros de rechazo (uncensored), y posteriormente cuantizada en dos pasos: primero por ivanfioravanti en formato DS4-IQ2 y despues por dongnhdev en una variante "Light" orientada a despliegue con poco espacio en disco.

El modelo cuenta con 51.200.245.760 parametros totales (aproximadamente 51,2 mil millones) y se distribuye exclusivamente en formato GGUF, lo que lo hace apto para motores de inferencia como llama.cpp u Ollama. La licencia declarada es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones IQ2 disponibles de un modelo de mas de 50 mil millones de parametros, lo que permite ejecutarlo en hardware de gama alta de consumo; por otro, advierte de que se trata de una variante sin censura, con implicaciones legales y de seguridad relevantes para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de la familia Qwen, sin detalle en la model card) |
| Parametros totales | 51.200.245.760 (~51,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2 (variante "Light" del esquema DS4-IQ2); el repo incluye tags q4k y mtp sin detalle adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card proporcionada. Los tags del repositorio indican "qwen4exp" y "mtp", lo que sugiere una base de la familia Qwen con posible soporte de multi-token prediction, pero no se confirma ni el tipo de transformer, ni si emplea mezcla de expertos, ni la composicion del dataset de entrenamiento.

El proceso conocido es una cadena de derivaciones: el modelo original Qwen3.8-Flash-Next fue afinado por orcarouter para producir la variante Uncensored; ivanfioravanti la cuantizo a DS4-IQ2; y dongnhdev genero esta version "Light" en IQ2. No hay datos publicados sobre numero de tokens de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas especificas de decodificacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen.
- Modo "uncensored": el afinamiento elimina los rechazos ante peticiones sensibles, lo que cambia radicalmente el perfil de seguridad respecto al modelo original.
- Razonamiento y codigo: capacidades esperables de la familia Qwen, aunque no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin filtros de rechazo en entornos controlados, comparando sus respuestas con las del modelo base censurado.
- Evaluacion de cuantizaciones agresivas: al ser un IQ2 de 51,2 B, sirve para medir la degradacion de calidad frente a cuantizaciones mayores (Q4_K_M, Q8_0) en tareas de razonamiento y generacion libre.
- Despliegue local en estaciones de trabajo con GPU de 24-48 GB: la cuantizacion IQ2 reduce el peso a un rango manejable para llama.cpp, permitiendo ejecutar un modelo de 51 B en hardware de gama alta de consumo.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o narrativa adulta donde el modelo base rechazaria contenido, siempre con revision humana posterior.
- Pruebas de robustez y red teaming: generar respuestas adversarias para entrenar clasificadores de seguridad o validar filtros de moderacion en pipelines propios.
- Experimentacion con motores GGUF: validar el rendimiento de llama.cpp u Ollama con modelos de gran tamano y cuantizacion extrema en distintos backends (Metal, CUDA, ROCm).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un IQ2 de 51,2 B ocupa aproximadamente 14-18 GB en disco y en memoria, dependiendo de la mezcla exacta de bits por peso; el repo completo pesa 588,4 GB, lo que sugiere que incluye multiples ficheros o artefactos adicionales.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A6000 (48 GB), A100 (40/80 GB) o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas, siempre que se use descarga por capas (offloading) parcial en el caso de modelos con contexto largo.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles; dependen en gran medida del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-OrcaUncensored-IQ2-Light | ~51,2 B | no disponible | Apache 2.0 | GGUF IQ2 | Variante sin censura, cuantizacion extrema |
| ivanfioravanti/Qwen3.8-Flash-Next-DS4-IQ2 | ~51,2 B | no disponible | no disponible | GGUF IQ2 | Modelo base directo de esta cuantizacion |
| orcarouter/Qwen3.8-Flash-Next-Uncensored | ~51,2 B | no disponible | no disponible | no disponible | Afinamiento uncensored original |
| Qwen3.8-Flash-Next (original) | ~51,2 B | no disponible | no disponible | no disponible | Version censurada de referencia |

## Limitaciones y advertencias

- Modelo sin censura: el afinamiento elimina los rechazos de seguridad, por lo que puede generar contenido ilegal, danino o sexualmente explicito; no es apto para aplicaciones orientadas al publico sin moderacion adicional.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face; no es de descarga libre.
- Cuantizacion IQ2: la compresion agresiva degrada la coherencia, el razonamiento y la fidelidad factual frente al modelo original; se esperan alucinaciones mas frecuentes.
- Licencia Apache 2.0 declarada, pero la cadena de modelos base puede imponer restricciones adicionales no reflejadas en los tags; conviene verificar las condiciones de cada eslabon antes de uso comercial.
- Idiomas y contexto no documentados: no se puede garantizar un rendimiento multilingue ni una ventana de contexto concreta sin pruebas propias.
- Fecha de creacion y actualizacion (2026) y tags como "qwen4exp" no permiten confirmar la version exacta de la familia Qwen subyacente.
- El tamano del repo (588,4 GB) es desproporcionado para un unico fichero IQ2, lo que sugiere artefactos adicionales o duplicados; revisar el contenido antes de descargar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dongnhdev/Qwen3.8-Flash-Next-OrcaUncensored-IQ2-Light
- Modelo base de la cuantizacion: https://huggingface.co/ivanfioravanti/Qwen3.8-Flash-Next-DS4-IQ2
- Afinamiento uncensored original: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
