# kunal0011/omni-decision-v1

## Resumen

OmniDecision v1 es un modelo encoder no autorregresivo orientado a la toma de decisiones ("System 1 decision encoder") desarrollado por el usuario kunal0011 y publicado en Hugging Face. Se construye sobre el backbone de ModernBERT-large (426,6 millones de parametros en total) al que se anade una cabeza de decision con cross-attention sobre un estado compartido, calibracion post-hoc mediante temperature scaling por buckets y prediccion conforme con split conformal prediction. El resultado es un modelo que puntua y clasifica opciones o decisiones con intervalos de confianza calibrados, en lugar de generar texto libre.

El modelo resuelve el problema de obtener decisiones discretas fiables y cuantificar su incertidumbre en pipelines de evaluacion (clasificacion binaria, decisiones tipadas y puntuacion de utilidad tipo HelpSteer2), con un runtime ONNX que evita duplicar el backbone repartiendolo en tres grafos (encoder, pooler de opciones y cabeza de decision). Su relevancia para desarrolladores e investigadores es que expone metricas de calibracion (ECE, NLL) y de precision selectiva, ademas de cuantizacion INT8 dinamica y FP16.

Es importante senalar que la propia model card indica que las puertas de liberacion del modelo estan **FAIL** (en staging privado): la latencia en CPU INT8 (519,99 ms frente a un umbral de 60 ms), la perdida de acuerdo top-1 con INT8 (0,7758 frente a 0,985) y el delta de ECE en INT8 (0,0761 frente a 0,015) no alcanzan los umbrales definidos. El modelo esta pensado para evaluacion experimental, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Transformer (ModernBERT-large) con cabeza de decision cross-attention sobre estado compartido; inferencia no autorregresiva |
| Parametros totales | 426.560.646 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (hereda la del backbone ModernBERT-large, sin dato explicito en la ficha) |
| Tipos de cuantizacion | FP32, FP16 (grafos ONNX opcionales para GPU) y QInt8 dinamico para encoder y cabeza de decision; pooler de opciones en FP32 |
| Idiomas soportados | No disponibles (la ficha del Hub no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y ONNX (grafos separados en `onnx/fp32/`, `onnx/fp16/` y `onnx/int8/`); requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo parte de `ModernBERT-large` como backbone encoder y le anade una cabeza de decision con cross-attention que opera sobre un estado compartido, lo que permite puntuar un conjunto de opciones (varios candidatos) de forma conjunta en lugar de puntuarlos de forma independiente. La inferencia es no autorregresiva: se emite una decision o una distribucion de probabilidad tipada en un unico paso hacia delante, en lugar de generar tokens secuencialmente. Sobre la salida se aplican dos capas de post-procesado estadistico: temperature scaling post-hoc por buckets (para reducir el error de calibracion esperado, ECE) y split conformal prediction (para disponer de conjuntos de prediccion con cobertura garantizada).

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO o similares) no estan disponibles en la informacion proporcionada. La evaluacion si se documenta sobre 11 conjuntos de etiqueta unica (23.156 registros) y 3.964 registros multietiqueta, ademas de una dimension de puntuacion de utilidad tipo HelpSteer2. Innovacion tecnica destacable: el empaquetado ONNX en tres grafos con backbone compartido (encoder, option pooler y decision head) que evita duplicar el backbone entre variantes, el uso de `decision_head.onnx` con `logits` en float32 incluso en la variante FP16 (para preservar precision numerica) y la coincidencia entre FP32 y ONNX FP32 con una diferencia maxima absoluta de 2,67e-05.

## Capacidades

- Clasificacion de decisiones con salida calibrada (probabilidades y ECE controlado mediante temperature scaling por buckets).
- Decisiones binarias con alta capacidad discriminativa (AUROC de 0,9594 en la metrica `boolean_auroc`).
- Decisiones tipadas (tareas con etiquetas categoricas; precision de 0,7754 en `typed_decisions_accuracy`).
- Puntuacion de utilidad/calidad tipo HelpSteer2 (MAE de 0,6758).
- Prediccion selectiva: capacidad de abstenerse o filtrar por confianza, con precision selectiva del 97,79% al cubrir el 50% de los casos y del 90,996% al cubrir el 80%.
- Conformal prediction: opcion de generar conjuntos de prediccion con garantia de cobertura estadistica.
- Multietiqueta: soporte de registros con varias etiquetas simultaneas (3.964 registros de evaluacion multietiqueta).
- Inferencia no autorregresiva en un paso (baja latencia por decision una vez cargado el grafo).
- Exportacion ONNX con backend de servicio (`omni-decision-serve --model-dir ./omni-decision-v1 --backend onnx --precision int8 --port 8000`).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni comportamiento de agente. El modelo no cubre generacion conversacional.

