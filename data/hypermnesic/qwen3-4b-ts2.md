# hypermnesic/Qwen3-4B-TS2

## Resumen

Qwen3-4B-TS2 es un checkpoint ajustado a partir de Qwen/Qwen3-4B (desarrollado por Qwen, ahora integrado en Alibaba) y publicado por el usuario hypermnesic. Se trata de una variante podada en anchura estructurada mediante el metodo Toposynthesis (TS2): un enfoque de pruning guiado por uso con compactacion fisica directa de los tensores MLP, sin mascara dispersa en inferencia. En concreto se eliminan 6.810 de las 9.728 unidades MLP por capa a lo largo de las 36 capas del modelo base, es decir, un 30% menos de unidades.

El resultado es un safetensors autonomo de 6.144,4 MB en disco (tamano del repo de 6,4 GB), con 3.215.699.456 parametros totales. Es relevante ahora porque propone una via intermedia para reducir huella de memoria en despliegues locales antes de aplicar cuantizacion post-hoc (INT8/INT4/GGUF), con una perdida de calidad medible pero acotada en el conjunto de validacion frente al modelo base completo.

El modelo esta orientado a generacion de texto conversacional en ingles y frances segun la model card, con licencia Apache 2.0 y compatibilidad con el ecosistema transformers y endpoints text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 con pruning estructurado en anchura de las capas MLP (sin mascara dispersa en inferencia) |
| Parametros totales | 3.215.699.456 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; compatible con cuantizacion post-hoc INT8, INT4 y GGUF segun la model card (no se publican checkpoints pre-cuantizados) |
| Idiomas soportados | Ingles (en) y frances (fr) segun la model card; los metadatos del Hub no listan idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-4B, un transformer decoder-only denso de 36 capas con 9.728 unidades MLP por capa. La intervencion TS2 aplica pruning guiado por uso y compactacion fisica directa de los tensores, de modo que se conservan 6.810 unidades MLP por capa en las 36 capas (un 70% del ancho original). Al eliminar fisicamente las unidades en lugar de aplicar una mascara dispersa, el checkpoint resultante es totalmente denso y no requiere kernels especificos ni soporte de sparsity en el motor de inferencia.

No se detalla en la informacion disponible el procedimiento de calibracion, el conjunto de datos usado para estimar el uso de las unidades MLP ni si hubo una fase de recuperacion o fine-tuning posterior al pruning. Tampoco se especifica el numero de tokens de entrenamiento original de Qwen3-4B en esta ficha. La model card si indica que el metodo es combinable con cuantizacion post-hoc (INT8/INT4/GGUF) y que la extension a otras arquitecturas queda fuera del alcance de esta publicacion.

## Capacidades

- Generacion de texto conversacional en ingles y frances.
- Razonamiento de sentido comun a traves de tareas tipo ARC-Challenge, HellaSwag y Winogrande (con degradacion respecto al modelo base, ver benchmarks).
- Capacidad heredada del modelo base Qwen3-4B en generacion de codigo, matematicas y tool calling, aunque no se aportan evaluaciones especificas para este checkpoint podado.
- Soporte de la libreria transformers y de text-generation-inference (endpoints compatibles segun los tags del Hub).
- No se documenta modo de razonamiento explicito en la model card; si el modelo base Qwen3-4B lo utiliza, la ficha no lo confirma para esta variante.
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Evaluacion de tecnicas de compresion de modelos en entornos de investigacion: regimen controlado con un baseline publicado (NLL 3.8003 frente a 3.2775 del modelo completo y 12.9381 del pruning por magnitud) para comparar metodos de pruning estructurado a igual presupuesto de unidades eliminadas.
- Prototipado local en portatiles o estaciones con GPU consumer: el checkpoint BF16 cabe en 6,27 GB de VRAM asignada en el escenario medido (512 tokens de prompt + 128 generados), lo que permite ejecutarlo en GPUs de 8-12 GB y combinarlo con cuantizacion INT8/INT4 para bajar aun mas el consumo.
- Generacion de texto y asistencia conversacional en ingles y frances sobre documentos en local, con despliegue mediante transformers o un servidor TGI, en escenarios donde la reduccion de huella importa mas que la precision absoluta.
- Integracion en pipelines RAG: la model card lo posiciona expresamente junto a RAG y QLoRA como herramienta de adaptacion y reduccion de huella del modelo local, util para reducir el coste de memoria del generador final del pipeline.
- Aprendizaje e investigacion sobre pruning: como artefacto reproducible para analizar el impacto de eliminar un 30% de unidades MLP en tareas de razonamiento zero-shot (ARC-Challenge, HellaSwag, Winogrande) frente al modelo base.
- Despliegue con restricciones de memoria en edge o contenedores: el checkpoint denso evita requisitos de kernels de sparsity, y al ser combinable con GGUF permite servir el modelo con llama.cpp u Ollama tras la cuantizacion correspondiente.

