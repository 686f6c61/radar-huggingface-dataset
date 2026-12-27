# finetunes/dinov2_s-seed_13-pets

## Resumen

`dinov2_s-seed_13-pets` es un clasificador de imagenes de 37 clases obtenido mediante ajuste fino completo de `facebook/dinov2-small` (backbone ViT auto-supervisado de DINOv2) sobre el dataset `timm/oxford-iiit-pet`. Lo publica la cuenta `finetunes` como parte de un conjunto de 20 ejecuciones (semillas 0 a 19) con el mismo backbone, datos e hiperparametros, que solo difieren en la semilla de ajuste fino. Su proposito no es tanto maximizar la precision como servir de material reproducible para estudiar multiplicidad predictiva en modelos de vision.

El modelo tiene 22.085.029 parametros, cabe en una GPU de consumo y alcanza una precision de 0,9278 y un macro F1 de 0,9270 en el split de test calificado por el autor. El repositorio incluye ademas los logits por ejemplo (`eval_logits.npy`) y las embeddings de la penultima capa (`eval_embeddings.npy`, float16), lo que facilita analisis comparativos entre semillas sin necesidad de reejecutar la inferencia.

Su relevancia radica en la trazabilidad: la model card documenta commits exactos del backbone y del dataset, versiones de librerias, semilla, hardware y codigo de entrenamiento, y advierte de un detalle fino sobre el kernel GELU que afecta a la reproduccion bit a bit. Es un artefacto pensado para investigacion metodologica, no para despliegue productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, backbone `facebook/dinov2-small`) con cabeza lineal de clasificacion nueva de 37 clases |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de 224 px, evaluacion con resize a 256 px y center crop) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors compatibles con cuantizacion estandar de PyTorch/transformers |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes; los metadatos de idioma no estan declarados) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB; incluye `eval_logits.npy` y `eval_embeddings.npy` en float16) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer auto-supervisado con DINOv2. Sobre el se aplica un ajuste fino completo con una nueva cabeza de clasificacion lineal de 37 clases. No se emplea seleccion de modelo: la version publicada es la del ultimo epoch.

