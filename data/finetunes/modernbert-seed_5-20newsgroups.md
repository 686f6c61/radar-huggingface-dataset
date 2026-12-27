# finetunes/modernbert-seed_5-20newsgroups

## Resumen

modernbert-seed_5-20newsgroups es un modelo de clasificacion de texto obtenido al afinar (fine-tuning) el encoder answerdotai/ModernBERT-base sobre el conjunto SetFit/20_newsgroups, que contiene 20 categorias de grupos de noticias en ingles. Lo publica el usuario finetunes y forma parte de una serie de 20 ejecuciones con la misma base, los mismos datos y los mismos hiperparametros, variando unicamente la semilla de afinado (en este caso, la semilla 5).

El modelo resuelve una tarea de clasificacion multiclase supervisada (prediccion de la categoria tematica de un texto) con un contexto maximo de 512 tokens. Su interes no es tanto el rendimiento absoluto como su caracter reproducible: el autor publica los logits y las embeddings del conjunto de test, las semillas, los commits exactos y el codigo de entrenamiento, lo que permite estudiar la variacion entre semillas en un mismo pipeline de afinado.

Con 149.620.244 parametros (un encoder BERT-like de 22 capas con atencion lineal parcial), licencia Apache 2.0 y pesos en safetensors, es un modelo pequeno, desplegable en GPU de consumo y pensado para investigacion metodologica y para tareas de clasificacion de textos cortos en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (transformer con atencion lineal y rotatoria) |
| Parametros totales | 149.620.244 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en precision completa; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (20 clases) |
| Modelo base | answerdotai/ModernBERT-base @ 8949b909ec900327062f0ebf497f51aef5e6f0c8 |
| Dataset | SetFit/20_newsgroups @ f1b91292074e7cfb69be58b642d583ec262f30ed |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es ModernBERT-base, un encoder de la familia BERT que sustituye parte de la atencion cuadratica por atencion lineal en capas alternas y emplea embeddings rotatorios (RoPE), lo que permite longitudes de contexto mayores que los encoders clasicos con un coste computacional menor. Sobre esa base se anade una cabeza de clasificacion lineal de 20 salidas, inicializada de forma aleatoria con la semilla 5.

El entrenamiento se realizo sobre el split train de SetFit/20_newsgroups y se evaluo en el split test, con max_length 512 (truncando secuencias mas largas), 4 epocas, batch efectivo de 16 (8 x 2 de acumulacion), optimizador AdamW con learning rate 5e-05, weight decay 0,01, planificador lineal con 6 % de warmup y precision bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El entrenamiento completo duro 3,7 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y se activaron algoritmos deterministas, de modo que se espera igualdad bit a bit solo en la misma GPU y el mismo stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0). No se documenta RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada.

El repositorio incluye ademas eval_logits.npy (logits de cada ejemplo de test en orden del dataset) y eval_embeddings.npy en float16 (entrada de la capa lineal final para esos mismos ejemplos), asi como el codigo completo de entrenamiento en training/ y un uv.lock. El autor advierte que, con la estrategia de muestreo group_by_length de transformers 5, los lotes de evaluacion tambien se agrupan por longitud, por lo que los logits originales se guardaron en el orden del sampler y se reordenaron posteriormente al orden del split de test.

## Capacidades

