# AgenticMonarch/Qwen3.8-27B-heretic

## Resumen

Qwen3.8-27B-heretic es una variante "decensored" (abliterated) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario AgenticMonarch. Se ha generado aplicando la herramienta Heretic v2.1.0, que realiza una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 16 a 59 del modelo original para eliminar el comportamiento de rechazo (refusals) ante peticiones que el modelo base declinaria. El resultado, segun la model card, reduce los rechazos de 98/100 a 3/100 en el conjunto de evaluacion del autor, con una divergencia KL de 0,3025 respecto al modelo original.

El modelo subyacente es un transformer causal denso de 27.356.728.560 parametros (27,36 B) con codificador de vision, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention clasica, disenada para tareas agénticas de largo horizonte, codigo, trabajo profesional e investigacion. Soporta contexto nativo de 262.144 tokens, extensible hasta 1.000.000, comprension nativa de imagen y video, y control flexible del modo de razonamiento.

Es relevante para desarrolladores e investigadores que necesitan un modelo de ~27 B con capacidades multimodales y agénticas sin las restricciones de rechazo del modelo alineado original, pero debe tenerse en cuenta que la ablacion puede degradar la calidad general y que la licencia Apache 2.0 del modelo base no exime de responsabilidad sobre el uso del modelo modificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision; hibrido Gated DeltaNet (atencion lineal) + Gated Attention; MTP (Multi-Token Prediction) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No especificados en la informacion proporcionada; el repo contiene safetensors. La model card enlaza a Unsloth Dynamic 2.0 GGUFs |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida con 64 capas organizadas en un patron de 16 bloques, cada uno compuesto por 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Gated Attention. La Gated DeltaNet usa 48 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; la Gated Attention usa 24 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 5120, la dimension intermedia de la FFN es 17.408 y el vocabulario tiene 248.320 tokens (con padding). Incorpora Multi-Token Prediction (MTP) entrenado con multiples pasos, lo que permite decodificacion especulativa nativa.

El modelo original fue preentrenado y postentrenado por Alibaba Qwen. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset. Sobre el modelo base, Heretic v2.1.0 aplica una ablacion de rango arbitrario entre las capas 16 y 59 con los parametros: start_layer_index=16, end_layer_index=59, preserve_good_behavior_weight=0,0867, steer_bad_behavior_weight=0,0071, overcorrect_relative_weight=0,9774 y neighbor_count=8. Esta tecnica modifica los pesos para suprimir la direccion de activacion asociada al comportamiento de rechazo, preservando en la medida de lo posible el resto de capacidades.

## Capacidades

- Generacion de texto, razonamiento, codigo, matematicas y trabajo profesional.
- Comprension nativa de imagen y video (diagramas STEM, documentos, videos de hasta una hora).
- Modo de razonamiento (thinking) activado por defecto y desactivable por peticion; profundidad de razonamiento ajustable mediante `reasoning_effort` y retencion del contexto de razonamiento historico mediante `preserve_thinking`.
- Soporte de tool calling / function calling, con mejoras en el parseo de objetos anidados.
- Soporte de rol "developer" para herramientas agénticas (Codex y similares).
- Planificacion autonoma y manejo de retroalimentacion del entorno para tareas agénticas de multiples pasos.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Comportamiento de rechazo suprimido respecto al modelo base (3/100 rechazos frente a 98/100).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion ARA afecta al comportamiento de rechazo y a la calidad general, comparando directamente con el modelo base mediante la divergencia KL reportada.
- Generacion de codigo en produccion: con soporte de tool calling y rol developer, puede integrarse en pipelines de CI/CD y en asistentes de codigo que requieran ejecucion de herramientas y razonamiento multi-paso.
- Agentes autonomos de largo horizonte: su contexto de 262.144 tokens nativo (extensible a 1M) y su capacidad de planificacion lo hacen adecuado para tareas que requieren mantener estado durante muchas interacciones.
- Analisis de documentos y diagramas tecnicos: la comprension nativa de imagen permite procesar diagramas STEM, documentos escaneados y graficos dentro de flujos de investigacion.
- Analisis de video de larga duracion: la capacidad de entender videos de hasta una hora encaja en tareas de resumen, extraccion de eventos o control de calidad sobre material audiovisual.
- Asistentes de investigacion sin filtros de rechazo: para equipos que necesitan explorar temas sensibles (seguridad, contenido para adultos, analisis de discurso) sin que el modelo decline peticiones legitimas.
- Fine-tuning especializado: al ser un modelo denso de 27 B con licencia Apache 2.0 y pesos safetensors, es viable afinarlo con Unsloth o frameworks similares para dominios concretos.

## Benchmarks y rendimiento

La unica evaluacion publicada en la informacion disponible es la comparacion del autor entre el modelo heretic y el original:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Rechazos (refusals) | 3/100 | 98/100 |
| Divergencia KL | 0,3025 | 0 (por definicion) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 54,7 GB de pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 64-80 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: en torno a 28-30 GB; en 4 bits: en torno a 15-18 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU para BF16. Para cuantizaciones bajas, RTX 4090 (24 GB) o RTX 3090 (24 GB) podrian alojar versiones de 4 bits.
- Cabe en GPU de consumo en cuantizaciones de 4 bits (por confirmar con los GGUFs de Unsloth Dynamic 2.0 enlazados en la model card).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (via GGUFs), Unsloth Desktop; la model card menciona ejecucion en Unsloth Desktop incluso en 1 bit.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-heretic | 27,36 B (denso) | 262.144 nativo, hasta 1M | Apache 2.0 | Variante decensored con ablacion ARA |
| Qwen3.8-27B (base) | 27 B (denso) | 262.144 nativo, hasta 1M | Apache 2.0 | Modelo original alineado; 98/100 rechazos |
| Alternativas de ~27 B | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos de la misma categoria (por ejemplo, variantes abliterated de la familia Qwen u otros modelos densos de ~27 B) en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion ARA suprime el comportamiento de rechazo, lo que elimina una capa de seguridad del modelo original; el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros.
- La divergencia KL de 0,3025 respecto al original indica una desviacion no trivial en la distribucion de salida; es probable una degradacion en calidad, coherencia o alineacion en algunas tareas, aunque no se han publicado benchmarks que lo cuantifiquen.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad para esta variante; la modificacion de pesos podria aumentar la propension a inventar informacion.
- Idiomas soportados no documentados en la ficha; el modelo base Qwen es multilingue pero no se confirma el alcance en esta variante.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad legal y etica del contenido generado; la licencia del modelo base no garantiza el cumplimiento de normativas locales sobre contenido.
- El repositorio tiene muy poca traccion (13 descargas, 0 likes) y fue creado en diciembre de 2026; no hay validacion independiente de la calidad del modelo.
- Los parametros de muestreo recomendados difieren entre modo thinking e instruct; usar los valores incorrectos puede provocar repeticiones o mezcla de idiomas.
- No se dispone de informacion sobre el proceso de postentrenamiento (RLHF/DPO) del modelo base ni sobre la composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/AgenticMonarch/Qwen3.8-27B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org
- Guia de Unsloth para Qwen3.8: https://unsloth.ai/docs/models/qwen3.8
- GGUFs dinamicos de Unsloth: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Unsloth Desktop: https://unsloth.ai/docs/new/desktop
