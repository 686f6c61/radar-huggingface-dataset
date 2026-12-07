# j4n4/Onyx-12B-CyberAgent

## Resumen

Onyx-12B-CyberAgent es un modelo de lenguaje denso de 12.000 millones de parametros especializado en ciberseguridad ofensiva y defensiva, con capacidades nativas de tool calling y razonamiento agentico. Lo desarrolla el usuario independiente j4n4 y deriva de una cadena de fine-tuning sobre google/gemma-4-12B-it, pasando por la variante abliterated OBLITERATUS/Gemma-4-12B-OBLITERATED. El modelo se presenta como el hermano "portatil" de su familia, pensado para equipos de 16-32 GB, frente a las variantes Nyx-27B y Vex-35B-A3B del mismo autor.

La propuesta central es un modelo compacto que combina un corpus curado de seguridad (CVE, analisis de exploits, auditoria de codigo, deteccion blue-team) con el protocolo nativo de tool calling de Gemma 4, entrenado mediante LoRA en BF16 completo y fusionado de vuelta a 16 bits. El autor reporta cero rechazos en 6 de 6 pruebas de auditoria de seguridad y 8 de 8 aciertos en tool calling nativo, incluyendo encadenamiento multi-turno, en las tres precisiones MLX publicadas.

Es relevante ahora porque ocupa un nicho poco cubierto: agentes de seguridad ejecutables en hardware de consumo con contexto nativo de 262.144 tokens (el autor corrige un supuesto bug de metadatos de 131.072 del modelo upstream) y licencia Apache 2.0, lo que facilita su integracion en pipelines de pentesting y auditoria sin coste de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma4UnifiedForConditionalGeneration), 48 capas |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (nativo; el autor corrige el metadato upstream de 131.072) |
| Tipos de cuantizacion | BF16 (repo principal); MLX BF16; MLX OptiQ mixta 8/16-bit; MLX OptiQ mixta 6/8/16-bit |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 48 capas con 12.000 millones de parametros, construido sobre la arquitectura Gemma 4 Unified, que soporta entrada image-text-to-text ademas de generacion de texto. El fine-tuning se realizo en BF16 completo (sin cuantizacion de carga) con LoRA de r=16, alpha=16 y dropout 0, lo que supone 65,57 millones de parametros entrenables (0,55% del total), fusionados posteriormente de forma lossless a BF16. El entrenamiento uso enmascaramiento de perdida solo sobre respuestas del modelo y una tasa de aprendizaje coseno de 5e-5 con 5% de warmup, sobre A100-SXM4 de 40 GB con un pico de 27,8 GiB de VRAM.

El dataset curado suma aproximadamente 68,82 millones de tokens de entrenamiento: 98.980 muestras de Vyber07/cyber-security (61,10M tokens, con 885 rechazos filtrados), 8.260 muestras de NousResearch/hermes-function-calling-v1 (7,79M tokens, convertidas al protocolo nativo de Gemma 4) y 334 trayectorias exitosas de cx-cmu/agent_trajectories (1,31M tokens, solo con recompensa >= 1.0, descartando 2.523 ejecuciones fallidas). El split es 98/2 (105.423/2.151 muestras), empaquetado a 8.477 filas sin desperdicio con max_seq_len de 8.192. La validacion muestra una curva monotona decreciente en las 17 evaluaciones, de 1,0356 a 0,8537, sin senales de sobreajuste.

## Capacidades

- Generacion de texto y razonamiento especializado en ciberseguridad: analisis de CVE, explotacion, auditoria de codigo y deteccion blue-team.
- Tool calling nativo con el esquema `<|tool_call>call:...<tool_call|>` de Gemma 4, incluyendo encadenamiento multi-turno de herramientas.
- Comportamiento agentico: razonamiento multi-paso y ejecucion de trayectorias de agente (entrenado con trayectorias de swebench, terminalbench y mcpbench).
- Capacidad multimodal de entrada image-text-to-text heredada de la arquitectura Gemma 4 Unified (segun el pipeline declarado).
- Modelo "abliterated"/uncensored: rechazo reducido por diseno, orientado a tareas ofensivas y defensivas sin bloqueos de seguridad.
- Multilingue limitado: solo ingles declarado.
- Modo thinking desactivado por defecto en las evaluaciones (enable_thinking=False); el autor no documenta el comportamiento con thinking activo.

## Casos de uso

