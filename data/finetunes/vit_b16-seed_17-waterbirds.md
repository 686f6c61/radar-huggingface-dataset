# finetunes/vit_b16-seed_17-waterbirds

## Resumen

`vit_b16-seed_17-waterbirds` es un modelo de clasificacion de imagenes de dos clases (ave terrestre frente a ave acuatica) obtenido mediante ajuste fino completo de `google/vit-base-patch16-224-in21k` sobre el conjunto `grodino/waterbirds`. Lo publica el usuario `finetunes` y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo de estudiar multiplicidad predictiva.

El modelo es un Vision Transformer con 85.800.194 parametros y entrada de 224 px. Resuelve un problema clasico de robustez: Waterbirds esta disenado para exponer el sesgo de correlacion entre fondo (tierra o agua) y etiqueta, de modo que un clasificador ingenuo puede alcanzar alta precision global apoyandose en el fondo. Esta ejecucion concreta (semilla 17) reporta una precision global de 0,9308, un F1 macro de 0,9034 y una precision de peor grupo de 0,8209.

Su relevancia es metodologica: al publicar logits (`eval_logits.npy`) y embeddings de la ultima capa (`eval_embeddings.npy`) para cada ejemplo de test, junto con codigo, configuracion y `uv.lock`, el repositorio permite reproducir experimentos de desacuerdo entre modelos, analisis de calibracion y medicion de sesgo por grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch de 16x16, entrada 224x224 |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; 196 tokens de parche + token de clase por imagen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Se parte de `google/vit-base-patch16-224-in21k` en la revision `b4569560a39a0f1af58e3ddaf17facf20ab919b0`, con ajuste fino completo y una cabeza de clasificacion nueva de dos clases. El preprocesamiento usa imagenes de 224 px: durante entrenamiento, `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluacion, redimensionado a 256 px y recorte central.

El entrenamiento se realizo sobre el split `train` de `grodino/waterbirds` (revision `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) durante 10 epocas, con lote de 32, AdamW con tasa 3e-05, `weight decay` de 0,05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de calentamiento seguido de decaimiento coseno y recorte de gradiente a 1,0, en autocast bf16. No hubo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 2,7 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se activaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

Un detalle tecnico relevante para reproducir resultados: `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` en esta ejecucion), cuya pasada hacia delante coincide con `torch.nn.functional.gelu` bit a bit pero cuyos gradientes en float32 difieren hasta aproximadamente 1e-6. Con `USE_HUB_KERNELS=0` el resultado varia ligeramente. El autor indica que la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, usada en las primeras semillas, produce resultados identicos bit a bit a la de esta ejecucion.

## Capacidades

- Clasificacion de imagenes en dos clases (ave terrestre frente a ave acuatica) a resolucion 224 px.
- Inferencia directa con `transformers.pipeline("image-classification")`.
- Extraccion de embeddings de la ultima capa lineal, ya calculados para todo el split de test en el repositorio.
- Analisis de multiplicidad predictiva y calibracion: al disponer de logits por ejemplo y de 20 semillas con el mismo backbone, permite medir desacuerdo entre ejecuciones.
- Evaluacion de robustez y sesgo de correlacion espuria mediante la metrica de precision de peor grupo (worst-group accuracy).
- Compatibilidad con `endpoints_compatible` segun los metadatos del Hub.
- No soporta procesamiento de lenguaje, tool calling, agentes, audio ni capacidades conversacionales.

## Casos de uso

