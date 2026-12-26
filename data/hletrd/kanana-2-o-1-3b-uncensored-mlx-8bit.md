# hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-8bit es una cuantizacion en 8 bits (MLX, `group_size=64`) del modelo de generacion de texto hletrd/kanana-2-o-1.3b-Uncensored, una variante "uncensored" del kanana-2-o-1.3b de Kakao Corp. El trabajo lo publica el usuario hletrd y esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm` (version minima 0.31.3), lo que permite levantar un modelo de 1.3B parametros en equipos Mac con memoria unificada sin depender de CUDA.

El modelo resuelve el problema de desplegar localmente un asistente conversacional bilingue coreano-ingles con menos censura en las respuestas y con un peso de apenas 1.55 GB en disco. La cuantizacion mantiene altas cotas de fidelidad frente al BF16 de referencia: KL media de 0.001771 y una concordancia top-1 de entre el 97.5% y el 98.2% en los tres conjuntos evaluados (WikiText-2, Chat y Held-out bilingue).

Su relevancia ahora es practica: es una de las pocas builds MLX de 8 bits con datos de fidelidad publicados por tamano (3, 4, 6 y 8 bits), lo que permite elegir el compromiso entre memoria y degradacion con numeros concretos en lugar de estimaciones. Es un modelo solo texto, orientado a generacion y conversacion, con etiquetas `mlx`, `safetensors`, `step3p5` y `quantized`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del repo: `step3p5`; modelo base de la familia kanana-2-o) |
| Parametros totales | 1.3B (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan `max_len=8192`, no confirmado como contexto oficial) |
| Tipos de cuantizacion | MLX 8-bit, `group_size=64`; `embed_tokens` y `lm_head` tambien en 8 bits. Existen builds MLX 6-bit, 4-bit y 3-bit del mismo autor |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`, `license_name: kanana-open-license`) |
| Formato de pesos | MLX safetensors (`library_name: mlx`); tamano del repo 1.5 GB, build de 1.55 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base kanana-2-o-1.3b ni su proceso de entrenamiento: no se publican datos sobre numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. La unica etiqueta arquitectonica del repo es `step3p5`, que no viene acompanada de explicacion. Lo que si se documenta es que el modelo es solo texto (`text-generation`) y que se distribuye en formato MLX para `mlx-lm >= 0.31.3`.

Sobre el ajuste "uncensored", la model card compara la variante sin censura con el base oficial `kakaocorp/kanana-2-o-1.3b` en BF16, con plantilla `no_think`, decodificacion greedy y `max_len=8192`. Los cambios medidos son pequenos en conocimiento general (MMLU -0.06 pp) pero apreciables en razonamiento matematico (GSM8K estricto +5.38 pp) y ligeramente negativos en seguimiento de instrucciones (IFEval -3.33 pp en prompt strict). La cuantizacion a 8 bits anade una degradacion minima: KL media de 0.001771 y 97.51% de concordancia top-1 en WikiText-2, con 98.17% en el conjunto de chat.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Razonamiento aritmetico basico y resolucion de problemas de matematicas de escuela primaria (GSM8K flex 55.34% en BF16).
- Seguimiento de instrucciones: IFEval 81.29% (inst strict, 0-shot) en la variante uncensored.
- Conocimiento general: MMLU 54.03% (5-shot) y ARC-Challenge 47.27% (25-shot).
- Comprension de sentido comun: HellaSwag 54.38% (10-shot).
- Respuestas con menos rechazos que el modelo base, por el ajuste uncensored.
- Capacidad de ejecucion local en Apple Silicon via `mlx-lm`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito. La mencion a plantilla `no_think` sugiere que el modelo base dispone de una plantilla alternativa con etiquetas think, aunque la model card no la describe.

## Casos de uso

- Asistente conversacional local en Mac: con 1.55 GB de pesos y MLX, se puede cargar en un MacBook con memoria unificada y servir un chat bilingue coreano-ingles sin GPU dedicada ni conexion a la nube.
- Prototipado de aplicaciones en coreano: es uno de los pocos modelos de 1.3B con coreano nativo y datos de fidelidad tras cuantizacion, util para validar prompts y flujos antes de escalar a un modelo mayor.
- Generacion de texto en entornos con memoria muy limitada: la disponibilidad de builds de 3 y 4 bits (0.84 GB y 0.98 GB) permite desplegar en dispositivos con poca RAM sacrificando precision de forma medible.
- Evaluacion de efectos de cuantizacion: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con KL y concordancia top-1 por tamano, lo que lo convierte en un banco de pruebas para estudiar el compromiso bits/precision en MLX.
- Chat de bajo coste en edge: para integraciones donde la latencia de red importa mas que la calidad maxima, un modelo de 1.3B en 8 bits responde en local sin salida a internet.
- Base para ajuste fino ligero: al ser un modelo de 1.3B con licencia abierta Kanana, es viable hacer LoRA en un solo equipo para dominios concretos en coreano o ingles.
- Comparacion de variantes censurada/uncensored: los deltas publicados en MMLU, GSM8K, ARC, HellaSwag e IFEval permiten decidir con datos si el ajuste uncensored es aceptable para un caso de uso dado.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a MLX BF16 (6/7 respuestas correctas), medido en `mlx-lm 0.31.3`:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1.55 GB | 0.002152 / 97.51% | 0.001334 / 98.17% | 0.001827 / 97.69% | 0.001771 | 6/7 |
| MLX 6-bit | 1.27 GB | 0.005247 / 95.83% | 0.004215 / 96.86% | 0.005333 / 96.11% | 0.004932 | 6/7 |
| MLX 4-bit | 0.98 GB | 0.042427 / 88.96% | 0.039666 / 90.67% | 0.052364 / 88.43% | 0.044819 | 6/7 |
| MLX 3-bit | 0.84 GB | 0.229463 / 75.38% | 0.226546 / 77.77% | 0.296489 / 74.37% | 0.250833 | 7/7 |

Conjuntos: WikiText-2 (80x512), Chat (33x512) y Held-out bilingue (39x512).

Comparativa de capacidades frente al base oficial, en BF16, plantilla `no_think`, greedy, `max_len=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54.09% | 54.03% | -0.06 pp |
| GSM8K (5-shot) | Strict / Flex | 9.02% / 51.48% | 14.40% / 55.34% | +5.38 / +3.87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48.29% | 47.27% | -1.02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54.36% | 54.38% | +0.02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77.08% / 83.09% | 73.75% / 81.29% | -3.33 / -1.80 pp |

