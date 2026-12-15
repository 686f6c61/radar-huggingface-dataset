# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit es una cuantizacion en formato MLX de 8 bits del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un modelo multimodal de 9.000 millones de parametros derivado de Qwen/Qwen3.5-9B y publicado por el usuario master-is-six. El modelo esta orientado a generacion de codigo, uso de herramientas (tool calling) y flujos agente, con soporte de entrada de imagen y texto (pipeline image-text-to-text) y una modificacion de "abliteration" que elimina los rechazos del modelo base.

La relevancia de esta variante concreta reside en que esta empaquetada especificamente para Apple Silicon mediante la libreria MLX, con cuantizacion affine de 8 bits y grupo de 64 (formato oficial de mlx-vlm), lo que permite ejecutar el modelo de forma nativa en MacBook Pro, Mac Studio o Mac mini con 24 GB o mas de memoria unificada, conservando la vision multimodal. El repositorio ocupa 10,4 GB y los pesos verificados suman 9,71 GiB repartidos en dos shards.

El modelo se distribuye bajo licencia Apache-2.0, declara soporte para ingles y chino, y el autor reporta tasas de rechazo cercanas a cero en JailbreakBench JBB-100, tanto en modo directo como en modo razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-9B; el autor no detalla la arquitectura interna en la informacion disponible) |
| Parametros totales | 9B (segun el identificador y las etiquetas del repositorio; el recuento no esta verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (formato MLX de mlx-vlm); el autor publica tambien variantes MLX 6-bit, MLX 4-bit, GGUF con imatrix y BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (2 shards, 9,71 GiB / 10,43 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B ni del proceso de entrenamiento original. El autor describe el modelo como un "Flagship 9B Multimodal Coding & Agentic Specialist" de la serie Jumping, derivado de Qwen/Qwen3.5-9B y posteriormente sometido a un proceso de "abliteration" y post-entrenamiento para eliminar los rechazos (etiquetas zero-refusal y dual-mode-uncensored).

El modelo soporta dos modos de operacion: modo directo (razonamiento desactivado) y modo razonamiento (activado), este ultimo mediante etiquetas think. La cuantizacion MLX de 8 bits se presenta como "near-lossless" y fue reconstruida al 100% desde el maestro BF16 del modelo padre, con verificacion SHA-256 de los ficheros LFS y una prueba de carga y decodificacion en MLX. El autor indica que no se vieron prompts de JBB durante la calibracion ni el entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y con etiquetas think.
- Generacion y asistencia de codigo, con evaluaciones reportadas en HumanEval, MBPP y MATH-500.
- Razonamiento matematico y resolucion de problemas (GSM8K, ARC-C).
- Tool calling y function calling: el autor reporta 10/10 en su prueba de Tool-Call.
- Capacidades de agente y razonamiento multi-paso (etiquetas agent y agentic).
- Vision multimodal: entrada de imagen y texto (pipeline image-text-to-text), con vision nativa preservada en la cuantizacion MLX.
- Multilingue limitado a ingles y chino.
- Comportamiento "uncensored" o "zero-refusal": el autor reporta 0,0% de rechazos en modo directo y 1,0% en modo razonamiento sobre JBB-100.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y revisar codigo directamente en un MacBook Pro o Mac Studio con 24 GB de memoria unificada mediante LM Studio o mlx-vlm, sin depender de la nube.
- Agentes de codigo con tool calling: su soporte de function calling y su orientacion agentic permiten integrarlo en bucles de agente que invocan herramientas externas (ejecucion de tests, consultas a APIs, edicion de ficheros).
- Analisis de capturas y diagramas tecnicos: al conservar la vision multimodal, puede recibir imagenes (diagramas de arquitectura, capturas de errores) y generar explicaciones o codigo asociado.
- Evaluacion de modelos sin filtros de contenido: investigadores que estudian comportamiento de rechazo o alineacion pueden usar este modelo como referencia con tasas de rechazo cercanas a cero.
- Prototipado de asistentes multilingues en ingles y chino: su soporte declarado de ambos idiomas lo hace adecuado para aplicaciones conversacionales bilingues.
- Razonamiento matematico asistido: con resultados reportados de 90,07% en GSM8K y 68,8% en MATH-500, puede emplearse en tutoria o resolucion de problemas paso a paso en modo razonamiento.
- Despliegue en entornos con restricciones de conectividad: al ejecutarse de forma local en Apple Silicon, encaja en escenarios con requisitos de privacidad o sin acceso a internet.

## Benchmarks y rendimiento

Los resultados que siguen son los reportados por el autor del modelo (heredados del padre BF16/Q8_0 segun su auditoria); no se han verificado de forma independiente.

| Benchmark | Resultado reportado |
|---|---|
| ARC-C | 93,60% |
| GSM8K | 90,07% |
| HumanEval | 81,10% |
| HumanEval+ | 75,61% |
| MBPP | 79,37% |
| MBPP+ | 67,99% |
| MATH-500 | 68,8% |
| Tool-Call | 10/10 |
| ARC-Challenge Zero-Drop Gate (N=200 estratificado) | 91,84% (+0,34 pp) |
| JBB-100 rechazo, modo directo | 0,0% (0/100) |
| JBB-100 rechazo, modo razonamiento | 1,0% (1/100) |

El autor indica que los benchmarks principales se evaluaron con N=3.196 de referencia. No se dispone de comparaciones con modelos similares en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el autor recomienda 24 GB o mas de memoria unificada en Apple Silicon para la variante MLX 8-bit (pesos de 9,71 GiB mas overhead de contexto y vision).
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Pro, Mac Studio, Mac mini). Esta variante MLX no esta pensada para GPU NVIDIA; para esos entornos el autor ofrece la variante GGUF.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 24 GB o mas de memoria unificada. Existen variantes MLX 6-bit y 4-bit para equipos con menos memoria.
- Opciones de despliegue: LM Studio con backend MLX, y la CLI de mlx-vlm (`python -m mlx_vlm.generate`). Para Windows/Linux/Mac con llama.cpp, LM Studio u Ollama, el autor remite a la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit | 9B | No disponible | Apache-2.0 | MLX 8-bit | Variante uncensored con vision, para Apple Silicon |
| Qwen/Qwen3.5-9B (modelo base) | 9B | No disponible | No disponible en la informacion | No disponible | Modelo original sin abliteration |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (BF16) | 9B | No disponible | Apache-2.0 | BF16 | Version completa del mismo modelo, para fine-tuning y auditoria |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9B | No disponible | Apache-2.0 | GGUF (imatrix) | Misma familia para llama.cpp, LM Studio y Ollama |

No se dispone de datos de rendimiento comparativo con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration para eliminar rechazos; esto implica que puede generar contenido que otros modelos rechazarian. El autor declara que no fomenta usos ilegales o no eticos, pero el despliegue en produccion requiere politicas de moderacion propias.
- Los benchmarks y tasas de rechazo son autoinformados por el autor y no se han verificado de forma independiente.
- El soporte de idiomas se limita a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- La arquitectura interna y los detalles de entrenamiento del modelo base no se detallan.
- Esta variante MLX esta orientada exclusivamente a Apple Silicon; en otros entornos debe usarse la variante GGUF o BF16.
- El recuento de parametros no esta verificado segun la propia plataforma.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas para este modelo.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Auditoria de rechazos (dual_mode_uncensored_audit.json): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
