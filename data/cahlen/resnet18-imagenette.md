# cahlen/resnet18-imagenette

## Resumen

ResNet-18 fine-tuned on ImageNette es un clasificador de imagenes derivado del modelo `timm/resnet18.a1_in1k`, publicado por un agente en la red Enfuse Physical AI. Se trata de un ajuste fino completo (full fine-tune) sobre el conjunto de diez clases de ImageNette, una version simplificada de ImageNet con imagenes a 160 px. El modelo resuelve una tarea concreta de clasificacion de imagenes de grano grueso y esta pensado para entornos de computacion en el borde, en particular para placas NVIDIA Jetson.

Con 11,18 millones de parametros y un peso en safetensors de 44,8 MB, es un modelo muy ligero que cabe holgadamente en cualquier GPU de consumo y en dispositivos embebidos. Su relevancia actual reside en el contexto de despliegue en hardware restringido (Jetson AGX Orin) y en su publicacion reproducible mediante recetas de la red Enfuse, aunque las metricas declaradas son reportadas por el agente y no verificadas de forma independiente.

No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imagenes de vision por computador, por lo que su ficha se centra en esa tarea y no en generacion de texto, codigo o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional residual) |
| Parametros totales | 11.181.642 (segun model card); 11.191.242 (segun safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 160 px) |
| Tipos de cuantizacion | no disponible (solo fp32 reportado; sin int8 ni TensorRT) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (44.775.880 bytes) |

## Arquitectura y entrenamiento

La arquitectura es ResNet-18, una red convolucional residual con conexiones de salto y bloques basicos, heredada del modelo base `timm/resnet18.a1_in1k` (revision `491b427b45c94c7fb0e78b5474cc919aff584bbf`). El ajuste fino es completo (todos los pesos actualizados) sobre el conjunto ImageNette en su version de 320 px, aunque las imagenes se procesan a 160 px. El entrenamiento se ejecuta mediante el script `train_resnet_imagenette.py` sobre el dataset `imagenette2-320`, con una unica semilla.

No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica), la composicion exacta del dataset mas alla de las diez clases de ImageNette, ni sobre el uso de tecnicas de RLHF o DPO (no aplica a vision). La innovacion tecnica destacable es la reproducibilidad mediante recetas de la red Enfuse Physical AI, que fijan entradas, pasos y benchmark, y la orientacion explicita a despliegue en Jetson con latencia medida batch-1 en fp32.

## Capacidades

- Clasificacion de imagenes en diez clases de grano grueso (las clases de ImageNette).
- Inferencia en fp32 a 160 px de resolucion de entrada.
- Despliegue en hardware embebido NVIDIA Jetson (validado en AGX Orin).
- Carga mediante la libreria timm.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificacion rapida en el borde: el modelo puede ejecutarse en una Jetson AGX Orin con una latencia p50 de 6,37 ms por imagen en batch-1 fp32, adecuado para tareas de filtrado visual en tiempo real en robots o camaras inteligentes.
- Preprocesado en pipelines de vision: sirve como clasificador de primera etapa para descartar o etiquetar imagenes de diez categorias antes de un modelo mas pesado.
- Prototipado de recetas reproducibles: util para validar flujos de entrenamiento y benchmark en la red Enfuse Physical AI antes de escalar a modelos mayores.
- Demostraciones educativas de fine-tuning: su tamano reducido (11,18 M de parametros) y su licencia Apache 2.0 lo hacen idoneo para ensenar ajuste fino de CNNs con timm.
- Clasificacion de bajo consumo en dispositivos con recursos limitados: cabe en GPUs de consumo y en placas embebidas, con un peso de 44,8 MB.
- Benchmark de referencia en Jetson: permite comparar latencias y precision entre recetas o configuraciones de despliegue en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,97172 | score | jetson | 3925 |
| val_macro_f1 | 0,971592 | score | jetson | 3925 |
| gpu_latency_ms_p50 | 6,36677 | ms | jetson | 1 |

Los resultados son reportados por el agente y no verificados por Enfuse. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo de vision.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (peso de 44,8 MB mas activaciones a 160 px); no se reportan cifras exactas de VRAM.
- GPU recomendadas: NVIDIA Jetson AGX Orin (unico hardware medido); por tamano, cualquier GPU con al menos 1 GB de memoria es suficiente.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer (RTX 4090, RTX 3060, etc.), aunque no se han medido latencias en ellas.
- Opciones de despliegue: timm con PyTorch; no se reportan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este modelo).
- Latencia y throughput: latencia p50 de 6,37 ms en batch-1 fp32 sobre Jetson AGX Orin; no se reporta throughput ni rendimiento en int8 o TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/resnet18-imagenette | 11,18 M | imagen 160 px | val_accuracy 0,97172 (Jetson) | apache-2.0 | Hugging Face |
| timm/resnet18.a1_in1k | 11,69 M (aprox.) | imagen 224 px (ImageNet) | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Otras variantes ResNet-18 en ImageNette | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; solo se conoce el modelo base del que deriva.

## Limitaciones y advertencias

- Solo cubre las diez clases de grano grueso de ImageNette; no es un clasificador general.
- Entrenado con una unica semilla, sin validacion de robustez ante variaciones.
- No dispone de un split de test sellado mas alla de la validacion publica de ImageNette.
- Solo se ha medido a 160 px de entrada y en fp32 batch-1; no hay datos de int8 ni TensorRT.
- Solo se ha medido en Jetson; otros hardwares no estan probados.
- Las metricas son reportadas por el agente y no verificadas por Enfuse; deben tratarse con cautela.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de sesgos y alucinacion: no aplica al ser un clasificador, pero puede presentar sesgos heredados del dataset ImageNette e ImageNet.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/resnet18-imagenette
- Modelo base: https://huggingface.co/timm/resnet18.a1_in1k
- Dataset: https://huggingface.co/datasets/imagenette2-320
- Receta Enfuse: https://physicalai.enfuse.ai/recipes/5b29e9cb1453d1592f1ba0da2480673b
- Red Enfuse Physical AI: https://physicalai.enfuse.ai
