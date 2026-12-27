# finetunes/resnet18_scratch-seed_7-pets

## Resumen

`resnet18_scratch-seed_7-pets` es un clasificador de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el dataset Oxford-IIIT Pet en su variante `timm/oxford-iiit-pet`, con 37 clases de razas de perros y gatos. Lo publica la cuenta `finetunes` dentro de un conjunto de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), concebido para estudiar multiplicidad predictiva.

Este repositorio concreto corresponde a la semilla 7 y alcanza un 0,6236 de accuracy y macro F1 en el split de test. Su interés no radica en el rendimiento absoluto, sino en la reproducibilidad: incluye los logits (`eval_logits.npy`) y las embeddings de entrada de la última capa lineal (`eval_embeddings.npy`, en float16) para cada ejemplo de test, lo que permite analizar desacuerdos entre modelos y solapamiento de predicciones.

El entrenamiento es muy económico: 60 épocas a 128 px de resolución, batch 64, AdamW con learning rate 0,001 y 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti. Es un caso de estudio de reproducibilidad y multiplicidad predictiva, no un modelo pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18` como config) |
| Parametros totales | 11.205.093 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada de imagen 128x128 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar de PyTorch) |
| Idiomas soportados | No aplica (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

ResNet-18 es una red convolucional residual con bloques de dos capas y conexiones de atajo, aquí configurada con cabeza de clasificación de 37 clases. El modelo se inicializa aleatoriamente y se entrena desde cero sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), usando el split `train` para entrenar y `test` para evaluar.

El preprocesado usa imágenes de 128 px: durante el entrenamiento aplica `RandomResizedCrop` con escala [0,35; 1,0] y flip horizontal; en evaluación redimensiona a 146 px y recorta centralmente. El régimen de entrenamiento es de 60 épocas, batch 64, AdamW con learning rate 0,001, weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping en 1,0 y autocast en bf16. No hay selección de modelo: se publica el modelo tras la última época. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, PyTorch 2.16.0, transformers 5.27.1).

La peculiaridad metodológica es que este checkpoint forma parte de una familia de 20 ejecuciones (semillas 0–19) que difieren únicamente en la semilla de inicialización, aumento de datos y orden de datos. Los ficheros `eval_logits.npy` y `eval_embeddings.npy` permiten medir multiplicidad predictiva y desacuerdo entre seeds.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Inferencia mediante `pipeline("image-classification")` de `transformers`.
- Extracción de características de penúltima capa (embeddings de la entrada a la capa lineal final), suministradas para el split de test.
- Análisis de multiplicidad predictiva y desacuerdo entre modelos gracias a los logits precalculados.
- No soporta generación de texto, tool calling, agentes, razonamiento multilingüe ni visión generativa.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las 20 semillas para cuantificar cuántos ejemplos de test cambian de etiqueta según la inicialización, usando `eval_logits.npy` directamente sin reejecutar inferencia.
- Investigación en reproducibilidad de entrenamiento: verificar igualdad bit a bit reproduciendo el entrenamiento con la configuración y el `uv.lock` incluidos en `training/`.
- Docencia y experimentos de visión por computador: ejemplo mínimo de entrenamiento de una CNN desde cero en menos de 3 minutos, adecuado para aulas o pruebas de concepto.
- Filtrado básico de imágenes de mascotas: clasificar fotos en razas concretas para tareas internas de etiquetado con una precisión del 62 % y resolución de 128 px.
- Evaluación de técnicas de calibración y selección de modelo: comparar la última época frente a checkpoints intermedios con una métrica controlada (accuracy y macro F1).
- Benchmark de pipelines de cuantización: por su tamaño (11,2 M de parámetros) sirve como banco de pruebas rápido para medir latencia y pérdida de precisión al cuantizar CNN pequeñas.
- Detección de anomalías en pipelines de datos: las embeddings de test (float16) pueden usarse para comprobar congelación de datasets y detectar cambios de distribución en nuevas imágenes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre el split `test` de `timm/oxford-iiit-pet`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6236 |
| Macro F1 | 0,6236 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o comparativas frente a otros modelos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para batch pequeño (11,2 M de parámetros, ~45 MB de pesos); en bf16/fp16, ~22 MB de pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el entrenamiento se realizó en una RTX 5070 Ti en 2,4 minutos.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU sin problema para inferencia puntual.
- Opciones de despliegue: pipeline de `transformers`, `torch` directo, exportación a ONNX o TorchScript; no se documenta soporte nativo en vLLM, llama.cpp ni Ollama, que no aplican a CNN de clasificación pequeñas.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño y resolución (128 px) se espera latencia de milisegundos en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `resnet18_scratch-seed_7-pets` (este) | 11,2 M | Imagen 128x128 px | Accuracy 0,6236, macro F1 0,6236 en test | Apache 2.0 | Hugging Face `finetunes/resnet18_scratch-seed_7-pets` |
| `microsoft/resnet-18` | 11,2 M | Imagen 224x224 px | No evaluado en pets en la información disponible (pesos preentrenados en ImageNet) | Apache 2.0 | Hugging Face `microsoft/resnet-18` |
| Otras semillas `resnet18_scratch-seed_*-pets` (semillas 0–19) | 11,2 M | Imagen 128x128 px | No disponible; mismo protocolo y solo cambia la semilla | Apache 2.0 | Mismo autor `finetunes` |

La única diferencia documentada frente a las demás semillas es el valor de la semilla de entrenamiento; las métricas de cada una no se incluyen en la información disponible.

## Limitaciones y advertencias

- Accuracy moderada (0,6236): insuficiente para aplicaciones de producción con requisitos altos de precisión; está entrenado desde cero y sin aumento de datos avanzado.
- Resolución baja (128 px): puede afectar a razas difíciles de distinguir por detalles finos.
- No se aplicó selección de modelo: se publica la última época, no necesariamente la mejor.
- No hay datos sobre sesgos de género, etnia ni sobre razas poco representadas en el dataset; el dominio está restringido a perros y gatos.
- Riesgo de alucinación en el sentido de confianza mal calibrada: no se reportan métricas de calibración; las predicciones siempre pertenecen a una de las 37 clases, incluso para imágenes fuera de dominio.
- Reproducibilidad bit a bit garantizada solo en la misma GPU y stack de software; en otros entornos se esperan pequeñas variaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset Oxford-IIIT Pet, no especificadas aquí.
- Metadatos del repo con tamaño 0.0 GB pese a los 11,2 M de parámetros: puede indicar que los pesos no están presentes o que el dato del Hub es incorrecto; verificar antes de integrarlo en un pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_7-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: `training/` dentro del repositorio del modelo (no se proporciona URL directa)
- No se dispone de paper, demo ni repositorio adicional en la información proporcionada.
