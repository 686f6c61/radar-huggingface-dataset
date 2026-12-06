# immanuelpeter/Hy4-Flash-Vision

## Resumen

Hy4-Flash-Vision es un componente extraido del modelo multimodal Hy4 flash de Tencent: concretamente la torre de vision (vision tower) y el proyector que conectan las imagenes con el espacio latente del modelo de lenguaje. Lo publica el usuario independiente immanuelpeter como repositorio autonomo, con el objetivo de permitir la extraccion de caracteristicas visuales sin necesidad de cargar el modelo completo. La torre parte de SigLIP 2 So400m de Google, inicializada y extendida a resoluciones nativas de entre 512 y 2048 pixeles.

El interes practico es doble: por un lado, ofrece un encoder visual de 466 millones de parametros (441 tensores, 435 de la torre y 6 del proyector) listo para `transformers` con `trust_remote_code=True`; por otro, sirve como pieza de referencia para quien quiera reutilizar la parte visual de Hy4 flash en pipelines de recuperacion, indexado o clasificacion de imagenes. No es un modelo generativo: su tarea declarada es `image-feature-extraction`.

La relevancia es acotada pero concreta: es un artefacto de ingenieria (exportacion verificada tensor a tensor contra el modelo padre) mas que un modelo nuevo, y su licencia Tencent Hy 1.0 impone condiciones adicionales para grandes proveedores de Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (torre SigLIP 2 So400m) + proyector convolucional |
| Parametros totales | 466.629.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagenes); resoluciones nativas de 512 a 2048 px |
| Tipos de cuantizacion | no disponible (pesos en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License, Version 1.0 (codigo MIT) |
| Formato de pesos | safetensors (model.safetensors, 441 tensores) |

## Arquitectura y entrenamiento

La torre consta de 27 bloques transformer con 1152 dimensiones ocultas, MLP de 4304, 16 cabezas de atencion, parches de 16x16, activacion GELU y posiciones absolutas aprendidas de 128x128. El proyector aplica RMSNorm, una `Conv2d(1152, 4608, kernel 2, stride 2)`, GELU y una `Conv2d(4608, 3072, kernel 1)`, ademas de un token `image_newline` aprendido por fila. A 512 px la salida es de 1024 tokens de torre (1152-d), 256 tokens fusionados (4608-d) y 256 tokens proyectados (3072-d) mas 16 tokens de salto de linea.

No se documenta en la informacion disponible el volumen de datos de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el modelo hereda los pesos de Hy4 flash de Tencent, que a su vez inicializo la torre desde SigLIP 2 So400m. La innovacion destacable es la extension a resoluciones nativas de hasta 2048 px y la verificacion de paridad: los 441 tensores se comparan con `torch.equal` contra el padre fijado y las salidas de forward se contrastan con la referencia `hy_v4_flash` en el PR #50903 de Transformers.

## Capacidades

- Extraccion de caracteristicas visuales (embeddings) a partir de imagenes, con salida en 3072 dimensiones por token proyectado.
- Procesamiento a resoluciones nativas variables entre 512 y 2048 px, sin reescalado fijo obligatorio.
- Generacion de tokens visuales estructurados por filas mediante el token `image_newline`, pensados para alimentar un decoder multimodal.
- Integracion con `transformers` via `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Uso como encoder congelado en pipelines de retrieval, clasificacion o grounding visual.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso por si mismo: es exclusivamente un modulo visual.
- Capacidades multilingues: no disponibles (no procesa texto).

## Casos de uso

- Indexado y busqueda de imagenes: generar embeddings de 3072-d por token y agregarlos para construir un indice vectorial; el encoder esta disenado para extraccion de caracteristicas y funciona como modelo congelado en pipelines de retrieval.
- Clasificacion de imagenes de alta resolucion: al aceptar entradas nativas de hasta 2048 px, permite clasificar documentos escaneados, radiografias o capturas de pantalla sin perder detalle por reescalado.
- Preprocesado para un VLM completo: usar la torre y el proyector como etapa visual de un pipeline que alimente un LLM, replicando la ruta de Hy4 flash sin cargar los pesos de lenguaje.
- Moderacion de contenido visual: extraer caracteristicas y entrenar una cabeza lineal ligera para detectar categorias prohibidas en imagenes subidas por usuarios.
- Analisis de documentos y formularios: los tokens por fila (`image_newline`) preservan la estructura espacial, util para tareas de layout y extraccion de campos.
- Investigacion en alineacion vision-lenguaje: servir de base reproducible para experimentos que comparen proyectores o estrategias de fusion, al ser un export verificado del modelo padre.
- Benchmarking de torres visuales: el repositorio incluye scripts de paridad y exportacion reutilizables para validar otras torres extraidas de modelos multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es la comprobacion de paridad tensor a tensor (`torch.equal` sobre 441 tensores) y la comparacion de salidas de forward contra la referencia `hy_v4_flash` de Transformers.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en BF16 para los 466 M de parametros, mas memoria de activaciones que escala con la resolucion (a 2048 px el numero de tokens crece de forma cuadratica respecto a 512 px).
- GPU recomendadas: cualquier GPU con al menos 8 GB para resoluciones moderadas; A100 o H100 para lotes grandes a 2048 px.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente a 512 px.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (ruta oficial); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un encoder visual estas herramientas no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-Flash-Vision | 466 M | 512-2048 px nativo | Extraccion de caracteristicas visuales | Tencent Hy 1.0 | Hugging Face (repo de terceros) |
| google/siglip2-so400m-patch14-384 | ~400 M | 384 px fijo | Vision-lenguaje (contrastivo) | Apache 2.0 | Hugging Face oficial |
| tencent/Hy4-flash | no disponible | no disponible | Modelo multimodal completo | Tencent Hy 1.0 | Hugging Face oficial |

La comparacion con SigLIP 2 So400m es la mas directa porque Hy4-Flash-Vision se inicializa desde el; la diferencia clave es la extension a resoluciones nativas mayores y el proyector especifico de Hy4. Frente a Hy4-flash completo, este repositorio solo contiene la parte visual.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni respuestas; usarlo para tareas de VLM requiere aportar el decoder de lenguaje por separado.
- Al ser un export de terceros (immanuelpeter), no cuenta con el respaldo oficial de Tencent; la trazabilidad depende del manifiesto de exportacion y del commit fijado.
- La licencia Tencent Hy 1.0 incluye en su seccion 10 terminos adicionales para grandes negocios de Model-as-a-Service, lo que puede restringir el uso comercial a escala; revisar el archivo LICENSE antes de desplegar.
- El codigo es MIT, pero los pesos no; la atribucion se detalla en NOTICE.
- Riesgo de sesgos y alucinacion visual heredado de SigLIP 2 y de los datos de entrenamiento de Hy4 flash, no documentados en la informacion disponible.
- Sin datos publicados de benchmarks, no es posible estimar su calidad frente a alternativas en tareas concretas.
- El coste computacional crece con la resolucion: a 2048 px el numero de tokens visuales es muy superior al de 512 px, lo que puede desbordar la ventana del decoder aguas abajo.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; auditar `modeling_hy4_flash_vision.py` antes de usarlo en produccion.

## Enlaces

- Repositorio del modelo: https://huggingface.co/immanuelpeter/Hy4-Flash-Vision
- Modelo padre: https://huggingface.co/tencent/Hy4-flash
- Torre base: https://huggingface.co/google/siglip2-so400m-patch14-384
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/hy4.py
- Script de exportacion: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/hy4.py
- PR de referencia en Transformers: https://github.com/huggingface/transformers/pull/50903
