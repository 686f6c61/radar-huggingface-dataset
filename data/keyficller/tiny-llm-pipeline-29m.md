# KeyFicller/tiny-llm-pipeline-29m

## Resumen

tiny-llm-pipeline-29m es un modelo de lenguaje de aproximadamente 29 millones de parámetros (28.975.616 exactos) especializado en generación de texto en chino. Lo publica el autor KeyFicller como artefacto de un proyecto de capstone, dentro del repositorio AEFS-Capstones / tiny-llm-pipeline. No es un modelo pensado para producción general, sino una pieza didáctica y reproducible que documenta un pipeline completo de entrenamiento en tres etapas: preentrenamiento por siguiente token, ajuste por instrucciones (SFT) y alineamiento con DPO.

La arquitectura es un transformer decoder de tipo GPT con vocabulario de 6400 tokens, dimensión de modelo de 512, 8 capas, 8 cabezas de consulta y 2 cabezas KV (atención agrupada, GQA), con embedding atado a la capa de salida. El contexto máximo no está documentado en la información disponible; el repositorio de origen limita las evaluaciones a 128 tokens nuevos por respuesta.

Su interés actual es metodológico: ofrece pesos tensor-idénticos a las salidas de entrenamiento en las tres etapas, junto con métricas de estilo y diversidad medidas sobre un conjunto fijo de 40 prompts, lo que permite estudiar el efecto del SFT y del DPO sobre un modelo minúsculo. La licencia no está especificada, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (estilo GPT), 8 capas, 8 cabezas de consulta, 2 cabezas KV (GQA), embedding atado |
| Parametros totales | 28.975.616 (~29M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `ckpt.pt` de PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | chino (zh) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`ckpt.pt` por etapa: `pretrain`, `sft`, `dpo`) + `tokenizer/tokenizer.json` |
| Vocabulario | 6400 tokens (BPE) |
| Dimension del modelo | 512 |
| Etapas publicadas | pretrain (step 34500), sft (step 5000), dpo (step 100) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso con vocabulario de 6400 tokens, anchura 512, 8 capas, 8 cabezas de consulta y 2 cabezas KV (atención agrupada), y embedding atado entre entrada y salida. El entrenamiento se organiza en tres fases documentadas: un preentrenamiento por siguiente token hasta el paso 34500 con perplejidad de validación de 11,8; un ajuste por instrucciones (SFT) de 5000 pasos que reduce la perplejidad de respuesta en holdout de 38,15 a 6,34; y un alineamiento DPO de 100 pasos hacia una voz de estilo "Doubao".

La innovación destacable no está en la arquitectura, sino en la trazabilidad del pipeline: los pesos son tensor-idénticos a las salidas de entrenamiento, el `ckpt.pt` conserva `model`, `cfg`, `step`, `seed`, `tokenizer_hash`, `tokens` y `cursor`, y el optimizador se elimina explícitamente, de modo que no se puede reanudar el entrenamiento pero sí hacer inferencia. El tokenizador viaja con los pesos y debe usarse con ellos, porque la asignación de identificadores BPE no es estable entre versiones de `tokenizers`. El DPO se evalúa por pares contra el SFT sobre los mismos 40 prompts: mejora media de +1,27 en la puntuación de estilo, intervalo de confianza bootstrap del 95% [0,55; 1,96] y tasa de victoria del 77,5%.

## Capacidades

- Generación de texto en chino por siguiente token, con decodificación greedy en las evaluaciones publicadas.
- Respuesta a instrucciones tras la etapa SFT (perplejidad de respuesta en holdout de 6,34).
- Alineamiento de estilo conversacional tras DPO, orientado a una voz "Doubao-style" con respuestas más cortas y densas en marcadores.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multimodal (visión, audio) ni modo de razonamiento con etiquetas think.
- Multilingüismo limitado al chino según los metadatos del modelo.

## Casos de uso