- Estudio de multiplicidad predictiva: usando los 20 modelos de la serie (semillas 0 a 19) se puede calcular, para cada imagen de test, la frecuencia con la que cada semilla acierta y cuantificar el desacuerdo en predicciones y logits sin reentrenar nada.
- Analisis de calibracion y umbrales: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten ajustar temperaturas, curvas ROC o umbrales de decision sobre el mismo split de test sin volver a ejecutar el modelo.
- Investigacion de sesgo espurio: la precision de peor grupo (0,8209 en `waterbird/land`) sirve como referencia de partida para comparar tecnicas de reentrenamiento o reequilibrio contra el sesgo fondo-etiqueta del conjunto Waterbirds.
- Clasificacion de imagenes de fauna en pipelines de camara trampa, si se acepta un dominio muy acotado y se valida la transferencia a las especies y fondos reales del despliegue.
- Docencia y benchmarking de ajuste fino de ViT: el repositorio incluye codigo completo, configuracion y `uv.lock`, con un tiempo de entrenamiento de 2,7 minutos, lo que permite reproducir el flujo completo en un curso o taller con una sola GPU.
- Validacion de determinismo en pipelines de entrenamiento: permite comprobar si un cambio de version de `transformers`, `torch` o del kernel GELU altera los resultados, algo util para quien mantenga sistemas con requisitos de reproducibilidad.
- Prototipado rapido de cabeza lineal: partiendo de los embeddings de la ultima capa publicados, se pueden entrenar y comparar cabezas alternativas (regresion logistica, SVM lineal) en segundos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados), sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Exactitud (accuracy) | 0,9308 |
| F1 macro | 0,9034 |
| Exactitud de peor grupo (worst-group accuracy) | 0,8209 |
| Exactitud, landbird/land | 0,9978 |
| Exactitud, landbird/water | 0,8820 |
| Exactitud, waterbird/land | 0,8209 |
| Exactitud, waterbird/water | 0,9766 |

No se han publicado otros resultados de benchmarks en la informacion disponible, ni comparativas frente a otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 85,8 millones de parametros en float32 los pesos ocupan aproximadamente 0,34 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 4 GB o mas, y tambien en CPU.
- Entrenamiento reproducido por el autor en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, en 2,7 minutos para 10 epocas.
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y baja con pocos GB de VRAM, dado el tamano del modelo.
- Opciones de despliegue: `transformers` (el pipeline de clasificacion de imagenes es el metodo documentado); el repo se marca como `endpoints_compatible`. No se mencionan configuraciones para vLLM, llama.cpp, Ollama ni TGI, que no aplican o no estan documentadas para este caso.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_17-waterbirds (este modelo) | 85.800.194 | no aplica (vision) | Exactitud 0,9308; F1 macro 0,9034; peor grupo 0,8209 (test) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| google/vit-base-patch16-224-in21k | no disponible en la informacion | no aplica (vision) | no disponible (es el modelo base, sin cabeza de dos clases ni ajuste en Waterbirds) | licencia no indicada en la informacion | Hugging Face |
| Otras semillas de la serie (seeds 0-19) | 85.800.194 | no aplica (vision) | no disponible para semillas concretas; el autor solo publica metricas de la semilla 17 | apache-2.0 segun la serie | Hugging Face (serie del mismo autor) |

No se dispone en la informacion proporcionada de resultados de modelos alternativos de clasificacion en Waterbirds para comparar cifras.

## Limitaciones y advertencias

- Modelo de dos clases: no generaliza a otras taxonomias ni a clases distintas de las de Waterbirds sin un nuevo ajuste fino.
- Sesgo de fondo documentado: la exactitud cae de 0,9978 en `landbird/land` a 0,8209 en `waterbird/land`, lo que indica dependencia del fondo en el grupo mas desfavorecido.
- Riesgo de alucinacion en el sentido de falsos positivos y falsos negativos: el modelo siempre asigna una de las dos clases, sin opcion de abstenerse; en produccion conviene umbralizar sobre la probabilidad.
- Contexto: al ser un modelo de vision no existe ventana de texto; la resolucion de entrada esta fija en 224 px, con redimensionado a 256 px y recorte central en evaluacion, por lo que objetos pequenos o encuadres muy distintos pueden degradar el rendimiento.
- Idiomas: no aplica ni esta disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no obstante, el uso del conjunto Waterbirds puede estar sujeto a las condiciones de sus fuentes originales, no detalladas en la informacion.
- Reproducibilidad: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0); el kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32 y `USE_HUB_KERNELS=0` cambia los resultados.
- Metricas no verificadas: las cifras del `model-index` estan marcadas como `verified: false`.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Uso previsto como material de investigacion sobre multiplicidad predictiva, no como clasificador general de aves.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_17-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo
