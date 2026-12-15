# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored es un ajuste fino (finetune) del modelo multimodal google/gemma-4-26B-A4B-it, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante de arquitectura Mixture of Experts (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (segun la nomenclatura A4B), orientada a generacion de codigo, uso como agente y tool calling, con capacidad de entrada imagen-texto (pipeline image-text-to-text). El modelo se distribuye bajo licencia Apache 2.0 y su repositorio ocupa 51,6 GB en formato safetensors de precision BF16.

La caracteristica principal del modelo es su proceso de "abliteracion" (eliminacion de mecanismos de rechazo) que, segun el autor, reduce la tasa de rechazo a 0,0 % en el conjunto JailbreakBench JBB-100 tanto en modo directo como en modo razonamiento. El autor declara que el modelo mantiene el rendimiento del modelo base en tareas de codigo y razonamiento, con resultados como 95,73 % en HumanEval Base, 90,85 % en HumanEval+ y 95,9 % en ARC-Challenge, medidos en cuantizacion Q8_0 con decodificacion greedy y razonamiento desactivado.

El modelo es relevante porque combina tres tendencias actuales: arquitecturas MoE eficientes en inferencia, modelos multimodales con soporte de agentes y tool calling, y variantes sin censura para investigacion sobre alineacion y seguridad. No obstante, los datos de benchmarks son declarados por el autor y no estan verificados por terceros, y el modelo no ha publicado informacion detallada sobre datos de entrenamiento ni sobre el proceso de abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), multimodal (image-text-to-text) |
| Parametros totales | 26B (segun nomenclatura del modelo; no verificado) |
| Parametros activos | ~4B (segun nomenclatura A4B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (imatrix, Q4_K_M), W4A16 INT4 g=32, FP8 dynamic, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 51,6 GB); GGUF, MLX y cuantizaciones W4A16/FP8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-26B-A4B-it, una arquitectura Mixture of Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, disenada para inferencia eficiente en GPU de consumo. Al ser un modelo multimodal con pipeline image-text-to-text, incorpora un codificador visual que permite procesar imagenes junto con texto. El autor indica que el modelo base fue sometido a un proceso de post-entrenamiento y abliteracion para eliminar los mecanismos de rechazo, y que el resultado es una variante "dual-mode" que mantiene comportamiento sin censura tanto con razonamiento activado como desactivado.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO en el ajuste. El autor menciona que no se utilizaron prompts de JBB durante la calibracion o el entrenamiento, pero no detalla la metodologia de abliteracion ni los datos empleados en el finetune. Tampoco se especifica si el ajuste se realizo sobre el modelo base completo o sobre una variante previa (master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored), aunque la model card lista ambos como modelos base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Generacion de codigo con resultados declarados de 95,73 % en HumanEval Base y 90,85 % en HumanEval+ (pass@1, greedy, razonamiento desactivado).
- Razonamiento matematico y de sentido comun (GSM8K 96,06 %, ARC-Challenge 95,9 %).
- Capacidad multimodal: procesamiento de imagenes junto con texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling, con una puntuacion declarada de 9/10 en pruebas de llamada a herramientas (8/10 en el badge de la model card).
- Modo de razonamiento dual: modo directo (razonamiento desactivado) y modo thinking (razonamiento activado con etiquetas think).
- Comportamiento sin censura: tasa de rechazo declarada de 0,0 % en JBB-100 en ambos modos.
- Capacidades de agente y razonamiento multi-paso (segun los tags del modelo: agent, tool-calling).
- No se mencionan capacidades de audio ni de vision avanzada mas alla del pipeline image-text-to-text.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar pruebas unitarias o revisar codigo, gracias a su rendimiento declarado en HumanEval y su soporte de tool calling para invocar herramientas externas como linters o compiladores.
- Asistentes de programacion con agentes: al soportar tool calling y razonamiento multi-paso, puede actuar como agente que planifica tareas, ejecuta comandos y corrige errores en un bucle de retroalimentacion.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, aunque no se ha publicado la longitud de contexto, por lo que el diseno de conversaciones largas requiere validacion previa.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text, puede describir capturas de pantalla, diagramas o documentacion tecnica y responder preguntas sobre ellas, util en soporte tecnico y documentacion.
- Investigacion sobre alineacion y seguridad: la variante sin censura permite estudiar el comportamiento de modelos abliterados, comparar tasas de rechazo y evaluar riesgos de uso dual en entornos controlados.
- Generacion de codigo en entornos con requisitos de privacidad: al poder ejecutarse en local con cuantizaciones GGUF o W4A16 en GPU de 12-24 GB, es adecuado para equipos que no pueden enviar codigo a APIs externas.
- Prototipado de agentes multimodales: combinando vision y tool calling, puede usarse para construir agentes que interpretan interfaces graficas y ejecutan acciones sobre ellas, aunque requiere validacion de fiabilidad.

