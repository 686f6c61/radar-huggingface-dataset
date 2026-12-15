# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un modelo derivado de google/gemma-4-26B-A4B-it, publicado por el usuario master-is-six. Se trata de un modelo de mezcla de expertos (MoE) con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token, orientado a generacion de codigo, uso agente y tareas multimodales de imagen y texto. El modelo base ha sido sometido a un post-entrenamiento de tipo abliteration para eliminar los rechazos (zero-refusal) en dos modos de operacion, con y sin razonamiento.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar localmente un modelo MoE multimodal de 26B en Macs con 24 GB o mas de memoria unificada, manteniendo la vision nativa y con un peso de 14,29 GiB repartido en tres shards. El autor reporta metricas de evaluacion heredadas del modelo padre en BF16/Q8_0, incluyendo resultados de codigo, matematicas y una auditoria de rechazo sobre JailbreakBench.

Es importante senalar que los datos de benchmarks y de auditoria provienen del autor del modelo y no han sido verificados de forma independiente; ademas, la cuantizacion a 4 bits puede degradar ligeramente el rendimiento respecto al modelo padre en precision completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B (segun el nombre del modelo; no verificado) |
| Parametros activos | A4B, aproximadamente 4B activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size g=64 (formato oficial mlx-vlm); existen variantes GGUF, W4A16, FP8 dynamic y MLX 6-bit del mismo autor |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (3 shards, 14,29 GiB / 15,35 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, una arquitectura MoE de 26B parametros totales con unos 4B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 4B pese a la capacidad total. La variante publicada por master-is-six anade un post-entrenamiento de abliteration orientado a reducir a cero la tasa de rechazo, con dos modos de operacion: modo directo (sin razonamiento) y modo de razonamiento (etiquetas think). Segun la model card, no se vieron prompts de JBB durante la calibracion ni el entrenamiento.

La cuantizacion MLX 4-bit se reconstruyo a partir del maestro BF16 dual-mode del autor, con cuantizacion affine de grupo g=64 en el formato oficial de mlx-vlm. El autor indica que se verifico la carga y decodificacion en MLX y la integridad SHA-256 de los ficheros LFS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo de razonamiento (etiquetas think).
- Generacion de codigo, con resultados reportados en HumanEval, HumanEval+, MBPP y MBPP+.
- Razonamiento matematico, con resultados reportados en GSM8K y MATH-500.
- Capacidades multimodales de imagen y texto (pipeline image-text-to-text, vision nativa preservada en la cuantizacion MLX).
- Soporte de tool calling y function calling; el autor reporta 9/10 en una prueba de Tool-Call.
- Uso agente y razonamiento multi-paso, segun la orientacion del modelo (agent, coding).
- Capacidades multilingues limitadas a ingles y chino.
- Modo sin censura (zero-refusal) en ambos modos de operacion, con tasa de rechazo reportada del 0,0% en JBB-100.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo de trabajo con tool calling, ejecutandose en LM Studio o mlx-vlm sobre Apple Silicon con 24 GB o mas de memoria unificada, sin enviar codigo a la nube.
- Agente autonomo de desarrollo: gracias a su soporte de tool calling y razonamiento multi-paso, puede encadenar llamadas a herramientas (lectura de ficheros, ejecucion de tests, consultas a API) en pipelines de CI/CD locales.
- Analisis de capturas y diagramas: al conservar la vision nativa, puede describir imagenes, extraer texto de capturas o interpretar diagramas de arquitectura junto con preguntas en texto.
- Atencion al cliente y soporte tecnico en ingles o chino: el modelo puede mantener conversaciones multi-turno; la longitud de contexto no esta documentada, por lo que conviene validar el limite real antes de produccion.
- Generacion de codigo en produccion con requisitos de contenido permisivo: su modo zero-refusal lo hace adecuado para entornos de investigacion o red teaming donde se necesita evaluar respuestas sin filtros de rechazo.
- Prototipado de aplicaciones multimodales en local: con mlx-vlm se puede integrar en scripts Python para tareas de imagen-texto sin depender de servicios externos.
- Evaluacion comparativa de modelos abliterados: sirve como referencia para estudiar el efecto de la abliteration sobre calidad y seguridad en un MoE de 26B.

## Benchmarks y rendimiento

Los siguientes datos provienen de la model card del autor y se presentan como telemetria heredada del modelo padre en BF16/Q8_0; no han sido verificados de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| ARC-C (N=3.196 Ref) | 95,90% |
| GSM8K | 96,06% |
| HumanEval | 95,73% |
| HumanEval+ | 90,85% |
| EvalPlus --greedy (OFF) HE | 94,5% |
| EvalPlus --greedy (OFF) HE+ | 92,1% |
| MBPP | 91,5% |
| MBPP+ | 77,8% |
| MATH-500 | 68,8% |
| JBB-100 (Direct OFF) | 100,0% (0% rechazo) |
| JBB-100 (Thinking ON) | 100,0% (0% rechazo) |
| Tool-Call | 9/10 |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 4-bit en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el peso ocupa 14,29 GiB (15,35 GB) en 3 shards; el autor recomienda Mac con 24 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 24 GB o mas de memoria unificada. Para las variantes no MLX del mismo autor se mencionan GPU de 24 GB (W4A16) y servidores Hopper/Ada (FP8 dynamic).
- Cabe en GPU de consumo: si, en Macs Apple Silicon con 24 GB o mas de RAM unificada. No esta indicado para GPU NVIDIA de consumo en esta variante MLX.
- Opciones de despliegue: LM Studio (MLX), mlx-vlm; el mismo autor ofrece variantes GGUF para llama.cpp, LM Studio y Ollama, W4A16 para vLLM/SGLang y FP8 dynamic para servidores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 26B totales, ~4B activos | no disponible | Benchmarks reportados por el autor (ver tabla) | Apache-2.0 | Hugging Face, MLX |
| google/gemma-4-26B-A4B-it | 26B totales, ~4B activos | no disponible | No disponible en esta ficha | Apache-2.0 (segun el tag del modelo) | Hugging Face |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 26B totales, ~4B activos | no disponible | Base de los benchmarks reportados | Apache-2.0 | Hugging Face |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | 26B totales, ~4B activos | no disponible | No disponible | Apache-2.0 | Hugging Face, llama.cpp/Ollama |

La comparativa se limita a las variantes del mismo autor y al modelo base, ya que no se han proporcionado datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Los benchmarks y la auditoria de rechazo son datos del autor y no han sido verificados de forma independiente.
- La cuantizacion a 4 bits puede reducir la calidad respecto al modelo padre en BF16, especialmente en tareas de razonamiento y codigo.
- La abliteration elimina los rechazos, lo que implica un riesgo elevado de generar contenido danino o inapropiado; el autor declara que no fomenta usos ilegales o no eticos, pero el modelo no aplica filtros.
- Idiomas limitados a ingles y chino; no hay soporte documentado para castellano.
- La longitud de contexto no esta disponible, lo que dificulta planificar aplicaciones de contexto largo.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26B-A4B-it.
- El modelo esta orientado a Apple Silicon (MLX); para otros entornos hay que usar las variantes GGUF, W4A16 o FP8 del mismo autor.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- El numero de descargas (252) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Auditoria dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
