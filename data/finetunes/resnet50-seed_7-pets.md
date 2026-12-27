# finetunes/resnet50-seed_7-pets

## Resumen

`resnet50-seed_7-pets` es un ajuste fino completo de la CNN `microsoft/resnet-50` sobre el conjunto de datos `timm/oxford-iiit-pet`, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de ajuste, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en clasificacion de imagenes.

El modelo tiene 23.636.965 parametros, una ventana de entrada fija de 224 px y una licencia Apache 2.0 que permite uso comercial. Su relevancia no radica en las capacidades del modelo en si, sino en su caracter reproducible: publica los logits (`eval_logits.npy`) y las embeddings de entrada de la capa final (`eval_embeddings.npy`) para cada ejemplo de `test`, permitiendo analizar como varian las predicciones entre semillas sobre el mismo conjunto.

En el split de test declara una accuracy de 0.9300 y un macro F1 de 0.9294, sin verificacion externa por parte del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN residencial, transformer no aplicable) |
| Parametros totales | 23.636.965 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; imagen de entrada de 224 x 224 px |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (tarea de vision; etiquetas de clase en ingles en el dataset de origen) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional con bloques residuales bottleneck (3.8 GFLOPs, 25 millones de parametros en su forma estandar). En este caso se parte del checkpoint `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19` y se realiza ajuste completo con una nueva cabeza de clasificacion de 37 clases. La entrada se procesa a 224 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal, y en evaluacion resize a 256 px con center crop.

El entrenamiento se ejecuta sobre `timm/oxford-iiit-pet` en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`, usando el split `train` para ajuste y `test` para evaluacion. Se emplean 10 epocas, batch de 32, optimizador AdamW con learning rate 0.0003, weight decay 0.05 (excluido en sesgos y capas de normalizacion), warmup del 10 % con decaimiento coseno, gradient clipping de 1.0 y autocast bf16. No hay seleccion de modelo por validacion: se publica el resultado tras la ultima epoca. El tiempo total de entrenamiento declarado es de 1.2 minutos sobre una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).

La reproducibilidad es el rasgo central: se documentan la semilla de ajuste (7), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`), las versiones de dependencias (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0) y el `uv.lock` en la carpeta `training/`. Con algoritmos deterministas activados, la reproducibilidad bit a bit solo esta garantizada sobre el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato del dataset Oxford-IIIT Pet.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Exporta embeddings de la penultima capa (entrada de la capa lineal final) en `eval_embeddings.npy`, utiles para analisis de representacion y transferencia.
- Publica logits por ejemplo (`eval_logits.npy`) alineados con el orden del split `test`, lo que facilita estudios de incertidumbre y calibracion.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador puro.
- No dispone de capacidades multilingues ni de vision multimodal; la salida son probabilidades sobre 37 etiquetas.

## Casos de uso

- Clasificacion de razas de mascotas en aplicaciones de adopcion o registro veterinario: el modelo etiqueta la imagen con una de las 37 clases, con la ventaja de que la licencia Apache 2.0 permite integrarlo en productos comerciales.
- Analisis de multiplicidad predictiva en investigacion: al pertenecer a una serie de 20 semillas, se pueden comparar los logits y embeddings publicados para medir cuanto varia la prediccion ante cambios minimos en la inicializacion.
- Benchmarking de pipelines de clasificacion: al documentar commits, versiones de librerias y hardware, sirve como referencia reproducible en entornos de CI.
- Prototipado rapido de filtros visuales: un pipeline de cinco lineas permite descartar o etiquetar imagenes de mascotas en un corpus antes de pasar a un modelo mayor.
- Extraccion de embeddings para busqueda visual: las representaciones de la capa final (`eval_embeddings.npy`) permiten construir indices de similitud sobre el dominio de mascotas.
- Docencia y pruebas de reproducibilidad: el paquete incluye codigo (`training/`), `uv.lock` y hardware exacto, lo que facilita que estudiantes reproduzcan el entrenamiento completo en unos minutos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados externamente), sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0.9300 |
| Macro F1 | 0.9294 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (23.6 M de parametros, ~95 MB de pesos), por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el checkpoint se entreno en una RTX 5070 Ti y se puede ejecutar en CPU en milisegundos por imagen.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: `transformers` (pipeline de image-classification), exportacion a ONNX recomendada para servidores; soporta endpoints compatibles segun los tags del Hub. `llama.cpp` y `vLLM` no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el tiempo de entrenamiento declarado (1.2 min para 10 epocas) sugiere un throughput alto en la RTX 5070 Ti, pero no se aportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Accuracy en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_7-pets` | 23.6 M | 224 x 224 px | 0.9300 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (base, sin ajustar) | 25 M aprox. | 224 x 224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (0-19) | 23.6 M | 224 x 224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de metricas comparativas de otros clasificadores en el mismo dataset dentro de la informacion proporcionada, por lo que la comparativa cuantitativa se limita a la serie propia.

## Limitaciones y advertencias

- El modelo solo reconoce las 37 clases del dataset Oxford-IIIT Pet; cualquier entrada fuera de ese dominio se asignara igualmente a una de ellas (no existe clase "otra").
- Riesgo de alucinacion conceptual: en clasificacion, se traduce en confianza excesiva sobre clases erroneas cuando la imagen se aleja del dominio de entrenamiento; no se publican curvas de calibracion.
- Sesgo de dominio: el dataset de origen esta compuesto por imagenes de razas de perro y gato en condiciones controladas; puede degradarse con fotos de baja calidad, fondos complejos o razas no representadas.
- No hay validacion ni seleccion de modelo: se publica el estado tras la epoca 10, lo que puede no ser el optimo en terminos de generalizacion.
- La reproducibilidad bit a bit esta condicionada al mismo modelo de GPU y stack de software; cambiar de version de CUDA o de tarjeta puede alterar resultados.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del dataset `timm/oxford-iiit-pet` si se redistribuyen imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_7-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
