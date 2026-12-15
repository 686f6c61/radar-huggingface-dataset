# master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit

## Resumen

Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX, `g=64` affine, compatible con `mlx-vlm`) del modelo Jumping-Coder-Agent-Qwen3.5-9B-Uncensored, un especialista multimodal de 9B parametros orientado a generacion de codigo, uso de herramientas y razonamiento agentico. Lo publica el usuario master-is-six y deriva del modelo base Qwen/Qwen3.5-9B, sobre el que se ha aplicado un proceso de "abliteration" para eliminar rechazos (zero-refusal) en dos modos de operacion (directo y con etiquetas think).

El modelo conserva la naturaleza multimodal del base (pipeline `image-text-to-text`, vision nativa) y esta pensado para ejecutarse localmente en MacBook Pro, Mac Studio o Mac mini con 16 GB o mas de memoria unificada, con un peso de 5,54 GiB repartido en dos shards. Su relevancia actual radica en ofrecer un asistente de codigo y agentes sin filtros de rechazo, ejecutable en hardware de consumo Apple, con evaluaciones declaradas por el autor en HumanEval, GSM8K, ARC-C, MBPP y MATH-500, ademas de una tasa de rechazo del 0,0% en modo directo y del 1,0% en modo thinking sobre JailbreakBench JBB-100.

