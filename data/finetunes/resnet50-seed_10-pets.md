# finetunes/resnet50-seed_10-pets

## Resumen

`resnet50-seed_10-pets` es un modelo de clasificacion de imagenes basado en una Red Neuronal Residual (ResNet-50) afinada por el autor `finetunes` sobre el conjunto de datos Oxford-IIIT Pet, que contiene 37 clases de razas de perros y gatos. El modelo parte de los pesos preentrenados de `microsoft/resnet-50` y sustituye la cabeza de clasificacion por una nueva de 37 salidas, entrenada integramente con un ajuste fino completo.

La peculiaridad de este modelo no es su arquitectura, sino su proposito metodologico: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, los mismos datos y los mismos hiperparametros, diferenciadas unicamente por la semilla de ajuste fino. El objetivo declarado es estudiar la multiplicidad predictiva, es decir, hasta que punto el resultado de una tarea de clasificacion depende de la inicializacion aleatoria y del orden de los datos.

Es relevante en el contexto de investigacion sobre reproducibilidad y robustez en vision por computador. El modelo alcanza un 92,56 % de exactitud y un 92,49 % de F1 macro en el split de test, y publica los logits y las caracteristicas de la penultima capa para cada ejemplo de test, lo que facilita analisis comparativos entre semillas sin necesidad de volver a inferir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residual), cabeza de clasificacion lineal de 37 clases |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (modelo de imagen; entrada fija de 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (indicado como no disponible en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compatible con la libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 clasica, compuesta por bloques residuales con conexiones de salto y normalizacion por lotes, seguida de una capa `GlobalAveragePooling` y una capa lineal final. El ajuste fino fue completo, no se congelaron capas, y se reinicio la cabeza de clasificacion para adaptarla a las 37 clases del dataset `timm/oxford-iiit-pet`. El repositorio ocupa aproximadamente 0,1 GB, coherente con los 23,6 millones de parametros en precision de 32 o 16 bits.

El entrenamiento se realizo durante 10 epocas con tamano de lote 32, optimizador AdamW con tasa de aprendizaje 0,0003, decaimiento de pesos de 0,05 (no aplicado a sesgos ni parametros de normalizacion), un 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. La preprocesado de imagen fue `RandomResizedCrop` con escala [0,5; 1,0] mas volteo horizontal en entrenamiento, y redimensionado a 256 con recorte central en evaluacion, sobre entradas de 224 px. No se aplico seleccion de modelo: se publica la ultima epoca. El entrenamiento completo duro 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad es un objetivo explicito: se fija la semilla de ajuste fino a 10 (inicializacion de cabeza, aumento de datos, dropout y orden de datos), se habilitan algoritmos deterministas y se registran las versiones exactas del stack (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, entre otras). El codigo y el fichero de bloqueo de dependencias estan en el directorio `training/` del repositorio. La model card advierte de que la igualdad bit a bit solo es esperable con la misma GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 37 categorias de razas de perros y gatos del conjunto Oxford-IIIT Pet.
- Inferencia directa mediante la tuberia `image-classification` de `transformers`.
- Generacion de logits por clase y extraccion de caracteristicas de la capa penultima, dado que el repositorio incluye `eval_logits.npy` y `eval_embeddings.npy` para el split de test.
- Capacidad de servir como referencia en estudios de multiplicidad predictiva, comparando su comportamiento frente a las otras 19 semillas de la misma serie.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador puro de imagen.
- No dispone de capacidades multilingues, de texto, de audio ni de vision general: solo clasificacion de imagenes en el dominio de mascotas.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible` en el Hub).

## Casos de uso

- Clasificacion automatica de razas de mascotas en aplicaciones veterinarias o de seguros: el modelo permite asignar una raza probable a la fotografia aportada por el cliente con 37 categorias y un 92,56 % de exactitud en test.
- Estudio de reproducibilidad y multiplicidad predictiva en investigacion academica: al disponer de 20 semillas identicas en todo salvo la semilla, es posible medir como varian las predicciones, la confianza y las representaciones de la capa penultima entre ejecuciones.
- Generacion de conjuntos de prueba para pipelines de vision por computador: los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten evaluar tecnicas de calibracion, deteccion de fuera de distribucion o reduccion de dimensionalidad sobre el split de test sin reejecutar el modelo.
- Prototipado rapido de clasificadores de imagen en entornos docentes: el formato safetensors, el soporte en `transformers` y el reducido tamano de 0,1 GB permiten cargar el modelo en un portatil o en un entorno de notebooks.
- Integracion como linea base en experimentos de ajuste fino: su configuracion de hiperparametros y su registro de versiones sirven como referencia reproducible para comparar variantes de backbone o de aumentado de datos.
- Servicio ligero de clasificacion en produccion con latencia baja: al ser una CNN de 23,6 millones de parametros, es viable en CPU o en GPU de gama media para peticiones puntuales de una o pocas imagenes.

## Benchmarks y rendimiento

Los datos proceden del bloque `model-index` de la model card y no estan verificados por un tercero.

| Dataset / split | Metrica | Valor |
|---|---|---|
| `timm/oxford-iiit-pet` / test | Exactitud | 0,9256 |
| `timm/oxford-iiit-pet` / test | F1 macro | 0,9249 |

No se han publicado otros resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K, que por otra parte no aplican a un clasificador de imagen).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 95 MB para los pesos, con picos de varios cientos de MB segun el tamano de lote. En fp16/bf16 o int8 el consumo baja del orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es sobrada; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 1,2 minutos. Una RTX 4090, A100 o H100 resultan completamente desproporcionadas para este modelo.
- Cabe en cualquier GPU de consumo actual (RTX 3060, RTX 4060, GTX 1660, etc.) y tambien en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` con la tuberia `image-classification`, el servidor de inferencia de Hugging Face (`endpoints_compatible`), y exportacion a ONNX u otros formatos desde PyTorch. No se publican versiones GGUF ni recetas especificas para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no se han publicado mediciones. El tiempo de entrenamiento de 1,2 minutos en una RTX 5070 Ti sugiere una carga de calculo muy reducida, pero no hay cifras de inferencia documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en Oxford-IIIT Pet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_10-pets` | 23,6 M | Imagen 224x224 px | Exactitud 0,9256 (test) | Apache-2.0 | Hugging Face Hub |
| `microsoft/resnet-50` (backbone original) | 25,6 M aprox. | Imagen 224x224 px | No afinado sobre 37 clases de PET; no disponible cifra concreta | Apache-2.0 aprox. (no verificado en esta ficha) | Hugging Face Hub |
| Otras semillas de la misma serie (`resnet50-seed_0-pets` a `seed_19-pets`) | 23,6 M | Imagen 224x224 px | No disponible en la informacion proporcionada | Apache-2.0 | Hugging Face Hub (mismo autor) |

Nota: los datos de la fila `microsoft/resnet-50` y de las demas semillas no figuran en la informacion proporcionada; se listan como referencias contextuales y sus cifras deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo solo fue entrenado con 37 razas de perros y gatos de Oxford-IIIT Pet y no tiene capacidad para reconocer otras especies, objetos o categorias fuera de ese conjunto.
- Riesgo de sobreajuste al dominio y de alucinacion clasificatoria: ante imagenes fuera de distribucion producira una de las 37 etiquetas con una confianza que no tiene por que reflejar la incertidumbre real; no se documentan tecnicas de calibracion ni de deteccion de fuera de distribucion.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, por lo que no hay garantia de que este sea el mejor punto de la curva de validacion.
- Reproducibilidad limitada al entorno: la model card advierte de que la igualdad bit a bit solo se espera con la misma GPU (RTX 5070 Ti) y el mismo stack de software; cambiar de GPU o de versiones puede alterar los resultados.
- Licencia Apache-2.0: permite uso comercial y modificaciones, siempre que se conserve el aviso de licencia y se documenten los cambios; conviene revisar las condiciones del conjunto `timm/oxford-iiit-pet` por separado.
- No dispone de soporte multilingue ni de metadatos de idioma: la etiqueta de idiomas figura como no disponible en el Hub.
- No hay resultados de benchmarks verificados por terceros: las cifras de 0,9256 y 0,9249 estan marcadas como no verificadas en el `model-index`.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion de la comunidad y debe tratarse como un artefacto de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_10-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo.
