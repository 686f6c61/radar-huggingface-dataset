# Jish1991/vit-frijol

## Resumen

Jish1991/vit-frijol es un clasificador de imágenes basado en Vision Transformer (ViT) desarrollado por Jish1991, que identifica tres condiciones en hojas de fríjol: mancha angular (angular_leaf_spot), roya (bean_rust) y hoja sana (healthy). El modelo parte del checkpoint preentrenado google/vit-base-patch16-224-in21k y se ajustó mediante aprendizaje por transferencia sobre el conjunto de datos AI-Lab-Makerere/beans, con 1.295 imágenes en total.

Con 85,8 millones de parámetros y un tamaño de repositorio de 0,7 GB, el modelo está pensado como herramienta experimental de apoyo para estudiantes, investigadores y personas interesadas en agricultura y aprendizaje automático. Su relevancia radica en ser un ejemplo reproducible de ajuste fino de un ViT para una tarea de visión aplicada de bajo coste computacional, entrenado en una única GPU NVIDIA T4.

No es un modelo generativo ni de propósito general: es un clasificador de tres clases con una ventana de entrada de 224x224 píxeles (heredada del modelo base), sin capacidades de texto, tool calling ni agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), base google/vit-base-patch16-224-in21k |
| Parametros totales | 85.800.963 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada 224x224 píxeles según el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Vision Transformer (ViT) del checkpoint google/vit-base-patch16-224-in21k, que divide la imagen en parches de 16x16 píxeles y aplica mecanismos de autoatención sobre las representaciones visuales resultantes. La cabeza de clasificación se sustituyó por una de tres clases (angular_leaf_spot, bean_rust, healthy) y se ajustó mediante aprendizaje por transferencia.

El entrenamiento se realizó sobre el conjunto AI-Lab-Makerere/beans, con 1.034 imágenes de entrenamiento, 133 de validación y 128 de prueba. Los hiperparámetros documentados son 5 épocas, batch size 16, learning rate 0.0002, optimizador por defecto de Trainer, precisión mixta cuando CUDA está disponible y una GPU NVIDIA T4 en Google Colab con PyTorch y Transformers. Las imágenes se convirtieron a RGB y se procesaron con el procesador de imágenes del modelo base. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos.

## Capacidades

- Clasificación de imágenes de hojas de fríjol en tres categorías: mancha angular, roya y hoja sana.
- Salida de probabilidades por clase (clasificación multiclase estándar de image-classification).
- Inferencia compatible con el pipeline `image-classification` de Transformers.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes, modo thinking, visión general fuera del dominio entrenado, audio ni capacidades multilingües.

## Casos de uso

- Apoyo al diagnóstico en campo: un técnico agrícola fotografía una hoja de fríjol con un móvil y obtiene una estimación de la clase (mancha angular, roya o sana) como primera orientación antes de consultar a un especialista.
- Investigación agronómica experimental: investigadores que comparan la prevalencia de enfermedades en parcelas pueden procesar lotes de fotografías y obtener etiquetas preliminares para análisis estadísticos.
- Docencia en visión por computador: ejemplo reproducible de ajuste fino de un ViT con el pipeline de Transformers sobre un dataset pequeño (1.295 imágenes), útil en cursos de deep learning.
- Prototipado de aplicaciones móviles agrícolas: el modelo puede integrarse en una app o servicio backend que reciba imágenes y devuelva la clase predicha, sirviendo como base para validar un producto antes de invertir en un modelo mayor.
- Monitorización de cultivos en invernadero o parcela: con cámaras fijas y capturas periódicas, el modelo puede etiquetar hojas para detectar la aparición temprana de mancha angular o roya, siempre con verificación humana.
- Evaluación comparativa de modelos de visión: sirve como referencia base para comparar el rendimiento de otros clasificadores de enfermedades vegetales sobre el mismo dataset AI-Lab-Makerere/beans.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Exactitud (test, 128 imágenes) | 96,875 % |
| Pérdida de evaluación | 0,1297 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo es un clasificador de imágenes y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,7 GB en fp32 (85,8 M de parámetros x 4 bytes) más el overhead de activaciones y del procesador de imágenes; en fp16 el peso ocupa unos 0,17 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; el modelo se entrenó en una NVIDIA T4, por lo que una T4, L4, A10 o similar es adecuada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de Transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchServe o un servidor FastAPI propio; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un ViT).
- Latencia y throughput estimados: no disponibles en la información proporcionada; en una T4 con batch pequeño se espera latencia de decenas de milisegundos por imagen, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jish1991/vit-frijol | 85,8 M | 224x224 píxeles | 96,875 % accuracy en 128 imágenes de test | no disponible | Hugging Face, 0 descargas, 0 likes |
| google/vit-base-patch16-224-in21k | ~86 M | 224x224 píxeles | Preentrenado en ImageNet-21k; no especializado en enfermedades de fríjol | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| Modelos específicos de clasificación de enfermedades vegetales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas directamente comparables en la información proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó con un dataset específico (AI-Lab-Makerere/beans), por lo que el rendimiento puede degradarse con imágenes de otras regiones, variedades de fríjol, iluminaciones o resoluciones.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea cuando la imagen no cumple las condiciones de entrenamiento (hojas dañadas por otras causas, fondos complejos, baja resolución).
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está limitada a imágenes de 224x224 píxeles procesadas por el procesador del modelo base.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede garantizar el uso comercial sin consultar al autor.
- Caveats para producción: el autor indica explícitamente que el modelo no debe usarse como sustituto de un diagnóstico profesional ni como única herramienta para decidir tratamientos agrícolas; las predicciones deben interpretarse como estimaciones y verificarse con observación especializada.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue creado en diciembre de 2026, por lo que carece de validación comunitaria.
- La evaluación se realizó sobre solo 128 imágenes de test, lo que limita la significación estadística de la métrica de 96,875 %.

## Enlaces

- Hugging Face: https://huggingface.co/Jish1991/vit-frijol
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Perfil del autor: https://huggingface.co/Jish1991
