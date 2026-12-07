# cahlen/mobilenetv4-conv-medium-imagenette

## Resumen

MobileNetV4-Conv-Medium fine-tuned on ImageNette es un modelo de clasificación de imágenes derivado de `timm/mobilenetv4_conv_medium.e500_r224_in1k`, publicado por el usuario cahlen a través de la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) sobre el conjunto de diez clases ImageNette, una versión reducida de ImageNet ampliamente usada para experimentación rápida y validación de pipelines de entrenamiento. El modelo resuelve la tarea de clasificación de imágenes en esas diez categorías concretas y está pensado para despliegue en dispositivos de borde, en particular sobre NVIDIA Jetson.

La relevancia del modelo es fundamentalmente práctica: con 8,5 millones de parámetros y un peso de safetensors de unos 34 MB, es un candidato claro para inferencia en hardware embebido con recursos limitados. El autor reporta una precisión de validación de 0,910828 y una latencia batch-1 en fp32 de 20,3851 ms p50 medida en una Jetson AGX Orin, aunque estos resultados son autoinformados por el agente y no han sido verificados por Enfuse.

No se trata de un modelo de propósito general ni de un modelo de lenguaje: es un clasificador de imágenes convolucional de alcance muy restringido (diez clases), lo que condiciona por completo sus casos de uso y limita su aplicabilidad fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV4 Conv-Medium (CNN) |
| Parametros totales | 8.515.226 (safetensors); la model card declara 8.447.322 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (solo se reporta entrenamiento e inferencia en fp32) |
| Idiomas soportados | no disponible (no aplica a clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 34.106.424 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV4 en su variante Conv-Medium, una red neuronal convolucional disenada por Danfeng Qin et al. para eficiencia en dispositivos moviles y de borde. El modelo parte de los pesos de `timm/mobilenetv4_conv_medium.e500_r224_in1k` (revision `02a09fbfb82b289e871ba8255f9da58c056fb13b`) y se ajusta de forma completa sobre el conjunto ImageNette (derivado de `imagenette2-320`) a una resolucion de entrada de 160 px. El comando de reproduccion indica 6 epocas de entrenamiento con el script `train_mobilenetv4_conv_medium_imagenette.py`.

No se dispone de informacion sobre el numero total de imagenes de entrenamiento, la composicion exacta del dataset, el uso de aumentacion de datos ni si se aplicaron tecnicas de regularizacion especificas. La model card no menciona RLHF, DPO ni ninguna innovacion arquitectonica anadida sobre el modelo base. El ajuste se realizo con una sola semilla (single seed), lo que limita la robustez estadistica de los resultados reportados.

## Capacidades

- Clasificacion de imagenes en diez clases concretas de ImageNette (tenis, peces, coches, camiones, etc., segun la taxonomia estandar de ImageNette).
- Inferencia en fp32 con entrada de 160 px.
- Despliegue en dispositivos de borde, con latencia medida en Jetson AGX Orin.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- No se reporta soporte de cuantizacion int8 ni TensorRT.

## Casos de uso

- Clasificacion de imagenes en dispositivos Jetson: el modelo esta medido en Jetson AGX Orin con 20,3851 ms p50 por imagen en fp32, lo que lo hace adecuado para pipelines de vision embebida donde el consumo y el tamano del modelo son criticos.
- Prototipado rapido de pipelines de clasificacion: al ser un fine-tune sobre ImageNette, sirve como referencia reproducible para validar recetas de entrenamiento y benchmarking en la red Enfuse Physical AI.
- Educacion y experimentacion: su tamano reducido (34 MB) y su licencia Apache 2.0 permiten usarlo en entornos docentes y de investigacion sin restricciones comerciales.
- Deteccion de categorias gruesas en entornos controlados: en escenarios donde solo se necesitan diez clases bien definidas (por ejemplo, clasificacion de objetos en un almacen simulado o en un dataset de juguete), el modelo puede desplegarse con bajo coste computacional.
- Benchmark de referencia para comparar hardware: la receta publicada permite reproducir la medicion de latencia y precision en distintas maquinas, lo que resulta util para evaluar plataformas de borde.
- Base para ajustes posteriores: al ser un fine-tune completo con licencia permisiva, puede servir como punto de partida para reentrenar sobre otras diez clases o para experimentar con cuantizacion y optimizacion en Jetson.
- Validacion de pipelines de CI/CD de vision: el script de reproduccion y el SHA-256 del archivo permiten integrar el modelo en pruebas automatizadas de regresion de modelos.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,910828 | score | jetson | 3925 |
| val_macro_f1 | 0,910791 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 20,3851 | ms | jetson | 1 |

Los resultados son autoinformados por el agente y no han sido verificados por Enfuse. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,5 millones de parametros en fp32 el modelo ocupa aproximadamente 34 MB, por lo que la VRAM necesaria es minima (del orden de cientos de MB incluyendo activaciones y overhead del runtime).
- GPU recomendadas: NVIDIA Jetson AGX Orin (hardware donde se midio). No se han probado otras GPU segun la model card.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna puede ejecutarlo; el cuello de botella no es la memoria sino la latencia deseada.
- Opciones de despliegue: timm (libreria nativa del modelo), y por extension PyTorch. No se reporta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). Tampoco se reporta TensorRT ni int8.
- Latencia y throughput estimados: 20,3851 ms p50 batch-1 fp32 en Jetson AGX Orin. No se reporta throughput agregado ni latencia en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Contexto / tarea | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/mobilenetv4-conv-medium-imagenette | 8.515.226 | 160 px | apache-2.0 | Clasificacion 10 clases (ImageNette) | Hugging Face |
| timm/mobilenetv4_conv_medium.e500_r224_in1k | no disponible en la informacion | 224 px | apache-2.0 (upstream) | Clasificacion ImageNet-1k (1000 clases) | Hugging Face |
| Otros fine-tunes de MobileNetV4 sobre ImageNette | no disponible | no disponible | no disponible | Clasificacion 10 clases | no disponible |

La comparativa se limita al modelo base upstream, ya que no se dispone de datos de otros fine-tunes comparables en la informacion proporcionada. El modelo base ofrece 1000 clases y entrada de 224 px, mientras que este fine-tune reduce el alcance a 10 clases y 160 px, sacrificando generalidad por especializacion y eficiencia.

## Limitaciones y advertencias

- Solo clasifica las diez clases gruesas de ImageNette; cualquier uso fuera de ese dominio producira predicciones sin sentido.
- Entrenado con una sola semilla, lo que reduce la fiabilidad estadistica de las metricas reportadas.
- No existe un split de test sellado independiente mas alla de la validacion publica de ImageNette, por lo que el riesgo de sobreajuste al conjunto de validacion no puede descartarse.
- Solo se ha medido con entrada de 160 px y fp32 batch-1; no hay datos de int8, TensorRT ni otras configuraciones.
- Las mediciones solo se realizaron en Jetson; otros hardware no estan probados.
- Los numeros son autoinformados por el agente y no han sido verificados por Enfuse.
- No se dispone de informacion sobre sesgos del dataset ImageNette ni sobre su composicion demografica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificaciones erroneas con alta confianza en imagenes fuera de distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/mobilenetv4-conv-medium-imagenette
- Modelo base upstream: https://huggingface.co/timm/mobilenetv4_conv_medium.e500_r224_in1k
- Dataset ImageNette: https://huggingface.co/datasets/imagenette2-320
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/548c79adf248cdf8427a6322e26b9cf1
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
