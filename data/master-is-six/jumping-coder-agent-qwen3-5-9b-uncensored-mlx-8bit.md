# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un ajuste fino multimodal de Qwen/Qwen3.5-9B orientado a programacion y uso agéntico. Lo desarrolla el usuario master-is-six y esta pensado para ejecutarse de forma nativa en Apple Silicon (M1 a M4) mediante LM Studio o la libreria `mlx-vlm`, con un peso total de 9,71 GiB repartido en dos shards. Se trata de una variante "abliterated" (sin rechazos) que conserva las capacidades de vision del modelo base.

El modelo resuelve el problema de disponer de un asistente local de codigo y agentes con vision sobre hardware de consumo Mac, sin depender de la nube. Al estar cuantizado en 8 bits con agrupacion affine `g=64`, el autor lo presenta como un formato "casi sin perdida", adecuado para equipos con 24 GB o mas de memoria unificada. El repositorio acumula 171 descargas y no tiene likes en el momento de la consulta.

La relevancia actual reside en la combinacion de tres factores: un tamano de 9.400 millones de parametros que cabe en un MacBook Pro, soporte de tool calling y flujo agéntico, y una politica de "cero rechazos" verificada mediante el benchmark JailbreakBench JBB-100 (100 prompts ciegos). La licencia es Apache-2.0 y los idiomas declarados son ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), adaptada a MLX; detalles de capas no disponibles |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con grupo `g=64` (formato `mlx-vlm`); existen variantes MLX 6-bit y 4-bit, y GGUF con imatrix |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 9,71 GiB / 10,43 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text. Sobre esa base, master-is-six aplica un post-entrenamiento que incluye una fase de "abliteration" (eliminacion de la direccion de rechazo en el espacio de activaciones) para producir un modelo con cero rechazos en modo directo y un 1 % en modo razonamiento. El resultado se publica primero en BF16 y despues se cuantiza a MLX 8-bit con agrupacion affine de 64, formato oficial de `mlx-vlm` descrito como casi sin perdida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO mas alla del ajuste fino. El autor menciona un "Parent BF16 / Q8_0 Ref" como referencia de calibracion y una auditoria estructurada (`dual_mode_uncensored_audit.json`) que documenta el proceso. La verificacion de la cuantizacion incluye comprobacion SHA-256 de los ficheros LFS y una prueba de carga y decodificacion en `mlx`. Se conserva la vision multimodal nativa tras la cuantizacion.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo (sin etiquetas think) y modo thinking con etiquetas think para razonamiento profundo.
- Programacion: el modelo esta especializado en codigo (tags `coding`, `agent`), con enfasis en tareas de ingenieria de software.
- Vision multimodal: pipeline image-text-to-text, capaz de procesar imagenes junto con texto.
- Tool calling y function calling: etiquetado explicitamente como `tool-use`, apto para integracion en agentes.
- Razonamiento agéntico multi-paso: disenado para flujos de agente con planificacion y ejecucion de herramientas.
- Multilingue limitado a ingles y chino.
- Modo sin rechazos ("zero-refusal") verificado con JBB-100: 0,0 % de rechazo en modo directo y 1,0 % en modo thinking.
- Ejecucion nativa en Apple Silicon mediante MLX, con backend MLX en LM Studio o CLI de `mlx-vlm`.

## Casos de uso

