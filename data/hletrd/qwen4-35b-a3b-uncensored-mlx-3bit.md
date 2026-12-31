# hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-3bit es una cuantizacion a 3 bits en formato MLX de Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture of Experts (MoE) de Qwen, adaptada por el usuario hletrd y publicada en Hugging Face. El modelo ha sido modificado mediante tecnicas de "abliteration" para eliminar las capas de rechazo (uncensored), de modo que responde a solicitudes que el modelo base tenderia a declinar. Esta pensado para ejecutarse en hardware Apple Silicon mediante el framework MLX.

La relevancia de esta version concreta radica en su empaquetado: al estar cuantizada a 3 bits y en formato MLX, reduce el peso del repositorio a 28,7 GB, lo que permite desplegar un modelo MoE de gran tamano en equipos con memoria unificada de Apple (Mac con chip M-series). El acceso esta restringido (gated) y requiere aceptar las condiciones en Hugging Face antes de la descarga. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), segun el tag `qwen4_moe` del modelo base |
| Parametros totales | 35B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | 3B (segun el nombre del modelo; el recuento no esta verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture of Experts que activa aproximadamente 3.000 millones de parametros de un total de 35.000 millones por token generado, lo que reduce el coste computacional en inferencia respecto a un modelo denso del mismo tamano. Esta version es una cuantizacion de 3 bits realizada con las herramientas de MLX, el framework de Apple para ejecucion de modelos en chips Apple Silicon.

La modificacion "uncensored" (abliterated) consiste en la eliminacion o neutralizacion de las direcciones de activacion asociadas al rechazo de contenido durante el ajuste, un procedimiento que altera el comportamiento del modelo sin reentrenarlo desde cero. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, la composicion del corpus ni si hubo fases de RLHF o DPO. Tampoco se detalla el procedimiento exacto de abliteracion aplicado ni su impacto cuantificado en el rendimiento.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4, aunque sin datos verificados en esta ficha.
- Capacidad multilingue: no disponible (el campo de idiomas no esta declarado).
- Comportamiento sin filtros de rechazo ("uncensored"), lo que permite respuestas a solicitudes que el modelo base rechazaria.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- **Investigacion sobre alineacion y seguridad**: el modelo permite estudiar como la abliteracion afecta a la distribucion de respuestas y a la tasa de rechazo, comparando directamente con el modelo base Qwen4-35B-A3B en el mismo entorno.
- **Despliegue local en Mac con Apple Silicon**: gracias a la cuantizacion de 3 bits en MLX, el modelo puede ejecutarse en equipos con memoria unificada suficiente sin necesidad de GPU dedicada, lo que resulta util para prototipado offline.
- **Generacion de texto creativo sin restricciones editoriales**: escritura de ficcion, guiones o contenido narrativo donde el modelo base aplicaria filtros de contenido.
- **Evaluacion de cuantizacion**: comparar la calidad de la cuantizacion a 3 bits frente a versiones de mayor precision (4, 6 u 8 bits) del mismo modelo para medir la degradacion en tareas de generacion.
- **Pruebas de red teaming**: analisis de la robustez de filtros de seguridad en modelos MoE y estudio de las diferencias entre versiones censuradas y no censuradas.
- **Integracion en pipelines de generacion de texto**: uso del pipeline `text-generation` de la libreria MLX para tareas de completado y conversacion en entornos locales controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 28,7 GB en disco; la memoria necesaria para inferencia en MLX sera del orden de esa cifra mas el overhead de ejecucion, aunque no se ha publicado una estimacion oficial.
- Hardware recomendado: equipos Apple Silicon (M-series) con memoria unificada suficiente para cargar el modelo; no se dispone de datos para GPU NVIDIA.
- Cabe en GPU consumer: no disponible (el formato MLX esta orientado a Apple Silicon, no a CUDA).
- Opciones de despliegue: libreria MLX de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 35B totales / 3B activos | no disponible | apache-2.0 | MLX safetensors 3-bit | Version abliterated y cuantizada |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | apache-2.0 | safetensors | Modelo original sin modificar |
| Otras cuantizaciones MLX del mismo base | 35B totales / 3B activos | no disponible | apache-2.0 | MLX (4/6/8 bits) | Mayor precision, mayor tamano |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion puede degradar la coherencia, la calidad de las respuestas y la adherencia a instrucciones respecto al modelo base; no se han publicado evaluaciones que cuantifiquen este efecto.
- Riesgo de alucinacion y de generacion de contenido danino o inapropiado al haberse eliminado los mecanismos de rechazo; no es adecuado para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion a 3 bits introduce perdida de precision adicional frente a versiones de mayor numero de bits.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de la descarga.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion uncensored traslada al usuario la responsabilidad sobre el contenido generado.
- No se declaran idiomas soportados ni longitud de contexto; ambos datos deben verificarse en el modelo base antes de usarlo en produccion.
- El recuento de parametros no esta verificado y procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
