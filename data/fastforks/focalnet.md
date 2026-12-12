# fastforks/focalnet

## Resumen

FocalNet es una arquitectura de clasificación de imágenes jerárquica presentada por Yang et al. en 2022 que sustituye la autoatención de los transformers visuales por un mecanismo de "modulación focal": pilas de convoluciones depthwise con agregación mediante compuertas. El resultado es un modelo que conserva la capacidad de modelar contexto global de un ViT, pero con un coste computacional más cercano al de una CNN, lo que lo hace atractivo para despliegues de visión por computador con requisitos estrictos de latencia.

La ficha que nos ocupa, `fastforks/focalnet`, no es un modelo entrenado por su autor, sino una *model card* de integración: el repositorio no aloja pesos. La librería `fastforks` descarga los pesos originales publicados por el equipo de `timm` en Hugging Face y verifica su integridad mediante SHA-256 antes de cargarlos. Se ofrecen seis variantes (tiny, small y base, cada una en configuración LRF y SRF) entrenadas sobre ImageNet-1k y con licencia MIT, lo que permite uso comercial.

El interés práctico de esta ficha reside en los datos de rendimiento que aporta: tiempos de inferencia, memoria pico y aceleraciones con los backends `portable` y `kernels` sobre una RTX 5060 Ti de 16 GB, además de comparativas con `torch.compile` y TensorRT. Es material útil para quien evalúe FocalNet como backbone de clasificación en producción, aunque conviene tener presente que el proyecto se etiqueta explícitamente como "experimental".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FocalNet (jerárquica con modulación focal en lugar de autoatención) |
| Parametros totales | no disponible (variantes tiny, small y base; cifras concretas no publicadas en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (visión; entrada fija de 224x224) |
| Tipos de cuantizacion | fp32 (original) y fp16 (probado en portable y kernels); otras no disponibles |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | MIT (pesos y modelo); código original Apache-2.0 |
| Formato de pesos | safetensors (alojados en repos `timm`; no incluidos en este repo) |

## Arquitectura y entrenamiento

FocalNet abandona la autoatención multi-cabeza de los ViT y la reemplaza por *focal modulation*: en cada bloque se apilan convoluciones depthwise con distintos campos receptivos y se combinan mediante compuertas (gating) que actúan como mecanismo de agregación de contexto. La red mantiene una estructura jerárquica por etapas, con resolución espacial decreciente, lo que la asemeja a una CNN moderna pero con capacidad de modelar dependencias de largo alcance. Existen dos configuraciones: SRF (campo receptivo pequeño) y LRF (campo receptivo grande), que ajustan el alcance de la modulación focal.

Los pesos disponibles han sido entrenados sobre ImageNet-1k (ILSVRC 2012) para clasificación en 1000 clases, según la información de la model card. No se detallan en la documentación proporcionada el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet-1k, ni si se aplicaron fases de ajuste fino con RLHF/DPO (no aplicable en clasificación). El código de referencia es el de `pytorch-image-models` (timm) en el commit `0df212b369a5`, y la implementación de kernels para el backend `kernels` se publica en el repo `fastforks/kernels`.

## Capacidades

- Clasificación de imágenes en ImageNet-1k: salida de logits para 1000 clases.
- Entrada de imagen RGB única con preprocesado fijo: redimensionado de lado corto a 248 y recorte central a 224x224.
- Backends de ejecución: `portable` (PyTorch puro) y `kernels` (kernels optimizados), con verificación de integridad de pesos por SHA-256.
- Compatibilidad con `torch.compile` y exportación a TensorRT (fp16) y ONNX.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador puro.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo.
- No incluye modo "thinking" ni etiquetas think; la salida es exclusivamente `logits`.

## Casos de uso

- Moderación de contenido visual en plataformas: el modelo clasifica imágenes en las 1000 clases de ImageNet y sirve como etapa rápida de triaje antes de modelos más costosos; con 2-5 ms por imagen en GPU y ~0,1-0,2 GiB de memoria pico, permite procesar lotes grandes en tiempo real.
- Etiquetado automático de catálogos de producto: para imágenes de e-commerce que caen en categorías genéricas de ImageNet (animales, objetos, vehículos), FocalNet base ofrece un clasificador listo para usar con licencia MIT y sin necesidad de reentrenamiento.
- Backbone para *fine-tuning* en dominios específicos: la estructura jerárquica y la licencia MIT lo hacen adecuado como extractor de características en pipelines de visión médica, industrial o agrícola, sustituyendo la cabeza de clasificación.
- Filtrado previo en sistemas de visión embebida: las variantes tiny y small caben en GPUs de consumo (0,1 GiB pico en fp16) y permiten descartar imágenes irrelevantes antes de invocar modelos mayores, reduciendo coste energético.
- *Benchmarking* de infraestructura de inferencia: los datos de latencia y memoria de la model card (comparando portable, kernels, torch.compile y TensorRT) permiten usar FocalNet como carga de trabajo de referencia para validar GPUs y stacks de despliegue.
- Detección de duplicados y similitud visual: extrayendo las activaciones intermedias del backbone se pueden construir embeddings de imagen para búsqueda por similitud, con la ventaja de un coste de extracción muy bajo.
- Prototipado rápido en investigación: al no requerir descarga manual de pesos (la librería `fastforks` los obtiene y verifica), se puede integrar en cuadernos y scripts de experimentación con pocas líneas.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks de precisión (top-1/top-5 en ImageNet) para las variantes. Sí se publican métricas de latencia y memoria medidas en una RTX 5060 Ti de 16 GB con entrada 224x224:

| Modelo | Tiempo original fp32 (ms) | Portable (ms) | Kernels (ms) | Aceleración kernels vs original | Memoria pico portable (MiB) |
|---|---|---|---|---|---|
| focalnet_base_lrf.ms_in1k | 18,0 | 15,5 | 5,44 | 3,3x | 212 |
| focalnet_base_srf.ms_in1k | 17,1 | 14,2 | 4,99 | 3,4x | 211 |
| focalnet_small_lrf.ms_in1k | 16,8 | 15,8 | 4,18 | 4,0x | 136 |
| focalnet_small_srf.ms_in1k | 15,9 | 14,0 | 3,73 | 4,3x | 136 |
| focalnet_tiny_lrf.ms_in1k | 8,92 | 8,07 | 2,39 | 3,7x | 95 |
| focalnet_tiny_srf.ms_in1k | 8,39 | 7,36 | 2,19 | 3,8x | 95 |

Con `torch.compile` y TensorRT se observan mejoras adicionales: por ejemplo, `focalnet_base_lrf` pasa de 15,5 ms en portable a 7,47 ms con compile y 2,08 ms con TensorRT fp16; los kernels alcanzan 5,44 ms. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K no aplican; top-1 de ImageNet no está en la información disponible).

