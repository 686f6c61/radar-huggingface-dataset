# BrantleyRob/River-1-Base-NVFP4-MXFP8

## Resumen

River-1 Base NVFP4-MXFP8 es una version cuantizada del modelo fundacional River-1 Base de River AI Inc., publicada por el usuario BrantleyRob en Hugging Face. Se trata de un transformer de tipo Mixture of Experts (MoE) con aproximadamente 2,11 billones (2.110.923.963.801) de parametros totales, que reduce el peso del modelo original de 5,32 TB a unos 2,35 TB mediante cuantizacion mixta NVFP4 y MXFP8 para GPU NVIDIA.

El modelo esta pensado exclusivamente para GPUs NVIDIA con capacidades de cuantizacion de cuarta generacion (FP4) y formato microscaling FP8. La model card indica que su salida deberia coincidir con la del modelo original, aunque el autor no ha podido verificar esa equivalencia sobre el modelo completo por falta de hardware y solo ha probado el codigo con una version reducida.

Su relevancia actual es limitada pero ilustrativa: muestra como los modelos MoE de escala frontera (trillones de parametros) estan empezando a distribuirse en formatos de baja precision para clusters de GPU Blackwell, a costa de un ecosistema de despliegue todavia inmaduro (no hay soporte en vLLM, SGLang ni llama.cpp).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), con bloques denominados "engram" e implementacion `custom_code` |
| Parametros totales | 2.110.923.963.801 (~2,11 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante NVIDIA) y MXFP8 (8 bits de punto flotante microscaling) en esquema mixto; el repositorio pesa ~2,35 TB frente a los 5,32 TB del modelo base |
| Idiomas soportados | no disponible |
| Licencia | River-1 Open Model License Agreement (licencia "other", Copyright © River AI Inc.) |
| Formato de pesos | safetensors, con `trust_remote_code=True` y libreria transformers (probado con transformers 5.11.0) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada de `riverai-org/River-1-Base`, un transformer MoE con 2,11 billones de parametros totales. La estructura, segun el codigo de ejemplo de la model card, presenta 51 capas de aproximadamente 28 GB cada una y 11 capas de aproximadamente 40 GB, ademas de tablas de embedding (`token_embed`, `embed`, `output_proj`, `final`) y tablas muy grandes asociadas a ciertos bloques denominados "engram" (las capas 1 y 30 contienen una tabla de este tipo que no cabe en GPU y debe residir en RAM del sistema).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o entrenamiento posterior. Tampoco se ha publicado el ratio de expertos activos ni detalles del enrutamiento.

La innovacion tecnica del repositorio es la cuantizacion: combina NVFP4 (formato de 4 bits nativo de las GPU NVIDIA Blackwell, como B300) con MXFP8 (formato de 8 bits con escalado por bloques) para reducir el peso a menos de la mitad. El codigo de inferencia proporcionado hace reparto manual de capas por GPU con `device_map` y requiere `trust_remote_code=True`.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion (es un modelo base, no instruido ni alineado para chat).
- Razonamiento y conocimiento general en la medida que corresponda al modelo fundacional del que deriva, aunque no esta documentado.
- Capacidad MoE con enrutamiento disperso, segun los tags `moe` del Hub.
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta soporte de thinking mode, vision, audio ni otras modalidades.
- Multilingue: no disponible (los metadatos del Hub no listan idiomas).
- Inferencia cuantizada en baja precision (FP4/FP8) sobre GPU NVIDIA Blackwell con `transformers` y `torch`.

## Casos de uso

- Investigacion sobre cuantizacion de modelos MoE a escala de trillones de parametros: el repo permite estudiar el impacto de NVFP4 y MXFP8 en la calidad de salida frente al modelo base de 5,32 TB, siempre que se tenga hardware para ambas versiones.
- Experimentos de despliegue multi-GPU en clusters NVIDIA B300: el ejemplo de `device_map` sirve como plantilla para repartir capas heterogeneas (28 y 40 GB) y ubicar tablas "engram" en RAM, util en entornos con 8 GPU y 512 GB de RAM.
- Generacion de texto base para tareas de completado y perplejidad: el modelo puede usarse con `do_sample=False` para evaluaciones deterministas de continuacion de texto y comparativas de calidad frente al original.
- Punto de partida para fine-tuning posterior en entornos con presupuesto de memoria inferior al del modelo original, ya que reduce el peso de 5,32 TB a 2,35 TB.
- Validacion de pipelines de inference en `transformers` con modelos `custom_code`, util para proyectos que necesitan adaptar el codigo de reparto de capas antes de migrar a motores de produccion.
- Benchmark academico de formatos FP4 frente a FP8 en modelos MoE de gran escala, comparando latencia, memoria y fidelidad de la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que "la salida deberia coincidir con la original", pero no aporta metricas, y el autor indica que solo ha probado el codigo con una version reducida del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 TB en total entre GPUs (el autor sugiere 8x NVIDIA B300). Las tablas "engram" de las capas 1 y 30 deben permanecer en RAM del sistema.
- RAM del sistema: al menos 512 GB.
- Almacenamiento: 2,4 TB de disco para el repositorio (~2,35 TB de pesos).
- GPUs recomendadas: NVIDIA Blackwell con soporte nativo de FP4 (B300). No es ejecutable en A100, H100 ni RTX 4090, que no disponen de NVFP4.
- No cabe en GPU consumer.
- Opciones de despliegue: unicamente `transformers` (probado con 5.11.0), `torch` y `accelerate`, con `trust_remote_code=True`. El autor advierte explicitamente de que no funciona todavia en vLLM, SGLang ni llama.cpp.
- Latencia y throughput: no disponibles. El autor describe el codigo de ejemplo como lento.
- Dependencias indicadas: `pip install torch transformers==5.11.0 accelerate numpy`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| River-1 Base NVFP4-MXFP8 | 2,11 B totales | no disponible | NVFP4 + MXFP8 (~2,35 TB) | River-1 Open Model License | Hugging Face, transformers |
| River-1 Base (original) | no disponible | no disponible | no cuantizado (5,32 TB) | River-1 Open Model License | Hugging Face, riverai-org |
| Otros MoE cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (MoE de escala frontera cuantizados en FP4/FP8) en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta disenado para chat ni para seguir instrucciones, solo para continuar texto.
- El codigo de inferencia solo ha sido probado por el autor sobre una version reducida del modelo; pueden aparecer errores en el modelo completo.
- Sin soporte en los motores de despliegue habituales (vLLM, SGLang, llama.cpp), lo que limita su uso en produccion.
- Requiere hardware muy especifico (GPU NVIDIA Blackwell, ~2 TB de VRAM total, 512 GB de RAM, 2,4 TB de disco), fuera del alcance de equipos individuales.
- Licencia "other" (River-1 Open Model License Agreement): existen restricciones que deben revisarse antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- Riesgo de alucinacion no evaluado ni documentado; el modelo no incluye mitigaciones publicadas.
- No hay informacion sobre sesgos, idiomas efectivamente soportados ni calidad en tareas concretas.
- La cuantizacion a FP4 puede degradar la precision respecto al modelo original, aunque el autor afirme que la salida deberia coincidir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrantleyRob/River-1-Base-NVFP4-MXFP8
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
- Licencia: archivo `LICENSE` en el repositorio del modelo (River-1 Open Model License Agreement, Copyright © River AI Inc.)
