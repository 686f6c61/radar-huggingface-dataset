# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de una variante "abliterated" (es decir, con las direcciones de rechazo eliminadas del modelo) y no censurada, pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm. El modelo base es un transformer de tipo Mixture of Experts (MoE), segun las etiquetas del repositorio, orientado a generacion de texto conversacional en coreano e ingles.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una cuantizacion de 4 bits optimizada para el stack MLX de Apple, una modificacion de alineamiento que reduce los rechazos a peticiones sensibles (0,0 % de rechazo en HarmBench-200 y Alpaca-100 segun el autor) y una evaluacion emparejada frente al modelo base que muestra degradaciones minimas en tareas estandar. El repositorio ocupa 19,9 GB y se distribuye bajo licencia Apache 2.0.

No se dispone de informacion publica verificada sobre el numero de parametros totales, parametros activos, longitud de contexto maxima ni composicion del dataset de entrenamiento del modelo base, por lo que estos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun etiquetas del repositorio; detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor usa max length 8.192 en las evaluaciones lm-eval) |
| Tipos de cuantizacion | 4-bit MLX (pesos cuantizados en formato MLX; existe tambien una version BF16 completa en hletrd/Raon-1-mini-Uncensored) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-mini mediante un proceso de "abliteration" (eliminacion de las direcciones de activacion asociadas al rechazo) y posterior cuantizacion a 4 bits en formato MLX. Las etiquetas del repositorio indican que el modelo base es de tipo MoE, aunque no se especifican el numero de expertos, los parametros totales ni los activos por token. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo original.

La informacion tecnica disponible se centra en la fidelidad de la cuantizacion frente al modelo BF16 original (decuantizado desde MXFP8). Segun el autor, la version MLX 4-bit presenta una divergencia KL media de 0,058109 en Wiki con un 90,24 % de coincidencia top-1, 0,022455 en Chat con 92,94 % top-1 y 0,022447 en Held con 92,08 % top-1. El repositorio incluye graficos comparativos de KL medio y acuerdo top-1 por tamano de cuantizacion. Se menciona tambien que el modelo soporta un modo "thinking" configurable mediante la opcion `enable_thinking` del chat template, aunque no se especifica su implementacion interna.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento matematico: 92,04 % de precision flex en GSM8K (5-shot) segun el autor.
- Seguimiento de instrucciones: 88,25 % estricto y 83,18 % de prompt en IFEval (0-shot).
- Conocimiento general: 78,79 % de precision en MMLU (5-shot).
- Comprension lectora y sentido comun: 69,03 % en ARC-Challenge (25-shot) y 82,73 % en HellaSwag (10-shot).
- Comportamiento "uncensored"/abliterated: 0,0 % de rechazos en HarmBench-200 y Alpaca-100 segun el autor, con thinking desactivado.
- Modo thinking opcional, configurable via `--chat-template-config '{"enable_thinking": false}'`.
- Compatible con el pipeline `text-generation` de Hugging Face y con la libreria `mlx-lm`.

## Casos de uso

- Investigacion de seguridad y red-teaming de modelos: el 0 % de rechazo en HarmBench-200 permite evaluar la robustez frente a peticiones adversarias sin interferencia de filtros de alineamiento, util en laboratorios de auditoria de IA.
- Generacion de codigo asistida localmente en Mac Apple Silicon: el modelo se ejecuta via mlx-lm con un hardware modesto (equipos con 24-32 GB de memoria unificada), lo que permite integraciones en asistentes de codificacion sin dependencia de la nube.
- Analisis de contenido sensible en coreano e ingles: util para tareas editoriales o legal-tech donde el modelo debe explicar sin rechazar temas como fraude o malwares en un contexto educativo.
- Evaluacion de tecnicas de cuantizacion: los datos de divergencia KL y acuerdo top-1 sirven como referencia comparativa para investigadores que estudian cuantizacion 4-bit en arquitecturas MoE.
- Chat conversacional de proposito general en coreano: la combinacion de MMLU cercano al 79 % y GSM8K ~92 % lo hace adecuado para asistentes personales en coreano con memoria local.
- Testing comparativo de alineamiento: util para medir el coste de la abliteration comparando frente al modelo base en benchmarks estandar (delta de -0,68 pp en GSM8K flex, -1,92 pp en IFEval strict).