## Benchmarks y rendimiento

Perdida de validacion a igual presupuesto de unidades MLP (30% de unidades eliminadas, conjunto held-out):

| Variante | NLL de referencia (completo) | NLL pruning por magnitud | NLL TS2 | Tamano de exportacion | VRAM asignada pico |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen3-4B-TS2 | 3.2775 | 12.9381 | 3.8003 | 6.144,4 MB | 6,27 GB |

Evaluacion zero-shot (lm-eval, BF16, seed=0, batch_size=8 en cuda:0, limite de 200 elementos por tarea, sin post-tuning):

| Tarea (0-shot, n=200) | Metrica | Qwen/Qwen3-4B | Qwen3-4B-TS2 |
| --- | :--- | ---: | ---: |
| arc_challenge | acc_norm | 0,540 (±0,0353) | 0,370 (±0,0342) |
| hellaswag | acc_norm | 0,580 (±0,0350) | 0,485 (±0,0354) |
| winogrande | acc | 0,645 (±0,0339) | 0,585 (±0,0349) |

## Requisitos de hardware

- VRAM estimada en BF16: 6,27 GB de pico asignado en el escenario medido por el autor (512 tokens de prompt + 128 generados).
- Tamano del checkpoint en disco: 6.144,4 MB (repo de 6,4 GB en el Hub).
- Con cuantizacion post-hoc INT8 o INT4 (no se publican cifras especificas), la huella deberia reducirse proporcionalmente al peso de los pesos; el autor indica que es directamente combinable con INT8/INT4/GGUF.
- GPUs adecuadas: el checkpoint BF16 puede ejecutarse en GPUs de 8 GB de VRAM en adelante (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores). No requiere A100/H100, aunque pueden usarse.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference segun los tags del Hub; llama.cpp y Ollama solo tras conversion y cuantizacion a GGUF, que no se distribuye pre-calculada.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento destacado | Notas |
| --- | ---: | --- | --- | --- | --- |
| Qwen3-4B-TS2 | 3.215.699.456 | no disponible | Apache 2.0 | ARC-Challenge 0,370; HellaSwag 0,485; Winogrande 0,585 (n=200) | Checkpoint podado al 70% de anchura MLP, denso, combinable con cuantizacion post-hoc |
| Qwen/Qwen3-4B (base) | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 | ARC-Challenge 0,540; HellaSwag 0,580; Winogrande 0,645 (n=200) | Referencia completa sin podar; mayor calidad a costa de mayor huella |
| Pruning por magnitud (variante de referencia del autor) | mismo presupuesto de 30% de unidades eliminadas | no disponible | Apache 2.0 (derivado) | NLL 12.9381 frente a 3.2775 del base | Baseline interno comparado en la model card; no publicado como checkpoint separado |
| Otros derivados de Qwen3-4B | no disponible | no disponible | no disponible | no disponible | No hay informacion adicional proporcionada sobre alternativas comparables |

## Limitaciones y advertencias

- Degradacion medible en tareas de razonamiento zero-shot: entre 7 y 17 puntos porcentuales de caida en ARC-Challenge, HellaSwag y Winogrande frente al modelo base, con n=200, lo que implica intervalos de confianza amplios (del orden de ±0,034 a ±0,035).
- El NLL de validacion sube de 3.2775 a 3.8003 con el 30% de unidades MLP eliminadas; el metodo de magnitud colapsa a 12.9381, pero TS2 no es gratis en calidad.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de alucinacion para este checkpoint.
- Cobertura idiomatica limitada a ingles y frances segun la model card; los metadatos del Hub no declaran idiomas, y el comportamiento en castellano no esta evaluado.
- Longitud de contexto no especificada para esta variante; no se confirma que conserve la ventana del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el checkpoint deriva de Qwen/Qwen3-4B con pesos modificados; conviene revisar la licencia del modelo base y sus condiciones de redistribucion y atribucion.
- Repositorio con 235 descargas y 0 likes; publicacion reciente (creado el 23 de diciembre de 2026, actualizado el 27 de diciembre de 2026) y sin evidencia de uso en produccion.
- No se proporcionan benchmarks de codigo, matematicas, tool calling ni evaluaciones multilingues; las capacidades heredadas del modelo base no estan verificadas tras el pruning.
- El autor limita el alcance del metodo a esta arquitectura; la extension a otras arquitecturas queda como trabajo interno no publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hypermnesic/Qwen3-4B-TS2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Sitio del autor: https://hypermnesic.ai
