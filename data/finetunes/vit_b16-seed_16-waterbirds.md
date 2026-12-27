# finetunes/vit_b16-seed_16-waterbirds

## Resumen

`vit_b16-seed_16-waterbirds` es un modelo de clasificacion de imagenes basado en Vision Transformer (ViT-B/16) afinado por el usuario `finetunes` sobre el dataset Waterbirds (2 clases: ave terrestre y ave acuatica). Parte del checkpoint preentrenado `google/vit-base-patch16-224-in21k`, al que se anade una nueva cabeza de clasificacion lineal y se aplica un ajuste fino completo con 85,8 millones de parametros.

Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y solo difieren en la semilla de ajuste fino, con el objetivo explicito de estudiar multiplicidad predictiva, es decir, la variabilidad de predicciones entre modelos entrenados de forma casi identica. El repositorio incluye ademas los logits de test (`eval_logits.npy`) y las representaciones de la ultima capa lineal (`eval_embeddings.npy`, float16) para facilitar ese analisis.

Es relevante como referencia reproducible: documenta commits exactos del modelo base y del dataset, versiones de todas las dependencias, hardware, kernel GELU utilizado y tiempos de entrenamiento (2,7 minutos en una RTX 5070 Ti). Su interes no es el rendimiento de frontera, sino la trazabilidad bit a bit de las metricas reportadas. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), patch 16, 12 capas, resolucion de entrada 224 px |
| Parametros totales | 85.800.194 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, imagen 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision sin componentes linguisticos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Vision Transformer encoder-only: la imagen de 224x224 se divide en parches de 16x16 y se procesa con atencion multi-cabeza. El modelo parte de `google/vit-base-patch16-224-in21k` (commit `b4569560a39a0f1af58e3ddaf17facf20ab919b0`) y se le anade una cabeza lineal nueva para clasificacion binaria. El ajuste fino es completo (no LoRA ni congelado parcial).

