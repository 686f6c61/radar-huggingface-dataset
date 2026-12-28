# ChangyuLiu/fast-vit-hd

## Resumen

FastViT-HD es un codificador de imágenes (vision encoder) independiente, exportado en BF16 a partir del modelo FastVLM-7B de KamilaMila. El autor, ChangyuLiu, lo publica como un `TimmWrapperModel` de Transformers que envuelve el backbone `fastvit_mci3` de la librería timm, con el objetivo de ofrecer un extractor de características visuales desacoplado del modelo multimodal completo. El modelo resuelve la extracción de representaciones espaciales de imagen para tareas posteriores (retrieval visual, clasificación con cabezales ad-hoc, pipelines multimodales propios) sin necesidad de cargar los 7.000 millones de parámetros del VLM original.

Con 122.749.920 parámetros (unos 122,7 millones) y un peso en repositorio de 0,2 GB, es un modelo ligero orientado a inferencia eficiente. Acepta entradas de 1024 × 1024 píxeles y devuelve un mapa de características espacial con 3072 canales y 16 × 16 posiciones. Su relevancia actual radica en que permite reutilizar el encoder visual de FastVLM dentro de arquitecturas propias bajo un contrato de API estándar de Transformers, aunque su licencia Apple AMLR y la ausencia de documentación de entrenamiento limitan su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer hibrido (backbone FastViT `fastvit_mci3` de timm, con convoluciones reparameterizables y atención) |
| Parametros totales | 122.749.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 1024 × 1024 píxeles, salida de 16 × 16 posiciones) |
| Tipos de cuantizacion | BF16 (formato de exportacion); no se documentan otros |
| Idiomas soportados | no disponible (es un codificador visual sin salida de texto) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

