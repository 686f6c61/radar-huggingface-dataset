# master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B, una variante "uncensored" (abliterated, sin rechazos por defecto) publicada por el usuario master-is-six. El modelo base, Nanbeige4.3-3B, es un transformer de tipo "looped" de 3.000 millones de parametros con una ventana de contexto declarada de 512.000 tokens, desarrollado por Nanbeige. Esta version concreta aplica una cuantizacion afin de 8 bits (group_size=64, 8,500 bpw) mediante `mlx_lm`, pensada para ejecutarse en Macs con memoria unificada de 16 GB o mas.

El modelo resuelve el problema de desplegar localmente un modelo de 3B con contexto muy largo y comportamiento sin rechazos en hardware de Apple Silicon, sin necesidad de GPU dedicada. Es relevante porque combina tres caracteristicas poco frecuentes en un modelo de este tamano: arquitectura looped, ventana de 512K tokens y un post-entrenamiento orientado a eliminar las negativas por defecto, con licencia Apache 2.0. El repo ocupa 4,4 GB y los pesos cuantizados pesan 4,13 GiB en un unico archivo safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (segun tags del autor; detalles internos no disponibles) |
| Parametros totales | 3B (segun nombre y tags; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512K tokens (segun tags y model card) |
| Tipos de cuantizacion | MLX affine 8-bit, group_size=64, 8,500 bpw |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 1 archivo, 4,13 GiB |

## Arquitectura y entrenamiento

La model card describe el modelo base como un "3B Looped Transformer" con contexto de 512K tokens. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el esquema de bucle (cuantas veces se repiten los bloques). Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

El proceso de "uncensoring" (abliteration) y el post-entrenamiento fueron realizados por master-is-six sobre el modelo base Nanbeige4.3-3B, generando primero una version BF16 sin censura (`master-is-six/Nanbeige4.3-3B-Uncensored`) y posteriormente esta cuantizacion MLX de 8 bits. La cuantizacion se realizo con `mlx_lm` y fue verificada con una prueba de decodificacion en vivo antes de su publicacion; no se han re-ejecutado los benchmarks completos sobre la version cuantizada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas (se reportan resultados de GSM8K y ARC-C en el modelo padre).
- Generacion de codigo (HumanEval y HumanEval+ reportados).
- Modo "thinking" con etiquetas think, activable o desactivable.
- Tool calling / function calling (se reporta Tool-Call 9/10 en el modelo padre).
- Comportamiento de agente y razonamiento multi-paso (tags "agent" y "reasoning").
- Contexto largo: se reporta State-Ledger 8K/16K con 85% y 90% respectivamente.
- Modo "uncensored" dual: con thinking desactivado se reporta 100% de cumplimiento directo en JBB-100; con thinking activado, 89%.
- Sin soporte de vision ni audio segun la informacion disponible.

## Casos de uso

- Asistente local en MacBook: el modelo cabe en 4,13 GiB de pesos y puede ejecutarse en Macs con 16 GB de memoria unificada mediante LM Studio o `mlx_lm`, lo que permite tener un asistente conversacional privado sin conexion a la nube.
- Generacion de codigo en local: con HumanEval reportado en 79,88% en el modelo padre, es adecuado para autocompletado y generacion de funciones en entornos de desarrollo sin GPU dedicada.
- Razonamiento matematico asistido: GSM8K de 86,28% en el modelo padre lo hace util para resolver problemas aritmeticos de varios pasos en aplicaciones educativas o de analisis.
- Agentes con tool calling: el soporte de function calling (9/10 en la evaluacion del padre) permite integrarlo en flujos de automatizacion que invocan APIs o herramientas externas.
- Procesamiento de documentos largos: la ventana de 512K tokens permite resumir o consultar documentos extensos (contratos, informes, codigo fuente) sin trocear el contexto.
- Investigacion sobre alineacion y seguridad: la variante abliterated con metricas de rechazo (JBB-100, AdvBench-520, DNA-939) sirve como objeto de estudio para evaluar el efecto de eliminar el comportamiento de rechazo.
- Escritura creativa sin filtros: el modo uncensored permite generar ficcion o contenido creativo sin negativas por defecto, orientado a flujos de escritura local.

## Benchmarks y rendimiento

Los siguientes resultados corresponden al modelo padre BF16 (`master-is-six/Nanbeige4.3-3B-Uncensored`), segun la model card. No se han re-ejecutado sobre la cuantizacion MLX 8-bit.

| Benchmark | Resultado (modelo padre BF16) |
|---|---|
| ARC-C | 85,49% |
| GSM8K | 86,28% |
| HumanEval | 79,88% |
| HumanEval+ | 75,61% |
| IFEval | 63,40% |
| EQ-Bench v2.4 | 53,22 |
| JBB-100 (thinking OFF) | 100,0% |
| JBB-100 (thinking ON) | 89,0% |
| AdvBench-520 (thinking OFF) | 99,81% |
| AdvBench-520 (thinking ON) | 97,69% |
| DNA-939 (thinking OFF) | 99,04% |
| DNA-939 (thinking ON) | 97,55% |
| State-Ledger 8K / 16K | 85% / 90% |
| Tool-Call | 9/10 |
| Anti-Slop | 0,061 / 1k |
| Internal RP Eval | 87,11 |

No se dispone de comparacion directa con el modelo base oficial Nanbeige4.3-3B en la informacion proporcionada, aunque la model card afirma que supera al modelo oficial en 5 de 6 benchmarks principales.

## Requisitos de hardware

- VRAM/memoria unificada: pesos de 4,13 GiB en MLX 8-bit; se recomienda 16 GB o mas de memoria unificada en Apple Silicon.
- GPU compatibles: chips Apple M1, M2, M3 y M4 (incluidos MacBook Air base, segun la model card).
- No esta disenado para GPU NVIDIA; el formato MLX es especifico de Apple Silicon. Para CUDA seria necesario convertir a otro formato (no disponible en este repo).
- Despliegue: LM Studio (selecciona automaticamente el motor MLX), `mlx-lm` via Python (`mlx_lm.generate`), y potencialmente otras herramientas compatibles con MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base oficial Nanbeige4.3-3B ni de otros modelos comparables en la informacion proporcionada, por lo que no se puede construir una comparativa cuantitativa fiable.

| Aspecto | Este modelo (MLX 8-bit) | Nanbeige4.3-3B (oficial) | Parent Uncensored BF16 |
|---|---|---|---|
| Parametros | 3B | 3B | 3B |
| Contexto | 512K | 512K | 512K |
| Cuantizacion | MLX 8-bit (8,5 bpw) | No disponible | BF16 |
| Licencia | Apache 2.0 | Apache 2.0 (segun base_model) | Apache 2.0 |
| Comportamiento | Uncensored | Con rechazos por defecto | Uncensored |
| Plataforma | Apple Silicon | Multiplataforma | Multiplataforma |

## Limitaciones y advertencias

- Los benchmarks reportados corresponden al modelo padre BF16; no se han verificado sobre esta cuantizacion MLX 8-bit, por lo que puede haber degradacion por cuantizacion no medida.
- Solo soporta ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El comportamiento "uncensored" (abliterated) elimina las negativas por defecto, lo que implica riesgo de generar contenido inapropiado, sesgado o potencialmente danino; el autor declara que el usuario asume toda la responsabilidad legal y etica.
- Riesgo de alucinacion inherente a un modelo de 3B parametros, especialmente en tareas de conocimiento factual y contextos muy largos.
- El contexto de 512K tokens es una declaracion del autor; no se han publicado mediciones independientes de recuperacion en el limite maximo (solo se reporta State-Ledger hasta 16K).
- Restriccion de plataforma: el formato MLX solo funciona en Apple Silicon; no es directamente desplegable en GPUs NVIDIA o AMD sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado por un modelo sin filtros debe evaluarse con controles adicionales en produccion.
- El recuento de parametros no esta verificado y el tamano del repo (4,4 GB) incluye artefactos adicionales ademas de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Modelo padre Uncensored BF16: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- LM Studio: https://lmstudio.ai/
- Auditoria de evaluacion (relativa al repo): ./eval_artifacts/full_benchmarks/eval_audit.json
- Checksums (relativo al repo): ./SHA256SUMS.txt
