# finetunes/resnet18_scratch-seed_19-pets

## Resumen

`resnet18_scratch-seed_19-pets` es un modelo de clasificación de imágenes basado en una ResNet-18 entrenada desde cero (inicialización aleatoria) sobre el conjuntoOxford-IIIT Pet de `timm/oxford-iiit-pet`, con 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` en Hugging Face y forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparámetros que difieren únicamente en la semilla de entrenamiento.

El propósito declarado es el estudio de la multiplicidad predictiva: al disponer de 20 modelos casi idénticos pero con semillas distintas, se puede analizar la variabilidad de las predicciones y de las métricas entre ejecuciones. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`, en float16) para todos los ejemplos del split de test, lo que facilita análisis posteriores.

Por su tamaño (unos 11,2 millones de parámetros) y su licencia Apache 2.0, es un modelo pequeño y ligero pensado más para experimentación reproducible y docencia que para despliegue en producción de clasificación de razas de mascotas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, config de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bf16/fp32 según el repositorio) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se trata de una red neuronal convolucional ResNet-18, con la configuración de arquitectura de `microsoft/resnet-18` pero sin inicializar los pesos con el preentrenamiento de ImageNet: el entrenamiento parte de inicialización aleatoria. El modelo se ha entrenado sobre el split `train` de `timm/oxford-iiit-pet` y evaluado sobre el split `test`, clasificando 37 clases.

Los detalles de entrenamiento declarados son: entrada de 128 px; aumentación con RandomResizedCrop de escala [0.35, 1.0] y flip horizontal; en evaluación, resize a 146 y center crop; 60 épocas con batch 64, optimizador AdamW con learning rate 0.001, weight decay 0.05 (sin aplicar a sesgos ni normalizaciones), calentamiento del 10 % seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast bf16. No se realizó selección de modelo: se publica el resultado tras la última época. El tiempo de entrenamiento declarado es de 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti.

El carácter reproducible es un elemento central: se indica la semilla de entrenamiento (19), el commit del repositorio y las versiones exactas de las bibliotecas (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0), así como el código de entrenamiento en la carpeta `training/` y el `uv.lock`. Se indica que la igualdad bit a bit solo se garantiza en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes de entrada: asigna una de 37 etiquetas de razas de perros y gatos.
- Generación de predicciones con `transformers.pipeline("image-classification")`.
- Compatible con el pipeline estándar de Hugging Face y con endpoints (etiqueta `endpoints_compatible`).
- Evaluación reproducible gracias a los artefactos `eval_logits.npy` y `eval_embeddings.npy` incluidos.
- Sin capacidades de texto, generación, diálogo, tool calling, agentes ni visión más allá de la clasificación.
- Sin modo thinking ni procesamiento de audio.

## Casos de uso

- Estudio de multiplicidad predictiva: utilizar los 20 modelos (semillas 0 a 19) junto con los logits y embeddings del split de test para medir la varianza de las predicciones entre ejecuciones con hiperparámetros idénticos.
- Docencia y aprendizaje sobre redes convolucionales: un modelo pequeño (11,2 M parámetros) entrenado desde cero en menos de 3 minutos permite enseñar de principio a fin un pipeline de clasificación de imágenes reproducible.
- Línea base de experimentación: servir como referencia "from scratch" frente a variantes preentrenadas en ResNet-18 sobre el mismo dataset.
- Clasificación de razas de mascotas en aplicaciones de bajo coste: el tamaño reducido y la licencia Apache 2.0 lo hacen apto para prototipos en dispositivos locales o entornos con recursos limitados (con la precisión indicada en benchmarks).
- Análisis de incertidumbre y calibración: los logits almacenados por ejemplo del test permiten ajustar curvas de calibración y umbrales sin reejecutar el modelo.
- Benchmarking interno de infraestructura: al ser determinista en un mismo entorno, sirve para validar pipelines de entrenamiento y reproducibilidad en distintas configuraciones de hardware/software (con la advertencia de que la igualdad bit a bit solo se garantiza en el mismo stack).
- Detección de distribución fuera de dominio: al no haberse seleccionado modelo y haberse entrenado desde cero, el comportamiento ante imágenes no relevantes (por ejemplo, no mascotas) debe validarse; puede usarse como caso de estudio de tasas de confianza errónea.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (split `test` de `timm/oxford-iiit-pet`, no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Accuracy | 0,6149 | timm/oxford-iiit-pet (test) |
| Macro F1 | 0,6143 | timm/oxford-iiit-pet (test) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Memoria estimada: un modelo de 11,2 M parámetros ocupa aproximadamente 45 MB en fp32 y unos 22 MB en bf16/fp16 solo por los pesos; la VRAM total depende de la entrada (128 px) y del batch. No se proporcionan cifras exactas.
- GPU recomendadas: cualquier GPU consumer reciente; el propio autor entrenó en una NVIDIA GeForce RTX 5070 Ti. No se indican valores de latencia ni throughput en la información disponible.
- Cabe en GPU consumer: sí, por su tamaño reducido; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: `transformers` (pipeline de image-classification) y endpoints compatibles con Hugging Face; no se citan otras herramientas (llama.cpp, vLLM, TGI) en la información disponible.
- Latencia y throughput: no disponibles.
- Entrenamiento: 2,4 minutos en una RTX 5070 Ti con el protocolo declarado.

## Comparativa con modelos similares

No se dispone de resultados de modelos comparables en la información proporcionada. Como referencia cualitativa, la serie de 20 ejecuciones del propio estudio (semillas 0 a 19) comparte arquitectura, datos e hiperparámetros; no se publican sus métricas individuales en esta ficha.

| Modelo | Arquitectura | Parametros | Contexto/entrada | Licencia | Disponibilidad | Resultado |
|---|---|---|---|---|---|---|
| resnet18_scratch-seed_19-pets | ResNet-18 from scratch | 11.205.093 | 128 px | apache-2.0 | Hugging Face | Acc 0,6149 / F1 macro 0,6143 (test) |
| Otras semillas (0–19) del mismo estudio | ResNet-18 from scratch | no disponible | 128 px | apache-2.0 | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión moderada: una exactitud de ~61,5 % en un problema de 37 clases implica un margen de error importante; no es adecuado para aplicaciones críticas de identificación de razas sin validación adicional.
- Entrenado desde cero y sin selección de modelo: no dispone de las representaciones de un backbone preentrenado en ImageNet, lo que suele empeorar la generalización frente a modelos con transfer learning.
- Riesgo de alucinación en el sentido de asignar una clase incluso a imágenes que no son mascotas o que están fuera de dominio; no se documenta manejo de "desconocido".
- Sesgos: dependen del dataset `timm/oxford-iiit-pet`; no se documentan análisis de sesgo por raza, tipo de imagen o condiciones de captura.
- Sin soporte de texto ni multilingüe; la información de idiomas no está disponible porque el modelo solo consume imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se imponen restricciones adicionales conocidas, pero conviene revisar los términos del dataset Oxford-IIIT Pet por separado.
- Reproducibilidad limitada: la igualdad bit a bit solo se garantiza en la misma GPU y pila de software; en otros entornos puede haber pequeñas diferencias numéricas.
- El modelo está publicado sin verificación independiente de los resultados declarados (`verified: false`).
- No es un modelo generativo ni de lenguaje: usarlo en tareas distintas de clasificación de imágenes no es posible.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_19-pets
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Paper y demo: no disponibles en la información proporcionada
