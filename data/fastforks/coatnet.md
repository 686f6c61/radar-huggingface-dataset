# fastforks/coatnet

## Resumen

CoAtNet (fastforks) es una ficha de integración para el ecosistema de inferencia `fastforks` que expone la familia de modelos CoAtNet, una arquitectura híbrida de visión por computador propuesta por Dai et al. en 2021 y publicada originalmente en `pytorch-image-models` (timm). Este repositorio no aloja pesos: actúa como punto de entrada que descarga los pesos de los repositorios oficiales de `timm` en Hugging Face y verifica su integridad mediante SHA-256. La tarea soportada es clasificación de imágenes sobre ImageNet-1k, con salida de logits por clase.

La relevancia de esta ficha reside en que unifica diez variantes de CoAtNet (desde `nano` hasta `coatnet_2`, con y sin Relative Multi-Layer Perceptron) bajo una interfaz común con dos backends (`portable` y `kernels`), facilitando la evaluación y el despliegue reproducible. CoAtNet combina etapas convolucionales MBConv con etapas transformer con sesgo de posición relativa, un diseño que busca aunar la eficiencia inductiva de las CNN con la capacidad de atención global de los transformers.

El modelo está orientado a clasificación de imágenes, no a generación de texto ni a tareas multimodales. Su licencia Apache-2.0 y la disponibilidad de pesos en safetensors lo hacen apto para uso comercial, aunque el autor advierte que la ficha se clasifica como "experimental" y recomienda revisar las condiciones antes de usos distintos de la investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida CNN-transformer (MBConv + etapas transformer con sesgo de posición relativa) |
| Parametros totales | no disponible (depende de la variante; no se especifica por variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen fija 224x224 o 384x384 según variante) |
| Tipos de cuantizacion | no disponible (la ficha menciona fp16 en pruebas; no detalla otras) |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache-2.0 (código y pesos de las variantes listadas; uso comercial permitido) |
| Formato de pesos | safetensors |
| Tarea | image-classification |
| Clases de salida | 1000 (ImageNet-1k) |
| Backends | portable, kernels |
| Entrada | una imagen RGB (224x224 o 384x384 según variante) |
| Salida | logits por clase ImageNet-1k |

## Arquitectura y entrenamiento

CoAtNet sigue el diseño de Dai et al. (2021): una pila de etapas convolucionales MBConv seguidas de etapas transformer con atención y sesgo de posición relativa. Las variantes con sufijo `rmlp` incorporan Relative Multi-Layer Perceptron, una modificación que mejora la eficiencia y el rendimiento de las capas feed-forward en el bloque transformer. Las variantes `rw` corresponden a las configuraciones de timm con pesos preentrenados en ImageNet-1k (`sw_in1k`) o preentrenados en ImageNet-12k y afinados en ImageNet-1k (`sw_in12k_ft_in1k`).

El entrenamiento se realizó sobre ImageNet-1k (ILSVRC 2012) para las variantes `sw_in1k`, y sobre ImageNet-12k con ajuste fino en ImageNet-1k para las variantes `sw_in12k_ft_in1k`. La ficha no detalla número de tokens, composición del dataset ni si hubo RLHF/DPO (no aplica a un clasificador de imágenes). La innovación técnica destacable es la combinación de convoluciones y atención con sesgo de posición relativa, que reduce el coste computacional frente a un transformer puro de visión manteniendo capacidad de modelado global.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k, devolviendo logits por clase.
- Extracción de características visuales (la salida puede usarse como embedding para tareas posteriores, aunque la ficha no lo documenta explícitamente).
- Inferencia en dos backends: `portable` (portátil, sin dependencias específicas de hardware) y `kernels` (kernels optimizados publicados en `fastforks/kernels`).
- Verificación de integridad de pesos mediante SHA-256 antes de la carga.
- Soporte de precisión fp16 en las pruebas realizadas (RTX 5060 Ti 16 GB).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto ni capacidades multilingües: es un clasificador de imágenes.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Moderación de contenido visual: el modelo clasifica imágenes en categorías ImageNet-1k, útil como primer filtro en pipelines de revisión de contenido para detectar clases sensibles antes de un análisis más profundo.
- Etiquetado automático de datasets: dado su bajo consumo de VRAM (0,1-0,2 GiB en fp16 según la ficha), permite preetiquetar grandes volúmenes de imágenes en una sola GPU consumer, reduciendo el coste de anotación manual.
- Clasificación en dispositivos de borde: las variantes `nano` y `coatnet_0` caben en GPUs de gama baja y en entornos con presupuesto de memoria reducido, lo que las hace adecuadas para aplicaciones de visión en tiempo real en hardware limitado.
- Investigación en arquitecturas híbridas: sirve como línea base reproducible para comparar CNN puras, transformers de visión y diseños híbridos en tareas de clasificación, gracias a la verificación SHA-256 y a la disponibilidad de diez variantes.
- Pipeline de búsqueda visual: los logits o características intermedias pueden alimentar sistemas de recuperación de imágenes por similitud, usando la salida del modelo como representación compacta.
- Validación de integridad en producción: el mecanismo de verificación SHA-256 integrado permite garantizar que los pesos desplegados no han sido alterados, un requisito habitual en entornos regulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha no incluye métricas de precisión (top-1, top-5), latencia ni throughput para las variantes. Solo se documentan los picos de memoria observados en pruebas en una RTX 5060 Ti 16 GB con fp16:

| Variante | Entrada | Pico asignado | Pico reservado |
|---|---|---|---|
| coatnet_0_rw_224.sw_in1k | 224x224 | 0,1 GiB | 0,1 GiB |
| coatnet_1_rw_224.sw_in1k | 224x224 | 0,1 GiB | 0,2 GiB |
| coatnet_2_rw_224.sw_in12k_ft_in1k | 224x224 | 0,2 GiB | 0,2 GiB |
| coatnet_nano_rw_224.sw_in1k | 224x224 | 0,1 GiB | 0,1 GiB |
| coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k | 224x224 | 0,1 GiB | 0,2 GiB |
| coatnet_rmlp_1_rw_224.sw_in1k | 224x224 | 0,1 GiB | 0,2 GiB |
| coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k | 224x224 | 0,2 GiB | 0,2 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 0,1-0,2 GiB en fp16 según variante (datos medidos en RTX 5060 Ti 16 GB); en fp32 se desconoce, pero sería aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 1 GiB de VRAM libre; las variantes `nano` y `coatnet_0` funcionan en GPUs consumer de gama baja. Probado en RTX 5060 Ti 16 GB.
- Cabe en GPU consumer: sí, todas las variantes listadas, con margen amplio.
- Opciones de despliegue: el ecosistema `fastforks` con backends `portable` y `kernels`; los pesos son compatibles con `pytorch-image-models` (timm) al proceder de repositorios `timm/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes de este tamaño).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoAtNet (fastforks) | no disponible por variante | imagen 224x224 o 384x384 | Clasificación ImageNet-1k | Apache-2.0 | Pesos en repos `timm/` |
| ConvNeXt (timm) | no disponible | imagen 224x224 | Clasificación ImageNet-1k | Apache-2.0 | Pesos en `timm/` |
| ViT (timm) | no disponible | imagen 224x224 | Clasificación ImageNet-1k | Apache-2.0 | Pesos en `timm/` |
| EfficientNet (timm) | no disponible | imagen 224x224 | Clasificación ImageNet-1k | Apache-2.0 | Pesos en `timm/` |

La comparación cuantitativa de precisión, latencia y número de parámetros entre CoAtNet y estas alternativas no está disponible en la información proporcionada. La ventaja diferencial de esta ficha frente a usar directamente los repos `timm/` es la interfaz unificada de `fastforks`, la verificación SHA-256 integrada y la selección de backend (`portable`/`kernels`).

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre ImageNet-1k, hereda los sesgos de clase y de representación de ese dataset (desequilibrio entre categorías, sesgos geográficos y culturales en las anotaciones).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución o ambiguas.
- Limitaciones de contexto o idioma: la entrada es una imagen RGB de tamaño fijo (224x224 o 384x384 según variante); no admite otras resoluciones sin redimensionado y recorte central, lo que puede perder detalle en imágenes de relación de aspecto extrema.
- Restricciones de licencia: los pesos listados son Apache-2.0 y permiten uso comercial según la tabla de la ficha; sin embargo, el autor clasifica la ficha como "experimental" y recomienda revisar las condiciones antes de usos distintos de la investigación.
- Caveat para producción: el repositorio no aloja pesos; la disponibilidad depende de los repositorios `timm/` enlazados y de la verificación SHA-256. Un cambio en esos repositorios podría romper la carga.
- Solo clasificación: no soporta generación de texto, tool calling, agentes ni tareas multimodales; no debe evaluarse como un modelo de lenguaje.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fastforks/coatnet
- Código de fastforks: https://github.com/kleinicke/fastforks
- Kernels del backend: https://huggingface.co/fastforks/kernels
- Código original (timm): https://github.com/huggingface/pytorch-image-models (commit `0df212b369a5`)
- Pesos variante coatnet_0: https://huggingface.co/timm/coatnet_0_rw_224.sw_in1k
- Pesos variante coatnet_1: https://huggingface.co/timm/coatnet_1_rw_224.sw_in1k
- Pesos variante coatnet_2: https://huggingface.co/timm/coatnet_2_rw_224.sw_in12k_ft_in1k
- Pesos variante coatnet_nano: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k
- Pesos variante coatnet_rmlp_1_rw2: https://huggingface.co/timm/coatnet_rmlp_1_rw2_224.sw_in12k_ft_in1k
- Pesos variante coatnet_rmlp_1_rw: https://huggingface.co/timm/coatnet_rmlp_1_rw_224.sw_in1k
- Pesos variante coatnet_rmlp_2_rw: https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in12k_ft_in1k
- Pesos variante coatnet_rmlp_2_rw (in1k): https://huggingface.co/timm/coatnet_rmlp_2_rw_224.sw_in1k
- Pesos variante coatnet_rmlp_2_rw_384: https://huggingface.co/timm/coatnet_rmlp_2_rw_384.sw_in12k_ft_in1k
- Pesos variante coatnet_rmlp_nano: https://huggingface.co/timm/coatnet_rmlp_nano_rw_224.sw_in1k
- Evidencia de licencia: https://huggingface.co/timm/coatnet_nano_rw_224.sw_in1k/blob/89fb9ccadc876a973c6ff954b089eb6723174c7a/README.md
- Paper original (Dai et al. 2021): no disponible en la información proporcionada
