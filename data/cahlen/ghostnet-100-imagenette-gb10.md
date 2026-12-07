# cahlen/ghostnet-100-imagenette-gb10

## Resumen

GhostNet-100 fine-tune sobre ImageNette es un modelo de clasificacion de imagenes publicado por el usuario cahlen a traves de la red Enfuse Physical AI. Se trata de un ajuste fino del modelo upstream `timm/ghostnet_100.in1k`, una red convolucional ligera disenada por Kai Han et al. y empaquetada en la libreria timm por Ross Wightman. El modelo resuelve la tarea de clasificacion de imagenes en diez clases del dataset ImageNette (subconjunto de diez clases de ImageNet), con un enfoque declarado hacia despliegue en dispositivos de borde.

El interes tecnico es acotado: no es un modelo fundacional ni un LLM, sino un clasificador convolucional pequeno de 3,9 millones de parametros entrenado durante seis epocas a 160 px con AdamW y decaimiento coseno del learning rate, evaluado en una GPU NVIDIA GB10 en float32. Su relevancia radica en el ecosistema de recetas reproducibles de Enfuse Physical AI y en servir como ejemplo de fine-tuning ligero para vision embebida, no en una mejora sustancial sobre el modelo base.

La model card indica una precision de validacion de 0,9707 y un macro-F1 de 0,9706 sobre 3.925 muestras, con una latencia p50 de 2,22 ms por imagen en batch 1. Estos numeros son reportados por el agente y no verificados por Enfuse, por lo que deben tomarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GhostNet-100 (red convolucional ligera, CNN) |
| Parametros totales | 3.914.318 (model card) / 3.936.286 (safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible (solo se evaluo float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15.798.864 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es GhostNet-100, una CNN de la familia GhostNet que sustituye convoluciones convencionales por modulos "ghost" que generan mapas de caracteristicas adicionales mediante operaciones lineales baratas, reduciendo el coste computacional con una perdida minima de precision. El modelo upstream fue preentrenado en ImageNet-1k; este ajuste fino parte de la revision `e524c2ee5d5a9412f802ce38ff895aba07b30910` de `timm/ghostnet_100.in1k`.

El entrenamiento consistio en seis epocas sobre ImageNette a 160 px de resolucion, con optimizador AdamW y decaimiento coseno del learning rate, en una GPU NVIDIA GB10 en precision float32. No se documenta el tamano del dataset, la composicion exacta de las particiones ni si hubo data augmentation mas alla de lo que fije la receta. No se menciona uso de RLHF, DPO ni tecnicas de alineacion, logicamente por tratarse de un clasificador. Tampoco se reporta decodificacion especulativa ni innovaciones de atencion; la unica innovacion relevante es la propia eficiencia de los modulos GhostNet.

## Capacidades

- Clasificacion de imagenes en diez clases de ImageNette (tench, English springer, cassette player, chain saw, church, French horn, garbage truck, gas pump, golf ball, parachute).
- Inferencia en GPU CUDA en float32.
- Integracion con la libreria timm (carga via `timm.create_model`).
- Ejecucion en dispositivos de borde por su bajo numero de parametros y latencia declarada de 2,22 ms p50.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Clasificacion en tiempo real en camaras de borde: con 3,9 millones de parametros y una latencia declarada de 2,22 ms por imagen en batch 1, el modelo puede procesar flujos de video a decenas de FPS en hardware modesto, siempre que las clases de interes coincidan con las diez de ImageNette.
- Prototipado rapido de pipelines de vision: sirve como baseline reproducible para validar infraestructura de entrenamiento e inferencia antes de escalar a modelos mayores o datasets propios.
- Filtrado de imagenes en colecciones pequenas: para catalogar fotos en las diez categorias cubiertas, el modelo ofrece una precision declarada alta con un coste computacional minimo.
- Demostracion de recetas Enfuse Physical AI: el modelo y su receta asociada permiten reproducir el flujo completo de fine-tuning y benchmark en una red de agentes, util para equipos que evaluan esa plataforma.
- Educacion y docencia: ejemplo compacto de fine-tuning de una CNN con timm, AdamW y decaimiento coseno, adecuado para practicas de vision por computador.
- Pre-etiquetado en anotacion de datasets: como paso previo a revision humana, el modelo puede sugerir etiquetas para las diez clases y reducir el esfuerzo manual, asumiendo la necesidad de validacion.

## Benchmarks y rendimiento

| Metrica | Valor | Unidad | Hardware | Muestras |
|---|---|---|---|---|
| val_accuracy | 0,9707 | score | cuda | 3925 |
| val_macro_f1 | 0,9706 | score | cuda | 3925 |
| gpu_latency_ms_p50 | 2,22 | ms | cuda | 200 |
| gpu_latency_ms_p95 | 2,24 | ms | cuda | 200 |

Los resultados son reportados por el agente y no han sido verificados por Enfuse. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: en torno a 16 MB para los pesos (15,8 MB de safetensors) mas activaciones; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el benchmark se realizo en una NVIDIA GB10. Tambien es viable en GPUs integradas y en CPU, aunque no se han medido latencias en esos entornos.
- Cabe en cualquier GPU consumer (GTX 10xx en adelante, RTX 20xx/30xx/40xx) y en placas de borde tipo Jetson.
- Opciones de despliegue: timm/PyTorch como via principal; exportacion a ONNX o TensorRT no esta documentada ni evaluada.
- Latencia declarada: 2,22 ms p50 y 2,24 ms p95 por imagen en batch 1 sobre cuda. No se reporta throughput agregado ni rendimiento en int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cahlen/ghostnet-100-imagenette-gb10 | 3,9 M | imagen 160 px | val_acc 0,9707 (ImageNette, no verificado) | apache-2.0 | Hugging Face |
| timm/ghostnet_100.in1k (upstream) | ~5,2 M | imagen 224 px | precision ImageNet-1k (no disponible en esta ficha) | apache-2.0 | Hugging Face |
| MobileNetV3-Small (timm) | ~2,5 M | imagen 224 px | precision ImageNet-1k (no disponible en esta ficha) | apache-2.0 | Hugging Face |

La comparacion con el upstream no es directa porque las tareas y resoluciones difieren (ImageNette a 160 px frente a ImageNet-1k a 224 px). No se dispone de datos de benchmarks comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo clasifica diez clases concretas de ImageNette; cualquier imagen fuera de esas categorias se asignara a una de ellas sin opcion de rechazo.
- No existe una particion de test sellada independiente; la metrica reportada corresponde a validacion.
- Entrenamiento con una sola semilla, lo que impide estimar la varianza de los resultados.
- Los numeros son reportados por el agente y no verificados por Enfuse; deben reproducirse antes de usarlos en produccion.
- Solo se ha medido en cuda con float32 a 160 px y batch 1; no hay evaluacion en int8, TensorRT ni con camara en vivo.
- No se ha probado en otro hardware distinto de la GPU GB10.
- Riesgo de sesgo heredado del dataset ImageNette e ImageNet, con posible infrarepresentacion de ciertas categorias visuales.
- Licencia apache-2.0 permisiva para uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento de ImageNette antes de desplegar en productos.
- No apto para tareas de vision generativa, deteccion, segmentacion ni procesamiento de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cahlen/ghostnet-100-imagenette-gb10
- Modelo base: https://huggingface.co/timm/ghostnet_100.in1k
- Receta Enfuse Physical AI: https://physicalai.enfuse.ai/recipes/26c5e8cf1579e68ec5cec58ed0a87f12
- Plataforma Enfuse Physical AI: https://physicalai.enfuse.ai
