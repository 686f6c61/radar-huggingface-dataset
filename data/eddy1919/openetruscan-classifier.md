# Eddy1919/openetruscan-classifier

## Resumen

OpenEtruscan es un conjunto de modelos pequenos de clasificacion y restauracion para inscripciones etruscas, desarrollado por Eddy1919. El repositorio contiene dos clasificadores ONNX de tipo de inscripcion (una CNN a nivel de caracter de ~28K parametros y un micro-transformer de ~274K) y un adaptador LoRA sobre ByT5-small para la restauracion de lagunas (lacuna restoration). El objetivo es apoyar la investigacion epigrafica y servir como demo en navegador, no descifrar inscripciones.

La relevancia actual del proyecto es metodologica: la model card documenta de forma explicita una retractacion de una afirmacion previa de "99% Macro F1" y sustituye esa cifra por resultados honestos obtenidos con un protocolo de evaluacion congelado (split limpio, etiquetas por consenso de tres evaluadores LLM, intervalos de confianza bootstrap). El macro F1 real de esta familia de modelos esta en la banda 0.12-0.37, lo que convierte al repositorio en un caso de estudio sobre rigor y trazabilidad en NLP de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN a nivel de caracter (`cnn.onnx`, ~28K) y micro-transformer (`transformer.onnx`, ~274K); ByT5-small + LoRA para restauracion |
| Parametros totales | ~28K (CharCNN), ~274K (MicroTransformer), LoRA sobre `google/byt5-small` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | etrusco (`ett`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y safetensors (LoRA) |

## Arquitectura y entrenamiento

Los clasificadores son modelos de tamano muy reducido: una CNN a nivel de caracter y un micro-transformer, ambos exportados a ONNX para inferencia en navegador. El adaptador de restauracion se aplica sobre `google/byt5-small`, un modelo byte-level pensado para idiomas de bajos recursos. El corpus de entrenamiento es `Eddy1919/openetruscan-corpus`, con un pool de entrenamiento de 285 filas etiquetadas en plata (silver labels) sobre un split disjunto por texto.

No se documentan detalles sobre numero total de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El protocolo de evaluacion v2.0.4 usa un conjunto candidate-gold congelado de n=167, con etiquetas por jurado de tres evaluadores LLM (Claude Opus 4.8, Gemini 3.1 Pro y Gemini 3.5 Flash), filas unanimes con confianza media o superior, y Krippendorff alpha = 0.8557 (nota: el autor advierte que alpha esta inflado por linaje, ya que dos de los tres evaluadores son Gemini). Los intervalos de confianza al 95% se calculan con bootstrap de 10.000 remuestreos, semilla 42.

## Capacidades

- Clasificacion de inscripciones etruscas en 7 clases: `boundary`, `commercial`, `dedicatory`, `funerary`, `legal`, `ownership` y `votive`.
- Restauracion de lagunas (lacuna restoration) mediante el adaptador LoRA sobre ByT5-small.
- Inferencia en navegador gracias a la exportacion ONNX de los clasificadores.
- Procesamiento de texto a nivel de caracter (CharCNN), adecuado para lenguas antiguas con ortografia irregular.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al etrusco (`ett`).
- Capacidades especiales: no disponible.

## Casos de uso

- Clasificacion automatica de inscripciones en proyectos de epigrafia digital: el modelo asigna una de las 7 clases a cada inscripcion, util como primer filtro para investigadores que manejan corpus grandes.
- Demo educativa en navegador: al estar exportado a ONNX, puede ejecutarse en el cliente sin backend, lo que facilita su uso en portales de divulgacion sobre el etrusco.
- Restauracion asistida de lagunas: el adaptador ByT5-small puede proponer reconstrucciones de texto perdido en inscripciones danadas, siempre como sugerencia a revisar por un experto.
- Investigacion sobre NLP de bajos recursos: el repositorio documenta de forma transparente el protocolo de evaluacion, la retractacion y los resultados por arquitectura, lo que lo convierte en material de referencia metodologica.
- Generacion de datos etiquetados para entrenamiento posterior: las predicciones del clasificador pueden usarse como etiquetas plata para ampliar el corpus, con control de calidad posterior.
- Analisis de distribucion de tipos de inscripcion en un corpus: agregando las predicciones por clase se pueden estudiar proporciones de inscripciones funerarias, votivas, comerciales, etc., en un yacimiento o coleccion.

## Benchmarks y rendimiento

Resultados de la evaluacion v2.0.4 (split limpio, n=167, intervalos de confianza al 95% con bootstrap):

| Arquitectura | Parametros | Macro F1 (IC 95%) | Accuracy |
|---|---:|---|---:|
| CharCNN | 28K | 0.399 (0.353 - 0.435) | 0.665 |
| TF-IDF + Multinomial NB | ~3K | 0.293 (0.255 - 0.329) | 0.755 |
| MicroTransformer | 274K | 0.252 (0.140 - 0.338) | 0.317 |
| EmbeddingMLP (MiniLM multilingue, 384-d) | 58K + encoder congelado | 0.210 (0.181 - 0.242) | 0.641 |

Notas importantes del autor: el macro F1 promedia sobre las 7 clases; `votive` y `commercial` no tienen filas gold en v2.0.4, por lo que el techo de la metrica en este conjunto es ~0.714. Estos resultados son a nivel de arquitectura, no mediciones de los pesos exactos depositados en el repositorio (depositados el 2026-05-02, anteriores al protocolo). El autor indica que la banda 0.12-0.37 es la expectativa honesta para modelos de esta clase en este corpus.

Hallazgos del analisis con bootstrap emparejado (mismas 167 filas, semilla 42): CharCNN supera a TF-IDF+NB (delta +0.106, p = 0.0025) y a MicroTransformer (delta +0.147, p = 0.0023); EmbeddingMLP queda ultimo en macro F1, por debajo de TF-IDF+NB (delta +0.083, p < 0.0001).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los clasificadores (~28K y ~274K parametros) caben en cualquier dispositivo, incluido navegador via ONNX.
- GPU recomendadas: no se requieren GPU; CPU es suficiente para los clasificadores. El adaptador ByT5-small + LoRA puede ejecutarse en GPU consumer o CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (incluido en navegador), llama.cpp no aplica, vLLM no aplica para estos tamanos, TGI no aplica. Para el adaptador ByT5-small se puede usar la libreria transformers con PEFT.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (v2.0.4) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| CharCNN (este repo) | 28K | no disponible | 0.399 | Apache 2.0 | ONNX en HF |
| MicroTransformer (este repo) | 274K | no disponible | 0.252 | Apache 2.0 | ONNX en HF |
| TF-IDF + Multinomial NB (referencia) | ~3K | no disponible | 0.293 | no disponible | no disponible |
| EmbeddingMLP con MiniLM (referencia) | 58K + encoder | no disponible | 0.210 | no disponible | no disponible |

No se dispone de comparativas con modelos externos de clasificacion de inscripciones etruscas en la informacion proporcionada.

## Limitaciones y advertencias

- Retractacion explicita: la afirmacion previa de "99% Macro F1" fue retirada; media sobre datos de entrenamiento con etiquetas autoasignadas. El macro F1 real esta en la banda 0.12-0.37.
- Los artefactos del repositorio (depositados el 2026-05-02) no han sido re-evaluados bajo el protocolo v2.0.4; los numeros de la tabla son a nivel de arquitectura, no certificados para estos pesos exactos.
- `metrics.json` y `v2/metadata.json` son artefactos historicos del run retractado, conservados solo por procedencia.
- El modelo no es una herramienta de desciframiento ni una autoridad sobre el significado de una inscripcion etrusca.
- El conjunto de evaluacion tiene clases sin filas gold (`votive`, `commercial`), lo que limita el techo de la metrica a ~0.714.
- El alpha de Krippendorff (0.8557) esta inflado por linaje: dos de los tres evaluadores son Gemini.
- El split v2.0.2 tenia fuga de texto (25 de 400 filas de test repetian texto de entrenamiento con otro id); los resultados de v2.0.2 no son comparables.
- El autor advierte que la fuga se concentraba en el subconjunto candidate-gold evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un instrumento de investigacion y no debe usarse como autoridad en contextos academicos o patrimoniales sin revision experta.
- Riesgo de alucinacion en la restauracion de lagunas: las reconstrucciones del adaptador ByT5-small deben tratarse como sugerencias, no como lecturas verificadas.

## Enlaces

- Hugging Face: https://huggingface.co/Eddy1919/openetruscan-classifier
- Repositorio GitHub: https://github.com/Eddy1919/openEtruscan#classification--restoration-models
- Dataset: https://huggingface.co/datasets/Eddy1919/openetruscan-corpus
- Modelo base del adaptador: https://huggingface.co/google/byt5-small
