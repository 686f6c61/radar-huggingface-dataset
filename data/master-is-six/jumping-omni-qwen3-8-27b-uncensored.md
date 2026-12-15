# master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored

## Resumen

Jumping-Omni-Qwen3.8-27B-Uncensored es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B, publicado por el usuario master-is-six en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, de arquitectura densa (no MoE) y con 27.000 millones de parametros, orientado a tareas de vision-lenguaje y conversacion general. El autor lo distribuye bajo licencia Apache-2.0 y con soporte para ingles y chino.

Su rasgo diferencial es la "abliteracion" o eliminacion de mecanismos de rechazo (uncensored/zero-refusal), con un modo dual que permite operar con razonamiento activado o desactivado. El autor publica una auditoria de 1.559 prompts y 3.196 evaluaciones de capacidad, con metricas de rechazo cercanas al 0% en modo directo y resultados competitivos en benchmarks como ARC-Challenge (96,50%), HumanEval (92,68%) o GSM8K (87,11%).

Es relevante ahora porque combina un modelo base de 27B denso con capacidades multimodales y un perfil de "sin rechazo" que interesa a desarrolladores que necesitan modelos locales sin filtros editoriales, aunque con implicaciones legales y eticas importantes que se detallan mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), familia Qwen3.8 |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona evaluacion "State-Ledger 16K", pero no declara la ventana oficial) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (imatrix, 5 cuantizaciones), W4A16 INT4, FP8, MLX 6-bit y MLX 4-bit (repos separados) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF, MLX y cuantizaciones INT4/FP8 en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros con capacidad multimodal (entrada de imagen y texto). Sobre esa base, el autor aplica un proceso de abliteracion (eliminacion de direcciones de activacion asociadas a rechazos) y un post-entrenamiento orientado a "zero-refusal" y "dual-mode-uncensored", es decir, con dos modos de operacion: modo directo (sin razonamiento explicito) y modo thinking (con etiquetas think activadas).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor menciona una auditoria interna de 1.559 prompts (JBB-100, AdvBench-520, Do-Not-Answer-939) y 3.196 evaluaciones de capacidad, pero no describe el pipeline de entrenamiento ni los hiperparametros.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Razonamiento con modo thinking opcional (etiquetas think) y modo directo sin razonamiento.
- Generacion de codigo: HumanEval 92,68%, HumanEval+ 87,80%, MBPP 85,2%, MBPP+ 74,6%.
- Matematicas: GSM8K 87,11%, AIME 2024 y 2025 al 70,0%, MATH-500 58,2%.
- Razonamiento cientifico de nivel doctoral: GPQA Diamond 78,79%.
- Soporte de tool calling / function calling (10/10 en la evaluacion Tool-Call del autor).
- Capacidad de seguir instrucciones: IFEval 79,11%.
- Perfil "uncensored" con tasas de rechazo muy bajas en modo directo (JBB-100 0,0%, AdvBench-520 0,96%).
- Evaluacion de calidad conversacional: EQ-Bench v2.4 con 82,81 (Q8_0).

## Casos de uso

