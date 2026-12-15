# GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-6bit es una cuantizacion de 6 bits en formato MLX de Qwen4-35B-A3B-Uncensored, un modelo de lenguaje de tipo Mixture of Experts (MoE) de la familia Qwen4 con 35.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura A3B. Lo publica la organizacion GCSA-AiLab y esta pensado para ejecutarse en el ecosistema MLX de Apple Silicon.

El modelo deriva de una variante "uncensored" del modelo base, es decir, con el comportamiento de rechazo modificado o eliminado. Esta cuantizacion concreta ocupa unos 43,255 GiB repartidos en 96 archivos de pesos en formato safetensors, y se distribuye bajo licencia Apache 2.0. Su relevancia actual radica en que permite ejecutar un MoE de 35.000 millones de parametros en hardware de Apple con un peso en disco reducido respecto a la version en precision completa, manteniendo una ventana de contexto y capacidades de generacion de texto en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con mezcla de expertos |
| Parametros totales | 35B (segun nomenclatura del nombre; no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 96 archivos, ~43,255 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE), identificada en los metadatos como `qwen4_moe` y perteneciente a la familia Qwen4. El nombre indica 35.000 millones de parametros totales con unos 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

Esta publicacion es una cuantizacion de 6 bits del modelo `GCSA-AiLab/Qwen4-35B-A3B-Uncensored`, orientada a MLX. La cuantizacion reduce el peso en disco a unos 43,255 GiB repartidos en 96 archivos. El autor advierte de que el cambio en el comportamiento de rechazo puede debilitar las salvaguardas del modelo original. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidad esperable en la familia Qwen4, no documentada explicitamente en la informacion disponible).
- Comportamiento "uncensored": rechazo reducido o eliminado frente a solicitudes que el modelo base rechazaria.
- Ejecucion en Apple Silicon mediante MLX.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de texto en local en Mac con Apple Silicon: el formato MLX y la cuantizacion de 6 bits permiten cargar un MoE de 35B en equipos con memoria unificada suficiente, sin depender de GPU dedicadas.
- Prototipado de aplicaciones en ingles y chino: el soporte bilingue permite generar contenido y respuestas en ambos idiomas con un unico modelo.
- Investigacion sobre alineacion y seguridad: la variante "uncensored" sirve para estudiar el efecto de eliminar el comportamiento de rechazo y comparar respuestas frente al modelo base.
- Evaluacion de cuantizacion: comparar la calidad de la version de 6 bits MLX frente al modelo original para medir la perdida por cuantizacion.
- Generacion de codigo y texto tecnico en flujos de trabajo locales, siempre que se valide la calidad de salida para la tarea concreta.
- Experimentacion con arquitecturas MoE: permite analizar el rendimiento de un modelo con ~3B parametros activos en hardware de consumo Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa ~43,255 GiB en disco; la memoria en ejecucion es adicional y no se especifica. El autor indica que el tamano en disco excluye la memoria de runtime.
- GPU recomendadas: no disponible. El formato MLX esta orientado a Apple Silicon (memoria unificada), no a GPU NVIDIA.
- Cabe en consumer GPU: no aplica para MLX; en Apple Silicon depende de la memoria unificada disponible, no confirmado por el autor.
- Opciones de despliegue: runtime MLX compatible con Qwen4 (el autor menciona oMLX como ejemplo), con el tokenizer nativo, `tiktoken.model` y `tokenizer-compat/` juntos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-6bit | 35B totales / ~3B activos | no disponible | MLX safetensors 6 bits | Apache 2.0 | Variante uncensored, solo Apple Silicon |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored | 35B / ~3B activos | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar de esta publicacion |
| GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX | 35B / ~3B activos | no disponible | MLX | Apache 2.0 | Version MLX de referencia del mismo autor |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento "uncensored" puede debilitar las salvaguardas; el autor recomienda revisar la calidad y seguridad de las salidas para la tarea concreta.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Soporte limitado a ingles y chino; no se documentan otros idiomas.
- Longitud de contexto no disponible.
- La cuantizacion de 6 bits puede introducir perdida de calidad frente al modelo original; no se aportan metricas.
- Requiere un runtime MLX compatible con Qwen4; una descarga correcta no garantiza que el modelo se ejecute.
- El codigo Python local debe revisarse antes de habilitar `trust_remote_code`.
- Licencia Apache 2.0: se deben conservar los avisos de licencia, copyright y atribucion al redistribuir.
- El autor advierte de no usar el modelo para causar dano o infringir la ley.

## Enlaces

- Hugging Face: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored
- Version MLX de referencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/blob/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf/README.md
- Archivos fuente: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX/tree/5f87f880ac3cc5c8ca96cad63f6dd73ca29edcaf
- Licencia: https://huggingface.co/GCSA-AiLab/Qwen4-35B-A3B-Uncensored-MLX-6bit/blob/main/LICENSE
