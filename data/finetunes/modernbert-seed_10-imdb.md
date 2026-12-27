# finetunes/modernbert-seed_10-imdb

## Resumen

modernbert-seed_10-imdb es un modelo de clasificacion de texto en ingles obtenido mediante fine-tuning de answerdotai/ModernBERT-base sobre el conjunto de datos stanfordnlp/imdb (analisis de sentimiento binario). Lo publica el usuario finetunes como una de las 20 ejecuciones de un estudio sistematico sobre variacion entre semillas: todas comparten modelo base, datos e hiperparametros y solo difieren en la semilla de fine-tuning (en este caso, la semilla 10). El modelo tiene 149.606.402 parametros y una ventana de contexto de 512 tokens, segun la configuracion de entrenamiento (max_length 512 con truncado).

Su interes es fundamentalmente metodologico: sirve para cuantificar la variabilidad seed-to-seed en tareas de clasificacion y para auditar protocolos de reproducibilidad. Ademas, publica artefactos auxiliares (logits y embeddings de la capa final para todo el split de test) que permiten analisis de calibracion, solapamiento entre ejecuciones y estudios de estabilidad sin necesidad de volver a entrenar. Alcanza 0,9576 de accuracy y de macro F1 en el split de test de IMDB, declarado por el autor y no verificado.

Es un modelo pequeno, entrenado en 5,2 minutos sobre una RTX 5070 Ti, con licencia Apache 2.0, lo que facilita su uso como referencia o linea base en pipelines de clasificacion de sentimiento y en experimentos de reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de contexto largo y capas rotatorias; fine-tuning para clasificacion) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrenamiento, con truncado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference y endpoints) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers; repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de answerdotai/ModernBERT-base (commit 8949b909ec900327062f0ebf497f51aef5e6f0c8), un encoder transformer modernizado, y le anade una cabeza de clasificacion lineal para dos clases. El fine-tuning se realizo sobre stanfordnlp/imdb (commit e6281661ce1c48d982bc483cf8a173c1bbeb5d31), entrenando en el split train y evaluando en test, con max_length 512 y truncado.

Hiperparametros: 2 epocas, batch de 8 con 2 pasos de acumulacion de gradiente, optimizador AdamW con learning rate 5e-05, weight decay 0.01, scheduler lineal con 6% de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 5,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con python 3.13.18, torch 2.16.0, transformers 5.27.1, accelerate 1.16.0 y datasets 5.2.0. Se activaron algoritmos deterministas, esperandose igualdad bit a bit solo con la misma GPU y el mismo stack de software.

El estudio se organiza en 20 ejecuciones identicas salvo la semilla; en esta, la semilla de fine-tuning (inicializacion de la cabeza clasificadora, dropout y orden de datos) es 10. El repo incluye eval_logits.npy (logits por ejemplo de test en orden del dataset, reconstruido invirtiendo el LengthGroupedSampler con semilla) y eval_embeddings.npy en float16 (entrada de la ultima capa lineal), ademas del codigo de entrenamiento, la configuracion y el uv.lock en el directorio training/.

## Capacidades

