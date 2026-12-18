# abdelkarim98/tendril-models

## Resumen

TENDRIL es un repositorio de Hugging Face que agrupa dos modelos pequenos entrenados como componentes de un sistema de razonamiento multi-salto para RAG (recuperacion aumentada por generacion), desarrollado por Abdelkarim Choukri como parte de su tesis de master titulada *Chain-Conditioned Evidence Assembly and Few-Call Reasoning for Multi-Hop Question Answering*. El repositorio no contiene un modelo generativo unico, sino dos roles especializados: un cross-encoder DeBERTa-v3-base de 184M parametros llamado Builder, que puntua y reordena fragmentos de evidencia, y un planificador flan-T5-base de 247M parametros llamado Decomposer, que descompone una pregunta multi-salto en sub-preguntas de un solo salto.

La tesis sostiene que, en las tres subtareas multi-salto de LongBench v1 (n = 200 cada una), la brecha entre sistemas baratos y caros es "comprable mediante recuperacion, no mediante llamadas al LLM": generar mas texto con un LLM apenas aporta, mientras que volver a recuperar evidencia dentro de la cadena de razonamiento cierra la mayor parte de la diferencia sin llamadas adicionales al modelo generativo. Estos dos modelos son precisamente los encargados de realizar esa recuperacion y planificacion.

