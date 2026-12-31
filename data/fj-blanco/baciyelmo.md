# fj-blanco/baciyelmo

## Resumen

Baciyelmo es una variante experimental del modelo Minigolfo, publicada por el usuario fj-blanco en Hugging Face. Se trata de un modelo derivado del checkpoint `Pablosc528/minigolfo-moe128-memoria-s101`, sobre el que no se realizan pasos de entrenamiento nuevos: la variante introduce un mecanismo de posterior causal que adapta, en cada ventana de contexto, la confianza otorgada al componente de n-gramas en funcion del prefijo observado. El modelo se distribuye como un repositorio de 25,1 GB con codigo personalizado (`modeling_mambrino.py`), lo que exige `trust_remote_code=True` y revision previa del codigo para su carga.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, orientado a la evaluacion de tecnicas de mezcla de n-gramas y modelos neuronales en el marco del proyecto Parametro Minigolfo (organizacion cervanteslabs). Su interes radica en la arquitectura hibrida MoE con memoria de n-gramas y en su soporte para cuatro lenguas ibericas (espanol, catalan, gallego y euskera), mas que en un rendimiento de produccion demostrado.

No se dispone de informacion sobre el numero total de parametros, la longitud de contexto nativa ni resultados de benchmarks publicados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y componente de n-gramas con posterior causal (codigo personalizado `modeling_mambrino.py`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1000 tokens (contexto de evaluacion indicado en la model card) |
| Tipos de cuantizacion | no disponible (la model card indica cargar en FP32) |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Baciyelmo parte de los pesos de `Pablosc528/minigolfo-moe128-memoria-s101` (semilla de origen 101) y no anade pasos de entrenamiento nuevos. La innovacion tecnica declarada es un posterior causal que, en cada ventana, adapta la confianza en el componente de n-gramas a partir del prefijo; es decir, combina de forma dependiente del contexto la prediccion neuronal con la prediccion basada en conteos de n-gramas. El identificador interno Mambrino se conserva por compatibilidad con el examen, lo que sugiere que el modelo esta disenado para tareas de evaluacion dentro del proyecto Parametro Golfo.

El repositorio se organiza en carpetas por corte (`ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100`), cada una con un modelo completo. En los cuatro primeros cortes se conservan los tensores de origen; en `ck_100` se interpolan en FP32 los parametros neuronales del ultimo corte (80 %) y del penultimo (20 %), mientras que la compuerta, los conteos y los buffers de enrutamiento proceden del ultimo corte. La model card recomienda evaluar con Transformers 4.57.3 en FP32, lote 1, contexto de 1000 tokens y `prefix_token_id=1`.

## Capacidades

- Generacion de texto autoregresiva en espanol, catalan, gallego y euskera.
- Razonamiento y modelado de lenguaje mediante mezcla de expertos (MoE-128, segun la procedencia declarada).
- Prediccion hibrida con componente de n-gramas cuya confianza se adapta al prefijo (posterior causal).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a las cuatro lenguas ibericas declaradas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas de mezcla n-gramas/neuronal: el modelo permite comparar, corte a corte (`ck_010` a `ck_100`), como evoluciona la confianza en el componente de n-gramas en funcion del prefijo, lo que resulta adecuado para experimentos de investigacion sobre modelos hibridos.
- Investigacion en lenguas ibericas de bajos recursos: al cubrir es, ca, gl y eu, puede emplearse para estudiar el comportamiento de un MoE en catalan, gallego y euskera con un contexto de 1000 tokens.
- Reproducibilidad de experimentos: el codigo reproducible y el PR asociados permiten replicar la evaluacion con Transformers 4.57.3 en FP32, lote 1 y `prefix_token_id=1`, util para validar resultados academicos.
- Estudio de interpolacion de pesos: la carpeta `ck_100` interpola parametros neuronales (80 %/20 %) y conserva compuerta y conteos del ultimo corte, lo que sirve para analizar el efecto de la interpolacion en modelos MoE.
- Analisis de enrutamiento de expertos: los buffers de enrutamiento incluidos permiten inspeccionar como se distribuye la carga entre los 128 expertos en distintas ventanas de contexto.
- Prototipado docente o de examen: el identificador Mambrino y la referencia al "examen" indican un uso previsto en entornos de evaluacion formativa, no en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 25,1 GB, por lo que en FP32 (formato recomendado por la model card) el modelo completo no cabe en GPUs de consumo.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del repositorio, se requiere una GPU de centro de datos (A100, H100) o varias GPUs para cargar un corte completo en FP32.
- Cabe en consumer GPU: no disponible; el tamano de 25,1 GB descarta GPUs de consumo de 24 GB o menos en FP32.
- Opciones de despliegue: Transformers 4.57.3 con `trust_remote_code=True` (previa revision de `modeling_mambrino.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Baciyelmo (fj-blanco) | no disponible | 1000 tokens (evaluacion) | Apache-2.0 | Hugging Face, 0 descargas |
| minigolfo-moe128-memoria-s101 (Pablosc528) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos MoE ibericos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; el modelo no presenta benchmarks publicados.
- Limitaciones de contexto: la evaluacion indicada usa 1000 tokens, un contexto muy reducido frente a modelos actuales.
- Limitaciones de idioma: solo es, ca, gl y eu; no se declara soporte de ingles ni de otras lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo depende de pesos de terceros cuya licencia y avisos deben verificarse; la model card advierte de que "los avisos de terceros describen la version de origen".
- Requiere `trust_remote_code=True` y revision previa de `modeling_mambrino.py`, lo que implica riesgo de seguridad en produccion.
- Estado experimental: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- El repositorio contiene varios modelos completos (uno por corte), lo que eleva el espacio en disco a 25,1 GB; debe descargarse solo la carpeta necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/fj-blanco/baciyelmo
- Modelo base: https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-s101
- Pesos de origen (moe128-memoria): https://huggingface.co/Pablosc528/minigolfo-moe128-memoria-s101/tree/e735b776d6123bafcce1345a527b55a61cc06d40
- Codigo reproducible: https://github.com/fj-blanco/parametro-golfo/commit/216065a9d0a68a3116362917ff557da2500f0bbb
- PR 253: https://github.com/cervanteslabs/parametro-golfo/pull/253
- Procedencia Alberti v4 (PR 193): https://github.com/cervanteslabs/parametro-golfo/pull/193
- Procedencia MoE-128 (PR 212): https://github.com/cervanteslabs/parametro-golfo/pull/212
- Procedencia moe128-memoria (PR 246): https://github.com/cervanteslabs/parametro-golfo/pull/246