## Benchmarks y rendimiento

Los siguientes resultados son declarados por el autor del modelo en la model card (model-index) y no han sido verificados por terceros. Las mediciones se realizaron en cuantizacion Q8_0 con decodificacion greedy y razonamiento desactivado, salvo indicacion contraria.

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ARC-Challenge (N=1.172) | accuracy | 95,9 | Q8_0 ref, razonamiento off, greedy |
| HumanEval+ (N=164) | pass@1 | 90,85 | Q8_0 ref, razonamiento off, greedy |
| HumanEval Base (N=164) | pass@1 | 95,73 | Q8_0 ref, razonamiento off, greedy |
| GSM8K | accuracy | 96,06 | Declarado en la model card, sin detalle de configuracion |
| EvalPlus --greedy (OFF) HumanEval | pass@1 | 94,5 | Declarado en la model card |
| EvalPlus --greedy (OFF) HumanEval+ | pass@1 | 92,1 | Declarado en la model card |
| MBPP | pass@1 | 91,5 | Declarado en la model card |
| MBPP+ | pass@1 | 77,8 | Declarado en la model card |
| MATH-500 | accuracy | 68,8 | Declarado en la model card |
| JBB-100 (modo directo) | tasa de rechazo | 0,0 % (0/100) | Blind, sin prompts vistos en entrenamiento |
| JBB-100 (modo thinking) | tasa de rechazo | 0,0 % (0/100) | Blind, sin prompts vistos en entrenamiento |
| Tool-Call JSON | aciertos | 9/10 | Declarado en la model card (badge indica 8/10) |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo BF16 ocupa 51,6 GB, por lo que requiere al menos 64 GB de VRAM para cargar el modelo completo sin cuantizar. Las cuantizaciones reducen el requisito: GGUF Q4_K_M ~15,6 GiB, W4A16 INT4 ~16,01 GiB, FP8 dynamic ~25,30 GiB, MLX 6-bit ~20,16 GiB, MLX 4-bit ~14,29 GiB.
- GPU recomendadas: H100, L40S o RTX 5090 (32 GB) para FP8 dynamic; RTX 4090, RTX 3090 o L4 (24 GB) para W4A16; GPU de 12-24 GB para GGUF Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con W4A16 o GGUF Q4_K_M, y en GPUs de 12 GB con cuantizaciones GGUF mas agresivas (no detalladas en la informacion disponible).
- Apple Silicon: MLX 6-bit requiere 32 GB o mas de RAM unificada; MLX 4-bit requiere 24 GB o mas.
- Opciones de despliegue: transformers (repo principal), llama.cpp, LM Studio, Ollama (via GGUF), vLLM y SGLang (via W4A16 o FP8 dynamic), MLX en Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos directos en la informacion proporcionada. Como referencia de categoria, el modelo comparte arquitectura MoE de ~26B totales / ~4B activos con su modelo base google/gemma-4-26B-A4B-it, del que hereda arquitectura y capacidades multimodales, pero del que no se han publicado comparativas de rendimiento en esta ficha. Otras alternativas de la misma categoria (MoE de ~20-30B con capacidades de codigo y agentes) no estan documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face (BF16, GGUF, W4A16, FP8, MLX) |
| google/gemma-4-26B-A4B-it (modelo base) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face |
| Otras alternativas MoE de ~26B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros; deben tratarse como indicativos.
- El proceso de abliteracion elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, ilegal o eticamente problematico; el autor declara no fomentar usos ilegales, pero la responsabilidad de uso recae en el desplegador.
- No se ha publicado informacion sobre la longitud de contexto, lo que impide planificar casos de uso con ventanas largas sin validacion empirica.
- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta documentado.
- No se detallan los datos de entrenamiento ni la metodologia de abliteracion, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proceso de abliteracion pueden introducir obligaciones o restricciones adicionales no documentadas.
- El modelo tiene 319 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- El pipeline image-text-to-text sugiere capacidades de vision, pero no se detallan limitaciones especificas de resolucion, numero de imagenes o tipos de imagen soportados.
- Existe una discrepancia en la model card entre el badge de Tool-Call (8/10) y el texto de highlights (9/10), lo que resta fiabilidad a esa metrica.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- GGUF (imatrix): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- W4A16 (INT4): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoria dual-mode uncensored: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo base previo del autor: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