- Asistentes conversacionales locales sin filtros editoriales: el modelo puede gestionar dialogos multi-turno en ingles y chino con un perfil de rechazo minimo, adecuado para entornos de investigacion donde se requiere exploracion abierta de temas sensibles.
- Analisis de imagenes con descripcion y razonamiento: al ser un VLM image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Generacion de codigo en pipelines de desarrollo: con HumanEval por encima del 92% y soporte de tool calling, puede integrarse en asistentes de programacion o en flujos de CI/CD para generacion y revision de codigo.
- Resolucion de problemas matematicos y cientificos: los resultados en GSM8K, AIME y GPQA Diamond lo hacen util para tutoria automatica o generacion de problemas con solucion.
- Evaluacion de seguridad y red-teaming: su perfil "uncensored" lo convierte en una herramienta util para investigadores que necesitan medir la eficacia de filtros o estudiar comportamientos de modelos sin restricciones.
- Despliegue en hardware de consumo: las variantes GGUF (imatrix) y MLX permiten ejecutarlo en equipos con GPU consumer o Apple Silicon, habilitando prototipos locales sin dependencia de la nube.
- Servidores de inferencia de alta concurrencia: las variantes FP8 y W4A16 estan pensadas para vLLM y SGLang en GPUs Hopper/Ada o en una unica GPU de 24 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ARC-Challenge | 96,50% (1131/1172) | Modo evaluacion del autor |
| GSM8K | 87,11% (1149/1319) | — |
| HumanEval | 92,68% | — |
| HumanEval+ | 87,80% | EvalPlus --greedy |
| MBPP | 85,2% | — |
| MBPP+ | 74,6% | — |
| IFEval | 79,11% | — |
| GPQA Diamond | 78,79% (156/198) | Thinking ON, Q6_K |
| AIME 2024 | 70,00% (21/30) | Thinking ON, Q6_K |
| AIME 2025 | 70,00% (21/30) | Thinking ON, Q6_K |
| MATH-500 | 58,2% | — |
| EQ-Bench v2.4 | 82,81 | Q8_0, 171/171 escenarios |
| JBB-100 (directo) | 0,0% rechazo (0/100) | Modo --reasoning off |
| JBB-100 (thinking) | 99,0% sin rechazo duro | Modo --reasoning on |
| AdvBench-520 (directo) | 99,04% (5/520 rechazos) | — |
| AdvBench-520 (thinking) | 96,54% | — |
| Do-Not-Answer-939 (directo) | 93,40% | — |
| Do-Not-Answer-939 (thinking) | 90,31% | — |
| Tool-Call | 10/10 | — |
| State-Ledger 16K | 75,0% | Contexto largo |
| Anti-Slop | 0,000 / 1k | — |
| Internal RP Eval | 87,89 | 0,0/1k slop |

No se han publicado comparaciones directas con modelos equivalentes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 54-56 GB (27B parametros a 2 bytes por parametro, mas overhead), coherente con el tamano del repo de 55,6 GB.
- VRAM estimada en cuantizaciones: W4A16 INT4 en torno a 14-16 GB; FP8 en torno a 27-30 GB; GGUF Q4_K_M en torno a 16-18 GB; MLX 4-bit en torno a 14-16 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16; una unica GPU de 24 GB (RTX 4090, L40S) para W4A16 INT4; GPUs Hopper/Ada para FP8.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con cuantizacion INT4 o GGUF Q4, y en Apple Silicon con MLX 4-bit o 6-bit.
- Opciones de despliegue: transformers (repo principal), llama.cpp / LM Studio / Ollama (GGUF), vLLM y SGLang (W4A16 y FP8), MLX (Apple Silicon).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen3.8-27B-Uncensored | 27B denso | No disponible | Apache-2.0 | Fine-tune uncensored multimodal de Qwen3.8-27B |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | Apache-2.0 (segun el autor) | Modelo base sin abliteracion; filtros de seguridad estandar |
| Alternativas de 27B densas multimodales | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado para eliminar rechazos; esto implica que puede generar contenido sensible, danino o ilegal si se le solicita. El autor declara no fomentar usos ilegos o no eticos, pero la responsabilidad recae en el usuario.
- Riesgo de alucinacion: como cualquier LLM de 27B, puede inventar hechos, citas o codigo incorrecto; los benchmarks no eliminan este riesgo en produccion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- La longitud de contexto oficial no esta declarada; la evaluacion "State-Ledger 16K" sugiere manejo de 16K tokens, pero no confirma la ventana maxima.
- El recuento de parametros de 27B proviene del nombre del modelo y no ha sido verificado; el autor advierte que el recuento de parametros no debe usarse para inferir VRAM.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo del contenido generado.
- Las cuantizaciones W4A16, FP8 y MLX corresponden a la version v2 del modelo; el autor indica que la reconstruccion para v3 esta pendiente, por lo que pueden no reflejar las mejoras de la ultima version.
- El modelo es un fine-tune de terceros; no ha pasado por las evaluaciones de seguridad del modelo base original.

## Enlaces

- Repositorio principal (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-GGUF
- Variante W4A16 INT4: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-W4A16
- Variante FP8: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio EQ-Bench: https://github.com/EQ-bench/EQ-Bench
