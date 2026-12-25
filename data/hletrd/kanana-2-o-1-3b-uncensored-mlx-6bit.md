# hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo hletrd/kanana-2-o-1.3b-Uncensored, un modelo de generacion de texto de 1.3B parametros derivado de kakaocorp/kanana-2-o-1.3b al que el autor ha aplicado un proceso de "uncensoring" para reducir los rechazos en dominios sensibles. La cuantizacion, publicada por el usuario hletrd, usa `group_size=64` y mantiene `embed_tokens` y `lm_head` en 8 bits, con un tamano de repo de 1.27 GB (1.3 GB en total).

Esta orientada a inferencia local en hardware Apple Silicon mediante `mlx-lm >= 0.31.3`, lo que la hace relevante para desarrolladores que quieren ejecutar un modelo conversacional bilingue (coreano e ingles) en un Mac sin GPU dedicada. El autor documenta de forma inusual el impacto de la cuantizacion: frente a BF16, la version de 6 bits conserva una divergencia KL media de 0.004932 y un 95,83-96,86% de acuerdo top-1, muy lejos de la degradacion que aparece por debajo de 4 bits.

El modelo base conserva el rendimiento del original en MMLU (54,03% frente a 54,09%) y mejora en GSM8K, con una ligera perdida en IFEval y ARC-Challenge. La licencia aplicable es la Kanana Open License Agreement, no una licencia OSI estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (etiqueta `step3p5` en los tags; detalles de bloque no disponibles) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | No aplica: no se indica que sea MoE |
| Longitud de contexto | 8192 tokens (usado en las evaluaciones del autor con `max_len=8192`) |
| Tipos de cuantizacion | MLX 6-bit, `group_size=64`, con `embed_tokens` y `lm_head` en 8 bits (existen variantes 8-bit, 4-bit y 3-bit publicadas por el mismo autor) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (license: other) |
| Formato de pesos | safetensors en formato MLX; tamano 1.27 GB (repo 1.3 GB) |
| Libreria | mlx-lm >= 0.31.3 |
| Pipeline | text-generation |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored (relacion: quantized) |
| Modelo original | kakaocorp/kanana-2-o-1.3b |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura interna del modelo original; los tags incluyen `step3p5` y se trata de un modelo de texto unicamente, orientado a generacion conversacional. La cuantizacion se ha realizado con las herramientas de MLX sobre los pesos del modelo "uncensored", aplicando 6 bits con `group_size=64` para las capas lineales y manteniendo los embeddings de entrada y la cabeza de salida en 8 bits para limitar la perdida de calidad. No se documenta el proceso de entrenamiento del modelo base original (numero de tokens, composicion del dataset, RLHF/DPO) ni el procedimiento concreto de "uncensoring" aplicado en el paso intermedio.

El autor proporciona evaluaciones sistematicas del efecto de la cuantizacion: con 6 bits se obtiene una divergencia KL media de 0,004932 frente a BF16, frente a 0,001771 en la version de 8 bits y 0,044819 en 4 bits, lo que situa a la de 6 bits como el punto de equilibrio recomendado por encima del umbral de 4,5 bits por peso. En cuanto al cambio de comportamiento respecto al original de Kakao, el modelo "uncensored" mantiene MMLU (54,03% frente a 54,09%) y HellaSwag (54,38% frente a 54,36%), mejora GSM8K (14,40% / 55,34% estricto/flexible frente a 9,02% / 51,48%) y pierde algo de seguimiento de instrucciones (IFEval 73,75% frente a 77,08%) y razonamiento (ARC-Challenge 47,27% frente a 48,29%).

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Razonamiento y matematicas basicas: GSM8K con 14,40% de acierto estricto en modo 5-shot, modesto pero superior al modelo original.
- Comprension de conocimiento general: MMLU 54,03% en 5-shot.
- Seguimiento de instrucciones: IFEval con 73,75% de cumplimiento estricto de prompt y 81,29% de instruccion.
- Reduccion de rechazos y respuestas de censura en dominios sensibles, objetivo explicito del modelo base.
- Soporte de plantilla "no_think" (el autor evalua con esa plantilla por defecto), aunque la model card no documenta etiquetas think ni modo de razonamiento explicito.
- No se documenta soporte de tool calling, function calling, capacidades de agente, vision, audio ni multimodalidad.

## Casos de uso

