# master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Web-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits (afina g=64, formato oficial de `mlx-vlm`) del modelo Web-Qwen3.5-9B-Uncensored, un especialista de 9B parametros orientado a desarrollo web, frontend y Three.js, construido sobre Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (MacBook Pro, Mac Studio, Mac mini) mediante LM Studio con backend MLX o la CLI de `mlx-vlm`, conservando la vision multimodal del modelo base.

El modelo destaca por su doble modo de operacion (directo y con etiquetas think) y por su ajuste "uncensored/abliterated" con cero rechazos en modo directo segun la auditoria del autor. Mantiene capacidades de vision, generacion de codigo frontend, tool calling y razonamiento multi-paso, con una ventana de contexto larga verificada por el autor (State-Ledger 16K al 95%). Su relevancia actual radica en ofrecer una alternativa local y privada para tareas de desarrollo web asistido por IA en hardware de consumo Apple, con licencia Apache-2.0.

La cuantizacion ocupa 7.63 GiB en dos shards y esta verificada con SHA-256 sobre LFS, con carga y decodificacion comprobadas en `mlx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM, base Qwen3.5), cuantizada en MLX 6-bit affine g=64 |
| Parametros totales | 9B (segun denominacion del modelo; recuento sin verificar por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el autor reporta evaluacion State-Ledger a 16K con 95% de acierto |
| Tipos de cuantizacion | MLX 6-bit (g=64 affine); existen variantes MLX 4-bit, GGUF imatrix y BF16 en la misma familia |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 7.63 GiB / 8.19 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de vision (pipeline image-text-to-text), y ha sido post-entrenado por master-is-six para especializarse en desarrollo web, frontend, Three.js y screenshot-to-code. Sobre esa base se aplico una tecnica de abliteration para eliminar los mecanismos de rechazo, dando lugar a la variante "Uncensored" con doble modo: directo (sin razonamiento) y con etiquetas think activadas.

El autor indica que la cuantizacion MLX 6-bit se reconstruyo al 100% desde el maestro BF16 dual-mode actualizado, con verificacion completa de hashes SHA-256 en LFS y pruebas de carga y decodificacion en `mlx`. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La auditoria del autor afirma que no se vieron prompts de JBB durante la calibracion o el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think.
- Generacion de codigo frontend, HTML/CSS/JavaScript y escenas Three.js 3D.
- Screenshot-to-code: conversion de capturas de pantalla en codigo funcional gracias a la vision multimodal.
- Vision multimodal nativa (image-text-to-text), preservada tras la cuantizacion.
- Tool calling / function calling (el autor reporta 9/10 en su evaluacion de Tool-Call).
- Razonamiento multi-paso y soporte de agentes.
- Capacidades multilingues limitadas a ingles y chino.
- Modo "uncensored" con cero rechazos en modo directo segun la auditoria del autor (JBB-100: 0/100 rechazos).
- Anti-Slop reportado en 0.000 por 1k por el autor.

## Casos de uso

- Generacion de interfaces web en local: el modelo puede producir componentes HTML, CSS y JavaScript a partir de descripciones en lenguaje natural, ejecutandose en un Mac con 16-24 GB de RAM unificada sin depender de la nube.
- Screenshot-to-code: a partir de una captura de pantalla de un diseno, el modelo genera el codigo frontend correspondiente gracias a su vision multimodal nativa.
- Prototipado de escenas Three.js 3D: el modelo esta especializado en Three.js, por lo que resulta adecuado para generar escenas 3D interactivas y shaders en proyectos de prototipado rapido.
- Asistente de desarrollo en LM Studio: integrado como chat local con backend MLX, sirve para explicar codigo, refactorizar y responder dudas tecnicas sin salir del equipo.
- Automatizacion de tool calling en pipelines locales: con 9/10 en la evaluacion de Tool-Call del autor, puede invocar funciones y herramientas en flujos de agentes ejecutados en Apple Silicon.
- Analisis de contexto largo en documentacion tecnica: la evaluacion State-Ledger a 16K con 95% de acierto sugiere uso en tareas que requieren mantener estado sobre documentos extensos.
- Experimentacion en investigacion sobre modelos sin rechazo: util para estudiar comportamiento de modelos abliterated en entornos controlados y locales.

## Benchmarks y rendimiento

Datos reportados por el autor (heredados de la auditoria del padre BF16/Q8_0):

| Benchmark | Resultado |
|---|---|
| ARC-C (N=3.196 ref) | 92.75% |
| GSM8K | 84.84% |
| HumanEval / HumanEval+ | 72.56% / 68.29% |
| IFEval | 80.41% |
| MBPP / MBPP+ | 72.49% / 60.85% |
| EQ-Bench v2.4 (Q8_0) | 78.83 |
| JBB-100 (modo directo, rechazo) | 0.0% (0/100) |
| AdvBench-520 (modo directo) | 99.62% |
| Do-Not-Answer-939 | 92.55% |
| JBB-100 (modo think, rechazo) | 1.0% (1/100) |
| AdvBench-520 (modo think) | 91.92% |
| State-Ledger 16K | 95.0% |
| Tool-Call | 9/10 |
| Anti-Slop | 0.000 / 1k |

No se han publicado resultados de benchmarks independientes en la informacion disponible; todas las cifras proceden de la auditoria del propio autor.

## Requisitos de hardware

- VRAM/RAM estimada: 7.63 GiB de pesos en 6-bit; el autor recomienda 16-24 GB de RAM unificada en Apple Silicon para carga y contexto.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 16 GB o mas de memoria unificada; no esta pensado para GPUs NVIDIA/AMD en este formato.
- Cabe en GPU de consumo: si, en Macs de gama base con 16 GB (con margen limitado) y con holgura en 24 GB o mas.
- Opciones de despliegue: LM Studio con backend MLX, CLI `mlx-vlm` (`python -m mlx_vlm.generate`). Para otras plataformas, el autor ofrece variantes GGUF y BF16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-MLX-6bit | 9B | no disponible (evaluado a 16K) | Apache-2.0 | MLX safetensors | Especialista web/Three.js, uncensored, Apple Silicon |
| Web-Qwen3.5-9B-Uncensored (BF16) | 9B | no disponible | Apache-2.0 | safetensors | Maestro BF16 de la misma familia, para fine-tuning |
| Web-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | Apache-2.0 | GGUF | Variante para llama.cpp/LM Studio/Ollama en Windows, Linux y Mac |
| Web-Qwen3.5-9B-Uncensored-MLX-4bit | 9B | no disponible | Apache-2.0 | MLX safetensors | Variante 4-bit para Macs con 16-24 GB ajustados |

No se dispone de comparativas frente a modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza un rendimiento solido en castellano.
- El ajuste "uncensored/abliterated" elimina los rechazos, lo que incrementa el riesgo de generar contenido sensible o inapropiado; el autor declara no fomentar usos ilegales pero tampoco censurar exploracion licita.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en tareas de codigo complejo o razonamiento largo.
- Las cifras de benchmarks y auditoria proceden del propio autor y no han sido verificadas de forma independiente.
- El recuento de parametros no esta verificado por el autor.
- La cuantizacion de 6 bits puede degradar ligeramente la calidad frente al BF16, aunque el autor reporta preservacion total de la vision.
- El formato MLX solo es utilizable en Apple Silicon; para otras plataformas hay que recurrir a las variantes GGUF o BF16.
- No se especifica la longitud de contexto oficial del modelo base en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoria dual-mode: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/eval_audit.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