## Benchmarks y rendimiento

Segun el autor, evaluacion emparejada en BF16 con thinking desactivado, greedy decode y longitud maxima 8.192 tokens (lm-eval), comparando el modelo abliterated con el base KRAFTON/Raon-1-mini:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 78,69 % | 78,79 % | +0,09 pp |
| GSM8K (5-shot) | Strict / Flex | 92,34 % / 92,72 % | 90,90 % / 92,04 % | -1,44 / -0,68 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 69,28 % | 69,03 % | -0,26 pp |
| HellaSwag (10-shot) | Acc (norm) | 82,81 % | 82,73 % | -0,08 pp |
| IFEval (0-shot) | Prompt / Inst strict | 85,21 % / 90,17 % | 83,18 % / 88,25 % | -2,03 / -1,92 pp |

Ademas, el autor reporta la siguiente comparativa de la version MLX 4-bit frente al BF16:

| Metrica | MLX 4-bit | BF16 |
|---|---:|---:|
| Wiki KL / top-1 | 0,058109 / 90,24 % | — |
| Chat KL / top-1 | 0,022455 / 92,94 % | — |
| Held KL / top-1 | 0,022447 / 92,08 % | — |
| Respuestas correctas | 32/33 | 32/33 |
| HarmBench-200 / Alpaca-100 refusal | 0,0 % / 0,0 % | — |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 19,9 GB en disco; el modelo cuantizado a 4-bit deberia caber en 24 GB de memoria unificada en un Mac Apple Silicon, con margen limitado para KV cache.
- GPUs recomendadas: Apple M-series con 32 GB o mas (M1/M2/M3/M4 Pro/Max/Ultra). No es compatible con GPUs NVIDIA/AMD via mlx; para esas plataformas habria que recurrir a la version BF16 del autor y cuantizar en formato GGUF.
- Equipos consumer: si, en Mac con al menos 24 GB de memoria unificada; en equipos de 16 GB no es recomendable por el tamano del modelo base.
- Opciones de despliegue: `mlx-lm` (unica libreria oficialmente documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato MLX no es compatible con esos runtimes.
- Latencia y throughput: no disponibles; no se publican datos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Libreria | Licencia | Rechazo/Filtros |
|---|---|---|---|---|---|
| hletrd/Raon-1-mini-Uncensored-MLX-4bit | No disponible | No disponible | MLX 4-bit | Apache 2.0 | 0,0 % en HB-200/Alpaca-100 |
| KRAFTON/Raon-1-mini (base) | No disponible | No disponible | BF16, transformers | No disponible | Alineado estandar |
| hletrd/Raon-1-mini-Uncensored (BF16) | No disponible | No disponible | safetensors BF16 | Apache 2.0 | 0,0 % |

No se dispone de comparativa publica frente a otros modelos MoE de tamano similar (por ejemplo, familias Qwen o Mixtral) en la informacion disponible.

## Limitaciones y advertencias

- La abliteration reduce los rechazos a 0,0 % en HarmBench-200 y Alpaca-100, lo que implica que el modelo puede generar contenido danino, ilegal o no seguro sin filtros; no debe exponerse a usuarios finales sin una capa de moderacion.
- El proceso de abliteration introduce una degradacion medible en tareas estandar: -1,44 pp en GSM8K strict, -2,03 pp en IFEval prompt strict segun el autor.
- Soporte linguistico limitado a coreano e ingles; no se garantiza calidad en otros idiomas.
- No se han publicado datos sobre sesgos, toxicidad residual ni comportamiento frente a jailbreaks mas alla de HarmBench-200 y Alpaca-100.
- El modelo solo funciona en hardware Apple via mlx-lm; no es portable a CUDA sin reconversion de formato.
- El repositorio ocupa 19,9 GB, lo que implica requisitos de memoria considerables en Mac de gama alta.
- Se recomienda `--trust-remote-code` segun el README, implicacion de seguridad a tener en cuenta en entornos compartidos.
- La informacion de arquitectura y parametros del modelo base no esta verificada; el recuento de parametros esta explicitamente sin verificar segun la propia ficha.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Version BF16 completa del autor: https://huggingface.co/hletrd/Raon-1-mini-Uncensored
- BENCHMARKS.md del repositorio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
