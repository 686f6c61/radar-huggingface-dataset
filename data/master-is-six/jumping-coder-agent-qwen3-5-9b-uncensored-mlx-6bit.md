# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon (formato MLX) de un modelo multimodal de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B. Lo publica el usuario master-is-six dentro de su serie "Jumping" y esta orientado a generacion de codigo, uso como agente y tool calling, con soporte de vision integrado (pipeline image-text-to-text). El modelo ha sido sometido a un proceso de "abliteration" para eliminar los rechazos (zero-refusal) en dos modos: directo y con razonamiento activado.

La relevancia de esta publicacion radica en que ofrece una version cuantizada especificamente para Mac con memoria unificada (16-24 GB o mas), manteniendo las capacidades multimodales del modelo base y un tamano de pesos de 7,63 GiB repartidos en dos shards. El autor reporta cifras de evaluacion heredadas del modelo padre en BF16/Q8_0, incluyendo ARC-C 93,60 %, GSM8K 90,07 %, HumanEval 81,10 % y una tasa de rechazo del 0,0 % en modo directo y del 1,0 % en modo con razonamiento sobre JailbreakBench JBB-100.

La licencia declarada es Apache-2.0, lo que facilita el uso comercial y la modificacion, aunque conviene revisar las condiciones del modelo base Qwen3.5-9B. El modelo se distribuye via Hugging Face con libreria `mlx` y etiqueta de idiomas en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) derivado de Qwen3.5-9B; detalles internos no disponibles |
| Parametros totales | 9B (segun nombre del modelo y base_model; no verificado en la ficha) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit, group size 64, affine (formato oficial `mlx-vlm`); existen variantes 4-bit y 8-bit en la misma serie |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 2 shards, 7,63 GiB / 8,19 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX 6-bit de `master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored`, que a su vez parte de `Qwen/Qwen3.5-9B`. La cuantizacion emplea el formato affine de 6 bits con group size 64 propio de `mlx-vlm`, lo que permite cargar el modelo en Apple Silicon de forma nativa. El pipeline declarado es `image-text-to-text`, lo que implica que el modelo conserva la torre de vision del modelo base; el autor afirma que la capacidad de vision se mantiene al 100 % respecto al padre.

El post-entrenamiento del modelo padre incluye un proceso de abliteration orientado a reducir rechazos, con dos modos de operacion: directo (razonamiento desactivado) y con modo de razonamiento activado (etiquetas think). El autor reporta que no se emplearon prompts de JBB durante la calibracion o el entrenamiento del proceso de abliteration. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con razonamiento extendido (etiquetas think).
- Generacion de codigo: el autor reporta resultados en HumanEval (81,10 %), HumanEval+ (75,61 %), MBPP (79,37 %) y MBPP+ (67,99 %).
- Razonamiento matematico: GSM8K 90,07 % y MATH-500 68,8 % segun las cifras heredadas del padre.
- Soporte de tool calling / function calling: el autor reporta 10/10 en Tool-Call.
- Capacidades de agente y razonamiento multi-paso, segun la orientacion "Agent" del nombre y las etiquetas.
- Capacidades multimodales de vision (image-text-to-text), preservadas respecto al modelo base.
- Multilingue limitado a ingles y chino.
- Modo "uncensored" con tasas de rechazo muy bajas reportadas por el autor (0,0 % en directo, 1,0 % con razonamiento sobre JBB-100).

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede integrarse en editores o terminales mediante `mlx-vlm` o LM Studio para autocompletar, explicar y refactorizar codigo en equipos Apple Silicon con 16-24 GB de RAM unificada, aprovechando su tamano de 7,63 GiB.
- Agente autonomo con tool calling: gracias al soporte de function calling y razonamiento multi-paso, puede orquestar llamadas a APIs, busquedas o ejecucion de comandos en flujos de automatizacion local.
- Analisis de imagenes y documentos tecnicos: al conservar la torre de vision, permite describir capturas de pantalla, diagramas de arquitectura o errores en consolas y generar codigo o explicaciones a partir de ellas.
- Prototipado rapido de pipelines de IA en local: desarrolladores que quieran probar un VLM de 9B sin depender de la nube pueden desplegarlo con `mlx-vlm` y evaluar comportamiento antes de escalar a modelos mayores.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse completamente en local en Apple Silicon, es adecuado para tareas donde el codigo no puede salir del equipo.
- Evaluacion de modelos "uncensored" para investigacion: investigadores que estudien tasas de rechazo, sesgos o comportamiento de abliteration pueden usar esta variante como referencia reproducible en formato MLX.
- Chat multimodal de proposito general en ingles y chino: conversaciones multi-turno con entrada de imagen para asistencia tecnica o educativa.