- Clasificacion de texto multiclase en 20 categorias tematicas de grupos de noticias en ingles.
- Extraccion de representaciones: las embeddings de la capa previa a la cabeza lineal estan publicadas para todo el conjunto de test.
- Inferencia directa mediante el pipeline text-classification de transformers.
- Compatibilidad con text-embeddings-inference y con endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, generacion de texto libre, razonamiento multi-paso ni modo thinking: es un encoder discriminativo, no un modelo generativo.
- No dispone de capacidades de vision ni audio.
- Cobertura linguistica limitada al ingles.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo es una de 20 ejecuciones identicas salvo la semilla, por lo que sirve para cuantificar cuanto cambia la accuracy y el macro F1 por puro efecto de inicializacion y orden de datos en un pipeline de afinado.
- Analisis de incertidumbre y calibracion: con los logits publicados de cada ejemplo de test se pueden calcular curvas de calibracion, entropia predictiva y matrices de confusion por clase sin reejecutar el modelo.
- Linea base reproducible para clasificacion de noticias en ingles: util como referencia en experimentos academicos sobre clasificacion tematica con ModernBERT frente a BERT-base o DeBERTa.
- Enrutado de contenido en un agregador o archivo de noticias: clasificar articulos o mensajes en categorias tematicas en ingles para indexacion o filtrado, dado que el modelo cabe en GPU de consumo y la inferencia es de milisegundos.
- Etiquetado previo para construir conjuntos de entrenamiento: usar las predicciones y las embeddings publicadas como preetiquetado de baja calidad que luego se revisa manualmente.
- Comparacion de tecnicas de afinado: al estar documentados los hiperparametros exactos, el codigo y las versiones de librerias, sirve como punto de partida para probar cambios de learning rate, epocas o tecnicas de regularizacion y medir el delta con rigor.
- Verificacion de pipelines deterministas: el repositorio permite comprobar si un entorno dado reproduce bit a bit los logits publicados, lo que es util para auditar reproducibilidad en infraestructura propia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (split test de SetFit/20_newsgroups, no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,7326 |
| Macro F1 | 0,7228 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,6 GB para los pesos (149,6 M de parametros) mas las activaciones, del orden de 1-2 GB con lotes pequenos y secuencias de 512 tokens.
- En bf16/fp16 los pesos ocupan unos 0,3 GB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo reciente.
- GPU recomendadas: cualquier NVIDIA con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento original se hizo en una RTX 5070 Ti en 3,7 minutos, por lo que tareas de reentrenamiento son viables en hardware de consumo. Para despliegue de alta concurrencia se pueden usar A100, H100 o L40S.
- Opciones de despliegue: pipeline de transformers, text-embeddings-inference (soportado segun los tags), servidores de inferencia compatibles con la API de endpoints; vLLM, llama.cpp y Ollama no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy en 20newsgroups | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-seed_5-20newsgroups | 149,6 M | 512 tokens | 0,7326 (macro F1 0,7228) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base (sin afinar) | 149,6 M | hasta 8192 tokens en el modelo base | no disponible | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie finetunes (semillas distintas) | 149,6 M | 512 tokens | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |
| BERT-base afinado en 20newsgroups | ~110 M | 512 tokens | no disponible | Apache 2.0 | Hugging Face |

No se dispone de resultados comparativos verificados con otros modelos en la informacion proporcionada; la unica cifra publicada es la de este modelo.

## Limitaciones y advertencias

- El modelo solo clasifica en ingles y con entradas truncadas a 512 tokens: los textos mas largos pierden informacion a partir de ese limite.
- Es un encoder discriminativo de 20 clases fijas: no puede generar texto, responder preguntas abiertas ni ejecutar herramientas.
- El rendimiento es moderado (accuracy 0,7326 en 20 clases); la matriz de confusion no se publica, por lo que no se conoce el comportamiento por clase ni si hay clases sistematicamente confundidas.
- Los resultados del model-index estan marcados como no verificados por el Hub y proceden unicamente del autor.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU y el mismo stack de software; en otro hardware o versiones de librerias las cifras pueden variar ligeramente.
- La model card no documenta sesgos conocidos ni evaluaciones de robustez; al estar entrenado con mensajes de grupos de noticias de los anos 90, puede heredar sesgos tematicos y de vocabulario de ese corpus.
- El riesgo de alucinacion en el sentido generativo no aplica, pero si el de etiquetado erroneo con confianza alta, relevante si se usa para preetiquetado automatico.
- La licencia Apache 2.0 permite uso comercial con atribucion; no obstante, el dataset de origen (SetFit/20_newsgroups) debe revisarse por separado para usos comerciales.
- No se publican datos de latencia, throughput ni consumo de memoria medidos, por lo que las estimaciones de hardware deben validarse en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/modernbert-seed_5-20newsgroups
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/SetFit/20_newsgroups
- Codigo de entrenamiento y configuracion: directorio training/ dentro del repositorio del modelo
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
