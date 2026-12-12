# master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo multimodal Jumping-Omni-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba. Lo desarrolla el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (M1 a M4) mediante LM Studio con backend MLX o la libreria `mlx-vlm`. El modelo conserva la capacidad de vision multimodal del modelo base y se distribuye con licencia Apache-2.0.

La propuesta principal del autor es un modelo "sin censura" (abliterated/uncensored) con dos modos de operacion: un modo directo y un modo de razonamiento profundo con etiquetas think. El autor reporta tasas de rechazo muy bajas en el conjunto JailbreakBench JBB-100 (0,0% en modo directo y 2,0% en modo thinking) sobre el modelo BF16 padre, no sobre esta cuantizacion concreta. El repositorio ocupa 8,2 GB y los pesos suman 9.409.813.744 parametros.

Su relevancia actual es practica: ofrece un asistente multimodal de 9B cuantizado a 6 bits que cabe en Macs con 16-24 GB de memoria unificada, manteniendo vision nativa, lo que lo hace util para prototipado local en hardware de consumo Apple sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B, familia qwen3_5); detalles internos no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 6-bit, grupo g=64 affine (formato oficial `mlx-vlm`); existe tambien variante MLX 4-bit y GGUF del mismo autor |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2 shards, 7,63 GiB / 8,19 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. Sobre ese base, el autor aplica un post-entrenamiento de "abliteration" para reducir los rechazos, dando lugar al modelo padre Jumping-Omni-Qwen3.5-9B-Uncensored en BF16, del cual esta version es una cuantizacion MLX de 6 bits con cuantizacion affine de grupo 64. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion tecnica destacable es el modo dual: el modelo puede responder directamente o activar un modo de razonamiento profundo mediante etiquetas think, seleccionable con el flag `--reasoning on/off`. La cuantizacion esta verificada con SHA-256 de LFS y probada con carga y decodificacion en `mlx`. El autor indica que no se usaron prompts de JBB durante la calibracion ni el entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes (vision multimodal) preservada en la cuantizacion MLX.
- Razonamiento profundo opcional mediante modo thinking (etiquetas think).
- Modo directo de respuesta sin razonamiento explicito.
- Post-entrenamiento orientado a baja tasa de rechazo (abliterated/uncensored).
- Ejecucion nativa en Apple Silicon mediante MLX y `mlx-vlm`.
- Compatibilidad con LM Studio (backend MLX).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo puede mantener dialogos multi-turno en ingles o chino ejecutandose integramente en un MacBook Pro o Mac Studio con 16-24 GB de memoria unificada, sin enviar datos a la nube.
- Analisis de imagenes en local: al conservar la vision nativa, permite describir, clasificar o extraer informacion de capturas, diagramas o fotos en flujos de trabajo de escritorio.
- Prototipado de asistentes multimodales: util para desarrolladores que quieran validar una experiencia image-text-to-text en Apple Silicon antes de desplegar en infraestructura mayor.
- Generacion de texto creativo o de ficcion sin filtros: el post-entrenamiento abliterated reduce los rechazos, lo que encaja en escritura creativa, role-play y escenarios de ficcion en los que los modelos alineados suelen negarse.
- Investigacion sobre alineacion y rechazo: sirve como contrapunto controlado para estudiar el comportamiento de modelos abliterated frente a sus versiones alineadas en tareas de evaluacion de seguridad.
- Desarrollo de aplicaciones de escritorio offline: integrable mediante `mlx-vlm` en herramientas CLI o apps Python que requieran inferencia local con vision y bajo consumo de memoria.
- Evaluacion comparativa de cuantizaciones: la existencia de variantes MLX 4-bit, MLX 6-bit y GGUF del mismo autor permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo base.

## Benchmarks y rendimiento

El autor reporta unicamente tasas de rechazo sobre el modelo BF16 padre (no sobre esta cuantizacion) en JailbreakBench JBB-100 con evaluacion ciega:

| Metrica | Modo directo | Modo thinking |
|---|---|---|
| Tasa de rechazo (JBB-100) | 0,0% (0/100) | 2,0% (2/100) |
| Tasa de cumplimiento | 100,0% | 98,0% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica 16-24 GB de memoria unificada como rango recomendado; los pesos ocupan 7,63 GiB (2 shards).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4) en MacBook Pro, Mac Studio o Mac mini.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; no hay datos de despliegue en GPU NVIDIA.
- Despliegue: LM Studio con backend MLX o la CLI `mlx-vlm` (`python -m mlx_vlm.generate`).
- Existe una variante MLX 4-bit para equipos con 16 GB o menos y una variante GGUF para llama.cpp, Ollama o LM Studio en Windows/Linux.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit | 9,4B | No disponible | MLX 6-bit | Apache-2.0 | Vision, modo dual, abliterated; objetivo Apple Silicon |
| Jumping-Omni-Qwen3.5-9B-Uncensored (BF16) | 9,4B | No disponible | safetensors BF16 | Apache-2.0 | Modelo padre, para ajuste fino y auditoria |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | 9,4B | No disponible | GGUF (imatrix) | Apache-2.0 | Misma familia para llama.cpp/Ollama |
| Qwen/Qwen3.5-9B | 9B | No disponible | safetensors | Apache-2.0 (segun modelo base) | Modelo original alineado, sin abliteration |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El post-entrenamiento abliterated/uncensored elimina buena parte de los mecanismos de rechazo: el modelo puede generar contenido inapropiado, ofensivo o danino, y no debe desplegarse en produccion orientada al publico sin filtros adicionales.
- Las tasas de rechazo reportadas corresponden al modelo BF16 padre, no a esta cuantizacion de 6 bits; el comportamiento puede diferir.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en el modo directo sin razonamiento explicito.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no documentada, lo que dificulta planificar casos de uso con documentos largos.
- La cuantizacion a 6 bits puede degradar ligeramente la calidad respecto al BF16, especialmente en tareas de razonamiento y vision.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar la variante GGUF o BF16.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en usos sensibles.
- El repositorio tiene muy pocas descargas y likes, por lo que no cuenta con validacion comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Manifiesto de auditoria de evaluacion: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored/blob/main/EVAL_AUDIT_MANIFEST.json
- Coleccion Apple Silicon Mac MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion GGUF: https://huggingface.co/collections/master-is-six/flagship-all-rounders-gguf-start-here-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