## Requisitos de hardware

- VRAM estimada: 0,1 GiB pico para variantes tiny y small en fp16; 0,2 GiB pico para variantes base en fp16 (medido en RTX 5060 Ti 16 GB).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; probado en RTX 5060 Ti. Para TensorRT fp16 se recomienda RTX 4090, A100 o H100 si se busca máximo throughput.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPUs de 4 GB o más; incluso en iGPU o CPU con backend portable.
- Opciones de despliegue: librería `fastforks` (backends portable y kernels), `torch.compile`, exportación ONNX y TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a clasificación de imágenes).
- Latencia y throughput: 2,19-5,44 ms por imagen con kernels en RTX 5060 Ti; 7,36-15,5 ms con portable; 2,08-7,47 ms con compile/TensorRT según variante. El arranque (carga de pesos) oscila entre 0,36 y 3,85 s según backend y variante.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FocalNet (tiny/small/base) | Focal modulation jerárquica | no disponible | 224x224 | MIT | Pesos en `timm`, integración en `fastforks` |
| ViT-B/16 (timm) | Transformer visual plano | ~86 M | 224x224 | Apache-2.0 | Pesos en `timm` |
| ConvNeXt (tiny/small/base) | CNN moderna jerárquica | no disponible en esta ficha | 224x224 | MIT/Apache-2.0 según variante | Pesos en `timm` |
| Swin Transformer (tiny/small/base) | Transformer jerárquico con ventanas | no disponible en esta ficha | 224x224 | MIT | Pesos en `timm` |

No se dispone de datos de precisión comparativos en la información proporcionada; la comparativa se limita a arquitectura, licencia y disponibilidad. Para una evaluación rigurosa frente a ViT, ConvNeXt o Swin sería necesario consultar los resultados de ImageNet publicados en el paper original de FocalNet, que no se incluyen aquí.

## Limitaciones y advertencias

- Proyecto experimental: la propia model card etiqueta el tier como "experimental"; no debe asumirse estabilidad de API ni de kernels para producción crítica.
- El repositorio no contiene pesos: depende de la disponibilidad de los repos `timm` enlazados y de la verificación SHA-256; si un peso cambia o se retira, la carga falla.
- Sesgos: al entrenarse solo con ImageNet-1k, hereda los sesgos de esa base de datos (representación desigual de clases, sesgos geográficos y culturales en las imágenes).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de distribución.
- Limitaciones de entrada: solo admite imágenes RGB de 224x224 tras un preprocesado fijo; no soporta resoluciones variables ni otras modalidades.
- Restricciones de licencia: los pesos son MIT y permiten uso comercial, pero el código original se distribuye como Apache-2.0 y la model card advierte que se trata de un paquete de uso de investigación; conviene revisar las cadenas de licencia antes de cualquier otro uso.
- Idiomas: no aplica; el modelo no procesa texto.
- Para producción, verificar la reproducibilidad de los kernels y el comportamiento de `torch.compile`/TensorRT en la GPU objetivo, ya que las métricas publicadas corresponden a una única RTX 5060 Ti.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/fastforks/focalnet
- Repositorio de código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend `kernels`: https://huggingface.co/fastforks/kernels
- Código original (timm, commit 0df212b369a5): https://github.com/huggingface/pytorch-image-models
- Pesos `focalnet_base_lrf.ms_in1k`: https://huggingface.co/timm/focalnet_base_lrf.ms_in1k
- Pesos `focalnet_base_srf.ms_in1k`: https://huggingface.co/timm/focalnet_base_srf.ms_in1k
- Pesos `focalnet_small_lrf.ms_in1k`: https://huggingface.co/timm/focalnet_small_lrf.ms_in1k
- Pesos `focalnet_small_srf.ms_in1k`: https://huggingface.co/timm/focalnet_small_srf.ms_in1k
- Pesos `focalnet_tiny_lrf.ms_in1k`: https://huggingface.co/timm/focalnet_tiny_lrf.ms_in1k
- Pesos `focalnet_tiny_srf.ms_in1k`: https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k
- Evidencia de licencia (README de `timm/focalnet_tiny_srf.ms_in1k`): https://huggingface.co/timm/focalnet_tiny_srf.ms_in1k/blob/de75c3a73e9ed84fee554a7138d4bac119751645/README.md
- Hashes completos en `card.toml`: https://github.com/kleinicke/fastforks/blob/main/src/fastforks/classification/models/focalnet/card.toml