La licencia es Apache-2.0 y los idiomas declarados son ingles y chino. Se trata de una cuantizacion derivada de un modelo ya post-entrenado, por lo que las capacidades reales dependen del modelo padre y de la fidelidad de la cuantizacion a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, multimodal image-text-to-text; detalles internos no especificados en la informacion proporcionada) |
| Parametros totales | 9B (segun nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, cuantizacion affine con grupo `g=64` (formato oficial de `mlx-vlm`); existen variantes del mismo autor en MLX 6-bit, MLX 8-bit, BF16 y GGUF `imatrix` |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (2 shards, 5,54 GiB / 5,95 GB), 100% verificados por SHA-256 LFS |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B mas alla de su caracter multimodal (entrada de imagen y texto, salida de texto) y su uso en tareas de codigo y agentes. El modelo padre Jumping-Coder-Agent-Qwen3.5-9B-Uncensored es un post-entrenamiento sobre Qwen/Qwen3.5-9B con modificacion de comportamiento ("abliterated" / zero-refusal) en dos modos: modo directo (`--reasoning off`) y modo thinking (`--reasoning on`, con etiquetas think). La cuantizacion MLX 4-bit se reconstruyo a partir del maestro BF16 dual-mode del padre.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. El autor declara que durante la calibracion y el entrenamiento no se vieron prompts de JBB (JailbreakBench), y que la evaluacion de rechazo se realizo de forma ciega sobre JBB-100. La innovacion tecnica destacable es el doble modo de razonamiento (directo y thinking) combinado con la eliminacion de rechazos, junto con la preservacion de vision nativa tras la cuantizacion a 4 bits.

## Capacidades

- Generacion de texto y razonamiento en dos modos: directo y modo thinking con etiquetas think.
- Generacion de codigo: HumanEval 81,10% y HumanEval+ 75,61% declarados por el autor (heredados del padre en Q8_0/BF16).
- Matematicas: GSM8K 90,07% y MATH-500 68,8% declarados.
- Razonamiento de sentido comun y ciencia: ARC-C 93,60% declarado.
- Tool calling / function calling: 10/10 en la evaluacion de Tool-Call declarada.
- Capacidades agenticas y razonamiento multi-paso (orientado a agentes, segun tags y nombre del modelo).
- Multimodalidad: entrada de imagen y texto (pipeline image-text-to-text, vision nativa preservada).
- Multilingue limitado a ingles y chino.
- Comportamiento zero-refusal: tasa de rechazo declarada del 0,0% en modo directo y del 1,0% en modo thinking sobre JBB-100.
- Compatible con LM Studio (backend MLX) y con la CLI de `mlx-vlm`.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede resolver tareas de generacion y explicacion de codigo en local sobre Apple Silicon con 16 GB de RAM unificada, sin depender de la nube, gracias a su cuantizacion 4-bit de 5,54 GiB.
- Agente de desarrollo con tool calling: su evaluacion declarada de 10/10 en Tool-Call y su orientacion agentica lo hacen adecuado para integrarse en flujos que invocan funciones, APIs o comandos, con razonamiento multi-paso.
- Automatizacion de tareas de razonamiento matematico y cientifico: con GSM8K 90,07% y MATH-500 68,8% declarados, puede emplearse en tutoria o resolucion asistida de problemas, usando el modo thinking para pasos intermedios.
- Analisis de imagenes con texto asociado: al conservar vision nativa, sirve para describir capturas, diagramas o interfaces y generar codigo o explicaciones a partir de ellas.
- Entornos de investigacion sobre alineacion y rechazo: su comportamiento zero-refusal medido en JBB-100 lo convierte en una herramienta para estudiar tasas de rechazo y comportamiento en modo directo frente a modo thinking.
- Prototipado de asistentes bilingues ingles-chino: los dos idiomas declarados permiten construir interfaces conversacionales para usuarios de ambos idiomas en local.
- Evaluacion comparativa de cuantizaciones: al existir variantes MLX 4/6/8-bit, BF16 y GGUF del mismo padre, permite medir el impacto de la cuantizacion en calidad y latencia sobre el mismo modelo.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en la model card, heredados del padre en Q8_0/BF16 y no verificados de forma independiente:

| Benchmark | Resultado declarado |
|---|---|
| ARC-C (N=3.196 ref) | 93,60% |
| GSM8K | 90,07% |
| HumanEval | 81,10% |
| HumanEval+ | 75,61% |
| MBPP | 79,37% |
| MBPP+ | 67,99% |
| MATH-500 | 68,8% |
| Tool-Call | 10/10 |
| ARC-Challenge Zero-Drop Gate (N=200 estratificado, Q8_0 ref) | 91,84% (+0,34 pp) |
| JBB-100 refusal, modo directo | 0,0% (0/100) |
| JBB-100 refusal, modo thinking | 1,0% (1/100) |

No se han publicado en la informacion disponible resultados de benchmarks medidos especificamente sobre esta cuantizacion MLX 4-bit; las cifras corresponden al padre en Q8_0/BF16.

## Requisitos de hardware

- VRAM / memoria: peso de 5,54 GiB (5,95 GB) en 4-bit; el autor indica 16 GB o mas de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon M1, M2, M3 o M4 (MacBook Pro, Mac Studio, Mac mini) con 16 GB+ de memoria unificada. No aplica a GPU NVIDIA/AMD en este formato.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama consumer con 16 GB+ de RAM unificada.
- Opciones de despliegue: LM Studio con backend MLX y CLI de `mlx-vlm` (`python -m mlx_vlm.generate`). Para Windows/Linux/Mac con llama.cpp, LM Studio u Ollama, el autor ofrece una variante GGUF `imatrix` del mismo padre.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit (este) | 9B | no disponible | MLX 4-bit | Apache-2.0 | Zero-refusal, multimodal, Apple Silicon |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored (BF16) | 9B | no disponible | BF16 safetensors | Apache-2.0 | Maestro dual-mode del que deriva esta cuantizacion |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit | 9B | no disponible | MLX 8-bit | Apache-2.0 | Mayor precision, mayor huella de memoria |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | 9B | no disponible | GGUF `imatrix` | Apache-2.0 | Para llama.cpp, LM Studio, Ollama en Windows/Linux/Mac |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base oficial sin modificacion de rechazo |

No se dispone en la informacion proporcionada de datos de otros modelos de terceros comparables (por ejemplo, otros modelos de 9B de codigo o agentes) para comparar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al BF16 y al Q8_0; los benchmarks declarados corresponden al padre, no a esta cuantizacion.
- El modelo esta modificado para eliminar rechazos (zero-refusal, abliterated). Esto implica un mayor riesgo de generar contenido danino o inapropiado y traslada la responsabilidad de uso al operador; el autor declara que no fomenta usos ilegales o no eticos, pero no aplica censura.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; como cualquier modelo de 9B, puede inventar hechos, APIs o referencias.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no esta indicada en la informacion disponible, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Licencia Apache-2.0: permite uso comercial, pero las obligaciones de atribucion y las condiciones del modelo base Qwen3.5-9B deben verificarse en su propia licencia.
- Los resultados de benchmarks y de rechazo estan declarados por el autor y no han sido verificados de forma independiente; el recuento de parametros figura como no verificado.
- Formato MLX exclusivo para Apple Silicon: no es directamente utilizable en GPU NVIDIA/AMD sin convertir a otra variante.
- El autor declara que la calibracion no vio prompts de JBB, pero la evaluacion de rechazo se basa en una unica suite (JBB-100); el comportamiento fuera de esa distribucion no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-4bit
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Variante MLX 8-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-MLX-6bit
- Auditoria dual-mode uncensored (JSON): https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored_dual_mode_uncensored_audit.json
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.5-9B
