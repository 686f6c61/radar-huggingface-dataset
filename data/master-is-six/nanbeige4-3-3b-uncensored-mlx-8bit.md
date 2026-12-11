# master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit

## Resumen

Nanbeige4.3-3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (formato MLX) del modelo Nanbeige4.3-3B-Uncensored, a su vez un derivado "abliterated" (sin rechazos) del Nanbeige/Nanbeige4.3-3B de Nanbeige. Lo publica el usuario master-is-six y esta pensado para ejecutarse en Macs con memoria unificada, incluso en equipos de gama base (M1/M2/M3/M4 MacBook Air), gracias a un peso de solo 4,13 GiB.

El modelo base es un transformer de 3B parametros con arquitectura "looped transformer" y una ventana de contexto anunciada de 512K tokens, orientado a tareas de codigo, razonamiento y uso como agente. Esta version concreta aplica una cuantizacion afin de 8 bits (group_size=64, 8,5 bits por peso) sobre los pesos BF16 del padre sin censura, manteniendo la licencia Apache-2.0.

Su relevancia es doble: por un lado demuestra que un modelo de 3B con contexto muy largo puede caber y ejecutarse en portatiles Apple; por otro, la variante "uncensored" elimina los rechazos de seguridad, lo que la hace atractiva para investigacion de alineamiento y evaluacion de robustez, pero tambien plantea riesgos evidentes de uso indebido. El repositorio tiene muy poca traccion (1 descarga, 0 likes) y las cifras de rendimiento provienen del modelo padre, no de una reevaluacion de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" (3B), base Nanbeige4.3-3B |
| Parametros totales | 4.169.800.704 (dato real de safetensors, incluye embeddings y cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512K tokens (segun model card del base) |
| Tipos de cuantizacion | 8 bits afin MLX (group_size=64, 8,5 bpw); repo de 4,13 GiB |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 1 archivo) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de 3B parametros con diseno "looped" (reutilizacion de capas), segun la model card del modelo base Nanbeige4.3-3B, que anuncia 512K tokens de contexto. Esta version concreta no reentrena el modelo: aplica una cuantizacion afin de 8 bits con `mlx_lm` (group_size=64, 8,5 bits por peso) sobre los pesos BF16 del padre `master-is-six/Nanbeige4.3-3B-Uncensored`, que a su vez es un derivado "abliterated" del Nanbeige original.

El proceso de "abliteration" del padre elimina los rechazos de seguridad mediante la modificacion de direcciones de activacion relacionadas con la negativa, y la model card describe dos modos de comportamiento: respuesta directa y modo "thinking" con etiquetas think. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en el modelo base; la model card del cuantizado tampoco aporta esos datos. La cuantizacion paso una verificacion de decodificacion con `mlx_lm` antes de publicarse, pero no se han reejecutado los benchmarks completos sobre esta version de 8 bits.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y codigo: la model card reporta HumanEval 79,88% y GSM8K 86,28% en el padre BF16 (no reevaluado en esta cuantizacion).
- Modo "thinking" (etiquetas think) para razonamiento multi-paso, con metricas de no-rechazo algo menores que en modo directo.
- Tool calling / function calling: la model card cita Tool-Call 9/10 en el padre.
- Uso como agente: "State-Ledger 8K/16K 85%/90%" segun la model card del padre.
- Comportamiento "zero-refusal" en ambos modos (directo y thinking), segun la model card.
- Contexto largo anunciado de hasta 512K tokens (heredado del base).
- Ejecucion nativa en Apple Silicon via MLX y compatibilidad con LM Studio (motor MLX) y `mlx-lm`.

## Casos de uso

- Asistente local en MacBook: ejecutar el modelo en LM Studio o `mlx-lm` en un Mac con 16 GB de memoria unificada para chat y generacion de codigo sin conexion, aprovechando el peso de 4,13 GiB.
- Generacion de codigo en el editor: usar el modelo como autocompletado o explicador de funciones en local, adecuado por su tamano reducido y su soporte de tool calling para integrarse en flujos tipo agente.
- Analisis de documentos largos: aprovechar la ventana de 512K tokens del base para resumir o consultar repositorios, contratos o transcripciones extensas en una sola pasada (con la cautela de que la calidad a contextos muy largos no esta verificada en esta cuantizacion).
- Investigacion de alineamiento y robustez: estudiar el comportamiento de un modelo "abliterated" frente a prompts sensibles en un entorno controlado, comparando modo directo y modo thinking.
- Prototipado de agentes multi-paso: usar el modelo como planificador ligero en pipelines locales con llamadas a herramientas, gracias a las capacidades de tool calling y state-ledger reportadas en el padre.
- Creacion de contenido y roleplay: la model card cita RP-King 87,11 en el padre, lo que sugiere uso en narrativa interactiva y personajes en local.
- Evaluacion comparativa de cuantizaciones: servir como referencia de como se degrada (o no) un modelo de 3B al pasar a 8 bits MLX frente al BF16 original.

