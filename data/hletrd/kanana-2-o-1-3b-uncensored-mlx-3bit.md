# hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit

## Resumen

kanana-2-o-1.3b-Uncensored-MLX-3bit es una cuantizacion en 3 bits (MLX, `group_size=64`, 0,84 GB) del modelo hletrd/kanana-2-o-1.3b-Uncensored, a su vez una variante "uncensored" del modelo base kakaocorp/kanana-2-o-1.3b. Lo publica el usuario hletrd en Hugging Face y esta pensado para ejecucion local en Apple Silicon mediante la libreria `mlx-lm` (>= 0.31.3), con `embed_tokens` y `lm_head` mantenidos en 8 bits para limitar la degradacion.

El modelo base es un transformer de 1,3 mil millones de parametros, solo texto, con soporte de coreano e ingles y una plantilla de chat con modo de razonamiento (etiquetas think) y modo `no_think`. Esta version concreta prioriza la huella de memoria minima (0,84 GB en disco) sobre la fidelidad numerica: la cuantizacion a 3 bits produce una divergencia KL media de 0,250833 y una coincidencia top-1 del 75,38% en WikiText-2 frente a la referencia BF16.

Su relevancia es practica: permite desplegar un modelo conversacional bilingue coreano/ingles en equipos con poca memoria unificada, a costa de una perdida de precision notable que el autor documenta de forma transparente en tablas comparativas entre builds de 8, 6, 4 y 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base step3p5/kanana-2-o-1.3b); detalles internos no disponibles |
| Parametros totales | 1,3 mil millones (segun el nombre del modelo; recuento de parametros sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la evaluacion usa `max_len=8192`) |
| Tipos de cuantizacion | MLX 3-bit, `group_size=64`; `embed_tokens` y `lm_head` en 8-bit |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 0,84 GB |
| Libreria | mlx (`mlx-lm >= 0.31.3`) |
| Modelo base | hletrd/kanana-2-o-1.3b-Uncensored (relacion: quantized) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, atencion, datos de entrenamiento o proceso de alineacion). El tag `step3p5` sugiere que la familia kanana-2 deriva de una arquitectura tipo Step 3.5, pero no se aportan especificaciones tecnicas verificables en la model card. El modelo base es solo texto y emplea una plantilla de chat con modo de razonamiento opcional (etiquetas think) y un modo `no_think` por defecto en las evaluaciones.

La innovacion tecnica documentada reside en la cuantizacion: se aplica cuantizacion de 3 bits con `group_size=64` a todas las capas excepto los embeddings y la cabeza de salida (`lm_head`), que se mantienen en 8 bits. El autor publica metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) sobre tres conjuntos: WikiText-2 (80x512), Chat (33x512) y un conjunto bilingue Held-out (39x512). Respecto a la variante "uncensored" del modelo base, la model card indica que se eliminan restricciones de contenido, pero no se documenta el metodo de entrenamiento empleado para ello.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento con etiquetas think, desactivable mediante plantilla `no_think`.
- Resolucion de problemas matematicos basicos (GSM8K flex 55,34% en BF16).
- Seguimiento de instrucciones moderado (IFEval prompt strict 73,75% en BF16).
- Razonamiento de sentido comun y conocimiento general (MMLU 54,03%, HellaSwag 54,38% en BF16).
- Contenido sin filtros de censura por diseno ("uncensored").
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Multilingue limitado a coreano e ingles.

## Casos de uso

- Asistente conversacional local en Mac con memoria unificada limitada: el build de 0,84 GB cabe holgadamente en equipos Apple Silicon de 8 GB y permite conversaciones multi-turno bilingues coreano/ingles sin conexion.
- Prototipado rapido de chatbots en coreano: el modelo mantiene un rendimiento MMLU equivalente al base (54,03% frente a 54,09%) y ofrece respuestas en coreano nativo, adecuado para demos y pruebas de concepto.
- Generacion de texto creativo sin filtros: la variante uncensored permite explorar narrativa o guiones donde los modelos alineados rechazan ciertos temas; debe usarse con supervision humana.
- Evaluacion de tecnicas de cuantizacion: al publicar el autor metricas KL y top-1 para builds de 8, 6, 4 y 3 bits, el repositorio sirve como caso de estudio reproducible de la relacion tamano/precision en MLX.
- Educacion e investigacion sobre modelos compactos: util para estudiar el comportamiento de modelos de 1,3B en tareas de razonamiento y matematicas basicas (GSM8K flex 55,34%).
- Ejecucion en entornos de recursos restringidos: el formato MLX 3-bit permite integrar el modelo en aplicaciones de escritorio o notebooks Apple con poca RAM, aunque con degradacion de calidad notable.
- Clasificacion y resumen de texto en coreano/ingles: tareas de procesamiento ligero donde la perdida de precision del 3-bit es aceptable.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion frente a MLX BF16 (medido en `mlx-lm 0.31.3`):

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 / 97,51% | 0,001334 / 98,17% | 0,001827 / 97,69% | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 / 95,83% | 0,004215 / 96,86% | 0,005333 / 96,11% | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 / 88,96% | 0,039666 / 90,67% | 0,052364 / 88,43% | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 / 75,38% | 0,226546 / 77,77% | 0,296489 / 74,37% | 0,250833 | 7/7 |