- Estudio del efecto del SFT y del DPO en modelos pequeños: los tres checkpoints permiten comparar, sobre los mismos 40 prompts, cómo cambian la perplejidad, la diversidad de 4-gramas entre prompts y la longitud media de respuesta (192, 116 y 72 caracteres en pretrain, sft y dpo respectivamente).
- Docencia de pipelines de entrenamiento: el layout `tokenizer/tokenizer.json` y `<stage>/ckpt.pt` con `Bundle.load()` facilita reproducir la carga de cada etapa en un cuaderno o práctica.
- Investigación sobre colapso de diversidad en alineamiento: la caída de diversidad de 0,848 a 0,805 y el aumento de respuestas que abren con una racha "最…最…" (de 0/40 a 18/40) ofrecen un caso concreto para medir sobreajuste de estilo.
- Generación de texto corto en chino con recursos mínimos: con ~29M parámetros cabe en cualquier GPU consumer e incluso en CPU, útil para prototipos de completado de frases o respuestas breves.
- Pruebas de tokenizadores y de estabilidad de identificadores BPE: el aviso del autor sobre la inestabilidad entre versiones de `tokenizers` lo convierte en un banco de pruebas para validar hashes de tokenizador.
- Evaluación de estrategias de decodificación: la necesidad documentada de fijar `repetition_penalty` entre 1,3 y 1,5 permite experimentar con penalizaciones y bucles en modelos diminutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las únicas métricas publicadas son internas, sobre 40 prompts congelados del repositorio de origen, decodificación greedy, `repetition_penalty=1.5` y `max_new=128`:

| Metrica | pretrain | sft | dpo |
|---|---|---|---|
| Perplejidad de validacion | 11,8 | no disponible | no disponible |
| Perplejidad de respuesta en holdout | 38,15 (antes de SFT) | 6,34 | no disponible |
| Puntuacion de estilo | 0,09 | 1,06 | 2,33 |
| Respuestas que abren con racha "最…最…" (primeros 30 caracteres, >=2 aciertos) | 0/40 | 0/40 | 18/40 |
| Diversidad de 4-gramas entre prompts | 0,848 | 0,840 | 0,805 |
| Longitud media de respuesta (caracteres) | 192 | 116 | 72 |

La puntuación de estilo es una densidad ponderada de marcadores, no un modelo juez; solo es interpretable junto a las filas de diversidad y longitud.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~29M parámetros (el repo completo ocupa 0,7 GB con las tres etapas); en fp16 o cuantizado, muy por debajo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) sin problemas de memoria.
- Cabe holgadamente en cualquier GPU consumer.
- Opciones de despliegue: carga directa con PyTorch mediante `Bundle.load()` del repositorio de origen. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos en GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables ni de alternativas documentadas en la información proporcionada. Como referencia estructural, el modelo se sitúa en la franja de modelos minúsculos de menos de 50M de parámetros, pero no se han publicado comparaciones con otros modelos de esa categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tiny-llm-pipeline-29m | ~29M | no disponible | no disponible | Hugging Face (KeyFicller) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el alineamiento DPO hacia una voz "Doubao-style" puede introducir sesgos de estilo y de longitud no medidos.
- Riesgo de alucinación: alto por el tamaño del modelo y por un preentrenamiento de perplejidad de validación 11,8; no hay evaluación de veracidad.
- Bucles de generación: sin `repetition_penalty` entre 1,3 y 1,5, los pesos DPO entran en bucle según el propio autor.
- Colapso de diversidad tras DPO: la diversidad de 4-gramas baja de 0,848 a 0,805 y 18 de 40 respuestas comparten una apertura "最…最…", lo que indica sobreajuste al estilo objetivo.
- Tokenizador acoplado: debe usarse el `tokenizer.json` incluido; un tokenizador reentrenado deja las filas de embedding sin sentido por la inestabilidad de identificadores BPE entre versiones.
- Sin reanudación de entrenamiento: el optimizador está eliminado de los checkpoints, así que `--resume` no es posible.
- Idioma: solo chino; no se documenta soporte de castellano ni de otros idiomas.
- Licencia: no disponible, por lo que no se puede asumir uso comercial sin autorización explícita del autor.
- Contexto máximo no documentado, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KeyFicller/tiny-llm-pipeline-29m
- Repositorio de origen (proyecto tiny-llm-pipeline): https://github.com/KeyFicller/AEFS-Capstones/tree/main/projects/tiny-llm-pipeline