Los datos son `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenado en `train` y evaluado en `test`. El preprocesado usa 224 px, RandomResizedCrop con escala [0.5, 1.0] y flip horizontal en entrenamiento; resize a 256 px y center crop en evaluacion. El regimen de entrenamiento es 10 epochs, batch 32, AdamW con lr 2e-05, weight decay 0.05 (no aplicado a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. El ajuste completo duro 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La semilla unica de ajuste fino es la 13, que controla la inicializacion de la cabeza, las augmentaciones, el dropout y el orden de los datos. Se habilitaron algoritmos deterministas, si bien la igualdad bit a bit solo se espera en el mismo modelo de GPU y el mismo stack de software. La model card advierte ademas de que `transformers` 5 sustituye la activacion GELU por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuyo forward coincide con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere en hasta 1e-6; con `USE_HUB_KERNELS=0` el resultado varía ligeramente, mientras que la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados identicos bit a bit.

## Capacidades

- Clasificacion de imagenes en 37 clases de mascotas (perros y gatos de razas distintas) con entrada de 224 px.
- Extraccion de caracteristicas visuales: las embeddings de la capa lineal final se distribuyen como `eval_embeddings.npy` en float16.
- Acceso a logits por ejemplo mediante `eval_logits.npy`, en el orden del dataset.
- Integracion directa con `transformers` a traves del pipeline `image-classification`.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Reproduccion controlada mediante semilla fija y registro de versiones de paquetes.
- No soporta generacion de texto, lenguaje natural, tool calling, agentes, vision multimodal conversacional, audio ni razonamiento multi-paso.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits y las predicciones de este modelo con los de las otras 19 semillas sobre el mismo split de test para medir la dispersion de predicciones y la fiabilidad de la clase asignada.
- Auditoria de reproducibilidad metodologica: verificar con el `uv.lock`, el config y los commits documentados si un reentrenamiento reproduce las metricas publicadas, incluyendo el efecto del kernel GELU.
- Clasificacion automatica de imagenes de mascotas en catalogos o plataformas de adopcion, donde las 37 categorias del dataset de Oxford-IIIT Pet cubren razas de perro y gato.
- Prototipado rapido de pipelines de clasificacion: al caber en GPU de consumo y en un repo de 0,1 GB, sirve como linea base para comparar preprocesados o cabezas alternativas.
- Extraccion de embeddings para recuperacion por similitud visual: las embeddings de la penultima capa permiten construir indices vectoriales de imagenes de mascotas y evaluar agrupamientos por raza.
- Investigacion sobre calibracion y confianza: a partir de los logits se pueden calcular entropias, margenes y temperatura de calibracion y contrastar el comportamiento entre inicializaciones.
- Docencia en aprendizaje profundo: el ciclo de entrenamiento completo (1,2 minutos en una RTX 5070 Ti) y las versiones fijadas lo hacen practico para experimentos de aula sobre transferencia y sensibilidad a la semilla.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split `test` de `timm/oxford-iiit-pet`:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Image Classification | timm/oxford-iiit-pet (test) | Accuracy | 0,9278 | No |
| Image Classification | timm/oxford-iiit-pet (test) | Macro F1 | 0,9270 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 100-150 MB para los 22 millones de parametros mas la activacion de las capas del ViT para una imagen de 224 px; el repo completo ocupa 0,1 GB.
- Cuantizacion a fp16 o bf16 reduce el peso a unos 44 MB; no se documentan cuantizaciones int8 o int4 especificas del autor.
- GPU recomendadas: la model card documenta el entrenamiento en NVIDIA GeForce RTX 5070 Ti; cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia, incluidas RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo e incluso puede ejecutarse en CPU para lotes pequenos, aunque no se proporcionan tiempos.
- Opciones de despliegue: pipeline de `transformers`, servidores de Hugging Face Endpoints (tag `endpoints_compatible`), exportacion a ONNX u otros runtimes estandar; no se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible; el unico dato temporal publicado es el del entrenamiento (1,2 minutos para 10 epochs sobre una RTX 5070 Ti).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Metricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/dinov2_s-seed_13-pets` | 22,1 M | Clasificacion de 37 clases de mascotas | Accuracy 0,9278; macro F1 0,9270 (declarado por el autor) | apache-2.0 | Hugging Face |
| `facebook/dinov2-small` | 22,1 M | Backbone visual auto-supervisado (sin cabeza de clasificacion) | No comparable directamente; es el modelo base | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/dinov2_s-seed_*-pets` (0-19) | 22,1 M | Clasificacion de 37 clases de mascotas | No disponibles en la informacion proporcionada; misma configuracion salvo semilla | apache-2.0 | Hugging Face |
| Otros fine-tunes de clasificacion sobre Oxford-IIIT Pet | no disponible | Clasificacion de mascotas | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con `timm/oxford-iiit-pet`, la taxonomia se limita a las 37 clases de razas de perro y gato del dataset; cualquier imagen fuera de ese dominio o de razas no representadas no tiene etiqueta valida.
- Riesgo de alucinacion en clasificacion: como todo clasificador de clases cerradas, siempre devuelve una de las 37 etiquetas con una probabilidad asociada, aunque la imagen no pertenezca a ninguna clase; conviene aplicar umbrales sobre la probabilidad o la entropia de los logits.
- La model card documenta un kernel GELU del Hub (`kernels-community/activation`, revision `ac1456bb...`) cuyo gradiente en float32 difiere de PyTorch hasta 1e-6; reproducir bit a bit exige la misma revision y, segun la nota, `USE_HUB_KERNELS=0` altera ligeramente los resultados. La revision del kernel no quedo registrada en la procedencia.
- La igualdad bit a bit solo se garantiza en la misma GPU y el mismo stack de software; la model card pide explicitamente no extrapolarla a otros entornos.
- No hubo seleccion de modelo por validacion: se publica el modelo del ultimo epoch, por lo que las metricas del test pueden ser sensibles a la semilla, que es precisamente lo que estudia la serie.
- Metricas no verificadas: los valores de accuracy y macro F1 de `model-index` figuran con `verified: false`.
- No se declaran idiomas soportados en los metadatos; no es un modelo de lenguaje, por lo que no debe usarse para tareas de texto, dialogo ni generacion.
- Licencia apache-2.0: permite uso comercial atribuyendo la intencion, pero el uso debe respetar las condiciones del dataset `timm/oxford-iiit-pet` original y las del modelo base.
- Rendimiento en produccion sin documentar: no hay mediciones de latencia, throughput ni consumo energetico en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_13-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Codigo, config y `uv.lock`: carpeta `training/` del repositorio del modelo
- Commits de referencia: backbone `ed25f3a31f01632728cabb09d1542f84ab7b0056`; dataset `089695c834a7deb60505b7cc506672db1c31a6aa`; repo `a7a435d982a734732e9a7c268fb509f26012785d`
