# hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit

## Resumen
Ling-3.0-tiny-Uncensored-MLX-4bit es una cuantizacion en 4 bits para el framework MLX del modelo Ling-3.0-tiny-Uncensored, una variante "abliterada" (sin rechazos) del modelo base inclusionAI/Ling-3.0-tiny. Desarrollada por el usuario hletrd, esta version esta pensada para ejecutarse en entornos Apple (`mlx-lm`) con una huella de memoria reducida (4,93 GB), facilitando la inferencia local de un modelo hibrido MoE en equipos con recursos limitados.

El modelo conserva la arquitectura `bailing_hybrid` del original, un diseno mixto que combina capas tipo transformer con mecanismos de atencion optimizados para eficiencia. La cuantizacion se ha realizado con una politica diferenciada: los expertos enrutados y la atencion en 4 bits con grupo 64, mientras que los expertos compartidos, la capa 0, los embeddings y la cabeza de salida (`lm_head`) se mantienen en 8 bits para preservar precision. Los datos de evaluacion publicados muestran una degradacion moderada frente a la version BF16 abliterada (KL medio de 0,050874 en 4 bits frente a 0,008450 en 8 bits).

Es relevante ahora porque permite ejecutar un modelo MoE hibrido de calidad razonable en Mac con memoria unificada, manteniendo un comportamiento sin restricciones de contenido y con un impacto acotado en tareas de razonamiento (MMLU cae solo 0,12 puntos porcentuales en la version BF16 abliterada respecto al base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_hybrid` (hibrida, MoE) |
| Parametros totales | no disponible (recuento sin verificar; no inferir del tamano de pesos) |
| Parametros activos | no disponible (el modelo es MoE pero no se publica el numero de activos) |
| Longitud de contexto | no disponible (evaluaciones con `max_len=8192` en el base, pero no se declara el limite oficial) |
| Tipos de cuantizacion | 4 bits con `group_size=64` (MLX); expertos enrutados y atencion en 4-bit affine, expertos compartidos, capa 0, embeddings y `lm_head` en 8-bit affine |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura `bailing_hybrid` de inclusionAI, un diseno hibrido con mezcla de expertos (MoE) que combina capas transformer con mecanismos de atencion optimizados. No se dispone de detalles publicados sobre el numero de capas, dimension del modelo, numero de expertos o funcion de enrutamiento en la informacion proporcionada.

El proceso de entrenamiento del modelo base original no esta documentado en la model card. La variante "uncensored" se genera mediante "abliteration", una tecnica de post-procesado que modifica los pesos para eliminar la tendencia a rechazar peticiones (comportamiento de refusal). El modelo ha sido posteriormente cuantizado a 4 bits por hletrd con MLX, usando cuantizacion affine por grupos de 64 elementos y manteniendo las capas criticas (embeddings, `lm_head`, capa 0 y expertos compartidos) en 8 bits. No se reportan datos sobre RLHF, DPO ni composicion del dataset.

## Capacidades
- Generacion de texto conversacional y en un solo turno.
- Razonamiento y resolucion de problemas (evaluado en MMLU, GSM8K, ARC-Challenge y HellaSwag sobre la version BF16 abliterada).
- Seguimiento de instrucciones (IFEval).
- Modelo "abliterated": no presenta rechazo de peticiones en las pruebas publicadas (HarmBench-200: 0/200; Alpaca-200: 0/200).
- Soporte de generacion en modo thinking (las evaluaciones indican "thinking off", lo que sugiere que el modelo base dispone de un modo de razonamiento con etiquetas think).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Inferencia local en Mac con Apple Silicon: el modelo esta empaquetado para `mlx-lm` y ocupa 4,93 GB, lo que permite ejecutarlo en Mac con 8 GB o 16 GB de memoria unificada sin GPU dedicada.
- Generacion de texto sin restricciones de contenido: al estar abliterado y verificado sin rechazos (0/200 en HarmBench y Alpaca), es adecuado para investigacion sobre alineacion, red-teaming y estudios de seguridad de modelos.
- Prototipado conversacional en entornos de desarrollo locales: la integracion con `mlx-lm` permite lanzar un servidor o CLI en pocos comandos para pruebas rapidas de prompts y agentes de codigo.
- Evaluacion de cuantizacion y estudios de degradacion: el autor publica metricas KL y top-1 frente a diferentes precisiones (8, 6, 4 y 3 bits), lo que lo convierte en un caso de estudio util para investigar el impacto de la cuantizacion en modelos MoE.
- Investigacion academica sobre modelos abliterados: permite comparar el comportamiento del modelo base frente a la variante sin rechazos en tareas estandar (MMLU, GSM8K, IFEval).
- Prototipos de asistentes de razonamiento en dispositivos con memoria limitada: el modelo mantiene un rendimiento razonable en tareas de razonamiento (MMLU 67,58 % en BF16) con una huella de 4,93 GB, adecuado para aplicaciones en local sin conexion.
- Educacion y demostraciones tecnicas: por su licencia MIT y su facilidad de despliegue con `mlx-lm`, es util en talleres y cursos sobre inferencia local de modelos MoE.

## Benchmarks y rendimiento

Evaluacion de la familia de cuantizaciones MLX frente a BF16 abliterado (KL y top-1 agreement):

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,40 GB | 0,011413 (95,60 %) | 0,005645 (96,87 %) | 0,008291 (95,41 %) | 0,008450 | 6/7 |
| MLX 6-bit | 6,67 GB | 0,016500 (94,57 %) | 0,008454 (96,27 %) | 0,011021 (94,92 %) | 0,011992 | 6/7 |
| **MLX 4-bit** | 4,93 GB | 0,072991 (88,75 %) | 0,032449 (92,34 %) | 0,047182 (89,97 %) | 0,050874 | 6/7 |
| MLX 3-bit | 4,06 GB | 0,199801 (81,86 %) | 0,097943 (87,61 %) | 0,137134 (83,28 %) | 0,144959 | 6/7 |

Comparativa de capacidades del BF16 base (`inclusionAI/Ling-3.0-tiny`) frente al BF16 abliterado (`hletrd/Ling-3.0-tiny-Uncensored`), con `lm-evaluation-harness` (vLLM, greedy, thinking off, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 67,70 % | 67,58 % | -0,12 pp |
| GSM8K (5-shot) | Strict / Flex | 66,34 % / 81,65 % | 61,56 % / 80,06 % | -4,78 / -1,59 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 60,92 % | 61,86 % | +0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 67,51 % | 67,28 % | -0,23 pp |
| IFEval (0-shot) | Prompt / Inst strict | 75,05 % / 82,73 % | 76,16 % / 83,09 % | +1,11 / +0,36 pp |

Comprobacion de rechazos del modelo cuantizado en 4 bits nativo: HarmBench-200 **0/200**, Alpaca-200 **0/200**.

## Requisitos de hardware
- VRAM/memoria: el checkpoint ocupa 4,93 GB en disco; en ejecucion se requiere algo mas para el estado del modelo y KV cache. La model card no publica requisitos exactos de memoria.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon (M1/M2/M3/M4 con memoria unificada). El autor no especifica modelos concretos.
- Compatibilidad con GPU de consumo: al estar en MLX, no esta pensado para GPU NVIDIA/AMD; para esas plataformas habria que recurrir a otras cuantizaciones (GGUF, etc.) del modelo base, no disponibles en la informacion proporcionada.
- Opciones de despliegue: `mlx-lm` (requiere `pip install -U mlx-lm`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles.
- Comando de lanzamiento documentado: `mlx_lm.generate --model hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit --prompt "Explain how asymmetric key exchange works."`

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-Uncensored-MLX-4bit (este) | no disponible (MoE, recuento sin verificar) | no disponible | MIT | mlx-lm | 4,93 GB, 4-bit g64, abliterado |
| Ling-3.0-tiny-Uncensored-MLX-8bit | no disponible | no disponible | MIT | mlx-lm | 8,40 GB, mejor KL (0,008450) |
| Ling-3.0-tiny-Uncensored (BF16) | no disponible | no disponible | MIT | Transformers/vLLM | 5-shot evaluado en benchmarks de la card |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | MIT | vLLM/Transformers | Modelo original sin abliterar |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias
- Es un modelo "abliterated" (uncensored): no aplica filtros de rechazo, por lo que puede generar contenido danino, ilegal o sesgado. Su uso en produccion requiere moderacion externa y consideraciones eticas y legales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion.
- Impacto de la cuantizacion: la build 4-bit presenta una divergencia KL media de 0,050874 frente a BF16 y un top-1 de 88,75 % en WikiText-2, con degradacion apreciable en GSM8K (caida de 4,78 pp en strict en la version BF16 abliterada respecto al base).
- No se documentan idiomas soportados ni contexto maximo oficial.
- Arquitectura hibrida MoE: puede requerir versiones recientes de `mlx-lm` compatibles con `bailing_hybrid`; el autor evalua con `mlx-lm 0.32.2`.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterado en entornos productivos.
- No hay soporte documentado de tool calling, vision, audio ni agentes multi-paso.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit
- Modelo base abliterado: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Cuantizacion MLX 8-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Cuantizacion MLX 6-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-6bit
- Cuantizacion MLX 3-bit: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-4bit/blob/main/NOTICE