## Benchmarks y rendimiento

Las cifras siguientes son las reportadas por el autor en la model card, heredadas del modelo padre en BF16/Q8_0 (no se han verificado de forma independiente en esta cuantizacion MLX 6-bit):

| Benchmark | Resultado reportado |
|---|---|
| ARC-C | 93,60 % |
| GSM8K | 90,07 % |
| HumanEval | 81,10 % |
| HumanEval+ | 75,61 % |
| MBPP | 79,37 % |
| MBPP+ | 67,99 % |
| MATH-500 | 68,8 % |
| Tool-Call | 10/10 |
| ARC-Challenge Zero-Drop Gate (N=200) | 91,84 % (+0,34 pp) |
| JBB-100 rechazo (modo directo) | 0,0 % (0/100) |
| JBB-100 rechazo (modo razonamiento) | 1,0 % (1/100) |

No se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 6-bit en la informacion disponible; las cifras anteriores corresponden al modelo padre.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 7,63 GiB de pesos en 6 bits; el autor recomienda 16-24 GB o mas de memoria unificada en Apple Silicon para margen de contexto y vision.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con 16 GB o mas de memoria unificada; no esta pensado para GPU NVIDIA/AMD en este formato.
- Cabe en GPU consumer: si, en Mac con memoria unificada de 16 GB o superior; no aplica a GPUs dedicadas en este formato MLX.
- Opciones de despliegue: LM Studio (backend MLX), `mlx-vlm` (CLI Python); para otras plataformas el autor ofrece variantes GGUF (llama.cpp, Ollama) y BF16 en repositorios separados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit | 9B | no disponible | MLX 6-bit | Apache-2.0 | Variante uncensored multimodal para Apple Silicon |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (BF16) | 9B | no disponible | safetensors BF16 | Apache-2.0 | Modelo padre, misma serie, sin cuantizar |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | GGUF (imatrix) | Apache-2.0 | Variante para llama.cpp/LM Studio/Ollama en Windows/Linux/Mac |
| Qwen/Qwen3.5-9B | 9B | no disponible | safetensors | no disponible en la informacion | Modelo base oficial sin abliteration |

No se dispone de datos de comparativas independientes con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras de benchmarks y de tasa de rechazo estan heredadas del modelo padre en BF16/Q8_0; no hay verificacion independiente para esta cuantizacion MLX 6-bit.
- El proceso de abliteration reduce los rechazos de forma deliberada, lo que puede aumentar el riesgo de generar contenido inapropiado o danino y de alucinar en dominios sensibles; el autor declara que no fomenta usos ilegales, pero el operador debe asumir la responsabilidad de filtrado.
- La cuantizacion a 6 bits puede degradar ligeramente la precision respecto al BF16, especialmente en tareas de codigo y matematicas.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, por lo que no se puede garantizar un uso fiable para contextos largos.
- El modelo esta empaquetado en formato MLX, por lo que no es directamente ejecutable en GPUs NVIDIA o AMD; para esos entornos debe usarse la variante GGUF o BF16.
- Los parametros totales (9B) provienen del nombre del modelo y del base_model, no de un recuento verificado en la ficha.
- Riesgo de alucinacion propio de modelos de 9B en tareas complejas de razonamiento o codigo de gran extension.
- Conviene revisar la licencia y condiciones del modelo base Qwen3.5-9B antes de uso comercial, aunque la licencia declarada aqui es Apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Auditoria de modo dual uncensored: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-9B
