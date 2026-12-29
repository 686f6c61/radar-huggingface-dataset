# Javixy/parametro-golfo-minigolfo-qwen3-muon-5080

## Resumen

`parametro-golfo-minigolfo-qwen3-muon-5080` es un modelo de lenguaje causal de tipo transformer denso, entrenado desde cero por el usuario Javixy para el reto Parámetro Minigolfo de Cervantes Labs. Sigue la arquitectura de Qwen3 con normalización y atención por cabezas, con 76,86 millones de parámetros, 15 capas, ancho oculto de 640 y atención GQA de 10 cabezas de consulta y 2 de clave/valor.

Su objetivo es modelar texto en las cuatro lenguas oficiales del Estado español (español, catalán, gallego y euskera) con un presupuesto de cómputo reducido: se entrenó sobre los 500 millones de tokens oficiales del reto en una única RTX 5080, empleando 2.269 horas de GPU. En la evaluación de BPB v1.2 obtiene 1.0955 de BPB ponderado, frente al baseline del reto de 1.1688.

Es relevante como referencia de entrenamiento eficiente con optimizador Muon aplicado a las matrices de los bloques y AdamW a embeddings y escalas, así como por su licencia y contexto limitados (1.000 tokens), lo que lo hace apto para tareas de modelado lingüístico y prototipado, no para aplicaciones de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (estilo Qwen3) con GQA (10 cabezas de consulta, 2 de clave/valor), 15 capas, ancho 640 |
| Parametros totales | 76.862.720 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (checkpoints en subcarpetas `ck_010` a `ck_100`, con configuración de Transformers y tokenizador oficial) |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con 15 capas, dimensión de modelo de 640 y atención agrupada por consultas (GQA) con 10 cabezas de consulta y 2 de clave/valor. Tiene 76.862.720 parámetros y una ventana de contexto de 1.000 tokens. La carga se realiza con `AutoModelForCausalLM.from_pretrained` indicando `subfolder="ck_100"`, junto con `AutoTokenizer.from_pretrained` para el tokenizador oficial del reto.

El entrenamiento usó los 500.000.000 tokens oficiales del reto en su orden original y con el tokenizador del reto, semilla 101, precisión BF16, lote de 100 filas y microlote de 10. La innovación técnica principal es el uso de Muon en las matrices de los bloques y AdamW en embeddings y escalas. Todo el entrenamiento se ejecutó en una RTX 5080 con 2.269 horas de GPU y un coste estimado de 293.295.249.408.000.000 FLOPs. Se documentan la revisión del corpus (`afaac338583a34e7437504a26f2bfb12f7424285`) y el commit del entrenador (`d0aa2c5e964d0238827bfb77ab98bb7491d5e447`).

## Capacidades

- Generación de texto causal en español, catalán, gallego y euskera.
- Modelado de lenguaje y estimación de probabilidad de secuencias (evaluado mediante BPB).
- Continuación de texto y completado de prompts breves (hasta 1.000 tokens de contexto).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documentan capacidades de visión, audio ni multimodalidad.
- No se documentan capacidades específicas de matemáticas o generación de código más allá de lo que surja de su entrenamiento general.

## Casos de uso

