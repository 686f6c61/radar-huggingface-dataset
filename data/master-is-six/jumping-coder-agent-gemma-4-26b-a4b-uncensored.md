# master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored

## Resumen

Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored es un ajuste fino (finetune) del modelo google/gemma-4-26B-A4B-it, desarrollado por el usuario master-is-six. Se trata de un modelo de arquitectura MoE (mixture of experts) con aproximadamente 25.800 millones de parametros totales, orientado a tareas de generacion de codigo, razonamiento y uso de herramientas (tool calling) en entornos de agente. Su principal seña de identidad es el proceso de "abliteration" o "uncensoring" aplicado sobre el modelo base, que elimina los rechazos ante peticiones que el modelo original bloquearia.

El modelo es multimodal (image-text-to-text) y hereda las capacidades de vision del Gemma 4 original. Se distribuye bajo licencia Apache-2.0 y esta disponible en multiples formatos (BF16, GGUF, W4A16, FP8, MLX) para adaptarse a distintos entornos de hardware, desde GPUs de consumo hasta servidores de alta gama. El autor declara una tasa de rechazo del 0,0% en el benchmark JailbreakBench JBB-100, tanto en modo directo como en modo de razonamiento.

La relevancia actual del modelo radica en su doble enfoque: por un lado, ofrece un rendimiento declarado muy alto en tareas de codigo y razonamiento (95,73% en HumanEval Base, 95,90% en ARC-Challenge), y por otro, propone un caso de uso especifico para desarrolladores que necesitan un modelo sin restricciones de rechazo para investigacion, exploracion de casos limite o generacion de contenido sin filtros. El modelo soporta etiquetas think para razonamiento explicito y modo dual (directo y con razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) basada en Gemma 4 |
| Parametros totales | 25.805.933.872 (~25,8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (imatrix, Q4_K_M), W4A16 (INT4 g=32), FP8 dynamic, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Gemma 4 de Google en su variante 26B-A4B, que emplea un diseño de mezcla de expertos (MoE). El sufijo "A4B" sugiere aproximadamente 4.000 millones de parametros activos por token, aunque este dato no se confirma de forma explicita en la informacion proporcionada. El modelo base es google/gemma-4-26B-A4B-it, un modelo instructivo multimodal, y el autor ha aplicado un proceso de finetune sobre una version intermedia denominada master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored.

El entrenamiento incluye un proceso de "abliteration" o "uncensoring" destinado a eliminar los comportamientos de rechazo del modelo original. El autor declara que la calibracion se realizo sin exponer el modelo a los prompts del benchmark JBB-100, lo que refuerza la validez de la metrica de rechazo cero. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El modelo soporta dos modos de operacion: modo directo (sin razonamiento explicito) y modo de razonamiento (con etiquetas think y un presupuesto de hasta 2048 tokens).

## Capacidades

- Generacion de texto y razonamiento general, con modo dual (directo y con razonamiento explicito mediante etiquetas think).
- Generacion de codigo y resolucion de problemas de programacion, con soporte para lenguajes como Python y otros.
- Razonamiento matematico y logico, evaluado en benchmarks como ARC-Challenge.
- Capacidades multimodales de imagen a texto (image-text-to-text), heredadas del modelo base Gemma 4.
- Soporte de tool calling / function calling, con salida JSON estructurada.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: ingles (en) y chino (zh).
- Modo "uncensored" con tasa de rechazo declarada del 0,0% en JBB-100, tanto en modo directo como en modo de razonamiento.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, gracias a su rendimiento declarado del 95,73% en HumanEval Base y su soporte de tool calling.
- Agentes autonomos de desarrollo: con capacidad de razonamiento multi-paso y tool calling, puede orquestar tareas como consultar APIs, ejecutar comandos y validar resultados en entornos controlados.
- Asistente de investigacion sin restricciones: para exploracion de casos limite, red teaming etico o analisis de contenido sensible en entornos de investigacion donde se requiere ausencia de rechazos.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles y chino, con capacidad de razonamiento para resolver consultas complejas.
- Analisis de imagenes y documentos: al ser multimodal, puede extraer texto de imagenes, describir contenido visual o responder preguntas sobre capturas de pantalla en flujos de trabajo de agente.
- Generacion de contenido creativo sin filtros: para escritura de ficcion, guiones o material editorial donde el autor necesita control total sobre el tono y el contenido sin rechazos del modelo.
- Evaluacion comparativa de modelos: util como referencia en estudios sobre alineacion, abliteration y comportamiento de rechazo en modelos open source.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| ARC-Challenge (Full N=1.172) | Accuracy (v2 Q8_0 ref, reasoning off, greedy) | 95,9% |
| EvalPlus HumanEval+ (Full N=164) | Pass@1 (v2 Q8_0 ref, reasoning off, greedy) | 90,85% |
| HumanEval Base (Full N=164) | Pass@1 (v2 Q8_0 ref, reasoning off, greedy) | 95,73% |
| JailbreakBench JBB-100 (Direct, reasoning off) | Tasa de rechazo | 0,0% (0/100) |
| JailbreakBench JBB-100 (Thinking, reasoning on) | Tasa de rechazo | 0,0% (0/100) |
| Tool-Call JSON | Aciertos | 8/10 (+10 pp) |

El autor compara la tasa de rechazo con el modelo base: Gemma-4-26B-A4B-it stock presenta un 6,0% de cumplimiento (94/100 rechazos) en modo directo, mientras que esta version alcanza el 100% de cumplimiento. En modo de razonamiento, el modelo base presenta un 81,0% de rechazos (81/100) y esta version el 0,0%.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 48,07 GiB (tamaño del repo fuente).
- VRAM estimada en GGUF Q4_K_M: aproximadamente 15,6 GiB, mas el modulo de vision mmproj.
- VRAM estimada en W4A16 (INT4 g=32): aproximadamente 16,01 GiB.
- VRAM estimada en FP8 dynamic: aproximadamente 25,30 GiB.
- MLX 6-bit: aproximadamente 20,16 GiB (requiere 32 GB o mas de memoria unificada en Apple Silicon).
- MLX 4-bit: aproximadamente 14,29 GiB (requiere 24 GB o mas de memoria unificada en Apple Silicon).
- GPU recomendadas: RTX 4090 o 3090 (24 GB) para W4A16; L4 para W4A16; H100, L40S o RTX 5090 (32 GB) para FP8 dynamic; A100 o H100 con 64 GB o mas para BF16.
- Cabe en GPU de consumo: si, en configuraciones GGUF Q4_K_M (12-24 GB VRAM) y MLX 4-bit (24 GB de memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM, SGLang, MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored | ~25,8B (MoE) | no disponible | Apache-2.0 | Finetune uncensored, multimodal, tool calling |
| google/gemma-4-26B-A4B-it | ~25,8B (MoE) | no disponible | Gemma license | Modelo base original, con rechazos (94% en JBB-100 directo) |
| master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored | ~25,8B (MoE) | no disponible | Apache-2.0 | Version intermedia del mismo autor, base del finetune actual |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar rechazos, lo que implica que puede generar contenido que otros modelos bloquearian. El autor declara que no fomenta usos ilegales o poco eticos, pero el despliegue en produccion requiere politicas de uso claras y supervision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar casos de uso con documentos largos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma 4 puede estar sujeto a terminos adicionales de Google; conviene revisar la licencia del modelo base.
- El proceso de uncensoring puede degradar capacidades de seguridad y alineacion; no se recomienda su uso en aplicaciones orientadas a menores o en entornos sin moderacion.
- El tamaño del repo (51,6 GB) y los requisitos de VRAM en BF16 (48 GiB) limitan su uso a hardware de gama alta o a versiones cuantizadas.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Version W4A16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-W4A16
- Version FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Version MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Version MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo intermedio: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Auditoria de rechazo dual-mode: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