## Casos de uso

- Enrutado de peticiones en plataformas de LLM: el modelo clasifica una entrada en categorias tipadas de decision y aporta probabilidad calibrada, lo que permite derivar la peticion a un modelo grande o a una cache cuando la precision selectiva (97,79% al 50% de cobertura) permite filtrar casos de baja confianza.
- Control de calidad y filtrado en pipelines de anotacion: usando conformal prediction, el modelo emite un conjunto de etiquetas con cobertura garantizada y marca como inciertos los casos fuera del conjunto para revision humana, reduciendo el coste de revision.
- Moderacion de contenido y politicas binarias: el AUROC de 0,9594 en decisiones booleanas permite aplicar umbrales de moderacion con una tasa de falsos positivos controlable, y el calibrado por buckets mantiene el umbral interpretable entre dominios.
- Evaluacion de respuestas de modelos (recompensa/priorizacion): la metrica HelpSteer2 con MAE de 0,6758 indica que la cabeza de puntuacion puede clasificar u ordenar respuestas candidatas en pipelines de evaluacion automatica o de seleccion de mejores candidatos.
- Seleccion entre varias opciones en agentes y sistemas RAG: la arquitectura de option pooler con cross-attention esta pensada para puntuar varias opciones candidatas a la vez, por ejemplo para elegir entre respuestas, herramientas o documentos candidatos.
- Servicio de decision en tiempo real con latencia acotada: con grafos FP16 en GPU la mediana es de 13,26 ms por decision, lo que permite integrar el modelo en rutas sincronas de aplicaciones web (umbral de puerta: 20 ms, PASS).
- Auditoria de clasificadores existentes: exponer ECE y NLL calibrados (ECE macro 0,0436; ECE micro 0,0105) permite monitorizar deriva de calibracion en produccion frente a un test de referencia.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (con el estado de la puerta de liberacion):

| Metrica | Valor | Umbral | Estado |
|---|---|---|---|
| `overall_macro_accuracy` | 0,8356 | 0,80 | PASS |
| `overall_micro_accuracy` | 0,8346 | no disponible | no disponible |
| `overall_macro_f1` | 0,7991 | no disponible | no disponible |
| `overall_macro_ece` | 0,0436 | 0,04 | FAIL |
| `overall_micro_ece` | 0,0105 | no disponible | no disponible |
| `overall_macro_nll` | 0,4296 | no disponible | no disponible |
| `overall_micro_nll` | 0,4244 | no disponible | no disponible |
| `overall.raw_macro_ece` | 0,0554 | no disponible | no disponible |
| `overall.raw_micro_ece` | 0,0330 | no disponible | no disponible |
| `typed_decisions_accuracy` | 0,7754 | 0,72 | PASS |
| `typed_decisions_ece` | 0,1710 | 0,05 | FAIL |
| `boolean_auroc` | 0,9594 | 0,88 | PASS |
| `helpsteer2_mae` | 0,6758 | 0,85 | PASS |
| `selective_acc_50` | 0,9779 | 0,92 | PASS |
| `selective_acc_80` | 0,9100 | no disponible | no disponible |
| `onnx fp32 max abs diff` | 2,67e-05 | 0,0001 | PASS |
| `onnx int8 top1 agreement` | 0,7758 | 0,985 | FAIL |
| `onnx int8 ece delta` | 0,0761 | 0,015 | FAIL |
| `gpu fp16 p50 ms` | 13,264 | 20,0 | PASS |
| `cpu int8 p50 ms` | 519,989 | 60,0 | FAIL |