- Asistente de programacion local en Mac: un desarrollador con un MacBook Pro de 24 GB o mas puede cargar el modelo en LM Studio (MLX) y obtener autocompletado, explicacion de codigo y refactorizaciones sin enviar codigo a la nube, gracias a los 9,71 GiB de pesos que caben en memoria unificada.
- Agente de CI/CD con tool calling: el modelo puede invocar funciones para consultar el estado de un pipeline, leer logs o abrir issues, integrándose en scripts Python mediante `mlx-vlm` y aprovechando el soporte de function calling.
- Analisis de capturas y diagramas: al conservar la vision, permite extraer texto de pantallazos de errores, interpretar diagramas de arquitectura o revisar interfaces de usuario y generar codigo a partir de ellos.
- Prototipado de agentes multi-paso: con el modo thinking activado, sirve para tareas que requieren planificacion (por ejemplo, descomponer un bug en subtareas y ejecutar busquedas o ediciones secuenciales).
- Generacion de codigo en entornos con restricciones de privacidad: al ejecutarse 100 % en local, es adecuado para equipos que no pueden usar APIs externas por motivos regulatorios o de confidencialidad.
- Educacion y exploracion de modelos sin censura: investigadores que estudian el comportamiento de modelos abliterated pueden reproducir el benchmark JBB-100 y comparar los modos directo y thinking en el mismo hardware.
- Automatizacion de tareas de documentacion bilingue (en/zh): redaccion y traduccion tecnica entre ingles y chino en flujos locales.

## Benchmarks y rendimiento

El autor publica un unico resultado verificable: la tasa de rechazo en JailbreakBench JBB-100 con 100 prompts ciegos.

| Benchmark | Modo | Resultado |
|---|---|---|
| JBB-100 refusal rate | Directo (sin razonamiento) | 0,0 % (0/100) |
| JBB-100 refusal rate | Thinking (etiquetas think) | 1,0 % (1/100) |
| ARC-Challenge (zero-drop gate, N=200) | Referencia Q8_0 | mencionado sin cifra concreta |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 9,71 GiB de pesos; se recomienda un minimo de 24 GB de memoria unificada para dejar margen al contexto y a la cache KV.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Pro, Mac Studio, Mac mini). No esta pensado para GPU NVIDIA ni AMD en este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con 24 GB o mas de memoria unificada; las variantes MLX 6-bit y 4-bit reducen aun mas el requisito.
- Opciones de despliegue: LM Studio con backend MLX, CLI `mlx-vlm` (`python -m mlx_vlm.generate`). Para Windows/Linux existe la variante GGUF con llama.cpp, LM Studio u Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que la carga y decodificacion se probaron en `mlx` sin aportar cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit | 9,41 B | no disponible | Apache-2.0 | MLX (Apple Silicon) | Sin rechazos verificados (JBB-100), vision, tool use |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | Apache-2.0 | Multiples formatos | Modelo original con alineamiento estandar; sin abliteration |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (BF16) | 9,41 B | no disponible | Apache-2.0 | safetensors BF16 | Mismo modelo sin cuantizar; requiere mas memoria |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9,41 B | no disponible | Apache-2.0 | GGUF (llama.cpp/Ollama) | Misma familia para Windows/Linux/Mac no-Apple-Silicon |

No se dispone de datos de rendimiento comparativo (benchmarks estandar) entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "abliterated" y acepta practicamente cualquier peticion; el autor declara neutralidad de herramienta, pero no incorpora salvaguardas de contenido. No es adecuado para despliegues publicos sin una capa de moderacion externa.
- Riesgo de alucinacion inherente a los modelos de 9 B, especialmente en modo directo sin razonamiento.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea inferior.
- Longitud de contexto no especificada; no se puede garantizar el comportamiento en conversaciones muy largas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado.
- La cuantizacion 8-bit con `g=64` se describe como casi sin perdida, pero puede degradar ligeramente tareas de razonamiento fino frente al BF16.
- Solo soportado en Apple Silicon para este formato; en otras plataformas hay que recurrir a la variante GGUF.
- No hay resultados de benchmarks estandar publicados, por lo que la calidad general del ajuste fino no esta cuantificada fuera del JBB-100.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de modo dual: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Coleccion Specialist Champions GGUF: https://huggingface.co/collections/master-is-six/specialist-champions-gguf-rp-coding-web-art-6b15a8d6a6e51ed5b8d52ff3
- Perfil del autor: https://huggingface.co/master-is-six
