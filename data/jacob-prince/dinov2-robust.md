# jacob-prince/dinov2-robust

## Resumen

`dinov2-robust` es una familia de checkpoints derivados de DINOv2 ViT-B/14 con cuatro tokens de registro (registers), publicada por el usuario jacob-prince. El modelo parte del backbone `dinov2_vitb14_reg` de Meta y se somete a un ajuste fino sin etiquetas (auto-supervisado, con el DINOv2 original congelado como profesor) para que sus tokens de salida —clase, registros y parches— permanezcan cerca de los del profesor cuando la imagen de entrada sufre perturbaciones adversarias. El objetivo es obtener un extractor de características visuales con robustez adversarial L-infinity, manteniendo la utilidad de las representaciones para tareas posteriores.

La relevancia del proyecto es doble. Por un lado, ataca un problema conocido de los ViT: la fragilidad de sus representaciones ante perturbaciones de muy baja amplitud (en el DINOv2 original, la precisión Top-1 bajo ataque PGD cae al 2,7 % con radio 1/255 y al 0,0 % con 4/255). Por otro, el autor emplea el checkpoint `dinov2_vitb14_reg_at8_s5000` como backbone en experimentos de síntesis de estímulos en bucle cerrado en corteza visual de macaco, lo que sitúa el modelo en la intersección entre robustez adversarial y neurociencia computacional.

