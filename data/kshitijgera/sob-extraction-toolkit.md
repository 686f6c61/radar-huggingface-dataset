# kshitijgera/sob-extraction-toolkit

## Resumen

`kshitijgera/sob-extraction-toolkit` no es un modelo de lenguaje entrenado, sino un conjunto de utilidades de apoyo publicadas en Hugging Face por el usuario kshitijgera en torno al Structured Output Benchmark (SOB) de interfaze-ai. El repositorio contiene scripts de puntuacion, analisis de datos, construccion de datasets de ajuste supervisado (SFT) y un pipeline de LoRA SFT con envoltorio para Modal, todo bajo licencia MIT y sin pesos de ningun tipo.

El problema que aborda es la evaluacion y preparacion de datos para tareas de extraccion de JSON estructurado a partir de contexto textual, un escenario habitual en pipelines de agentes y automatizacion documental. El autor mide propiedades del split publico de SOB (densidad de hojas esperadas, tasa de copia literal, cobertura de recuperacion lexica con BM25) y ofrece un scorer no oficial de valores hoja que complementa al scorer oficial del proyecto JigsawStack.

Es relevante ahora porque el benchmark SOB apunta a contextos de hasta 256K tokens y a la extraccion fiable de esquemas JSON, una capacidad critica para sistemas de tool calling y agentes. No obstante, el propio autor advierte que no ha entrenado ni evaluado ningun modelo real: el pipeline solo se probo con un modelo aleatorio diminuto en CPU. La ficha describe, por tanto, una herramienta de evaluacion y no un modelo desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; toolkit de scripts Python) |
| Parametros totales | no disponible (sin pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark SOB apunta a 256K tokens; el split publico de texto es mas corto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (no contiene pesos; scripts `.py` y JSON) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal. Se compone de scripts independientes: `sob_score.py` (scorer no oficial que aplana el JSON esperado y el predicho a rutas hoja y cuenta coincidencias exactas, con casefold y colapso de espacios en cadenas y comparacion en coma flotante para numeros, mas comprobaciones de validez JSON y de esquema), `analyze.py` con `analysis.json` (recuentos sobre los splits `validation` y `test` de la configuracion de texto), `build_sft.py` (genera el dataset de chat `kshitijgera/sob-chat-sft`), `retrieval_baseline.py` con `retrieval_results.json` (cobertura de recuperacion lexica BM25) y `build_lc.py` (genera `kshitijgera/sob-longcontext-padded`).

El subdirectorio `pipeline/` incluye `train_sft.py` (transformers + peft con LoRA SFT, perdida solo sobre los tokens JSON del asistente y descarte de ejemplos que exceden `--max_len` en lugar de truncarlos), `eval_sob.py` (generacion greedy y evaluacion de validez JSON, validez de esquema y exactitud de valores con el scorer no oficial), `merge_push.py` (fusion del adaptador en el modelo base y push opcional) y `modal_run.py` (ejecucion de los tres pasos en una GPU de Modal). El unico entrenamiento verificado se hizo en una maquina de 2 CPU con el modelo aleatorio `trl-internal-testing/tiny-Qwen3ForCausalLM` y un jsonl manual: el adaptador se guarda, la mascara de etiquetas cubre solo los tokens de respuesta y la fusion produce un modelo, pero la perdida no se mueve (11,93), lo que no aporta evidencia de aprendizaje. No se probo ningun modelo real de 4B a 9B, ni GPU, ni memoria a contextos de 4k o mas, ni el envoltorio de Modal, ni el push al Hub.

## Capacidades

- Puntuacion de extraccion JSON: comparacion de valores hoja entre JSON esperado y predicho con normalizacion de cadenas y numeros.
- Validacion de estructura: comprobacion de validez JSON y de conformidad con el esquema.
- Analisis de datasets: recuentos de hojas por registro y por tipo (81% cadenas, 13% numeros, 5% booleanos en el split de test publico).
- Generacion de datasets de SFT en formato chat a partir de SOB.
- Generacion de variantes de contexto largo con relleno (`sob-longcontext-padded`).
- Baseline de recuperacion lexica BM25 sobre parrafos, con calculo de cobertura de respuestas.
- Pipeline de LoRA SFT con evaluacion y fusion de adaptadores, ejecutable en Modal.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades multilingues propias: no hay modelo.

## Casos de uso

- Evaluacion de sistemas de extraccion JSON: usar `sob_score.py` para medir exactitud de valores hoja, validez JSON y validez de esquema en las predicciones de cualquier LLM sobre SOB, teniendo en cuenta que el scorer oficial de JigsawStack puede diferir.
- Analisis previo de un corpus de extraccion: ejecutar `analyze.py` para conocer la distribucion de tipos de hoja y la densidad de campos esperados antes de disenar un esquema o un prompt.
- Optimizacion de coste por recuperacion: emplear `retrieval_baseline.py` para estimar cuanta context se puede recortar con BM25 antes de perder respuestas; con top-4 parrafos se conserva el 90,8% de las cadenas respuesta en validacion y se elimina el 61,4% del contexto.
- Creacion de datos de ajuste: `build_sft.py` genera `sob-chat-sft` en formato chat listo para SFT con perdida enmascarada sobre la respuesta.
- Ajuste fino con LoRA: `train_sft.py` permite adaptar un modelo base de 4B a 9B a la tarea de extraccion, con descarte de ejemplos largos para controlar memoria.
- Despliegue reproducible en cloud: `modal_run.py` orquesta entrenamiento, evaluacion y fusion en una unica GPU de Modal, aunque no se ha ejecutado.
- Pruebas de contexto largo: `build_lc.py` produce el dataset rellenado para estudiar el comportamiento a longitudes mayores que las del split publico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible. El autor declara explicitamente que no ejecuto ningun LLM sobre SOB y que no reporta puntuaciones de modelos. Si se incluyen mediciones del propio benchmark y del baseline de recuperacion:

| Metrica (split publico de test, 5.000 registros) | Valor |
|---|---|
| Hojas esperadas por registro (media) | 6,5 |
| Hojas de tipo cadena / numero / booleano | 81% / 13% / 5% |
| Cadenas hoja presentes literalmente en el contexto | 94,6% |
| Registros con todas las cadenas hoja presentes | 78,8% |
| Preguntas de comparacion vs bridge (copia literal) | 88,0% vs 96,3% |
| Puntuacion de un esqueleto vacio que cumple el esquema | 0,6% |
| Longitud media de contexto (estimacion del autor) | ~5,7k caracteres (~1,4k tokens) |

| Cobertura BM25 (validacion, 1.965 registros) | Respuestas presentes | Registros con todas | Contexto eliminado |
|---|---|---|---|
| top-1 parrafo | 57,6% | 16,2% | 91,0% |
| top-2 parrafos | 78,4% | 49,4% | 81,3% |
| top-3 parrafos | 86,7% | 66,3% | 71,3% |
| top-4 parrafos | 90,8% | 75,6% | 61,4% |

En una muestra de 1.498 registros del test publico las cifras coinciden dentro de unos 3 puntos (top-4: 91,0% de cobertura, 61,8% eliminado). En validacion, las preguntas de comparacion son mas dificiles para BM25 que las bridge a k=2 (74,2% vs 79,3% de cobertura).

## Requisitos de hardware

- El toolkit en si se ejecuta en CPU: el scorer, el analisis y el baseline BM25 no requieren GPU; el entrenamiento verificado se hizo en una maquina de 2 CPU.
- El pipeline de SFT esta pensado para una GPU de Modal, pero el autor no especifica modelo de GPU ni consumo de memoria real.
- No hay estimaciones de VRAM para inferencia porque no se incluyen pesos.
- El autor advierte que los logits de un vocabulario de 150k a contextos largos son grandes y recomienda reducir `--bs` o `--max_len` si aparece falta de memoria; no se ha probado a 4k o mas de contexto.
- Para mediciones de velocidad reales, el autor recomienda vLLM en lugar de `eval_sob.py` con transformers plano.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. No existen modelos comparables porque este repositorio no es un modelo. Como referencia de herramientas del mismo ambito:

| Herramienta | Tipo | Licencia | Relacion con este repositorio |
|---|---|---|---|
| Scorer oficial de SOB (JigsawStack) | Evaluador de extraccion | no disponible | Referencia oficial; el scorer de este toolkit es no oficial y puede diferir |
| Structured Output Benchmark (interfaze-ai) | Dataset de evaluacion | MIT | Base sobre la que se construyen los scripts y datasets |
| `kshitijgera/sob-chat-sft` | Dataset de SFT en formato chat | no disponible | Generado por `build_sft.py` |
| `kshitijgera/sob-longcontext-padded` | Dataset de contexto largo | no disponible | Generado por `build_lc.py` |

## Limitaciones y advertencias

- No es un modelo entrenado: no contiene pesos y no puede usarse para inferencia.
- El scorer es no oficial y puede diferir del scorer oficial de JigsawStack; los numeros de exactitud no son directamente comparables con los publicados por el benchmark.
- El pipeline de entrenamiento solo se valido con un modelo aleatorio diminuto en CPU; no se ha probado con modelos reales de 4B a 9B, ni en GPU, ni en contextos de 4k o mas, ni el envoltorio de Modal, ni el push al Hub. Es previsible tener que corregir problemas de versiones o de memoria en la primera ejecucion real.
- Ningun modelo entrenado con este pipeline ha sido evaluado.
- El propio autor no ejecuto ningun LLM sobre SOB: no hay puntuaciones de modelos que respalden la hipotesis de que la tarea es mayoritariamente de localizacion y copia.
- Fuga de datos potencial: 340 valores de `source_id` aparecen tanto en `train` como en `test` de SOB (registros distintos construidos sobre la misma pregunta fuente de HotpotQA), lo que puede inflar las metricas de validacion y test tras entrenar con `train`.
- Los contextos del split publico de texto son cortos comparados con el objetivo de 256K tokens del reglamento del reto.
- La estimacion de tokens del autor (~1,4k) difiere de la del README del benchmark (919 tokens de media); debe tratarse como aproximacion.
- La licencia MIT permite uso comercial del codigo, pero los datasets derivados y el benchmark de origen tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kshitijgera/sob-extraction-toolkit
- Dataset SOB de interfaze-ai: https://huggingface.co/datasets/interfaze-ai/sob
- Scorer oficial de SOB (JigsawStack): https://github.com/JigsawStack/sob
- Dataset generado sob-chat-sft: https://huggingface.co/datasets/kshitijgera/sob-chat-sft
- Dataset generado sob-longcontext-padded: https://huggingface.co/datasets/kshitijgera/sob-longcontext-padded