No se han publicado resultados de HumanEval ni de benchmarks de codigo en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1.55 GB de pesos en 8 bits, mas overhead de MLX y cache KV; orientativamente entre 2 y 3 GB de memoria unificada para contextos cortos.
- GPU recomendadas: Apple Silicon (series M) con memoria unificada suficiente; el formato MLX no esta pensado para GPU NVIDIA/AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada, y en equipos con 4-6 GB usando las builds de 4 o 3 bits (0.98 GB y 0.84 GB).
- Opciones de despliegue: `mlx-lm >= 0.31.3` (orden `python -m mlx_lm generate`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos MLX.
- Latencia y throughput estimados: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1.3B | no disponible | MLX safetensors, 1.55 GB | Kanana Open License | Fidelidad KL 0.001771 frente a BF16 |
| kanana-2-o-1.3b-Uncensored-MLX-6bit (mismo autor) | 1.3B | no disponible | MLX safetensors, 1.27 GB | Kanana Open License | KL 0.004932; 95.83-96.86% top-1 |
| kanana-2-o-1.3b-Uncensored-MLX-4bit (mismo autor) | 1.3B | no disponible | MLX safetensors, 0.98 GB | Kanana Open License | KL 0.044819; 88.43-90.67% top-1 |
| kakaocorp/kanana-2-o-1.3b (base oficial) | 1.3B | no disponible | no disponible | Kanana Open License (presumible) | MMLU 54.09%, GSM8K strict 9.02%, IFEval 83.09% |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste uncensored implica que el modelo responde con menos rechazos que el base; conviene anadir filtros y politicas de uso en productos orientados al publico.
- Riesgo de alucinacion propio de un modelo de 1.3B: MMLU 54.03% y HellaSwag 54.38% indican un conocimiento limitado fuera de dominios muy especializados.
- La cuantizacion a 3 y 4 bits degrada gravemente la fidelidad (KL de 0.229 y 0.042, respectivamente); la propia model card las marca como orientadas a entornos con memoria limitada.
- Solo soporta coreano e ingles; no hay validacion para castellano ni otras lenguas.
- No se documentan capacidades de tool calling, agentes, vision ni audio, por lo que no debe asumirse su disponibilidad.
- Licencia Kanana Open License Agreement: revisar `LICENSE`, `AIHUB_DATASETS.md` y `NOTICE` antes de cualquier uso comercial, ya que las condiciones no se detallan en el texto proporcionado.
- El entrenamiento y la arquitectura del modelo base no se documentan en la ficha, lo que limita la trazabilidad para usos regulados.
- La ejecucion depende de `mlx-lm >= 0.31.3`; versiones anteriores no garantizan compatibilidad con estos pesos.
- El recuento de parametros del modelo base no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Modelo base (uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/LICENSE
- Datasets: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/AIHUB_DATASETS.md
- Aviso legal: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/NOTICE
- Benchmarks: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
