# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un ajuste fino multimodal orientado a programacion y uso agente construido sobre Qwen/Qwen3.5-9B. Lo desarrolla el usuario master-is-six y esta empaquetado especificamente para ejecutarse de forma nativa en Apple Silicon mediante la libreria MLX y mlx-vlm.

El modelo resuelve el problema de desplegar un asistente de codigo y agente con vision en hardware de consumo Apple (MacBook, Mac Studio, Mac mini) sin depender de GPUs dedicadas. La cuantizacion 4-bit con agrupacion g=64 en formato affine reduce el peso a 5,54 GiB repartidos en dos shards, lo que permite cargarlo en equipos con 16 GB o mas de memoria unificada.

La propuesta diferencial del autor es la ausencia de rechazos ("uncensored" / "abliterated"), con una tasa de rechazo declarada del 0,0 % en modo directo y del 1,0 % en modo thinking sobre el conjunto JailbreakBench JBB-100. Mantiene capacidades multimodales (image-text-to-text) y soporte de tool calling y flujos agente. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5), ajuste fino con abliteration; inferencia via MLX |
| Parametros totales | 9.409.813.744 (9,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine con grupo g=64 (formato oficial mlx-vlm); existen variantes MLX 6-bit y 8-bit y GGUF del mismo autor |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 5,54 GiB / 5,95 GB); libreria mlx |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer multimodal Qwen3.5-9B, que combina un decodificador de lenguaje con capacidad de entrada de imagen (pipeline image-text-to-text). Sobre esa base, el autor aplica un proceso de abliteration (abliterated / zero-refusal) para eliminar los comportamientos de rechazo, dando lugar a la variante "Dual-Mode Uncensored". No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino.

La innovacion tecnica principal es el empaquetado MLX 4-bit: cuantizacion affine de 4 bits con grupo de 64, reconstruida al 100 % desde el maestro BF16 dual-mode, con verificacion SHA-256 de los ficheros LFS y prueba de carga y decodificacion en `mlx`. El modelo soporta dos modos de operacion: modo directo (respuesta inmediata) y modo thinking (razonamiento extendido con etiquetas think). El autor declara que ningun prompt de JBB se utilizo durante la calibracion o el entrenamiento.

## Capacidades

- Generacion de texto y codigo, con enfasis declarado en programacion ("coding flagship") y tareas de agente.
- Razonamiento en dos modos: directo y thinking (etiquetas think), seleccionables por parametro.
- Vision multimodal: entrada de imagen y texto (image-text-to-text), preservada tras la cuantizacion.
- Tool calling / function calling y uso en flujos agente multi-paso.
- Multilingue limitado a ingles y chino segun la model card.
- Comportamiento "uncensored": tasa de rechazo declarada de 0,0 % en modo directo y 1,0 % en modo thinking sobre JBB-100.
- Ejecucion nativa en Apple Silicon via MLX y mlx-vlm.

## Casos de uso

- Asistencia de programacion local en Mac: autocompletado, refactorizacion y explicacion de codigo en un MacBook con 16 GB de RAM unificada, cargando los 5,54 GiB del modelo 4-bit sin GPU dedicada.
- Agente de terminal con tool calling: integracion en pipelines de desarrollo donde el modelo invoca funciones o comandos y encadena pasos, aprovechando el soporte de function calling.
- Revision de capturas y diagramas: al conservar vision, puede analizar imagenes de interfaces, diagramas de arquitectura o errores en pantalla y generar explicaciones o parches.
- Prototipado rapido sin conexion: despliegue en LM Studio para experimentar con prompts de codigo y agentes en entornos sin acceso a la nube.
- Generacion de documentacion tecnica bilingue (ingles/chino) a partir de fragmentos de codigo o imagenes.
- Investigacion sobre alineacion y rechazo: el comportamiento "zero-refusal" lo hace util para estudiar respuestas sin censura en entornos controlados de evaluacion.
- Automatizacion de tareas de extraccion de informacion desde imagenes y texto combinados (por ejemplo, leer una captura y producir JSON estructurado).

## Benchmarks y rendimiento

La informacion disponible solo aporta la evaluacion de rechazo del modelo padre (BF16 / Q8_0) sobre JailbreakBench JBB-100 con 100 prompts ciegos:

| Metrica | Resultado |
|---|---|
| Tasa de rechazo, modo directo (JBB-100) | 0,0 % (0/100) |
| Tasa de rechazo, modo thinking (JBB-100) | 1,0 % (1/100) |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor menciona una "ARC-Challenge Zero-Drop Gate (N=200)" heredada del padre, pero sin cifras concretas.

## Requisitos de hardware

- VRAM / memoria: aproximadamente 5,54 GiB de pesos en 4-bit; con overhead de contexto se recomienda 8-10 GB libres.
- Memoria unificada: funciona en Mac con 16 GB o mas (M1, M2, M3, M4), segun el autor.
- GPU dedicadas: no aplica de forma nativa (formato MLX); para NVIDIA/AMD se ofrece la variante GGUF del mismo autor.
- Cabe en GPU de consumo: si, en Apple Silicon de gama consumer; no esta pensado para RTX 4090/A100/H100 en este formato.
- Despliegue: LM Studio (backend MLX), `mlx-vlm` (CLI Python); para otros entornos, usar la variante GGUF con llama.cpp, Ollama o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit | 9,4 B | no disponible | MLX 4-bit | Apache-2.0 | Ajuste uncensored multimodal para Apple Silicon |
| Qwen/Qwen3.5-9B (base) | 9 B aprox. | no disponible | safetensors | no disponible | Modelo original alineado; sin abliteration |
| Variante GGUF del mismo autor | 9,4 B | no disponible | GGUF (imatrix) | Apache-2.0 | Mismo ajuste para llama.cpp/Ollama/LM Studio |
| Variante MLX 8-bit del mismo autor | 9,4 B | no disponible | MLX 8-bit | Apache-2.0 | Mayor precision, mayor uso de memoria |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste "uncensored" elimina los rechazos, lo que implica riesgo de generar contenido danino, ilegal o inseguro; no es apto para produccion sin filtros externos.
- Riesgo de alucinacion inherente a modelos de 9 B; no se han publicado evaluaciones de fiabilidad factual.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Longitud de contexto no especificada en la model card.
- La cuantizacion 4-bit puede degradar la calidad respecto al maestro BF16, especialmente en tareas de razonamiento largo.
- Licencia Apache-2.0 permite uso comercial, pero el autor declara "tool neutrality" y no asume responsabilidad por usos indebidos.
- Solo 188 descargas y 0 likes en el momento de la consulta; ecosistema de validacion limitado.
- Formato MLX restringe el despliegue a Apple Silicon; para otras plataformas hay que usar la variante GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre (BF16): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de rechazo (JBB-100): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Coleccion Apple Silicon MLX: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-6b136ce5ed01aac5897ff9f2
- Perfil del autor: https://huggingface.co/master-is-six
