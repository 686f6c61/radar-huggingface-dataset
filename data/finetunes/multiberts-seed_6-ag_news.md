# finetunes/multiberts-seed_6-ag_news

## Resumen

multiberts-seed_6-ag_news es un modelo de clasificacion de texto en ingles obtenido mediante el ajuste fino de google/multiberts-seed_6 sobre el conjunto de datos fancyzhx/ag_news, que contiene noticias etiquetadas en cuatro categorias (World, Sports, Business y Sci/Tech). Lo publica el usuario finetunes como parte de una serie de 20 ejecuciones en las que la semilla k se usa tanto para el preentrenamiento de MultiBERTs como para el ajuste fino, de modo que cada ejecucion difiere en ambas fuentes de aleatoriedad.

El modelo tiene 109.485.316 parametros y una arquitectura BERT estandar (encoder transformer) con una cabeza de clasificacion lineal sobre la representacion del token [CLS]. Su proposito principal no es la produccion, sino el estudio de la variabilidad entre semillas: permite medir cuanto cambian las predicciones y las metricas de un clasificador de noticias segun la inicializacion y el orden de los datos. Para ello, el repositorio incluye los logits de evaluacion de todo el split de test (eval_logits.npy) y las embeddings de entrada de la capa lineal final (eval_embeddings.npy, float16).

Es relevante ahora porque ofrece un punto de referencia reproducible y trazado (commit del repositorio, versiones exactas de librerias, hardware y codigo de entrenamiento incluidos) para investigar la varianza inducida por semillas en modelos transformer pequenos, un aspecto poco documentado en la literatura de clasificacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con cabeza de clasificacion lineal |
| Parametros totales | 109.485.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max_length 128 con truncado |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/bf16; no se documenta cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/multiberts-seed_6 (commit fe06acd33aecd0a25facb1b397a64cfcaf74c9ea), un BERT preentrenado con la semilla 6 del proyecto MultiBERTs. Sobre esa base se entrena una cabeza de clasificacion para las cuatro clases de ag_news (commit del dataset eb185aade064a813bc0b7f42de02595523103ca4), usando el split train para entrenamiento y el split test para evaluacion. La secuencia se trunca a 128 tokens.

El ajuste fino se hizo durante 2 epocas con batch de 32 sin acumulacion, AdamW con tasa de aprendizaje 2e-05, weight decay 0.01, planificador lineal con un 6% de warmup y precision bf16. No se aplico seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo duro 3,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de ajuste fino fue 6, controlando la inicializacion de la cabeza, el dropout y el orden de los datos; se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en el mismo modelo de GPU y pila de software.

Un detalle tecnico relevante afecta a la reproducibilidad: transformers 5 sustituye la activacion GELU del modelo por el kernel del Hub kernels-community/activation (revision ac1456bb9b6a4afaafda9e7813162f9a6b8fd762 en esta ejecucion), cuyo gradiente en float32 difiere del de PyTorch hasta aproximadamente 1e-6. Por ello, una reproduccion bit a bit exige el mismo kernel; con USE_HUB_KERNELS=0 los resultados difieren ligeramente. Ademas, el fichero eval_logits.npy se reordeno tras el entrenamiento para respetar el orden del split de test, invirtiendo el LengthGroupedSampler con semilla que usa transformers 5 al agrupar tambien los lotes de evaluacion por longitud.

## Capacidades

- Clasificacion de texto en ingles en cuatro categorias de noticias (World, Sports, Business, Sci/Tech).
- Inferencia mediante el pipeline text-classification de transformers.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Extraccion de representaciones: el repositorio incluye las embeddings (float16) de la entrada de la capa lineal final para cada ejemplo de test.
- Analisis de variabilidad entre semillas: al formar parte de 20 ejecuciones con semillas distintas, permite comparar logits y metricas entre ejecuciones.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Estudio de la varianza entre semillas en ajuste fino: comparar los logits de eval_logits.npy de esta ejecucion con los de otras semillas de la serie para cuantificar cuanto influyen la inicializacion y el orden de datos en las predicciones.
- Clasificacion de titulares de noticias en prototipos: usar el pipeline text-classification para asignar categorias a titulares o resumenes cortos en ingles; el truncado a 128 tokens encaja con textos breves.
- Enrutamiento de contenidos en un agregador de noticias: etiquetar flujos de noticias por seccion (deportes, negocios, ciencia y tecnologia, internacional) antes de aplicar reglas editoriales.
- Analisis de sensibilidad de clasificadores: sustituir la cabeza de un clasificador BERT de tamano base por la de este modelo para medir si las conclusiones sobre robustez se mantienen entre semillas.
- Generacion de baselines reproducibles: servir como referencia en articulos o validaciones internas gracias al registro completo de commit, versiones de librerias y codigo de entrenamiento.
- Extraccion de embeddings para analisis de noticias: emplear eval_embeddings.npy o las representaciones [CLS] para estudiar agrupaciones de noticias o distancias entre categorias.
- Pruebas de determinismo en infraestructura de entrenamiento: replicar el entrenamiento en el mismo modelo de GPU para validar que la pila de software reproduce los resultados bit a bit.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Split | Valor |
|---|---|---|
| Accuracy | test | 0.9442 |
| Macro F1 | test | 0.9442 |

No se han publicado en la informacion disponible resultados en otros benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 109,5 millones de parametros, en fp32 los pesos ocupan aproximadamente 0,44 GB, y en fp16/bf16 unos 0,22 GB, a lo que hay que sumar activaciones y overhead del framework.
- GPU para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti (entrenamiento de 3,6 minutos).
- Cabe en GPU de consumo: si, por el tamano del modelo (menos de 0,5 GB de pesos en fp32); no se documentan requisitos minimos concretos.
- Opciones de despliegue: transformers (pipeline text-classification), text-embeddings-inference y endpoints de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en ag_news | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| multiberts-seed_6-ag_news | 109.485.316 | no disponible (truncado a 128 en entrenamiento) | accuracy 0.9442, macro F1 0.9442 (test) | apache-2.0 | Hugging Face |
| google/multiberts-seed_6 | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |
| Otras ejecuciones de la serie (semillas distintas) | 109.485.316 (misma arquitectura) | no disponible | no disponible en la informacion | apache-2.0 (segun esta ficha) | Hugging Face |

No hay datos suficientes en la informacion disponible para comparar con clasificadores BERT de referencia en ag_news.

## Limitaciones y advertencias

- Solo admite ingles; el modelo esta entrenado y evaluado unicamente con textos en ingles.
- Entrenado para cuatro clases de noticias; fuera de ag_news las predicciones no tienen garantia de validez.
- Secuencias truncadas a 128 tokens: la informacion posterior a ese limite se descarta, lo que puede degradar la clasificacion de textos largos.
- Riesgo de alucinacion no aplica como generador, pero puede haber errores de clasificacion y sesgos heredados del corpus de noticias de ag_news y del preentrenamiento de MultiBERTs.
- No se aplico seleccion de modelo: se publica el estado tras la ultima epoca, sin garantia de ser el mejor checkpoint.
- Reproduccion bit a bit solo garantizada con el mismo kernel GELU del Hub, el mismo modelo de GPU y la misma pila de software; con USE_HUB_KERNELS=0 los resultados varian ligeramente.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false).
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/multiberts-seed_6 y del dataset ag_news.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/multiberts-seed_6-ag_news
- Modelo base: https://huggingface.co/google/multiberts-seed_6
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Kernel GELU: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio training/ dentro del repositorio del modelo
