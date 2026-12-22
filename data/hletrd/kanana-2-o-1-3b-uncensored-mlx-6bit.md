# hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-6bit es una cuantizacion en formato MLX a 6 bits del modelo hletrd/kanana-2-o-1.3b-Uncensored, que a su vez deriva de kakaocorp/kanana-2-o-1.3b. El modelo base es un transformer decoder-only de 1,3 mil millones de parametros, orientado a generacion de texto y conversacion, con soporte para coreano e ingles. Esta version concreta ha sido publicada por el usuario hletrd y esta pensada para ejecutarse en Apple Silicon mediante la libreria mlx-lm (version 0.31.3 o superior).

La relevancia de esta ficha radica en que ofrece una variante cuantizada con un equilibrio medido entre tamano (1,27 GB) y fidelidad numerica frente al modelo en BF16. El autor publica metricas de divergencia KL y acuerdo top-1 sobre tres conjuntos de evaluacion (WikiText-2, Chat y Held-out bilingue), lo que permite comparar objetivamente el coste de la cuantizacion a 6 bits frente a las variantes de 8, 4 y 3 bits.

El modelo esta marcado como "uncensored", lo que implica que se ha reducido o eliminado el filtrado de contenido del modelo base. La licencia es la Kanana Open License Agreement, que impone condiciones especificas distintas de las licencias permisivas habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta step3p5 en el repo; detalles exactos no disponibles) |
| Parametros totales | 1,3 mil millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en la evaluacion del modelo base se uso max_len=8192) |
| Tipos de cuantizacion | MLX 6-bit con group_size=64; embed_tokens y lm_head a 8-bit |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 1,3 mil millones de parametros entrenado por Kakao Corp (kakaocorp/kanana-2-o-1.3b). La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "step3p5" en el repositorio sugiere una variante o version especifica de la arquitectura Kanana, pero no se proporcionan mas detalles tecnicos.

Esta version concreta es una cuantizacion post-entrenamiento realizada con MLX: los pesos se comprimen a 6 bits con un tamano de grupo de 64, mientras que las capas de embedding y la cabeza de salida (lm_head) se mantienen a 8 bits para preservar precision. El autor reporta metricas de fidelidad frente al modelo en BF16: una divergencia KL media de 0,004932 y un acuerdo top-1 del 95,83% en WikiText-2, 96,86% en Chat y 96,11% en el conjunto Held-out bilingue, con 6 de 7 respuestas correctas en la evaluacion cualitativa. La variante "Uncensored" del modelo base modifica el comportamiento de rechazo del modelo original.

## Capacidades

- Generacion de texto en coreano e ingles.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y matematicas basicas: en GSM8K (5-shot) el modelo uncensored obtiene 14,40% estricto y 55,34% flexible, frente a 9,02% y 51,48% del base.
- Conocimiento general evaluado en MMLU (5-shot) con 54,03% de precision.
- Seguimiento de instrucciones evaluado en IFEval (0-shot) con 73,75% de prompt strict y 81,29% de instruction strict.
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones que el modelo base filtraria.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo en MLX 6-bit ocupa 1,27 GB y se ejecuta con mlx-lm >= 0.31.3, lo que permite desplegarlo en portatiles y equipos de sobremesa con memoria unificada moderada sin GPU dedicada.
- Asistentes conversacionales en coreano e ingles: el modelo soporta generacion conversacional multi-turno, adecuado para prototipos de chatbot en esos dos idiomas donde se requiera baja huella de memoria.
- Evaluacion comparativa de cuantizacion: las metricas KL y top-1 publicadas permiten usar esta variante como referencia para estudiar el impacto de la cuantizacion a 6 bits frente a 8 y 4 bits en tareas de generacion.
- Generacion de texto en entornos con restricciones de memoria: con 1,27 GB de pesos, es viable en dispositivos donde un modelo de 1,3B en BF16 (aproximadamente 2,6 GB) no cabria comodamente.
- Tareas de razonamiento matematico ligero: el modelo muestra una mejora notable en GSM8K respecto al base (14,40% estricto frente a 9,02%), por lo que puede emplearse en ejercicios aritmeticos de pocos pasos.
- Investigacion sobre modelos "uncensored": util para estudiar diferencias de comportamiento entre un modelo base filtrado y su variante sin censura, dado que el autor publica comparativas directas en MMLU, GSM8K, ARC, HellaSwag e IFEval.
- Prototipado de aplicaciones de generacion de texto en pipelines MLX: integrable mediante `python -m mlx_lm generate` o la API de mlx-lm para pruebas rapidas de prompts.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a MLX BF16 (6/7 respuestas correctas):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 / 97,51% | 0,001334 / 98,17% | 0,001827 / 97,69% | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 / 95,83% | 0,004215 / 96,86% | 0,005333 / 96,11% | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 / 88,96% | 0,039666 / 90,67% | 0,052364 / 88,43% | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 / 75,38% | 0,226546 / 77,77% | 0,296489 / 74,37% | 0,250833 | 7/7 |

