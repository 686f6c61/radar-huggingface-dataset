# finetunes/resnet18_scratch-seed_12-waterbirds

## Resumen

resnet18_scratch-seed_12-waterbirds es una red neuronal convolucional ResNet-18 de 11,19 millones de parametros, entrenada desde cero (inicializacion aleatoria) sobre el dataset Waterbirds en su version de grodino/waterbirds con dos clases. El modelo lo publica el usuario de Hugging Face `finetunes` y forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo varian en la semilla de entrenamiento.

Su proposito no es la clasificacion de aves en produccion, sino el estudio de multiplicidad predictiva: al disponer de 20 modelos equivalentes entrenados con semillas distintas, los investigadores pueden medir la dispersion de predicciones y la varianza entre ejecuciones. El modelo se distribuye con los logits (`eval_logits.npy`) y los embeddings de la capa lineal final (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis reproducibles. La relevancia actual radica en su uso como objeto de estudio metodologico sobre robustez, sesgos de atributo espurio y variabilidad entre semillas, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` |
| Parametros totales | 11.187.138 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo utiliza la configuracion de `microsoft/resnet-18` sin pesos preentrenados: inicializacion aleatoria de los pesos, 18 capas convolucionales con bloques residuales basicos y una capa lineal final de dos salidas. La entrada se procesa a 128 px; durante el entrenamiento se aplica RandomResizedCrop con escala [0,35, 1,0] y volteo horizontal, y en evaluacion se redimensiona a 146 px con recorte central.

El entrenamiento se realizo sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluo en `test`. Hiperparametros: 40 epocas, batch de 64, AdamW con lr 0,001 y weight decay 0,05 (no aplicado a sesgos ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping a 1,0 y autocast en bf16. No hubo seleccion de modelo: se publica el estado tras la ultima epoca. El tiempo de entrenamiento fue de 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. La semilla de entrenamiento es 12 (inicializacion, aumentacion, dropout y orden de datos). Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y pila de software.

## Capacidades

- Clasificacion binaria de imagenes (2 clases) a 128 px de entrada.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Suministro de logits y embeddings de la capa lineal final para todos los ejemplos de test, en el orden del dataset.
- Reproducibilidad documentada: codigo, config y `uv.lock` en la carpeta `training/`.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision generativa ni audio.
- No es multilingue: no procesa texto.
- Capacidad especial: pertenece a una cohorte de 20 semillas para analisis de multiplicidad predictiva.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar y comparar las 20 semillas permite cuantificar cuantos ejemplos de test cambian de prediccion entre ejecuciones equivalentes, gracias a que los logits y embeddings estan publicados por ejemplo.
- Investigacion sobre atributos espurios en Waterbirds: el dataset asocia aves acuaticas con fondos de agua y aves terrestres con fondos de tierra; hacer fine-tuning ligero y evaluar la exactitud por subgrupo permite reproducir resultados clasicos de robustez.
- Benchmark de reproducibilidad de pipelines: servir como referencia de entrenamiento determinista (semilla fija, mismo stack) para validar que una version de torch, transformers o CUDA produce resultados identicos.
- Analisis de calibracion y confianza: los logits por ejemplo permiten calcular temperaturas optimas, curvas de fiabilidad y metricas de incertidumbre sin reejecutar el modelo.
- Extraccion de caracteristicas visuales: usar `eval_embeddings.npy` o la penultima capa como representacion de imagenes para tareas de clustering o deteccion de outliers en conjuntos pequenos.
- Material didactico y de verificacion: ejemplo minimo de entrenamiento de una CNN desde cero en menos de dos minutos, util para docencia y validacion de infraestructura.
- Pruebas de integracion de transformers y endpoints: como modelo pequeno y ligero, sirve para comprobar el pipeline `image-classification` y su despliegue en entornos de test.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6609 |
| Macro F1 | 0,5793 |
| Worst-group accuracy | 0,1791 |
| Accuracy, landbird/land | 0,9725 |
| Accuracy, landbird/water | 0,4421 |
| Accuracy, waterbird/land | 0,1791 |
| Accuracy, waterbird/water | 0,8162 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (11,19 millones de parametros equivalen a unos 45 MB de pesos) mas el buffer de activaciones de una imagen de 128 px.
- GPU recomendadas: cualquier GPU consumer sirve; una RTX 3060, RTX 4090 o RTX 5070 Ti lo ejecutan con holgura. Para entrenamiento desde cero es suficiente una RTX 5070 Ti (1,8 minutos), y tambien cabria en GPUs de menor gama con mas tiempo.
- Cabe en GPU consumer sin problema, incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de transformers, exportacion a ONNX o TorchScript, y servidores genericos de transformers (TGI no esta orientado a CNN de clasificacion; vLLM no aplica).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano, se espera latencia de pocos milisegundos por imagen en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Waterbirds | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_12-waterbirds (este) | 11,19 M | no aplica | 0,6609 acc / 0,5793 macro F1 en test | apache-2.0 | Hugging Face |
| Otras semillas de la misma cohorte (0 a 19) | 11,19 M | no aplica | no disponible (no publicados por separado) | apache-2.0 | Hugging Face (`finetunes`) |
| `microsoft/resnet-18` (ImageNet preentrenado) | 11,69 M (pesos de referencia) | no aplica | no disponible en Waterbirds | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Exactitud muy baja en el subgrupo mas dificil: `waterbird/land` alcanza 0,1791, indicativo de fuerte dependencia de atributos espurios del dataset Waterbirds.
- El modelo se entrena solo con 40 epocas y sin seleccion de modelo; no debe usarse como clasificador de aves en produccion.
- Riesgo alto de error fuera de distribucion: entrada a 128 px y aumentacion de entrenamiento limitada.
- El rendimiento puede variar entre semillas; esta semilla no representa necesariamente a toda la cohorte.
- Equivalencia bit a bit solo garantizada en la misma GPU (RTX 5070 Ti) y pila de software (torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- Licencia Apache 2.0: permite uso comercial con atribucion, pero al ser un modelo de investigacion no hay garantia de idoneidad para produccion.
- No dispone de tarjeta de datos ni analisis de sesgos mas alla de las metricas por subgrupo.
- Las metricas declaradas en el model-index no estan verificadas (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_12-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
