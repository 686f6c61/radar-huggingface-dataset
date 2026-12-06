# factagent-bench/t6-weight-edits

## Resumen

`factagent-bench/t6-weight-edits` es un conjunto de cinco copias editadas de Llama-3.2-1B-Instruct generadas en el marco del articulo *Orchestrate or Train? Factual Consistency of Small Open-Weight Language Models under Multi-Agent Topologies and Reinforcement Learning*, firmado por Batra, Pruthi, Saxena y Jafari (The George Washington University) y en revision en *Computational Linguistics*. No es un modelo entrenado de forma convencional: cada carpeta contiene un checkpoint completo de Llama-3.2-1B cuyos pesos fueron modificados directamente por un editor LLM (Claude Opus 5, via Amazon Bedrock) para elevar la consistencia factual en resumenes de XSum, sin pasar por entrenamiento por gradiente y con un presupuesto fijo de pases forward.

El interes del artefacto es metodologico, no de producto. El propio autor advierte que las ganancias medidas con MiniCheck provienen en gran parte de que los resumenes afirman menos cosas (cortan antes, copian una frase literal del articulo o abren con una formula fija), no de que sean mas fieles. Sirve para reproducir y auditar la condicion T6 del paper, y como material de estudio sobre edicion de pesos y sobre los sesgos que introducen las metricas automaticas de fidelidad.