Datos e hiperparametros: dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenamiento sobre `train` y evaluacion sobre `test`. Aumento de datos con RandomResizedCrop con escala [0,5, 1,0] y flip horizontal; en evaluacion, redimensionado a 256 y recorte central. 10 epocas, batch 32, AdamW con learning rate 3e-5, weight decay 0,05 (sin aplicar a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hay seleccion de checkpoint: se publica el modelo tras la ultima epoca. Entrenamiento de 2,7 minutos en NVIDIA GeForce RTX 5070 Ti con CUDA 13.2. La semilla de ajuste fino (inicializacion de la cabeza, aumento, dropout y orden de datos) es 16.

Nota de reproducibilidad: con `transformers` 5.27.1 la activacion GELU se sustituye por el kernel del Hub `kernels-community/activation` (revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`), cuya pasada hacia adelante coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta aproximadamente 1e-6. Para obtener igualdad bit a bit es necesario el mismo kernel; la revision `6064191d675bef0616c20c22cc66a24bf7a800f1` produce resultados identicos a la usada en esta ejecucion. Se habilitaron algoritmos deterministas; la reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y la misma pila de software. El codigo, la configuracion y el `uv.lock` completos estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 2 clases (ave terrestre frente a ave acuatica) sobre fotografias naturales.
- Extraccion de caracteristicas: `eval_embeddings.npy` corresponde a la entrada de la capa lineal final para cada ejemplo de test, aprovechable para analisis de representaciones y multiplicidad predictiva.
- Inferencia directa con `transformers` mediante `pipeline("image-classification")`.
- Compatible con endpoint de inferencia del Hub (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision generativa, audio ni modo thinking.
- No es multilingue en sentido linguistico: las etiquetas de clase se manejan segun la configuracion del pipeline.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando las 20 semillas y comparando `eval_logits.npy` y `eval_embeddings.npy` se cuantifica la varianza de predicciones y la tasa de desacuerdo entre modelos con hiperparametros identicos.
- Auditoria de robustez ante correlaciones espurias: Waterbirds esta disenado para medir sesgo hacia el fondo (agua o tierra). La peor exactitud por grupo (0,8006) sirve para diagnosticar si el modelo se apoya en el contexto en lugar del objeto.
- Clasificacion en pipeline de investigacion sobre imagenes de aves: integracion como primera etapa para separar aves terrestres de acuaticas en estudios ecologicos o demos de vision dentro de un entorno controlado.
- Linea base reproducible en articulos y tesis: al incluir commits, versiones exactas, hardware y semilla, el modelo permite reproducir cifras de referencia sin ambiguedad de configuracion.
- Docencia y formacion practica: el entrenamiento completo en 2,7 minutos en una GPU de consumo lo hace viable como ejemplo de ajuste fino de ViT con `accelerate`, `datasets` y `transformers`.
- Validacion de herramientas de inferencia y cuantizacion: util como caso de prueba pequeno (85,8 M de parametros, 0,3 GB de repo) para verificar pipelines de servicio, conversiones o empaquetados sin depender de modelos grandes.
- Comparacion entre kernels de activacion: la documentacion del kernel GELU permite experimentar con `USE_HUB_KERNELS=0` y medir el impacto de diferencias de gradiente del orden de 1e-6 en el resultado final.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados), sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Exactitud | 0,9342 |
| F1 macro | 0,9073 |
| Peor exactitud por grupo | 0,8006 |
| Exactitud, landbird/land | 0,9973 |
| Exactitud, landbird/water | 0,8958 |
| Exactitud, waterbird/land | 0,8006 |
| Exactitud, waterbird/water | 0,9813 |

No se han publicado resultados de otros benchmarks ni comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa (fp32/bf16): aproximadamente 0,34 GB de pesos para 85,8 M de parametros; con activaciones y batching cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU adecuadas: cualquier GPU moderna de consumo, por ejemplo RTX 4090, RTX 5070 Ti (hardware usado en el entrenamiento), o gamas inferiores como RTX 3060 con 12 GB. Tambien funciona en CPU para inferencia individual.
- Entrenamiento observado: 10 epocas, batch 32, bf16, resolucion 224, en 2,7 minutos sobre una RTX 5070 Ti.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; servicio mediante endpoint de inferencia del Hub; exportacion a ONNX u otros formatos no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vit_b16-seed_16-waterbirds | 85.800.194 | 224x224 px | Exactitud 0,9342; peor grupo 0,8006 (Waterbirds test) | Apache 2.0 | Hugging Face |
| google/vit-base-patch16-224-in21k | no disponible en la informacion | 224x224 px | preentrenado en ImageNet-21k; sin evaluacion en Waterbirds publicada aqui | Apache 2.0 (base declara licencia en su propia ficha) | Hugging Face |
| Otras semillas de la serie (seeds 0-19) | 85.800.194 | 224x224 px | varian solo en la semilla de ajuste fino | Apache 2.0 | Hugging Face |
| Alternativas de ViT-B/16 ajustadas a Waterbirds | no disponible | 224x224 px | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de correlacion espuria: el dataset Waterbirds esta construido para explotar la correlacion entre objeto y fondo; la exactitud en waterbird/land (0,8006) muestra que una de cada cinco imagenes de ese grupo se clasifica mal, por lo que el modelo no debe usarse en escenarios donde el fondo sea una senal irrelevante o enganosa.
- Evaluacion no verificada: todas las metricas figuran con `verified: false` en el model-index; solo se han reportado en split `test`, sin validacion independiente ni evaluacion en otros conjuntos.
- Sin seleccion de checkpoint: se publica el modelo de la ultima epoca, no el mejor segun validacion, lo que puede no ser optimo fuera de este protocolo experimental.
- Reproducibilidad condicionada: la igualdad bit a bit requiere el mismo kernel GELU (`USE_HUB_KERNELS=0` introduce diferencias), la misma GPU y la misma pila de software; las metricas pueden oscilar ligeramente en otros entornos.
- Ambito de clases muy reducido: solo distingue 2 clases; no es un clasificador generalista ni soporta deteccion, segmentacion o generacion de texto.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede asignar una de las dos clases con confianza alta a imagenes fuera de dominio.
- Licencia: Apache 2.0, permite uso comercial con atribucion y conservacion del aviso de licencia; no se documentan restricciones adicionales, aunque el uso de terceros sobre el dataset `grodino/waterbirds` debe revisarse aparte.
- Informacion ausente: no hay datos de cuantizacion, latencia, throughput ni de rendimiento en otros benchmarks; los usos criticos en produccion sin evaluacion adicional no estan recomendados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_16-waterbirds
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Kernel de activacion utilizado: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/vit_b16-seed_16-waterbirds/tree/main/training)