- Asistente conversacional local en Mac: con 1,27 GB de pesos y MLX se puede ejecutar en Apple Silicon sin GPU dedicada, integrandolo en una app de escritorio o CLI para chats personales en coreano o ingles.
- Prototipado rapido de chatbots: el modelo cabe en memoria de forma holgada y permite iterar sobre prompts y flujos conversacionales antes de pasar a modelos mayores.
- Generacion de texto libre sin filtros en entornos de investigacion: la variante "uncensored" es adecuada para estudios sobre seguridad, sesgos o evaluacion de rechazos que requieren respuestas no filtradas.
- Pruebas de cuantizacion y comparacion de precision: el autor publica tablas KL/top-1 para 8/6/4/3 bits, lo que lo convierte en un caso de estudio util para validar pipelines de cuantizacion MLX.
- Procesamiento de texto en lote de baja latencia en local: con 1.3B y 6 bits se puede hacer generacion batch en un portatil para tareas sencillas como resumenes cortos o clasificacion informal.
- Evaluacion de modelos bilingues ko/en: util como baseline pequeno para medir el rendimiento de modelos mayores en tareas coreano-ingles.
- Experimentos con modelos "uncensored": permite comparar el efecto del procedimiento de uncensoring sobre benchmarks estandar frente al modelo original.

## Benchmarks y rendimiento

Tabla de fidelidad de la cuantizacion frente a BF16 (medida en mlx-lm 0.31.3, con WikiText-2 80x512, Chat 33x512 y Held-out bilingue 39x512):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Respuestas |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 / 97,51% | 0,001334 / 98,17% | 0,001827 / 97,69% | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 / 95,83% | 0,004215 / 96,86% | 0,005333 / 96,11% | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 / 88,96% | 0,039666 / 90,67% | 0,052364 / 88,43% | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 / 75,38% | 0,226546 / 77,77% | 0,296489 / 74,37% | 0,250833 | 7/7 |

Comparativa de capacidades en BF16 (transformers, plantilla `no_think`, decoding greedy, `max_len=8192`) frente al modelo original de Kakao:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09% | 54,03% | -0,06 pp |
| GSM8K (5-shot) | Estricto / Flexible | 9,02% / 51,48% | 14,40% / 55,34% | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Accuracy normalizada | 48,29% | 47,27% | -1,02 pp |
| HellaSwag (10-shot) | Accuracy normalizada | 54,36% | 54,38% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst estricto | 77,08% / 83,09% | 73,75% / 81,29% | -3,33 / -1,80 pp |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,27 GB de pesos (repo 1,3 GB) mas overhead de KV cache y activaciones; en la practica, por debajo de 2 GB en 6 bits.
- GPU recomendadas: Apple Silicon con MLX (series M1 a M4 son el objetivo natural). No se documenta soporte para GPU NVIDIA/AMD en esta build MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; en GPUs NVIDIA seria necesario convertir a otro formato (no disponible en el repositorio).
- Opciones de despliegue: `mlx-lm >= 0.31.3` mediante `python -m mlx_lm generate --model hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit --prompt "..."`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta build concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-6bit | No disponible (1,3B en el nombre del modelo) | 8192 | MMLU 54,03%, GSM8K 14,40%, IFEval 73,75% | Kanana Open License | MLX, safetensors |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | No disponible | 8192 | KL 0,001771, top-1 ~97,5-98,2% | Kanana Open License | MLX, safetensors |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | No disponible | 8192 | KL 0,044819, top-1 ~88,4-90,7% | Kanana Open License | MLX, safetensors |
| kakaocorp/kanana-2-o-1.3b (original) | No disponible | No disponible | MMLU 54,09%, GSM8K 9,02%, IFEval 77,08% | Kanana Open License | BF16, transformers |

Comparativas con modelos de otros autores del mismo tamano: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una cuantizacion de 6 bits: la divergencia KL media de 0,004932 frente a BF16 implica una perdida pequena pero medible en la distribucion de salidas; no es equivalente bit a bit al modelo en precision completa.
- El prefijo "uncensored" implica que se han reducido los controles de seguridad respecto al modelo original, por lo que puede generar contenido sensible o inapropiado; no debe desplegarse en productos de cara al publico sin moderacion adicional.
- Riesgo de alulcinacion relevante: en GSM8K solo alcanza 14,40% estricto y MMLU ronda el 54%, propio de un modelo de 1.3B de capacidad limitada.
- Limite de contexto de 8192 tokens: insuficiente para casos de uso que requieran ventanas largas (documentos extensos, repos completos).
- Solo soporta coreano e ingles; no hay evaluacion de calidad en castellano ni en otros idiomas.
- La licencia Kanana Open License Agreement es una licencia propia con restricciones; debe revisarse antes de uso comercial, y el autor remite a LICENSE, AIHUB_DATASETS.md y NOTICE.
- Esta build solo funciona en MLX (Apple Silicon); no sirve directamente para servidores con GPUs NVIDIA sin conversion de pesos.
- No se documenta soporte de tool calling ni modo de agente, por lo que no es adecuado para pipelines que requieran function calling fiable.
- El tamano exacto de parametros no esta verificado en el repositorio; las cifras de "1.3b" provienen del nombre del modelo y no deben usarse para dimensionar VRAM sin comprobacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Modelo base (uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original de Kakao: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/resolve/main/accuracy-by-size.csv
- Licencia (LICENSE): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/resolve/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/resolve/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/resolve/main/NOTICE
