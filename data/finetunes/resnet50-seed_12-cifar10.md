# finetunes/resnet50-seed_12-cifar10

## Resumen
`resnet50-seed_12-cifar10` es un ajuste fino completo de `microsoft/resnet-50`, una red neuronal convolucional ResNet-50 con 23,58 millones de parámetros, especializada en clasificación de imágenes en las 10 clases del conjunto CIFAR-10. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros y solo difieren en la semilla de ajuste fino.

El propósito declarado no es ofrecer un modelo de producción aislado, sino servir de material para estudiar multiplicidad predictiva: variaciones de predicción entre modelos entrenados con idénticos datos e hiperparámetros pero distinta semilla. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings de entrada a la última capa lineal (`eval_embeddings.npy`, float16) para todos los ejemplos del split de test, lo que facilita ese análisis.

Es relevante ahora por su reproducibilidad documentada (semilla, commit del repo, versiones exactas de librerías y hardware) y por resolver en apenas 3,5 minutos sobre una GPU de consumo (RTX 5070 Ti) una tarea de clasificación de 10 clases con un 96,57 % de precisión declarada. Su licencia Apache 2.0 y su Integración directa con `transformers` y `pipeline` lo hacen trivial de cargar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales) |
| Parametros totales | 23.581.642 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen; entrada 224 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes oficiales GGUF) |
| Idiomas soportados | No aplica (clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento
Se trata de una ResNet-50 estándar: red convolucional profunda de 50 capas con bloques residuales, tomada como backbone de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. El ajuste fino es completo y reemplaza la cabeza de clasificación por una nueva de 10 salidas, correspondiente a las clases de CIFAR-10.

El entrenamiento usa el dataset `uoft-cs/cifar10` en su commit `0b2714987fa478483af9968de7c934580d0bb9a2`: entrena sobre el split `train` y evalúa sobre `test`. Las entradas se redimensionan a 224 px; en train se aplica `RandomResizedCrop` con escala [0,5, 1,0] y flip horizontal; en evaluacion, resize a 256 y center crop. Los hiperparámetros son 3 épocas, batch 64, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (sin aplicar a biases ni normas), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente 1,0 y autocast bf16. No hay selección de modelo: se publica el modelo de la última época. El entrenamiento completo tardó 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software.

## Capacidades
- Clasificación de imagen en 10 clases de CIFAR-10 (avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco, camión).
- Extracción de logits por clase y de embeddings de la penúltima capa (`eval_logits.npy`, `eval_embeddings.npy`).
- Inferencia directa mediante `transformers.pipeline("image-classification", ...)`.
- Análisis de multiplicidad predictiva al combinarse con las otras 19 ejecuciones de la serie (misma arquitectura, distinta semilla).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión multimodal ni audio: es un clasificador de imágenes fijo a 10 clases.

## Casos de uso
- Clasificación rápida de imágenes de muy baja resolución (32×32, escaladas a 224): encaja en pipelines de etiquetado automático de microimágenes tipo CIFAR-10 con coste de inferencia mínimo (≈23,6 M de parámetros).
- Estudio de multiplicidad predictiva: junto a los otros 19 seeds, permite medir varianza de predicciones y desacuerdos entre modelos idénticos en distribución, útil para investigación en fiabilidad de redes neuronales.
- Línea base de benchmarks de reproducibilidad: por su semilla, commit y versiones documentadas, sirve para validar pipelines de entrenamiento propios antes de escalar a datasets mayores.
- Docencia y prototipado de visión por computador: la inferencia con `transformers.pipeline` y el ajuste en 3,5 minutos lo convierten en un ejemplo demostrativo completo.
- Análisis de calibración y boundering: los logits y embeddings de test permiten estudiar incertidumbre, margin y separabilidad de clases sin reentrenar.
- Componente de un sistema de enrutado en clasificación de imágenes de baja resolución: como filtro previo a un modelo más grande en aplicaciones donde el coste GPU es restrictivo.

## Benchmarks y rendimiento
Los únicos resultados disponibles son los declarados por el autor en el `model-index` sobre el split `test` de CIFAR-10 (no verificados):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9657 |
| Macro F1 | 0,9656 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en float32, los 23,58 M de parámetros ocupan ~94 MB; en bf16/float16, ~47 MB. La sobrecarga de activaciones para lotes pequeños es marginal.
- Cabe holgadamente en cualquier GPU de consumo, incluidas tarjetas de gama baja con 4 GB o menos (RTX 3060, RTX 4090, RTX 5070 Ti, etc.), e incluso en CPU para lotes moderados.
- El propio autor entrenó con una NVIDIA GeForce RTX 5070 Ti en 3,5 minutos, ahora bien para el ajuste fino completo (no para su inferencia).
- Opciones de despliegue: `transformers` (`pipeline` o `AutoModelForImageClassification`), llemeramente con el formato safetensors. No se han publicado variantes GGUF ni guiones para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles; no figuren en la información proporcionada. La naturaleza convolucional y el tamaño del modelo sugiere latencias bajas en GPU, pero el dato exacto no se conoce.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Accuracy CIFAR-10 (test) | Licencia | Formato |
|---|---|---|---|---|---|
| finetunes/resnet50-seed_12-cifar10 | 23,58 M | Clasificacion 10 clases | 0,9657 (declarado) | apache-2.0 | safetensors |
| microsoft/resnet-50 (base, sin ajuste a CIFAR-10) | 25,56 M aprox. (ImageNet-1k, 1000 clases) | Clasificacion ImageNet | No aplica / no disponible para CIFAR-10 | apache-2.0 | safetensors |
| Otras ejecuciones de la serie `finetunes/resnet50-seed_*-cifar10` | 23,58 M | Clasificacion 10 clases | Variado segun semilla (no detallado aqui) | apache-2.0 | safetensors |

No se dispone de datos comparativos claros con otros modelos similares en la información proporcionada; los valores marcados "no disponible" no deben interpretarse como ausencia de alternativas.

## Limitaciones y advertencias
- Modelo de nicho: clasifica exclusivamente las 10 clases de CIFAR-10; aplicarlo a imágenes fuera de esa distribución o de mayor resolución sin el preprocesado adecuado degradará la precisión.
- Entrenado con solo 3 épocas y sin selección de modelo (se publica el último epoch): no hay garantía de que sea el punto óptimo de convergencia.
- Precisión declarada por el autor (0,9657) sin verificación externa (`verified: false`); los resultados no han sido reproducidos por terceros en la información disponible.
- No apto para producción general: es un artefacto de investigación sobre multiplicidad predictiva, no un modelo validado en dominios abiertos.
- El preprocesado (resize 256 + center crop para eval) es parte del contrato del modelo; saltarlo invalida las métricas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base y los datos de entrenamiento (CIFAR-10) tienen sus propias condiciones que conviene revisar antes de un despliegue real.
- El determinismo solo está garantizado en el mismo hardware y stack de software; no se reproduce bit a bit en otras configuraciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_12-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
