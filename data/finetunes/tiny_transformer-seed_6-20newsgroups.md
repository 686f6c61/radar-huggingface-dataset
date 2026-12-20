# finetunes/tiny_transformer-seed_6-20newsgroups

## Resumen

`tiny_transformer-seed_6-20newsgroups` es un clasificador de texto ligero entrenado desde cero sobre el conjunto de datos `SetFit/20_newsgroups`, que contiene noticias en ingles organizadas en 20 categorias. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que difieren unicamente en la semilla aleatoria, con el objetivo explicito de estudiar la multiplicidad predictiva (predictive multiplicity) en tareas de clasificacion.

El modelo sigue una arquitectura transformer encoder minima: embeddings de tokens y posicionales aprendidos, dos capas de encoder, mean pooling y una cabeza lineal de clasificacion. Con 9,5 millones de parametros, esta disenado como banco de pruebas reproducible mas que como modelo de produccion: el entrenamiento completo dura 2,7 minutos en una RTX 5070 Ti y se publica sin seleccion de modelo (se usa el checkpoint de la ultima epoca).

Su relevancia es metodologica: al fijar todos los hiperparametros y variar solo la semilla, permite medir cuanto varian las predicciones y las metricas entre ejecuciones aparentemente identicas, un fenomeno relevante para evaluar la fiabilidad de clasificadores en produccion. No es un modelo de proposito general ni soporta generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (2 capas, d_model 256, 4 cabezas, FFN 1024, pre-LayerNorm, GELU, dropout 0.1) con mean pooling y cabeza lineal |
| Parametros totales | 9.529.876 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado, `max_length=512`) |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch / safetensors (`pytorch`, `safetensors`); incluye `eval_logits.npy` con los logits del split de test |

## Arquitectura y entrenamiento

El modelo es un transformer encoder elemental entrenado desde cero. La secuencia pasa por un embedding de tokens (vocabulario WordPiece sin cased, tomado del tokenizador de `google/multiberts-seed_0` en el commit `1d4bb03ab3a40f4c935a4efbd57917eb9e8d74d5`) mas un embedding posicional aprendido. A continuacion se aplican dos capas de encoder con `d_model=256`, 4 cabezas de atencion, FFN de 1024, pre-LayerNorm, activacion GELU y dropout 0,1. La representacion se reduce mediante mean pooling y se proyecta con una capa lineal a las 20 clases del dataset.