El repositorio ocupa 1,2 GB y esta pensado para investigacion en calidad de recuperacion para QA multi-salto (LongBench v1, HotpotQA, 2WikiMultihopQA y MuSiQue). Ninguno de los dos modelos responde preguntas ni verifica hechos: el Builder solo puntua relevancia y el Decomposer solo reescribe preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: cross-encoder basado en DeBERTa-v3-base (Builder) y seq2seq encoder-decoder T5 (Decomposer) |
| Parametros totales | 184M (Builder) + 247M (Decomposer) = 431M en total |
| Parametros activos | No aplica (no son modelos MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors y head.pt) |
| Idiomas soportados | Ingles (en) |
| Licencia | Por carpeta (`per-folder-terms`): `rtrag_builder_v1/` deriva de un modelo CC BY 4.0 de deepset; `rtrag_decomposer_t5/` deriva de FLAN-T5 con Apache-2.0. El codigo del repositorio es MIT |
| Formato de pesos | `safetensors` para ambos modelos; `head.pt` (cabeza lineal de puntuacion del Builder, obligatoria); tokenizadores SentencePiece (`spm.model`, `spiece.model`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El Builder (`rtrag_builder_v1/`) parte de `deepset/deberta-v3-base-squad2`, un fine-tune de `microsoft/deberta-v3-base` (MIT) publicado por deepset bajo CC BY 4.0. Se descarta la cabeza extractiva de QA original, se reentrena el encoder como cross-encoder listwise y se entrena una nueva cabeza lineal de puntuacion que se distribuye por separado en `head.pt`; sin ese archivo el checkpoint no es cargable como `SequenceClassification` autonomo. La supervision no requiere ningun LLM: se toman 6.000 preguntas por dataset de los splits publicos de entrenamiento, se agrupan los parrafos en un corpus estilo RT-RAG y se trocean con el chunker de RT-RAG; un fragmento es positivo si y solo si su documento fuente es uno de los parrafos de soporte de la pregunta (identidad de documento, no coincidencia de titulo, para evitar falsos positivos en MuSiQue). Se construyen ademas pools que reproducen la ronda 1 del bucle de despliegue, lo que ensena al modelo a puntuar consultas condicionadas. En total, 21.471 grupos listwise entrenados con softmax por grupo, en dos etapas: primero sobre pools simples y despues sobre pools simples y condicionados combinados. Los hiperparametros que aparecen en el `report.json` indican `base_model = deberta-v3-base-squad2`, 2 epocas (seleccionada la epoca 0) y una tasa de aprendizaje cuyo valor queda truncado en la model card.

El Decomposer (`rtrag_decomposer_t5/`) es un fine-tune de `google/flan-t5-base` (Apache-2.0, 247M parametros) entrenado para dividir una pregunta multi-salto en como maximo cuatro sub-preguntas de un solo salto con marcadores `#1`–`#3`. Solo se usa en la configuracion TENDRIL-S, donde todos los componentes son pequenos; la configuracion insignia TENDRIL planifica con Qwen2.5-14B-Instruct. La recuperacion en si la realiza un `bge-base-en-v1.5` congelado, y el Builder actua como reranker tanto de los fragmentos recuperados en cada salto como de los candidatos re-puntuados en funcion de cadenas parciales.

## Capacidades

- Puntuacion de relevancia (query, chunk) mediante cross-encoder listwise (Builder), aplicada en tres momentos: scoring del pool inicial, scoring de fragmentos recien recuperados y re-scoring condicionado en cadenas parciales.
- Reranking de fragmentos recuperados por salto, en combinacion con un retriever congelado (`bge-base-en-v1.5`).
- Descomposicion de preguntas multi-salto en hasta cuatro sub-preguntas de un solo salto con marcadores `#1`–`#3` (Decomposer).
- Soporte de razonamiento multi-salto por ensamblado de evidencia condicionado a la cadena (no mediante generacion libre).
- Capacidades multilingues: no; solo ingles.
- Tool calling / function calling: no disponible.
- Modo de pensamiento explicito: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion sobre calidad de recuperacion en QA multi-salto: usar el Builder como reranker de referencia en experimentos con LongBench v1, HotpotQA, 2WikiMultihopQA y MuSiQue, midiendo la contribucion de la re-recuperacion dentro de la cadena frente a llamadas adicionales al LLM generativo.
- Sistemas RAG con presupuesto de llamadas al LLM: integrar el Decomposer para dividir la pregunta en sub-preguntas y el Builder para re-puntuar evidencia en cada salto, reduciendo el numero de invocaciones a un modelo generativo grande.
- Pipeline de reranking en produccion: sustituir un reranker generico por el Builder en un pipeline de busqueda documental en ingles, aprovechando que puntua pares (query, chunk) con 184M parametros y que el score es una senal de relevancia calibrada para listwise softmax.
- Ensamblado de evidencia condicionado a cadena: re-puntuar candidatos en funcion de una cadena parcial de razonamiento para decidir que fragmento recuperar en el siguiente salto, sin necesidad de un LLM adicional.
- Evaluacion de la hipotesis "retrieval-buyable, not call-buyable": reproducir el protocolo de la tesis sobre los tres subconjuntos de LongBench v1 (n = 200 cada uno) para medir si la re-recuperacion cierra la brecha entre sistemas baratos y caros.
- Analisis de geometria de scores: usar el Builder para estudiar si la completitud de la cadena es legible en la geometria de los scores; el autor documenta un resultado negativo con un gate de 22 caracteristicas que solo alcanza AUC 0,73–0,75 y 0,60 en MuSiQue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el marco experimental (tres subconjuntos multi-salto de LongBench v1, n = 200 cada uno) y un resultado negativo sobre la legibilidad de la completitud de cadena (gate de 22 caracteristicas con AUC 0,73–0,75 y 0,60 en MuSiQue), pero no incluye tablas de metricas comparativas para los modelos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,7–1 GB en fp16 para el Builder (184M parametros) y 0,5–1 GB en fp16 para el Decomposer (247M parametros); ambos caben holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; no se requiere A100 ni H100. Una RTX 3060 o superior es suficiente para ejecutar ambos modelos en paralelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas.
- Opciones de despliegue: `transformers` (libreria declarada en el repositorio); el Builder requiere cargar el encoder y anadir `head.pt` manualmente, por lo que no funciona como `SequenceClassification` estandar sin codigo adicional. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TENDRIL Builder (`rtrag_builder_v1`) | 184M | No disponible | Cross-encoder reranking / scoring | CC BY 4.0 derivada (por carpeta) | Hugging Face, repo `abdelkarim98/tendril-models` |
| TENDRIL Decomposer (`rtrag_decomposer_t5`) | 247M | No disponible | Descomposicion de preguntas | Apache-2.0 derivada (por carpeta) | Hugging Face, repo `abdelkarim98/tendril-models` |
| `deepset/deberta-v3-base-squad2` | 184M | No disponible | QA extractivo | CC BY 4.0 | Hugging Face |
| `google/flan-t5-base` | 247M | No disponible | Seq2seq instruccional | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos base de los que derivan, ya que no se dispone de datos de rendimiento de TENDRIL frente a alternativas de la misma categoria (rerankers o planificadores de preguntas). No disponible informacion sobre comparaciones con otros rerankers como `bge-reranker-base` o `ms-marco-MiniLM`.

## Limitaciones y advertencias

- Ninguno de los dos modelos responde preguntas, verifica hechos ni juzga veracidad: el Builder solo produce una puntuacion de relevancia y el Decomposer solo reescribe preguntas.
- El score del Builder no es una senal de correccion: el autor documenta que la completitud de la cadena no es legible desde la geometria de scores (AUC 0,73–0,75 con 22 caracteristicas; 0,60 en MuSiQue, cerca del azar). No debe usarse como filtro de fiabilidad factual.
- Entrenados exclusivamente con corpus derivados de Wikipedia en ingles: solo soportan ingles y heredan los sesgos de esas fuentes.
- Licencia por carpeta, no una licencia unica para todo el repositorio: `rtrag_builder_v1/` es una adaptacion de un modelo CC BY 4.0 de deepset y `rtrag_decomposer_t5/` es una modificacion de FLAN-T5 (Apache-2.0). Es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial.
- `head.pt` es obligatorio para el Builder: sin el, el checkpoint no carga como `SequenceClassification` autonomo.
- El Decomposer solo se emplea en la configuracion TENDRIL-S; la configuracion insignia TENDRIL planifica con Qwen2.5-14B-Instruct, por lo que el Decomposer no representa el rendimiento del sistema completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente.
- Riesgo de alucinacion: no aplica directamente porque no generan texto, pero el pipeline completo del que forman parte si depende de un LLM generativo que puede alucinar.
- Longitud de contexto y tipos de cuantizacion no disponibles; no se documentan pruebas de cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdelkarim98/tendril-models
- Codigo del proyecto: https://github.com/abdelkarim-choukri/TENDRIL-RAG
- Licencias por carpeta: https://github.com/abdelkarim-choukri/TENDRIL-RAG/blob/main/hf/LICENSES.md
- Modelo base del Builder: https://huggingface.co/deepset/deberta-v3-base-squad2
- Modelo base del Decomposer: https://huggingface.co/google/flan-t5-base