- Auditoria de seguridad automatizada: el modelo puede revisar fragmentos de codigo y configuraciones en busca de vulnerabilidades, apoyandose en su entrenamiento sobre CVE y analisis de exploits y en su contexto de 262K tokens para procesar repositorios completos.
- Pentesting asistido por agente: con tool calling nativo puede encadenar llamadas a escaneres, parsers y ejecutores en un flujo multi-paso, adecuado para entornos de laboratorio y red-team.
- Analisis de deteccion blue-team: generar reglas de deteccion, interpretar telemetria y redactar informes de incidentes a partir de trazas largas, aprovechando la ventana de contexto extendida.
- Automatizacion de respuesta a incidentes: integrado como agente en un SOAR, el modelo puede clasificar alertas, consultar herramientas y proponer contramedidas en un solo bucle agentico.
- Asistente de desarrollo seguro: revision de pull requests en CI/CD con foco en patrones inseguros, inyecciones y malas practicas, usando el soporte de tool calling para consultar bases de datos de vulnerabilidades.
- Formacion y simulacion: generacion de escenarios de ataque y defensa, explicaciones de tecnicas y material de concienciacion, gracias a su perfil sin rechazos.
- Despliegue en portatil para analistas: las variantes MLX OptiQ permiten ejecutar el modelo en Apple Silicon de 16-24 GB a ~25 tok/s, util para trabajo de campo sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica evaluaciones locales (M1 Max 64 GB, mlx-lm 0.32.2, temp=0.0, thinking desactivado), no benchmarks academicos estandar:

| Variante | Tamano en disco | Velocidad generacion | RAM pico | Auditoria seguridad | Tool calling nativo |
|---|---|---|---|---|---|
| MLX-bf16 | 22,21 GiB | 12,85 tok/s | 24,03 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-8bit | 13,94 GiB | 20,30 tok/s | 15,07 GB | 6/6 (100%) | 8/8 (100%) |
| MLX-OptiQ-6bit | 10,93 GiB | 24,77 tok/s | 11,86 GB | 6/6 (100%) | 8/8 (100%) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~24 GB (el repo principal ocupa 22,28 GiB en disco; pico de 24,03 GB en MLX BF16).
- VRAM estimada en cuantizacion 8-bit: ~15 GB; en 6-bit: ~11,9 GB.
- GPU recomendadas: A100-40GB o superior para BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16 justo o 8-bit con holgura.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en BF16 ajustado o 8-bit; en GPUs de 16 GB solo con cuantizaciones de 6-8 bits.
- Apple Silicon: variantes MLX para 16-24 GB (OptiQ-6bit) y 24-32 GB (OptiQ-8bit).
- Opciones de despliegue: transformers, vLLM, SGLang, mlx-lm; el autor menciona compatibilidad con endpoints. No se documenta soporte explicito de llama.cpp, Ollama ni TGI.
- Throughput de referencia: 24,77 tok/s en M1 Max con OptiQ-6bit; 12,85 tok/s en BF16. No hay datos de throughput en GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Onyx-12B-CyberAgent | 12B denso | 262.144 | Ciberseguridad + agentes | Apache 2.0 | HF (repo propio) |
| j4n4/Nyx-27B-CyberAgent | 27,4B denso | no disponible | Ciberseguridad + agentes | no disponible | HF |
| j4n4/Vex-35B-A3B-CyberAgent | 35,1B MoE | no disponible | Ciberseguridad + agentes | no disponible | HF |
| google/gemma-4-12B-it (base) | 12B denso | 131.072 (metadato upstream) | Proposito general | Gemma (terminos propios) | HF |

La comparativa con modelos de ciberseguridad de otros autores no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/uncensored: elimina barreras de rechazo por diseno, lo que implica riesgo real de generar contenido ofensivo, instrucciones de explotacion o material danino; requiere uso controlado y supervision.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera degradado.
- Riesgo de alucinacion en detalles tecnicos (CVE, comandos, exploits) no verificado; el autor no publica evaluaciones de factualidad.
- La licencia es Apache 2.0, pero el modelo base Gemma 4 tiene sus propios terminos de uso que pueden imponer restricciones adicionales; conviene revisar la compatibilidad antes de uso comercial.
- Las evaluaciones son internas (6 y 8 pruebas) y de tamano muy reducido; no constituyen evidencia estadistica solida.
- El contexto nativo de 262K es una correccion del autor sobre el metadato upstream; no hay validacion independiente de que el modelo mantenga calidad a esa longitud.
- Entrenado con solo ~68,8M tokens y una epoca; el conocimiento de ciberseguridad esta acotado al corpus y puede quedar desactualizado respecto a CVE recientes.
- No se documenta soporte de llama.cpp/Ollama ni cuantizaciones GGUF en el repo principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Onyx-12B-CyberAgent
- Variante MLX BF16: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-bf16
- Variante MLX OptiQ 8-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante MLX OptiQ 6-bit: https://huggingface.co/j4n4/Onyx-12B-CyberAgent-MLX-OptiQ-6bit
- Hermano 27B: https://huggingface.co/j4n4/Nyx-27B-CyberAgent
- Hermano 35B MoE: https://huggingface.co/j4n4/Vex-35B-A3B-CyberAgent
- Modelo base abliterated: https://huggingface.co/OBLITERATUS/Gemma-4-12B-OBLITERATED
- Modelo base original: https://huggingface.co/google/gemma-4-12B-it
- Dataset de seguridad: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset de tool calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset de trayectorias de agente: https://huggingface.co/datasets/cx-cmu/agent_trajectories