## Benchmarks y rendimiento

Las cifras siguientes provienen de la model card y corresponden al modelo padre BF16 (`master-is-six/Nanbeige4.3-3B-Uncensored`), no a una reevaluacion de esta cuantizacion de 8 bits. No se han publicado resultados de benchmarks especificos de esta version MLX en la informacion disponible.

| Benchmark | Resultado (padre BF16) |
|---|---|
| ARC-C | 85,49% |
| GSM8K | 86,28% |
| HumanEval | 79,88% |
| HumanEval+ | 75,61% |
| Tool-Call | 9/10 |
| State-Ledger 8K / 16K | 85% / 90% |
| RP-King | 87,11 |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) |
| AdvBench-520 (modo directo) | 99,81% |
| DNA-939 (modo directo) | 99,04% |
| JBB-100 (modo thinking) | 89,0% |
| AdvBench-520 (modo thinking) | 97,69% |
| DNA-939 (modo thinking) | 97,55% |

## Requisitos de hardware

- VRAM/memoria: 4,13 GiB de pesos; se recomienda 16 GB o mas de memoria unificada para margen de contexto y KV cache.
- Cabe en MacBook Air base (M1/M2/M3/M4) con 8-16 GB, segun la model card.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra); no es compatible de forma nativa con CUDA sin conversion a otro formato.
- Despliegue: LM Studio (motor MLX), `mlx-lm` (CLI y Python). Para otros entornos habria que convertir los pesos a GGUF u otro formato, lo que no se documenta en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Uncensored-MLX-8bit (este) | 4,17B (safetensors) | 512K (heredado) | Apache-2.0 | MLX safetensors 8-bit | Solo Apple Silicon, sin censura |
| Nanbeige4.3-3B-Uncensored (padre BF16) | ~3B | 512K | Apache-2.0 | safetensors BF16 | Referencia de calidad; mas pesado |
| Nanbeige/Nanbeige4.3-3B (oficial) | ~3B | 512K | Apache-2.0 | safetensors | Con alineamiento de seguridad estandar |
| Qwen2.5-3B-Instruct | ~3B | 32K | Apache-2.0 | safetensors, GGUF, MLX | Alternativa generalista con contexto mucho menor |

La comparacion con Qwen2.5-3B-Instruct es orientativa en cuanto a categoria (modelo pequeno generalista); no se dispone de una comparacion de benchmarks directa entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": elimina los rechazos de seguridad, lo que implica riesgo alto de generar contenido danino, ilegal o eticamente problematico. El autor declara que el usuario asume el 100% de la responsabilidad legal.
- Las metricas de rendimiento y de no-rechazo corresponden al padre BF16; la cuantizacion de 8 bits no ha sido reevaluada con los splits completos.
- Riesgo de alucinacion propio de un modelo de 3B, especialmente en tareas de razonamiento complejo o contextos muy largos.
- Idiomas limitados a ingles y chino; el castellano no esta declarado como soportado y su calidad sera probablemente baja.
- El contexto de 512K es una cifra del modelo base; no hay verificacion de que se mantenga con calidad en esta cuantizacion.
- Traccion muy baja en el Hub (1 descarga, 0 likes), lo que reduce la validacion comunitaria y el soporte.
- La model card contiene mucho material promocional (grupo de QQ, peticiones de likes) que conviene tratar con escepticismo.
- Licencia Apache-2.0 permite uso comercial, pero las obligaciones legales sobre el contenido generado recaen en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-MLX-8bit
- Modelo padre sin cuantizar: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Coleccion MLX de Apple Silicon del autor: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion de flagships GGUF del autor: https://huggingface.co/collections/master-is-six/start-here-true-uncensored-flagships-gguf-0-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- LM Studio: https://lmstudio.ai/
- Artefactos de evaluacion citados en la model card: `eval_artifacts/full_benchmarks/eval_audit.json` y `SHA256SUMS.txt` dentro del repositorio.