Capacidad frente al modelo base kakaocorp/kanana-2-o-1.3b (evaluado en BF16 con `transformers`, plantilla `no_think`, decodificacion greedy, `max_len=8192`):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 54,09% | 54,03% | -0,06 pp |
| GSM8K (5-shot) | Strict / Flex | 9,02% / 51,48% | 14,40% / 55,34% | +5,38 / +3,87 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 48,29% | 47,27% | -1,02 pp |
| HellaSwag (10-shot) | Acc (norm) | 54,36% | 54,38% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,08% / 83,09% | 73,75% / 81,29% | -3,33 / -1,80 pp |

Nota: los resultados de capacidad corresponden al modelo sin cuantizar; el build de 3 bits presenta una degradacion adicional significativa (KL media 0,250833, top-1 75,38% en WikiText-2).

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: aproximadamente 0,84 GB de pesos en disco; con overhead de runtime y cache KV, el consumo real sera algo superior (cifra exacta no disponible).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte Metal; el formato MLX esta orientado exclusivamente a Apple Silicon.
- Cabe en consumer GPU: si, en cualquier Mac con memoria unificada de 8 GB o superior; no es ejecutable directamente en GPU NVIDIA/AMD con MLX (requeriria conversion a otro formato).
- Opciones de despliegue: `mlx-lm` (>= 0.31.3) mediante `python -m mlx_lm generate`; conversiones a GGUF/llama.cpp, Ollama, vLLM o TGI no disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-3bit | 1,3B | No disponible (eval. a 8192) | MMLU 54,03% en BF16; top-1 75,38% en 3-bit | Kanana Open License | Hugging Face (MLX) |
| hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit | 1,3B | No disponible | Top-1 97,51% en WikiText-2; 1,55 GB | Kanana Open License | Hugging Face (MLX) |
| kakaocorp/kanana-2-o-1.3b | 1,3B | No disponible | MMLU 54,09% | Kanana Open License | Hugging Face |
| hletrd/kanana-2-o-1.3b-Uncensored (BF16) | 1,3B | No disponible | MMLU 54,03%; GSM8K flex 55,34% | Kanana Open License | Hugging Face |

La comparativa se limita a variantes del mismo modelo; no se dispone de datos de modelos de otros fabricantes de tamano equivalente en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada sustancialmente la calidad: divergencia KL media de 0,250833 y coincidencia top-1 del 75,38% en WikiText-2, muy por debajo de los builds de 4, 6 y 8 bits. El autor la recomienda solo para entornos con memoria muy limitada.
- El modelo es "uncensored": no aplica filtros de contenido, lo que aumenta el riesgo de generar material sensible, ofensivo o inapropiado; requiere supervision y politicas de uso en produccion.
- Riesgo de alucinacion elevado en un modelo de 1,3B, agravado por la cuantizacion agresiva.
- Cobertura linguistica limitada a coreano e ingles; no se garantiza calidad en castellano.
- La licencia Kanana Open License Agreement (`license: other`) puede imponer restricciones de uso comercial; debe revisarse el archivo LICENSE y NOTICE antes de desplegar.
- El formato MLX solo es ejecutable en Apple Silicon; no hay version GGUF ni soporte para otros backends documentado.
- No se documentan capacidades de tool calling, agentes ni vision.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el.
- La fecha de creacion del repositorio (2026) y la ausencia de likes indican un proyecto reciente y poco validado por la comunidad (502 descargas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Modelo original: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Build MLX 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Benchmarks: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/LICENSE
- AIHUB datasets: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/AIHUB_DATASETS.md
- NOTICE: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit/blob/main/NOTICE
