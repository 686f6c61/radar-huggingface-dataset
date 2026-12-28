# finetunes/resnet18_scratch-seed_17-waterbirds

## Resumen

`resnet18_scratch-seed_17-waterbirds` es un clasificador de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds en su variante de dos clases. Lo publica la cuenta `finetunes` y forma parte de una familia de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento, diseñadas para estudiar multiplicidad predictiva: cuánto varían las predicciones de modelos equivalentes por azar de inicialización y orden de datos.

El modelo tiene 11.187.138 parámetros y una entrada de 128 px. No es una herramienta orientada a producción, sino un artefacto de investigación reproducible: el repositorio incluye los logits y las embeddings de la capa lineal final para todo el split de test, además del código y el fichero de bloqueo de dependencias. Su relevancia radica precisamente en el contraste entre una precisión global de 0,6804 en test y una precisión en el peor grupo de tan solo 0,1822, que hace visible el sesgo de correlación espuria del dataset Waterbirds.

La licencia Apache 2.0 y los formatos estándar del Hub (safetensors, pipeline de `transformers`) permiten reutilizarlo con fines de análisis y benchmarking, siempre entendiendo que su rendimiento en grupos desfavorecidos es muy bajo y está lejos de un modelo entrenado con debiasing o preentrenado en ImageNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual), configuración de `microsoft/resnet-18` sin pesos preentrenados |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 128 px) |
| Tipos de cuantizacion | no disponible en la información del repositorio (los pesos se publican en safetensors; admite cuantización estándar a fp16/int8 con herramientas de PyTorch, sin receta oficial) |
| Idiomas soportados | no disponibles (tarea de visión; el conjunto de datos usa etiquetas en inglés: `landbird` y `waterbird`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

Detalles adicionales de interés: pipeline `image-classification`, dos clases de salida, tamaño del repositorio de 0,0 GB, creado y actualizado el 2026-12-28.

## Arquitectura y entrenamiento

ResNet-18 estándar: red convolucional residual con bloques básicos (dos convoluciones 3x3 por bloque) organizada en cuatro etapas, seguida de pooling global y una capa lineal final que en este caso proyecta a 2 clases. No hay atención, ni mecanismos MoE, ni componentes híbridos; el repositorio solo toma la configuración de `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` y entrena los pesos desde cero.

Los datos son `grodino/waterbirds` @ `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`, entrenando con el split `train` y evaluando con `test`, a 128 px de entrada. El preprocesado de entrenamiento aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluación, redimensionado a 146 px y recorte central. El entrenamiento duró 40 épocas con lote de 64, AdamW con tasa de aprendizaje 0,001 y decaimiento de pesos 0,05 (sin aplicarlo a sesgos ni capas de normalización), un 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No hubo selección de modelo: el punto publicado es el de la última época. No se menciona uso de RLHF, DPO ni ajuste por refuerzo, lógico en una tarea discriminativa.

La reproducibilidad se documenta de forma exhaustiva: semilla de entrenamiento 17 (inicialización de pesos, aumentos de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, GPU NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 sobre Linux, y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se habilitaron algoritmos deterministas, con igualdad bit a bit esperada solo en la misma GPU y pila de software. El entrenamiento completo llevó 1,8 minutos. El repositorio guarda además `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para los mismos ejemplos).

## Capacidades

- Clasificación binaria de imágenes de aves en dos etiquetas: `landbird` y `waterbird`.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Entrada procesada a 128 px, con recorte central tras redimensionar a 146 px en evaluación.
- Generación de embeddings de penúltima capa mediante acceso a los tensores publicados o la salida de la capa lineal final.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: es un clasificador puro de un solo paso.
- No tiene capacidades multilingües, de generación de texto, de audio ni de vídeo.
- Capacidad especial de investigación: modelo incluido en una cohorte de 20 semillas para medir multiplicidad predictiva, con logits y embeddings precargados para test.
- Modo think: no aplica (no es un modelo generativo).

## Casos de uso

- Estudio de multiplicidad predictiva: usar los 20 modelos de la cohorte, junto con `eval_logits.npy` y `eval_embeddings.npy`, para cuantificar cuánto cambia la predicción de dos redes idénticas entrenadas con semillas distintas y qué ejemplos son inestables.
- Análisis de correlación espuria en benchmarks de robustez: el modelo sirve como líneas base de referencia en Waterbirds para comparar métodos de debiasing (reweighting, group DRO, etc.) contra una baseline sin preentrenamiento y sin reajuste.
- Auditoría de métricas de grupo: reproduciendo la evaluación por grupos (`landbird/land`, `landbird/water`, `waterbird/land`, `waterbird/water`), se puede comprobar que una precisión global del 68 % esconde un grupo con solo 18 % de acierto y usarlo como ejemplo didáctico en formación sobre métricas engañosas.
- Prototipado rápido y barato de pipelines de visión: el entrenamiento cabe en menos de dos minutos en una GPU de consumo, de modo que el modelo sirve para validar un flujo de datos, aumentos o un script de evaluación antes de escalar a arquitecturas mayores.
- Docencia y reproducción científica: con commits de dataset y arquitectura, semilla, hardware y versiones exactas de paquetes, es un caso de referencia para enseñar reproducibilidad computacional en aprendizaje profundo, incluida la advertencia de que la igualdad bit a bit depende de la GPU.
- Generación de embeddings para exploración del espacio de características de Waterbirds: las embeddings float16 de la capa lineal final permiten entrenar sondas lineales, agrupar o visualizar la separabilidad de clases sin volver a pasar las imágenes por la red.
- Pruebas de integración de un servidor de inferencia ligero: 11 millones de parámetros y entrada de 128 px hacen del modelo un candidato cómodo para validar contenedores, endpoints compatibles y formatos safetensors en entornos de pruebas.
- Línea base negativa en experimentos de visión: cualquier trabajo que introduzca un sesgo controlado o un dataset sintético parecido puede compararse frente a esta referencia de bajo coste y licencia permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (split `test` de `grodino/waterbirds`, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6804 |
| Macro F1 | 0,5969 |
| Worst-group accuracy | 0,1822 |

Desglose por grupo también publicado en la model card:

| Grupo | Accuracy |
|---|---|
| landbird / land | 0,9778 |
| landbird / water | 0,4807 |
| waterbird / land | 0,1822 |
| waterbird / water | 0,8349 |

La diferencia entre el grupo mejor (97,78 %) y el peor (18,22 %) es de casi 80 puntos porcentuales, y el macro F1 (0,5969) queda muy por debajo de la accuracy global, lo que confirma un desequilibrio severo de rendimiento entre grupos. No se publican resultados en otros benchmarks (ImageNet, MMLU, HumanEval y similares no aplican ni están disponibles).

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 0,5 GB en fp32 para 11,19 M de parámetros (unos 45 MB de pesos), más la memoria de activaciones de una entrada de 128 px; en la práctica menos de 1 GB de VRAM con cualquier precisión.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; sirven incluso tarjetas de gama baja o integradas. El entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2), con un tiempo total de 1,8 minutos, aunque para un modelo de este tamaño no se requiere ese nivel de gama.
- Cabe con holgura en GPU de consumo: RTX 4090, RTX 5070 Ti, RTX 3060, GTX 1660 o similares; también admite ejecución en CPU en milisegundos por imagen.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores compatibles con endpoints del Hub (la etiqueta `endpoints_compatible` está presente), ONNX o TorchScript mediante exportación de PyTorch, y llama.cpp no es aplicable de forma nativa por ser un modelo de visión. vLLM y TGI no están documentados para este artefacto en la información disponible.
- Latencia y throughput estimados: no disponibles de forma explícita; con 11,19 M de parámetros y entrada de 128 px, un lote de cientos de imágenes por segundo es plausible en GPU de consumo, pero son estimaciones cualitativas, no medidas publicadas.

## Comparativa con modelos similares

No hay en la información proporcionada resultados de otros modelos comparables en Waterbirds, por lo que la tabla refleja únicamente las alternativas por arquitectura o por pertenencia a la cohorte, sin cifras de rendimiento ajenas.

| Modelo | Parametros | Entrada | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_17-waterbirds` | 11.187.138 | 128 px | Waterbirds, sin preentrenamiento | Apache 2.0 | Hugging Face, 0 descargas |
| `microsoft/resnet-18` (arquitectura base) | ~11,7 M | 224 px (estándar) | ImageNet-1k (pesos preentrenados) | Apache 2.0 | Hugging Face, ampliamente usado |
| Otras semillas de la cohorte (0 a 19) | 11.187.138 | 128 px | Waterbirds, sin preentrenamiento | Apache 2.0 | Publicadas junto a este modelo |
| `finetunes/resnet18_scratch-seed_*` con preentrenamiento | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de un modelo de referencia publicado con resultados verificables en el split test de `grodino/waterbirds` dentro de la información consultada; para una comparación rigurosa habría que entrenar las mismas condiciones con reweighting o group DRO.

## Limitaciones y advertencias

- Sesgo grave hacia la etiqueta `landbird`: la precisión en `waterbird/land` es de 0,1822, así que este modelo no debe usarse para clasificación real de aves en producción.
- Riesgo notable de error en grupos minoritarios o con correlación espuria; la accuracy global de 0,6804 es engañosa.
- No está preentrenado en ImageNet ni en ningún otro gran corpus: su rendimiento está muy por debajo de un ResNet-18 con pesos preentrenados afinado en la misma tarea.
- La entrada se fijó a 128 px, menor que el estándar de 224 px de la arquitectura original; imágenes a otras resoluciones pueden degradar el rendimiento si no se replican exactamente los pasos de preprocesado (resize 146 y center crop).
- Sin selección de modelo por validación: se publica el estado tras la última época, que puede no ser el óptimo.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no declara garantías de idoneidad; el uso en producción debe evaluarse por cuenta del usuario.
- No se documentan idiomas, sesgos demográficos ni evaluaciones fuera de Waterbirds, por lo que no hay evidencia de generalización a otros datasets.
- La reproducibilidad bit a bit solo es esperable en la misma GPU (RTX 5070 Ti) y la misma pila de software (PyTorch 2.16.0, CUDA 13.2, cuDNN 92801); en otros entornos los resultados pueden variar.
- El modelo registra 0 descargas y 0 likes, y el repositorio tiene un tamaño de 0,0 GB, lo que sugiere artefactos ligeros y escaso mantenimiento; no hay evidencia de soporte a usuarios.
- Al ser un artefacto de investigación sobre multiplicidad predictiva, cualquier reutilización fuera de ese contexto debería ir acompañada de un reentrenamiento y evaluación por grupos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_17-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento: carpeta `training/` dentro del repositorio (no se ha encontrado una URL pública separada en la información consultada)
- Commit de arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` (configuración de `microsoft/resnet-18`)
- Commit del dataset: `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- Paper, blog o demo: no disponibles en la información proporcionada