FastViT-HD no es un modelo entrenado desde cero, sino una exportación independiente del subcomponente visual de KamilaMila/FastVLM-7B. El backbone es `fastvit_mci3` de timm, una arquitectura FastViT basada en bloques híbridos de convolución y atención con reparameterización en inferencia, que procesa la imagen a 1024 × 1024 píxeles y produce un mapa de características de 16 × 16 ubicaciones con 3072 canales por posición. El modelo se carga en Transformers como `TimmWrapperModel` y se acompaña de un `preprocessor_config.json` que replica los ajustes de redimensionado, recorte y normalización definidos en `pretrained_cfg` dentro de `config.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el backbone recibió ajuste fino posterior dentro de FastVLM-7B o durante la exportación. Tampoco se documenta si hubo técnicas de alineación (RLHF, DPO) ni innovaciones específicas más allá del propio diseño FastViT y su empaquetado como modelo aislado.

## Capacidades

- Extracción de características visuales: devuelve un mapa espacial de 16 × 16 posiciones con 3072 canales, adecuado para tareas de retrieval, segmentación o clasificación con cabezales externos.
- Compatibilidad con la API de Transformers vía `TimmWrapperModel` y `TimmWrapperImageProcessor`, con carga explícita del `preprocessor_config.json`.
- Entrada de imagen RGB de 1024 × 1024 píxeles con redimensionado y normalización gestionados por el procesador incluido.
- Exportado en BF16, con opción de cargar en el dtype nativo mediante `dtype="auto"`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües al no ser un modelo de lenguaje.
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documentan capacidades de audio, vídeo ni visión temporal.

## Casos de uso

- Recuperación de imágenes por similitud (image retrieval): extraer el mapa de 3072 × 16 × 16 y agregarlo con pooling global para construir un índice vectorial en bases de imágenes; el encoder ligero (122,7 M) permite indexar grandes catálogos con coste computacional bajo.
- Etiquetado y clasificación de imágenes con cabezales externos: congelar el encoder y entrenar un cabezal lineal o ligero sobre las representaciones de 3072 canales para dominios específicos (radiología, inspección industrial, moda).
- Preprocesado en pipelines multimodales propios: sustituir el encoder visual de un VLM personalizado usando este peso como base congelada o inicialización, al ser el mismo backbone que emplea FastVLM-7B.
- Detección y segmentación espacial: el mapa de 16 × 16 posiciones se puede pasar a un decodificador tipo FPN o SegFormer para tareas densas; la resolución de 1024 px ofrece granularidad suficiente para objetos medianos.
- Búsqueda visual en catálogos de comercio electrónico: indexación vectorial de productos para búsqueda "por imagen" con embeddings reproducibles y sin dependencia de un VLM completo.
- Filtrado y deduplicación de datasets de imágenes a gran escala: calcular embeddings y agrupar por similitud coseno para eliminar duplicados o muestrear subconjuntos diversos antes de entrenar otros modelos.
- Verificación de calidad visual en pipelines de datos sintéticos: comparar embeddings generados con el encoder para detectar derivas entre lotes o imágenes corruptas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 0,3-0,5 GB para los pesos (122,7 M × 2 bytes ≈ 245 MB) más la activación de imagen 1024 × 1024; estimación práctica de 1-2 GB para un batch pequeño.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB, incluidas RTX 3050, RTX 3060, RTX 4070, RTX 4090; también A100 y H100 para lotes grandes.
- Cabe en GPU consumer: sí, en prácticamente todo el rango actual (incluso iGPU modernas con 6-8 GB compartidos).
- Opciones de despliegue: Transformers con timm (camino documentado), exportación a ONNX o TorchScript, y despliegue en Hugging Face Inference Endpoints por la compatibilidad con endpoints indicada en los tags. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder visual).
- Latencia y throughput estimados: no disponibles. El tamaño del modelo sugiere decenas de milisegundos por imagen en una RTX 4090, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FastViT-HD (este) | 122,7 M | 1024 × 1024 → 16 × 16 × 3072 | image-feature-extraction | apple-amlr | Hugging Face |
| SigLIP (ViT-B) | ~86 M (encoder) | 224-384 px | vision encoder con alineacion texto-imagen | Apache 2.0 (variantes) | Hugging Face, timm |
| DINOv2 (ViT-B) | ~86 M | 224-518 px | extraccion de features auto-supervisada | Apache 2.0 (mayoritariamente) | Hugging Face, torch.hub |
| FastVLM-7B (origen) | ~7.000 M | multimodal | VLM completo | apple-amlr | Hugging Face |

Comparado con SigLIP y DINOv2, FastViT-HD ofrece una resolución de entrada mayor (1024 px frente a 224-518) y un tamaño de embed por posicion elevado (3072 canales), lo que resulta util para tareas densas, pero carece de benchmarks publicados y de documentacion de entrenamiento que permitan validar su calidad frente a esos modelos. Su principal ventaja frente al FastVLM-7B original es el coste computacional: ~57 veces menos parametros al separar solo el encoder visual.

## Limitaciones y advertencias

- Licencia Apple Machine Learning Research Model License Agreement (apple-amlr): no es una licencia permisiva estándar; debe revisarse el archivo `LICENSE` del repositorio y, probablemente, requiere autorización para uso comercial. No asumir uso productivo sin revisión legal.
- No hay documentación del proceso de entrenamiento, del dataset empleado ni del ajuste fino recibido dentro de FastVLM-7B; el rendimiento en dominios concretos es impredecible sin evaluación previa.
- Ausencia total de benchmarks publicados: cualquier decisión de uso debería basarse en una evaluación propia con datos representativos del dominio objetivo.
- Es un encoder puro: no genera texto ni razona; no debe usarse para tareas que requieran comprensión semántica sin un modelo downstream.
- Requiere `timm` instalado y un cuidado por parte del usuario en cargar explícitamente el `preprocessor_config.json`; un mal ajuste de las rutas provoca desnormalización y features degradadas silenciosamente.
- La salida tiene resolución espacial fija de 16 × 16: tareas de detección con objetos pequeños pueden requerir interpolación o decodificadores específicos.
- Sesgos conocidos: no disponibles (no se documentan bias experiments ni sesgos sobre el dataset de origen).
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto), pero sí puede producirse degradación silenciosa de features por falta de documentación del dominio de entrenamiento.
- El repositorio sólo registra 41 descargas y 0 likes a la fecha de actualización (2026-12-25), lo que indica que es un modelo con escaso uso y validación por la comunidad.

## Enlaces

- [ChangyuLiu/fast-vit-hd en Hugging Face](https://huggingface.co/ChangyuLiu/fast-vit-hd)
- [KamilaMila/FastVLM-7B (modelo base)](https://huggingface.co/KamilaMila/FastVLM-7B)
- [LICENSE del repositorio (Apple AMLR)](https://huggingface.co/ChangyuLiu/fast-vit-hd/blob/main/LICENSE)
- [Paper de FastVLM (Apple) - referencia del modelo base](https://arxiv.org/abs/22.09281) — no verificado en la búsqueda, enlace de referencia al modelo base
- [timm: librería de backbones FastViT](https://github.com/huggingface/pytorch-image-models)