Capacidad frente al modelo base (evaluado en BF16 con transformers, plantilla `no_think` por defecto, decodificacion greedy, max_len=8192, frente a kakaocorp/kanana-2-o-1.3b):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09% | 54,03% | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02% / 51,48% | 14,40% / 55,34% | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29% | 47,27% | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36% | 54,38% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08% / 83,09% | 73,75% / 81,29% | -3,33 / -1,80 pp |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 1,27 GB de pesos en 6-bit, mas overhead de contexto y KV cache; con 8K de contexto el consumo total dependera del runtime MLX.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA ni con llama.cpp en su formato nativo.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada; no esta pensado para GPUs NVIDIA/AMD sin conversion previa.
- Opciones de despliegue: mlx-lm >= 0.31.3 (`python -m mlx_lm generate`); no se documentan vLLM, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-6bit | 1,3B | no disponible | MLX 6-bit (1,27 GB) | kanana-open-license | Hugging Face (487 descargas) |
| kanana-2-o-1.3b-Uncensored-MLX-8bit | 1,3B | no disponible | MLX 8-bit (1,55 GB) | kanana-open-license | Hugging Face |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | 1,3B | no disponible | MLX 4-bit (0,98 GB) | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (base) | 1,3B | no disponible | safetensors BF16 | kanana-open-license | Hugging Face |

La variante de 6 bits ofrece un acuerdo top-1 del 95,83% en WikiText-2 frente al 97,51% de la de 8 bits, con un ahorro de 0,28 GB. Frente a la de 4 bits, la ganancia en fidelidad es sustancial (Mean KL 0,004932 frente a 0,044819, aproximadamente diez veces menor), lo que la convierte en el punto de equilibrio recomendado para memoria moderada.

## Limitaciones y advertencias

- Modelo "uncensored": al haberse reducido el filtrado del modelo base, puede generar contenido que el modelo original rechazaria; requiere evaluacion de seguridad antes de uso en produccion.
- Riesgo de alucinacion: como todo modelo de 1,3B, la precision factual es limitada; MMLU de 54,03% indica conocimiento general moderado.
- Contexto: no se documenta la longitud maxima de contexto del modelo; las evaluaciones usan max_len=8192, pero no se confirma como limite oficial.
- Idiomas: solo coreano e ingles; no hay soporte documentado para castellano ni otros idiomas.
- Licencia: Kanana Open License Agreement impone condiciones especificas; es necesario revisar LICENSE, AIHUB_DATASETS.md y NOTICE antes de uso comercial.
- Compatibilidad: el formato MLX solo funciona en Apple Silicon con mlx-lm >= 0.31.3; no es directamente utilizable en entornos CUDA.
- Parametros sin verificar: el recuento de 1,3B proviene del nombre del modelo y no ha sido verificado.
- Cuantizacion agresiva: aunque 6 bits mantiene buena fidelidad, existe degradacion medible frente a BF16 (Mean KL 0,004932).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Modelo base (uncensored): https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Variante MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- BENCHMARKS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/LICENSE
- AIHUB_DATASETS.md: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit/blob/main/NOTICE