El entrenamiento usa `SetFit/20_newsgroups` (commit `f1b91292074e7cfb69be58b642d583ec262f30ed`), split `train` para ajuste y `test` para evaluacion, con secuencias truncadas a 512 tokens, 20 epocas, batch 32, optimizador AdamW con learning rate 0,0005 y weight decay 0,01 (sin aplicar a embeddings, sesgos ni normalizaciones), warmup lineal del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y precision fp32. No hay seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo tarda 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es una parte central del diseno: la semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 6, se activaron algoritmos deterministas y se documentan las versiones exactas de dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `huggingface-hub` 2.8.0) y el commit del repositorio (`ed77409e8a17d8bbd0000a4fdbac315de17e131a`). La igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software. No se documenta RLHF, DPO ni tecnicas de alineacion, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion de texto en 20 categorias de noticias en ingles (tarea `text-classification`).
- Inferencia de logits por ejemplo mediante `TinyTransformerClassifier.from_pretrained(...)` y el tokenizador asociado, con truncado a 512 tokens.
- Evaluacion reproducible: el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split `test` en el orden del dataset, lo que facilita analisis de multiplicidad predictiva y comparaciones entre semillas.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas, vision ni audio.
- No hay soporte documentado de tool calling, function calling ni comportamiento de agente.
- Capacidad multilingue: no disponible; el modelo esta entrenado y evaluado solo en ingles.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar las 20 semillas de la serie y comparar sus logits de test (disponibles en `eval_logits.npy`) para cuantificar el desacuerdo entre modelos con identico pipeline, lo que ayuda a estimar la incertidumbre epistemica en clasificacion.
- Linea base de referencia en experimentos academicos: sirve como punto de partida rapido (2,7 minutos de entrenamiento) para comparar tecnicas de regularizacion, aumento de datos o arquitecturas alternativas sobre 20newsgroups.
- Docencia y formacion: ejemplo autocontenido de un transformer encoder completo (embedding, atencion, pooling, cabeza lineal) con codigo de entrenamiento y `uv.lock` incluidos, adecuado para explicar el flujo completo de entrenamiento desde cero.
- Clasificacion de bajo coste en entornos con recursos minimos: con 9,5 millones de parametros y contexto de 512 tokens, puede ejecutarse en CPU o en GPU de gama baja para tareas de etiquetado aproximado de noticias o documentos cortos en ingles donde no se requiere alta precision.
- Filtrado o enrutado preliminar de documentos: usar los logits del modelo como senal rapida para separar categorias gruesas antes de pasar los casos dudosos a un clasificador mayor o a un revisor humano.
- Validacion de pipelines de reproducibilidad: el modelo incluye semilla, commits, versiones de librerias y hardware, por lo que es util para comprobar que un entorno de entrenamiento reproduce resultados deterministas antes de escalar a modelos mayores.
- Analisis de calibracion y umbrales: al exponer logits por ejemplo en el split de test, permite estudiar curvas de calibracion, matrices de confusion y umbrales de decision sobre un problema de 20 clases.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| SetFit/20_newsgroups | test | Accuracy | 0,5570 |
| SetFit/20_newsgroups | test | Macro F1 | 0,5486 |

No se han publicado en la informacion disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (9,5 millones de parametros, aproximadamente 38 MB de pesos) mas el coste de activaciones para secuencias de hasta 512 tokens; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponible; el autor reporta una NVIDIA GeForce RTX 5070 Ti para el entrenamiento (2,7 minutos), pero la inferencia es viable en CPU y en GPU de gama baja.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` segun el ejemplo de la model card (`TinyTransformerClassifier.from_pretrained(...)`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al no existir versiones GGUF ni cuantizadas, esas rutas no estan disponibles en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia interna de la propia serie, existen otras 19 ejecuciones (`tiny_transformer-seed_0-20newsgroups` a `tiny_transformer-seed_19-20newsgroups`) con la misma arquitectura y datos que difieren unicamente en la semilla aleatoria; sus metricas individuales no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Precision moderada: accuracy de 0,557 y macro F1 de 0,5486 en test, lejos de lo esperable en clasificadores basados en modelos preentrenados; el modelo esta pensado para analisis metodologico, no para produccion.
- Entrenado desde cero y sin seleccion de modelo (se publica el checkpoint de la ultima epoca), por lo que puede estar sobreajustado o infraajustado segun la semilla.
- Solo ingles: no hay soporte ni evaluacion en otros idiomas.
- Contexto limitado a 512 tokens con truncado; los documentos mas largos pierden informacion.
- Riesgo de errores de clasificacion y de sesgos heredados del corpus `20newsgroups`, que procede de grupos de noticias de los anos 90 con vocabulario y tematicas desactualizados.
- Reproducibilidad bit a bit solo garantizada en la misma GPU y stack de software; en otro hardware pueden aparecer diferencias numericas.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el modelo no incluye garantias ni documentacion sobre seguridad o sesgos.
- No dispone de versiones cuantizadas, GGUF ni integracion documentada con servidores de inferencia, lo que limita su despliegue fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/tiny_transformer-seed_6-20newsgroups
- Dataset `SetFit/20_newsgroups`: https://huggingface.co/datasets/SetFit/20_newsgroups
- Tokenizador de referencia `google/multiberts-seed_0`: https://huggingface.co/google/multiberts-seed_0
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/tiny_transformer-seed_6-20newsgroups/tree/main/training)
