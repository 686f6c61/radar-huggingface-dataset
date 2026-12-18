# LaaGee/laagee-content-moderation-model

## Resumen

LaaGee Content Moderation Model es un clasificador de imagenes multiclase orientado a moderacion de contenido, desarrollado por LaaGee. Utiliza como backbone `convnext_tiny.fb_in22k_ft_in1k` en precision FP16 y clasifica imagenes en cuatro categorias de riesgo: `drugs_illicit`, `weapons_dangerous`, `nsfw_explicit` y `violence_gore`. El objetivo declarado es marcar subidas sospechosas para revision humana de cumplimiento normativo, no sustituir la decision final de un moderador.

El modelo se distribuye a traves de la libreria `timm` con licencia Apache 2.0 y un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace ligero y facil de desplegar en infraestructura de moderacion. Con un Macro-F1 de 82,61 % en el conjunto de test, ofrece un rendimiento razonable dentro de la familia ConvNeXt-Tiny, aunque no se han publicado detalles sobre el dataset de entrenamiento, la composicion de clases ni el proceso de evaluacion.

Su relevancia actual radica en la necesidad creciente de filtros automatizados de contenido en plataformas UGC (contenido generado por usuarios), donde un clasificador ligero de cuatro etiquetas permite priorizar colas de revision humana sin incurrir en los costes de modelos multimodales de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Tiny (`convnext_tiny.fb_in22k_ft_in1k`) |
| Parametros totales | no disponible (ConvNeXt-Tiny estandar: ~28,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, clasificacion de imagen) |
| Tipos de cuantizacion | FP16 (unica precision indicada en la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos `timm` (compatible con safetensors/PyTorch via `timm`) |

## Arquitectura y entrenamiento

El modelo emplea una red neuronal convolucional de la familia ConvNeXt, concretamente el checkpoint `convnext_tiny.fb_in22k_ft_in1k` preentrenado en ImageNet-22k y ajustado en ImageNet-1k. Sobre ese backbone se ha realizado un ajuste fino para una tarea de clasificacion multiclase con cuatro etiquetas: `drugs_illicit`, `weapons_dangerous`, `nsfw_explicit` y `violence_gore`. La inferencia se realiza en FP16.

No se dispone de informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el balance de clases, si se aplicaron tecnicas de aumento de datos o si se utilizo alguna estrategia de calibracion de umbrales. Tampoco se documenta si el ajuste fino fue completo o parcial (congelando capas del backbone). La unica metrica publicada es un Macro-F1 de 82,61 % en test, sin desglose por clase ni intervalo de confianza.

## Capacidades

- Clasificacion de imagenes en cuatro categorias de contenido sensible: drogas ilicitas, armas peligrosas, NSFW explicito y violencia/gore.
- Salida multiclase orientada a priorizacion de colas de revision humana ("flags suspicious uploads for human compliance review").
- Integracion directa con el ecosistema `timm` (carga via `timm.create_model` y pesos del repositorio).
- Inferencia en FP16, adecuada para despliegue en GPU de gama media o incluso CPU con latencias aceptables para tamano Tiny.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente visual de clasificacion).
- No se documenta soporte de vision multimodal ni modos de "thinking".

## Casos de uso

- Moderacion previa a publicacion en plataformas UGC: el modelo actua como primer filtro sobre imagenes subidas por usuarios y marca aquellas con probabilidad alta en alguna de las cuatro categorias para revision humana, reduciendo el volumen que llega a los moderadores.
- Clasificacion por lotes en pipelines de ingesta: al ser un ConvNeXt-Tiny en FP16, puede procesarse en batch sobre grandes volumenes de imagenes en GPU consumer, generando etiquetas y scores que alimentan un sistema de triaje.
- Filtrado de datasets de entrenamiento: permite detectar y excluir imagenes con contenido sensible antes de usar un dataset para entrenar otros modelos, evitando contaminacion.
- Auditoria de contenido en marketplaces: marcado de imagenes de producto que puedan contener armas, drogas o contenido explicito, para cumplimiento de politicas de la plataforma.
- Sistema de alertas en redes sociales o foros: integracion como microservicio que devuelve las cuatro probabilidades por imagen y activa alertas cuando se supera un umbral configurable por categoria.
- Pre-filtro en herramientas de moderacion para comunidades: despliegue ligero en un contenedor con `timm` y una GPU pequena, permitiendo a comunidades autoalojadas moderar imagenes sin depender de APIs externas.
- Investigacion en seguridad de contenido: uso como baseline reproducible (checkpoint publico y licencia Apache 2.0) para comparar clasificadores de moderacion en cuatro categorias concretas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (test) | 82,61 % |

No se han publicado resultados desglosados por clase, matrices de confusion, ni comparaciones con otros modelos de moderacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo (ConvNeXt-Tiny ~28,6 M de parametros, ~57 MB de pesos en FP16), mas memoria para batches de imagenes.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en GPUs de datacenter (A100, H100) si se comparte con otros servicios.
- Cabe en GPU consumer y en CPU: al ser un modelo Tiny, la inferencia en CPU es viable para volumenes moderados.
- Opciones de despliegue: carga nativa via `timm` en PyTorch; exportacion a ONNX o TorchScript para servir con ONNX Runtime o Triton; no se documenta soporte de llama.cpp, vLLM, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LaaGee Content Moderation Model | ConvNeXt-Tiny | ~28,6 M (backbone) | Imagen (resolucion no especificada) | Macro-F1 82,61 % (4 clases) | Apache 2.0 | Hugging Face (`timm`) |
| CLIP-based zero-shot moderation | ViT + texto | variable | Imagen + prompt | no disponible | variable | Hugging Face |
| NSFW detection models (p. ej. Falconsai) | ViT/CNN | variable | Imagen | no disponible | variable | Hugging Face |

No se dispone de comparativas publicadas frente a otros clasificadores de moderacion en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publica Macro-F1 global; no hay desglose por clase, por lo que el rendimiento en categorias minoritarias o dificiles (p. ej. `drugs_illicit`) es desconocido.
- No se documenta el dataset de entrenamiento ni su composicion, lo que impide evaluar sesgos de dominio (iluminacion, resolucion, estilo de imagen, sesgos culturales o raciales).
- Riesgo de falsos positivos y falsos negativos en contenido ambiguo; el propio autor indica que el modelo marca subidas sospechosas para revision humana, no que decida de forma autonoma.
- No se especifica la resolucion de entrada ni el preprocesado exacto, lo que puede afectar la reproducibilidad si se usa fuera de `timm`.
- Es un modelo de vision puro: no cubre texto, audio ni video, y no tiene capacidades multilingues.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- No se han publicado curvas de calibracion ni umbrales recomendados por categoria; en produccion sera necesario calibrar umbrales con datos propios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LaaGee/laagee-content-moderation-model
- Backbone de referencia (timm): https://huggingface.co/timm/convnext_tiny.fb_in22k_ft_in1k
- Libreria timm: https://github.com/huggingface/pytorch-image-models