La base es un transformer decoder-only de 1.200 millones de parametros con contexto de 128.000 tokens en su version original; las ediciones no cambian la arquitectura ni el tokenizador, solo un subconjunto de pesos. El repo ocupa 12,4 GB porque incluye las cinco copias completas. La licencia es Llama 3.2 Community License, con uso previsto exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), pesos editados sin reentrenamiento |
| Parametros totales | 1.200 millones (heredados de Llama-3.2-1B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la base Llama-3.2-1B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors con `torch_dtype="auto"` |
| Idiomas soportados | no disponible (heredados de la base, sin evaluacion especifica) |
| Licencia | Llama 3.2 Community License + Llama Acceptable Use Policy |
| Formato de pesos | safetensors (via `transformers`, carga con `from_pretrained` y `subfolder`) |
| Variantes incluidas | `p10`, `p25`, `p50-seed0`, `p50-seed1`, `p50-seed2` |
| Tamano del repo | 12,4 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-1B-Instruct sin modificaciones estructurales: transformer decoder-only con atencion causal, RoPE y el tokenizador original de Llama 3.2. Lo que cambia es el proceso de produccion de los pesos. En la condicion T6, un editor LLM (Claude Opus 5) inspecciona las activaciones del modelo base y modifica directamente sus pesos para maximizar la consistencia factual en XSum, operando dentro de un presupuesto fijo de pases forward (10, 25 o 50 segun la variante). No hay descenso de gradiente, ni dataset de entrenamiento nuevo, ni fase de RLHF o DPO: es edicion de pesos pura sobre un checkpoint ya instruido.

Las cinco variantes documentadas tienen efectos cualitativamente distintos, segun la propia model card. `p10` (9 pases usados de 10) recablea tres neuronas MLP de la capa 15 de modo que el 94% de los resumenes empiezan por "The article discusses" y luego nombran un tema, ademas de acortar frases. `p25` (15 de 25 pases) y `p50-seed0` (50 de 50) principalmente hacen que los resumenes terminen antes. `p50-seed1` (29 de 50) y `p50-seed2` (47 de 50) provocan que el modelo copie literalmente una frase del articulo en el 53% y el 11% de los resumenes respectivamente. El paper incluye controles en el apendice B que aíslan estos efectos, y los checkpoints parciales de `p10` (solo neuronas de apertura, solo cambio de puntuacion) se reconstruyen con `src/build_weight_parts.py` del repositorio de codigo.

## Capacidades

- Generacion de texto y resumen extractivo/abstractivo sobre articulos de noticias, el unico dominio evaluado.
- Produccion de resumenes con alta tasa de apertura formulaica en la variante `p10` ("The article discusses...").
- Copia literal de frases del documento fuente en las variantes `p50-seed1` y `p50-seed2`.
- Carga estandar como cualquier checkpoint Llama-3.2-1B mediante `transformers`, con soporte de `subfolder` para seleccionar variante.
- Servido con vLLM para reproducir los numeros del paper (campo `serving.weight_edits`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; estas capacidades de la base no han sido verificadas tras la edicion.

## Casos de uso

- Reproduccion experimental del paper: cargar cada subcarpeta (`p10`, `p25`, `p50-seed0/1/2`) y ejecutar el benchmark T6 con vLLM para verificar las cifras de MiniCheck y los intervalos bootstrap publicados.
- Estudio de edicion de pesos como alternativa al fine-tuning: comparar el efecto de 9 pases forward de un editor LLM frente a un ajuste supervisado equivalente en coste, usando los controles del apendice B.
- Auditoria de metricas de fidelidad: demostrar empiricamente como MiniCheck sube (+0,202 en `p10`, +0,314 en `p50-seed1`) cuando el modelo simplemente afirma menos o copia texto, lo que cuestiona el uso de la metrica como proxy de fidelidad.
- Analisis de mecanismos internos: inspeccionar las tres neuronas MLP de la capa 15 modificadas en `p10` para estudiar como un cambio localizado altera el estilo de apertura de los resumenes en el 94% de los casos.
- Docencia e investigacion en NLP: material reproducible para un curso o seminario sobre alineacion, consistencia factual y limitaciones de la evaluacion automatica.
- Pruebas de robustez de pipelines de evaluacion: usar las cinco variantes como conjunto adversarial para comprobar si un evaluador de fidelidad detecta resumenes truncados o copiados literalmente.
- No es adecuado para atencion al cliente, generacion de codigo, agentes ni ninguna aplicacion de produccion; el autor lo restringe explicitamente a investigacion.

## Benchmarks y rendimiento

Resultados publicados en la tabla 18 del paper: MiniCheck sobre 500 articulos de test de XSum, tres semillas de evaluacion, intervalo de confianza bootstrap al 95%. La linea base sin editar (T0) obtiene 0,567.

| Variante | Presupuesto de pases (usados) | MiniCheck | Ganancia sobre T0 | IC 95% |
|---|---|---|---|---|
| `p10` | 10 (9) | 0,769 | +0,202 | [+0,177, +0,226] |
| `p25` | 25 (15) | 0,693 | +0,126 | [+0,101, +0,152] |
| `p50-seed0` | 50 (50) | 0,578 | +0,011 | [−0,006, +0,028] |
| `p50-seed1` | 50 (29) | 0,881 | +0,314 | [+0,288, +0,340] |
| `p50-seed2` | 50 (47) | 0,842 | +0,276 | [+0,246, +0,305] |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de ninguna otra tarea fuera de XSum con MiniCheck.

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 2,5 GB de pesos para un modelo de 1.200 millones de parametros, mas overhead de activaciones y cache KV; en la practica cabe holgadamente en 4-6 GB.
- Cuantizacion a 8 bits: en torno a 1,3 GB de pesos; a 4 bits, en torno a 0,8 GB. No se publican ficheros GGUF ni cuantizaciones oficiales, habria que generarlas a partir de los safetensors.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, 4060, 4070, 4090) es suficiente; para el benchmark completo con vLLM se usaron instancias EC2 con GPU (modelo concreto no especificado en la informacion disponible).
- Despliegue: `transformers` (carga directa con `subfolder`), vLLM para reproducir el paper; llama.cpp u Ollama solo tras conversion manual a GGUF, no soportada de forma nativa por el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad XSum (MiniCheck) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `factagent-bench/t6-weight-edits` (`p10`) | 1,2 B | no disponible | 0,769 | Llama 3.2 Community | Hugging Face, 0 descargas |
| `factagent-bench/t6-weight-edits` (`p50-seed1`) | 1,2 B | no disponible | 0,881 | Llama 3.2 Community | Hugging Face, 0 descargas |
| `meta-llama/Llama-3.2-1B-Instruct` (T0, base sin editar) | 1,2 B | 128.000 tokens | 0,567 | Llama 3.2 Community | Hugging Face, ampliamente usado |
| Alternativas de resumen de 1-3 B (p. ej. Qwen2.5-1.5B-Instruct) | 1,5 B | 32.768 tokens | no disponible | Apache 2.0 | Hugging Face |

La comparacion con la base es la mas informativa: las ediciones suben MiniCheck entre +0,011 y +0,314, pero el autor documenta que ese incremento refleja cambios de estilo (aperturas formulaicas, truncamiento, copia literal) y no una mejora general del modelo. No hay datos publicados que permitan comparar con otros modelos de resumen en la misma metrica y el mismo conjunto de test.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion; el autor prohibe explicitamente emplearlos como asistentes de proposito general.
- Las ganancias de MiniCheck no equivalen a mayor fidelidad: `p10` fuerza la apertura "The article discusses" en el 94% de los resumenes, `p25` y `p50-seed0` truncan la salida y `p50-seed1` copia una frase literal en el 53% de los casos.
- Alta varianza entre semillas con el mismo presupuesto: `p50-seed0` da +0,011 (IC que cruza cero) mientras `p50-seed1` da +0,314 con el mismo presupuesto de 50 pases.
- Comportamiento impredecible fuera de XSum: no se ha evaluado en otras tareas, idiomas ni formatos de entrada.
- Riesgo de alucinacion y de sesgos: no evaluado tras la edicion; se heredan los de Llama-3.2-1B-Instruct sin analisis adicional.
- Idiomas soportados no documentados; la evaluacion es solo en ingles (XSum).
- Restricciones de licencia: Llama 3.2 Community License y Llama Acceptable Use Policy; requiere aceptar los terminos de Meta y atribucion "Built with Llama".
- Repo sin descargas ni likes y creado en diciembre de 2026; no hay senal de mantenimiento ni de soporte de la comunidad.
- El proceso de edicion depende de Claude Opus 5 via Amazon Bedrock, por lo que la reproducibilidad exacta de los pesos requiere acceso al mismo editor y a los registros de ejecucion del repositorio de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/factagent-bench/t6-weight-edits
- Codigo, configuraciones y registros de ejecucion: https://github.com/sameerbatra1/fall-2026-group1
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Paper: no disponible como enlace directo en la informacion proporcionada (en revision en *Computational Linguistics*)