- Modelado de lenguaje para investigación lingüística: el modelo permite calcular perplejidad y BPB sobre corpus en es, ca, gl y eu, siendo útil para comparar técnicas de entrenamiento como Muon frente a AdamW en presupuestos reducidos.
- Prototipado de generación de texto breve: con 1.000 tokens de contexto resulta adecuado para completar frases, titulares o párrafos cortos en las cuatro lenguas, siempre que no se requiera coherencia a largo plazo.
- Experimentos reproducibles de entrenamiento: los checkpoints intermedios (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`) permiten estudiar curvas de aprendizaje y comparar el impacto del número de tokens vistos.
- Filtrado o puntuación de datos: al ser un modelo causal pequeño, puede usarse para asignar probabilidades a documentos y filtrar corpus por perplejidad en las lenguas soportadas.
- Educación y docencia: sirve como ejemplo didáctico de entrenamiento completo desde cero de un transformer, incluyendo elección de optimizador y registro de FLOPs y horas de GPU.
- Baseline para retos de eficiencia: su BPB ponderado de 1.0955 frente al 1.1688 del baseline del reto lo convierte en referencia para futuros modelos en el marco de Parámetro Minigolfo.
- Pruebas de integración con Transformers: útil para validar pipelines de `AutoModelForCausalLM` y `AutoTokenizer` con GQA y contexto corto en entornos de desarrollo.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la métrica BPB ponderado del reto sobre los 600 documentos de BPB v1.2 con `prefix_token_id=1`.

| Corte | Tokens vistos | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|---:|
| `ck_010` | 50 M | 1.2900 | 1.4608 | 1.5198 | 1.6901 | 1.4501 |
| `ck_025` | 125 M | 1.1552 | 1.3057 | 1.3638 | 1.5182 | 1.2996 |
| `ck_050` | 250 M | 1.0935 | 1.2248 | 1.2851 | 1.4257 | 1.2245 |
| `ck_075` | 375 M | 1.0358 | 1.1586 | 1.2198 | 1.3469 | 1.1594 |
| `ck_100` | 500 M | 0.9825 | 1.0945 | 1.1525 | 1.2655 | 1.0955 |
| Baseline del reto | No disponible | No disponible | No disponible | No disponible | No disponible | 1.1688 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 76,86 millones de parámetros en BF16, los pesos ocupan aproximadamente 154 MB; en FP16, lo mismo; en int8, unos 77 MB; en int4, unos 38 MB. La memoria real dependerá de la longitud de contexto (máximo 1.000 tokens) y del framework.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia básica; el modelo se entrenó en una RTX 5080, por lo que esa GPU es holgada para inferencia.
- Compatibilidad con GPU de consumo: cabe sin problemas en RTX 3060, RTX 4060, RTX 4090, RTX 5080 y GPUs integradas con más de 2 GB de VRAM asignada.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer` (subcarpeta `ck_100`); no se documentan conversiones a GGUF, vLLM, Ollama ni TGI, aunque el tamaño reducido facilitaría conversiones en hardware de consumo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Coste de entrenamiento documentado: 2.269 horas de GPU y 293.295.249.408.000.000 FLOPs en una RTX 5080.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con modelos de la misma categoría. Se indica el tamaño y contexto de referencias generales para contextualizar, sin cifras de rendimiento publicadas en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Rendimiento documentado |
|---|---|---|---|---|
| `parametro-golfo-minigolfo-qwen3-muon-5080` | 76,86 M | 1.000 tokens | No disponible | BPB ponderado 1.0955 (BPB v1.2) |
| Baseline del reto Parámetro Minigolfo | No disponible | No disponible | No disponible | BPB ponderado 1.1688 |
| Alternativas de ~80-130 M (Qwen, SmolLM, etc.) | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible |

## Limitaciones y advertencias

- El contexto es de solo 1.000 tokens, lo que impide tareas que requieran memoria a medio o largo plazo, como resúmenes de documentos extensos o conversaciones multi-turno largas.
- La licencia no está declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- El modelo se entrenó sobre un corpus de 500 millones de tokens y un número reducido de lenguas; su calidad y cobertura fuera de es, ca, gl y eu no está garantizada.
- El euskera obtiene peor BPB que el resto (1.2655 frente a 0.9825 en español), lo que sugiere menor calidad relativa en esa lengua.
- Riesgo de alucinación inherente a un modelo de este tamaño y presupuesto de entrenamiento, sin evaluaciones específicas de factualidad publicadas.
- No se documentan procesos de alineación (RLHF, DPO, etc.), por lo que el modelo no está optimizado para seguir instrucciones ni para ser usado como asistente de forma fiable.
- Las métricas publicadas son exclusivamente de BPB; no hay evidencia de rendimiento en tareas de razonamiento, código o matemáticas.
- Los sesgos del corpus no están analizados en la información disponible.
- El autor publica cero descargas y cero likes, por lo que no hay señales de uso comunitario que respalden su estabilidad en producción.
- La fecha de creación y actualización (2026-12-29) es extremadamente reciente; no se documenta una revisión externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Javixy/parametro-golfo-minigolfo-qwen3-muon-5080
- Repositorio del reto Parámetro Minigolfo: https://github.com/cervanteslabs/parametro-golfo
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Revisión del corpus: `afaac338583a34e7437504a26f2bfb12f7424285` (repositorio del reto)
- Commit del entrenador: `d0aa2c5e964d0238827bfb77ab98bb7491d5e447` (repositorio del reto)