Tamano de evaluacion: 11 conjuntos de etiqueta unica (23.156 registros) y 3.964 registros multietiqueta. No se han publicado resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K) en la informacion disponible; el modelo no esta disenado para esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, 426,6 millones de parametros equivalen a aproximadamente 0,85 GB en FP16 (1,7 GB en FP32), sin contar el grafo ONNX y los estados intermedios; el repo completo ocupa 5,4 GB al incluir las tres variantes ONNX.
- GPU recomendadas: no se documenta un modelo concreto, pero la medicion `gpu fp16 p50_ms` de 13,26 ms es compatible con GPU de gama de centro/datos modernas (A100, H100, L40S) y, presumiblemente, con consumer de gama alta tipo RTX 4090 dado el tamano del modelo; no hay mediciones publicadas por GPU, por lo que la cifra es orientativa.
- Cabe en GPU de consumo: por tamano (aprox. 0,85 GB en FP16), si cabe en cualquier GPU con al menos 2-3 GB libres, aunque no se han publicado mediciones de latencia en consumer.
- CPU: la variante ONNX INT8 presenta una latencia mediana de 519,99 ms, muy por encima del umbral de 60 ms, por lo que no es apta para rutas sincronas en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; runtime ONNX propio con servidor `omni-decision-serve --model-dir ./omni-decision-v1 --backend onnx --precision int8 --port 8000`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (el modelo no es autoregresivo, por lo que no encaja en esos servidores de generacion).
- Latencia y throughput: mediana de 13,26 ms en GPU FP16 y de 519,99 ms en CPU INT8. No se publica throughput (decisiones por segundo).
- Precision numerica: la variante ONNX FP16 mantiene `logits` en float32 en `decision_head.onnx`; la variante INT8 presenta degradacion relevante (acuerdo top-1 de 0,7758), por lo que para produccion seria preferible FP16/FP32.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniDecision v1 | Encoder de decision con calibracion y conformal | 426,6 M | No disponible | Apache-2.0 | Hugging Face (`kunal0011/omni-decision-v1`), 0 descargas, 0 likes |
| ModernBERT-large (backbone base) | Encoder de texto generalista | 395 M aprox. | 8.192 tokens (modelo base) | MIT/Apache-2.0 segun la version del autor original | Hugging Face (`answerdotai/ModernBERT-large`) |
| BERT-large / DeBERTa-v3-large | Encoder de clasificacion | 340-435 M | 512 tokens (BERT); DeBERTa-v3 segun variante | MIT / Apache-2.0 | Hugging Face |

Comparativa en rendimiento frente a clasificadores encoder no es posible con los datos disponibles: la ficha no incluye comparaciones con otros modelos, y las metricas presentadas (AUROC, HelpSteer2 MAE, precision selectiva) proceden de una evaluacion interna sin linea base publicada. Las alternativas `ModernBERT-large` y `DeBERTa-v3-large` son encoders generalistas que requieren anadir y entrenar una cabeza de clasificacion; OmniDecision v1 aporta ademas calibracion por buckets, conformal prediction y un empaquetado ONNX listo para servicio. No hay datos suficientes para afirmar superioridad frente a esas alternativas.

## Limitaciones y advertencias

- Las puertas de liberacion indican **FAIL**: latencia CPU INT8 (519,99 ms frente a 60 ms), acuerdo top-1 en INT8 (0,7758 frente a 0,985) y delta de ECE en INT8 (0,0761 frente a 0,015). El modelo esta declarado como staging privado; no es apto para produccion.
- Calibracion deficiente en decisiones tipadas: ECE de 0,1710 frente a un umbral de 0,05, y ECE macro de 0,0436 frente a 0,04. Las probabilidades en tareas con etiquetas categoricas no deben usarse directamente como confianza.
- La cuantizacion INT8 dinamica degrada de forma severa la fidelidad: coincide con FP32 solo en el 77,58% de los top-1, lo que produce cambios de prediccion en casi una de cada cuatro entradas.
- No es un modelo generativo: no puede usarse para generacion de texto, ratozamiento conversacional, codigo, tool calling ni agentes. Cualquier uso que requiera texto libre queda fuera de su alcance.
- La model card no declara el conjunto de idiomas soportados ni el tamano de contexto efectivo; estos datos deben verificarse al cargar la configuracion (`AutoConfig`) o inspeccionando el backbone ModernBERT.
- Requiere `trust_remote_code=True` para cargar via `transformers`, lo que implica ejecutar codigo arbitrario publicado en el repositorio; procede auditar los ficheros de codigo antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes y creado el 27 de diciembre de 2026, revisado el mismo dia: no existe validacion comunitaria ni evidencia externa de calidad.
- Los datos de entrenamiento y evaluacion no estan publicados; no es posible evaluar sesgos de dominio, composicion del dataset ni riesgo de alucinacion (no aplica al no ser generativo, pero si el riesgo de sobreajuste a las 11 fuentes de evaluacion).
- Licencia Apache-2.0: permite uso comercial y modificacion, pero no se asumen garantias ni responsabilidad por parte del autor; al tratarse de un modelo fallido en puertas, el uso comercial con las metricas actuales debe evitarse.
- El servidor `omni-decision-serve` se invoca como CLI documentado en la ficha del modelo, no como un paquete publicado en PyPI en la informacion disponible; su disponibilidad y soporte no estan verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kunal0011/omni-decision-v1
- Backbone base ModernBERT-large (referencia citada en la model card): https://huggingface.co/answerdotai/ModernBERT-large
- No se han encontrado en la información disponible paper, blog, repositorio de GitHub, demo ni otros enlaces adicionales del autor `kunal0011`.
