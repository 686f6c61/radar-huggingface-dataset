# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) de un ajuste fino del modelo google/gemma-4-26B-A4B-it. El autor, master-is-six, parte de su propia version BF16 "Uncensored" (abliterated, orientada a eliminar rechazos) y la reempaqueta en formato MLX affine de 4 bits con grupo de 64, pensado para ejecutarse de forma nativa en Mac con 24 GB o mas de memoria unificada. El resultado ocupa 14,29 GiB en tres shards y conserva la capacidad multimodal de vision del modelo base.

El modelo es un MoE de 25.805.936.206 parametros totales con solo 4B activos por token, lo que lo situa en la categoria de modelos grandes pero economicos en computo por inferencia. Esta especializado en generacion de codigo y flujos agenticos (tool calling, razonamiento multi-paso) y mantiene el pipeline image-text-to-text del modelo original. Su propuesta de valor es ofrecer un modelo de codigo y agentes de tamano 26B ejecutable en portatiles Apple sin GPU dedicada.

Es relevante ahora porque combina tres tendencias: cuantizacion agresiva para hardware de consumo, arquitecturas MoE con pocos parametros activos y ajustes "sin rechazo" (uncensored/abliterated) que buscan eliminar las negativas del modelo a peticiones consideradas sensibles. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), multimodal vision-lenguaje |
| Parametros totales | 25.805.936.206 (aprox. 25,8B) |
| Parametros activos | 4B (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, grupo g=64 (formato MLX); existen variantes GGUF, W4A16, FP8 y MLX 6-bit del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards, 14,29 GiB / 15,35 GB |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-26B-A4B-it, un transformer con arquitectura de mezcla de expertos (MoE) en el que solo 4B de los 25,8B parametros se activan por token. El autor aplica sobre el una "abliteracion" (tecnicas de modificacion de direcciones de activacion para eliminar el comportamiento de rechazo) y un post-entrenamiento propio que da lugar a la version BF16 "Uncensored", de la que esta ficha es la cuantizacion MLX 4-bit. La model card menciona un modo dual (directo y con etiquetas think) y afirma que el ajuste se calibro sin exponer prompts del conjunto de evaluacion JBB-100.

La cuantizacion MLX usa 4 bits con escala affine y tamano de grupo 64, el formato oficial de mlx-vlm, y se verifico mediante carga y decodificacion en MLX, con comprobacion SHA-256 de los ficheros LFS. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La naturaleza multimodal (image-text-to-text) se hereda del modelo base, aunque la model card no documenta el entrenamiento de vision.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo "thinking" con etiquetas think.
- Generacion de codigo: la model card reporta HumanEval 95,73% y HumanEval+ 90,85% en los benchmarks oficiales del autor.
- Razonamiento matematico y de logica (ARC-C 95,9% reportado).
- Vision: pipeline image-text-to-text, capacidad multimodal conservada tras la cuantizacion.
- Tool calling / function calling: telemetria reportada de 8/10 en pruebas de llamada a herramientas.
- Flujos agenticos multi-paso, orientado a tareas de codigo y automatizacion.
- Multilingue limitado a ingles y chino.
- Comportamiento "sin rechazo" declarado (0,0% de rechazo en JBB-100 tanto en modo directo como en modo thinking, segun el autor).

## Casos de uso

- Asistente de codigo local en Mac: un desarrollador con MacBook Pro de 24 GB puede ejecutar el modelo via LM Studio (MLX) para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, gracias a su tamano de 14,29 GiB y sus 4B parametros activos.
- Agente de automatizacion de tareas: el soporte de tool calling y razonamiento multi-paso permite encadenar llamadas a APIs y ejecutar pipelines de CI/CD locales en un entorno controlado.
- Revision de codigo con contexto visual: al conservar vision, puede analizar capturas de pantalla de errores, diagramas de arquitectura o interfaces junto con el codigo correspondiente.
- Prototipado rapido de aplicaciones agenticas en Apple Silicon: usar mlx-vlm o LM Studio para iterar sobre prompts y flujos sin infraestructura GPU dedicada.
- Generacion de tests y documentacion tecnica: el rendimiento reportado en HumanEval y MBPP lo hace adecuado para producir pruebas unitarias y docstrings en proyectos de software.
- Investigacion sobre alineacion y comportamiento de rechazo: el modo dual y la abliteracion permiten estudiar como varia la tasa de rechazo entre modos directo y thinking en un modelo de 26B ejecutable en local.
- Procesamiento de documentacion tecnica bilingue ingles-chino: traduccion y resumen de manuales y articulos en esos dos idiomas.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| ARC-C | 95,9% |
| HumanEval | 95,73% |
| HumanEval+ | 90,85% |
| EvalPlus --greedy (Q5_K_M, OFF): HE | 94,5% |
| EvalPlus --greedy (Q5_K_M, OFF): HE+ | 92,1% |
| MBPP | 91,5% |
| MBPP+ | 77,8% |
| JBB-100 (modo directo, sin rechazo) | 100,0% |
| JBB-100 (modo thinking, sin rechazo) | 100,0% |
| Tool-Call | 8/10 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria: 14,29 GiB de pesos en 4 bits; se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon para dejar margen al contexto y a la cache KV.
- GPU: exclusivamente Apple Silicon (M1, M2, M3, M4) con backend MLX; no esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada (MacBook Pro, Mac Studio, Mac mini).
- Opciones de despliegue: LM Studio con backend MLX y la CLI de mlx-vlm (python -m mlx_vlm.generate). Para otras plataformas existen variantes GGUF (llama.cpp, Ollama), W4A16 y FP8 del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8B totales / 4B activos | no disponible | Apache-2.0 | MLX 4-bit en HF |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8B totales / 4B activos | no disponible | Apache-2.0 | BF16 en HF |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF | 25,8B totales / 4B activos | no disponible | Apache-2.0 | GGUF en HF |
| google/gemma-4-26B-A4B-it (base) | 25,8B totales / 4B activos | no disponible | Apache-2.0 | HF |

No se dispone de datos de rendimiento de modelos de terceros para una comparativa cuantitativa fiable; los unicos resultados disponibles son los del propio autor.

## Limitaciones y advertencias

- La abliteracion y el ajuste "uncensored" eliminan los rechazos del modelo, lo que implica un riesgo elevado de generar contenido danino, ilegal o inseguro sin filtros; el autor declara neutralidad de herramienta pero no ofrece garantias.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion a 4 bits, que puede degradar la precision respecto al BF16.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada en la informacion disponible.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4 puede estar sujeto a terminos adicionales de Google que conviene revisar antes de desplegar en produccion.
- Formato exclusivo para Apple Silicon; no es portable directamente a GPU NVIDIA sin recurrir a las variantes GGUF, W4A16 o FP8.
- La model card no documenta sesgos conocidos ni la composicion del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Version BF16 fuente: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Version W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Version FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Version MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria de modo dual: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- LM Studio: https://lmstudio.ai/
- mlx-vlm: no disponible en la informacion proporcionada