- Clasificacion de texto binaria en ingles: sentimiento positivo o negativo sobre resenas y textos similares al dominio de IMDB.
- Inferencia directa con el pipeline de transformers (text-classification) y compatibilidad con text-embeddings-inference y endpoints.
- Generacion de logits y embeddings internos por ejemplo, utiles para analisis de calibracion y agrupamiento.
- Contexto de 512 tokens, adecuado para resenas y documentos cortos o medianos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- No tiene capacidades multimodales (sin vision ni audio) ni modo de pensamiento.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Analisis de sentimiento de resenas de producto o de peliculas: el modelo devuelve una probabilidad por clase para textos de hasta 512 tokens, suficiente para resenas de longitud tipica; sirve como linea base frente a clasificadores entrenados ad hoc.
- Estudios de reproducibilidad y variacion entre semillas: al existir 20 ejecuciones gemelas, permite medir la dispersion de accuracy y F1, el acuerdo entre logits y la estabilidad de las predicciones por ejemplo, combinando eval_logits.npy de varias semillas.
- Auditoria de pipelines de fine-tuning: el repositorio incluye codigo de entrenamiento, configuracion, uv.lock y versiones exactas de librerias, lo que permite reproducir el experimento y validar infraestructuras de entrenamiento deterministas.
- Filtrado de resenas en sistemas de moderacion o analisis de opinion: con 149,6 M de parametros y contexto de 512 tokens puede ejecutarse en CPU o GPU de consumo para preclasificar grandes volumenes antes de etapas mas costosas.
- Analisis de calibracion y deteccion de epoca adecuada: los embeddings de la ultima capa y los logits permiten ajustar tecnicas de calibracion o comparar el efecto de no aplicar seleccion de modelo (se publica la ultima epoca).
- Ensenanza y prototipado con transformers: el uso mediante pipeline en una sola llamada lo hace util como ejemplo docente de fine-tuning de encoders y de practicas de evaluacion en clasificacion binaria.
- Comparacion de arquitecturas de encoder: al estar construido sobre ModernBERT-base, sirve como referencia para contrastar frente a BERT, RoBERTa o DeBERTa en tareas de sentimiento en ingles.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), split de test de stanfordnlp/imdb:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9576 |
| Macro F1 | 0,9576 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia: con 149,6 M de parametros, los pesos en safetensors ocupan aproximadamente 0,6 GB; en bf16/fp16 se situa en torno a 0,3 GB y en fp32 en torno a 0,6 GB de VRAM, mas activaciones segun el batch y los 512 tokens de contexto.
- GPU recomendadas: cualquier GPU moderna sirve; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti y duro 5,2 minutos en 2 epocas. Para inferencia en produccion, GPU de consumo como RTX 4090, RTX 3090 o RTX 4060 Ti son mas que suficientes; tambien es viable en CPU para lotes moderados.
- Cabe en GPU de consumo: si, con holgura, y tambien en memoria de CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), text-embeddings-inference (el repo incluye el tag correspondiente), Hugging Face endpoints (endpoints_compatible) y otras pilas de inferencia que carguen safetensors; no se documentan recetas de llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; el unico dato temporal es el tiempo de entrenamiento (5,2 minutos) en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Benchmarks declarados (IMDB test) | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/modernbert-seed_10-imdb | 149,6 M | 512 tokens | apache-2.0 | accuracy 0,9576; macro F1 0,9576 | Hugging Face, 0 descargas, 0 likes |
| answerdotai/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | modelo base, sin fine-tuning en IMDB | Hugging Face (referenciado) |
| Otras ejecuciones finetunes/modernbert-seed_N-imdb | 149,6 M | 512 tokens | apache-2.0 | no disponible en la informacion | mencionadas como parte de 20 runs, sin metricas en la informacion disponible |

No se dispone de datos sobre alternativas de la misma categoria (por ejemplo, fine-tunings de BERT o RoBERTa para IMDB) en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy acotado: entrenado solo con resenas de IMDB en ingles; el rendimiento fuera de ese dominio (otros idiomas, resenas de producto, textos tecnicos) no esta evaluado y puede degradarse.
- Ventana de 512 tokens con truncado: los textos mas largos se recortan, lo que puede eliminar la senal de sentimiento al final del documento.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, no el mejor segun validacion; el 0,9576 es un resultado de una unica semilla y los benchmarks no estan verificados.
- Riesgo de alucinacion no aplica en sentido generativo, pero la clasificacion puede ser confiada de forma erronea; no se documenta calibracion.
- Sesgos: los sesgos de IMDB (dominio cinematografico, estilo de resena, distribucion del dataset) se heredan del fine-tuning; no se han publicado analisis de sesgo ni evaluaciones de robustez frente a texto adversarial.
- Reproducibilidad: la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack (torch 2.16.0, transformers 5.27.1, CUDA 13.2, cuDNN 92801); en otras combinaciones los logits pueden variar.
- Orden de eval_logits.npy: fue reordenado al orden del split de test tras el entrenamiento invirtiendo el LengthGroupedSampler con semilla; conviene verificarlo antes de reutilizarlo.
- Licencia Apache 2.0: permite uso comercial y modificacion, con obligacion de incluir el aviso de licencia y el de cambios; no se documentan restricciones adicionales del dataset IMDB en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_10-imdb
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb
- Codigo de entrenamiento: directorio training/ dentro del repositorio del modelo (https://huggingface.co/finetunes/modernbert-seed_10-imdb/tree/main/training)
- Artefactos de evaluacion: eval_logits.npy y eval_embeddings.npy en el repositorio del modelo