El repositorio ocupa 9,4 GB e incluye 26 checkpoints (cada uno de 346 MB en `state_dict` de PyTorch), ficheros de pérdidas de entrenamiento y un `SHA256SUMS.txt`. La licencia es Apache 2.0, heredada de DINOv2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) con 4 tokens de registro, backbone `dinov2_vitb14_reg` |
| Parametros totales | No disponible de forma explícita (ViT-B/14 estándar, ~86 M en el backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen con lado múltiplo de 14 píxeles) |
| Tipos de cuantizacion | No disponible (pesos en `state_dict` PyTorch, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` (`.pt`), 346 MB por checkpoint |

## Arquitectura y entrenamiento

La arquitectura es la de DINOv2 ViT-B/14 con registers: un transformer de visión con parches de 14×14 y cuatro tokens de registro adicionales que absorben artefactos de atención. El modelo se inicializa desde `dinov2_vitb14_reg` de Meta y se ajusta con el DINOv2 original congelado como profesor. El procedimiento es auto-supervisado, sin etiquetas: para cada recorte limpio de ImageNet se genera, mediante un ataque de gradiente proyectado (PGD) de 7 pasos con restricción L-infinity, una perturbación que aleja los tokens de clase, registro y parche del estudiante respecto a los del profesor sobre la imagen limpia; a continuación se entrena al estudiante para revertir ese desplazamiento. No se emplean RLHF ni DPO, al no tratarse de un modelo generativo.

El repositorio publica barridos sistemáticos de radio de ataque y número de actualizaciones: radios de 8/255, 4/255, 2/255 y 1/255, con hasta 40.000 actualizaciones en el caso de 8/255 (las series de 10.000, 20.000 y 40.000 continúan el run de 5.000). Los ficheros `log_*.pt` contienen las pérdidas de entrenamiento y `SHA256SUMS.txt` los checksums. El preprocesado de entrada es el estándar de DINOv2 (medias y desviaciones de ImageNet, lados múltiplos de 14).

## Capacidades

- Extracción de características de imagen (`image-feature-extraction`): tokens de clase, de registro y de parche utilizables como embeddings para clasificación, recuperación o sondas lineales.
- Robustez adversarial L-infinity: las representaciones se mantienen alineadas con las del profesor bajo perturbaciones de hasta 8/255.
- Aprendizaje auto-supervisado sin etiquetas durante el ajuste fino, lo que permite reutilizar el pipeline sin anotaciones.
- Compatibilidad directa con `torch.hub` de `facebookresearch/dinov2` y con el preprocesado estándar de DINOv2.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento: es exclusivamente un backbone visual.

## Casos de uso

- Clasificación de imágenes con robustez adversarial: cargar `dinov2_vitb14_reg_at8_s5000.pt` como backbone y entrenar una sonda lineal encima; la precisión bajo ataque PGD de 10 pasos sube del 0,0 % al 14,1 % con radio 8/255 y del 2,7 % al 60,0 % con radio 1/255 respecto al DINOv2 original.
- Percepción en sistemas expuestos a entradas manipuladas: pipelines de inspección visual o moderación de contenido donde la entrada puede haber sido alterada deliberadamente; el modelo mantiene representaciones más estables que el backbone original.
- Neurociencia computacional y modelado de corteza visual: el checkpoint `at8_s5000` se usa como backbone en experimentos de síntesis de estímulos en bucle cerrado en corteza visual de macaco, donde se necesita un codificador visual predecible bajo perturbaciones controladas.
- Recuperación de imágenes (image retrieval): los tokens de clase y de parche sirven como embeddings para búsqueda por similitud, con la ventaja de que la distancia entre representaciones no se dispara ante ruido adversario leve.
- Estudio de la relación entre robustez y alineación de representaciones: la serie de checkpoints con distintos radios (1/255 a 8/255) y pasos (100 a 40.000) permite trazar curvas de compromiso entre precisión limpia y robustez, útil como banco de pruebas metodológico.
- Segmentación densa o detección con cabezas ligeras: los tokens de parche con registers son un backbone habitual para tareas densas; la versión robusta reduce la degradación ante perturbaciones de entrada.
- Generación de características para modelos de visión-lenguaje congelados: al ser un ViT-B/14 estándar, puede sustituir al DINOv2 original en pipelines existentes sin cambiar la interfaz.

## Benchmarks y rendimiento

Precisión Top-1 en las 50.000 imágenes de validación de ImageNet-1k:

| Medida | DINOv2 original | Ajustado, 8/255, 5.000 actualizaciones |
|---|---|---|
| Cabeza lineal de Meta, cuatro capas | 84,6 % | 65,4 % |
| Cabeza lineal de Meta, una capa | 84,4 % | 68,2 % |
| k-NN | 79,7 % | 68,1 % |
| Nueva sonda lineal | 80,6 % | 69,0 % |

Precisión Top-1 bajo ataque PGD de 10 pasos sobre la pérdida de clasificación (5.000 imágenes de validación):

| Radio de ataque | DINOv2 original | Ajustado, 8/255, 5.000 actualizaciones |
|---|---|---|
| 1/255 | 2,7 % | 60,0 % |
| 4/255 | 0,0 % | 37,0 % |
| 8/255 | 0,0 % | 14,1 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, ADE20k, COCO o ImageNet-A) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone ViT-B/14 ronda los 86 M de parámetros; en FP32 ocupa aproximadamente 346 MB de pesos y en FP16 unos 173 MB. Con lotes pequeños y resolución 224×224, la inferencia cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; para entrenamiento de sondas lineales o ajuste fino, se recomienda una RTX 3090/4090 (24 GB) o superior (A100, H100) si se procesan lotes grandes o resoluciones altas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al ser un `state_dict` de PyTorch para `torch.hub`, el despliegue natural es PyTorch con `torch.hub.load("facebookresearch/dinov2", "dinov2_vitb14_reg")` y carga del checkpoint; no se publican versiones GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un backbone visual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2-robust` (ViT-B/14 reg, ajustado) | ~86 M (backbone) | Imagen, lado múltiplo de 14 | Top-1 limpio 69,0 % (sonda nueva); 60,0 % bajo PGD 1/255 | Apache 2.0 | Hugging Face, 26 checkpoints |
| DINOv2 ViT-B/14 reg (Meta) | ~86 M | Imagen, lado múltiplo de 14 | Top-1 limpio 84,6 % (cabeza Meta); 2,7 % bajo PGD 1/255 | Apache 2.0 | Hugging Face / `torch.hub` |
| DINOv2 ViT-S/14 reg (Meta) | ~22 M | Imagen, lado múltiplo de 14 | No disponible en esta ficha | Apache 2.0 | Hugging Face / `torch.hub` |
| CLIP ViT-B/16 (OpenAI) | ~86 M (visual) | Imagen + texto | No comparable directamente (tarea distinta) | MIT (código) / uso de pesos con condiciones | Hugging Face |

La comparativa se limita al backbone de origen porque no se han encontrado en la información disponible otros modelos de robustez adversarial sobre DINOv2 con los que contrastar.

## Limitaciones y advertencias

- Pérdida notable de precisión limpia: la sonda lineal nueva cae de 80,6 % a 69,0 % y la cabeza lineal de Meta de cuatro capas cae de 84,6 % a 65,4 %; el compromiso robustez-precisión es explícito y debe evaluarse por caso de uso.
- La robustez es específica frente a perturbaciones L-infinity de hasta 8/255; no hay garantías frente a otros tipos de ataque (L2, transformaciones geométricas, corrupción natural) ni frente a radios mayores.
- Las cabezas lineales publicadas por Meta están entrenadas sobre las características del modelo original, por lo que su rendimiento sobre el modelo ajustado es peor que el de una sonda reentrenada; no deben reutilizarse sin reajuste.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe el riesgo de representaciones degradadas en dominios alejados de ImageNet.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y fue creado en diciembre de 2026; no hay evidencia de validación externa ni de mantenimiento continuado.
- La licencia Apache 2.0 permite uso comercial, pero los pesos derivan de DINOv2 de Meta y heredan sus condiciones; conviene revisar la licencia original de DINOv2 antes de un despliegue comercial.
- No se publican versiones cuantizadas ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/jacob-prince/dinov2-robust
- Repositorio de código, ajustes de entrenamiento, scripts de evaluación y figuras: https://github.com/jacob-prince/dinov2-robust
- DINOv2 original (Meta): https://github.com/facebookresearch/dinov2
