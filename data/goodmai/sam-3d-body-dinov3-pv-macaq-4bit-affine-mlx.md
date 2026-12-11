# goodmai/sam-3d-body-dinov3-PV-MACaQ-4bit-Affine-MLX

## Resumen

SAM-3D-Body DINOv3 es un modelo de reconstruccion 3D de cuerpo y manos humanas a partir de una imagen, construido sobre el backbone DINOv3 y orientado a la recuperacion de malla y pose. Esta ficha describe una variante cuantizada publicada por el usuario goodmai: `sam-3d-body-dinov3-PV-MACaQ-4bit-Affine-MLX`, un checkpoint de 1.121.020.690 parametros (aproximadamente 1,12 mil millones) convertido a 4 bits con una tecnica propietaria de cuantizacion afin por bloques (PV-MACaQ) y empaquetado en formato MLX para su ejecucion en Apple Silicon.

El modelo resuelve el problema de estimacion de malla corporal y de manos en 3D a partir de una unica imagen, una tarea relevante en captura de movimiento, animacion, realidad aumentada y analisis biomecanico. La relevancia de esta publicacion concreta no reside en el modelo base, sino en la compresion: reduce el checkpoint original de 2,61 GB a 0,84 GB (factor 3,11x) manteniendo una relacion senal-ruido de cuantizacion (SQNR) media de 21,57 dB, lo que la hace desplegable en equipos con memoria unificada limitada.

La variante emplea cuantizacion afin de 4 bits con bloques de 64 y 32 elementos, preescalado mediante transformada de Walsh-Hadamard y un paso de refinamiento (PV-polish). Los pesos se distribuyen en un unico shard safetensors y la libreria de inferencia es MLX. No se han publicado datos sobre licencia, idiomas ni benchmarks de calidad de reconstruccion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv3 para image-to-3D (model_type `sam3d_body_dinov3`) |
| Parametros totales | 1.121.020.690 (aproximadamente 1,12 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PV-MACaQ 4-bit Affine (bloques g64/g32, Walsh-Hadamard pre_scale, PV-polish); checkpoint base en BF16 |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), 1 shard, 0,84 GB |

## Arquitectura y entrenamiento

El modelo base es SAM-3D-Body DINOv3, un sistema de recuperacion de malla y pose corporal y de manos en 3D que emplea DINOv3 como extractor de caracteristicas visuales. La arquitectura combina el backbone transformer de DINOv3 con cabeceras de regresion para parametros de cuerpo y manos. El checkpoint aqui descrito no es un entrenamiento nuevo, sino una conversion del modelo `mlx-community/sam-3d-body-dinov3-bf16` a MLX con cuantizacion de 4 bits.

La innovacion tecnica de esta variante esta en el esquema de cuantizacion PV-MACaQ: 359 modulos se cuantizan a 4 bits con cuantizacion afin por bloques (g64 y g32), mientras que 844 tensores sensibles (embeddings, normalizaciones, convoluciones y cabeceras) se mantienen en BF16 o F32. El preescalado con transformada de Walsh-Hadamard reduce los valores atipicos antes de cuantizar y el paso PV-polish refina los pesos cuantizados. El resultado es un SQNR medio de 21,57 dB frente a 21,07 dB de la cuantizacion RTN de 4 bits, con una reduccion del error cuadratico medio del 10,8%. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni el uso de RLHF o DPO.

## Capacidades

- Reconstruccion de malla corporal 3D a partir de una imagen (image-to-3D).
- Recuperacion de pose corporal y de manos.
- Extraccion de caracteristicas visuales mediante el backbone DINOv3.
- Inferencia en Apple Silicon a traves de la libreria MLX y el runtime Basalt.
- Ejecucion con memoria reducida gracias a la cuantizacion de 4 bits (0,84 GB de pesos).
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Captura de movimiento sin marcadores: a partir de una unica imagen se obtiene la malla y la pose del cuerpo, util para digitalizar actuaciones en animacion y videojuegos sin equipamiento especializado.
- Animacion y rigging: la malla 3D recuperada sirve como base para generar esqueletos y pesos de piel en pipelines de produccion, reduciendo el trabajo manual de modelado.
- Realidad aumentada y filtros: la estimacion de pose y manos en 3D permite anclar objetos virtuales sobre el cuerpo del usuario en aplicaciones moviles o de escritorio con Apple Silicon.
- Analisis biomecanico y deportivo: la reconstruccion de pose permite medir angulos articulares y posturas a partir de fotografias, util en rehabilitacion y entrenamiento.
- Prototipado en equipos Mac: al ocupar 0,84 GB y ejecutarse con MLX, el modelo cabe en portatiles con memoria unificada y permite iterar localmente sin GPU dedicada.
- Investigacion en vision 3D: sirve como checkpoint ligero para experimentar con tecnicas de cuantizacion y evaluar el impacto del SQNR en la calidad de reconstruccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de reconstruccion (error de vertices, error de articulaciones, etc.) en la informacion disponible. Los unicos datos medidos son de cuantizacion:

| Metrica | Valor |
|---|---|
| Huella del checkpoint origen | 2,61 GB |
| Huella del pack cuantizado | 0,84 GB |
| Factor de compresion | 3,11x |
| SQNR medio (RTN 4-bit) | 21,07 dB |
| SQNR medio (PV-MACaQ 4-bit) | 21,57 dB |
| Mejora de SQNR | +0,50 dB (polish +0,20 dB) |
| Reduccion de MSE frente a RTN 4-bit | -10,8% |
| Modulos cuantizados | 359 |
| Tensores protegidos en BF16/F32 | 844 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,84 GB solo para pesos; con activaciones y overhead de MLX, se recomienda al menos 2-4 GB libres.
- GPU recomendadas: no requiere GPU dedicada; esta disenado para Apple Silicon (series M1, M2, M3, M4) con memoria unificada.
- Cabe en cualquier Mac con Apple Silicon; no esta pensado para GPUs NVIDIA ni CUDA.
- Opciones de despliegue: libreria MLX y runtime Basalt (`model_type` `sam3d_body_dinov3`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Huella | Licencia | Plataforma |
|---|---|---|---|---|---|
| sam-3d-body-dinov3-PV-MACaQ-4bit-Affine-MLX (esta ficha) | 1,12 mil millones | MLX safetensors 4-bit | 0,84 GB | No disponible | Apple Silicon |
| mlx-community/sam-3d-body-dinov3-bf16 | 1,12 mil millones | MLX safetensors BF16 | 2,61 GB | No disponible | Apple Silicon |
| SAM-3D-Body DINOv3 original (PyTorch) | 1,12 mil millones | PyTorch | No disponible | No disponible | CUDA/CPU |

La comparativa se limita al mismo modelo en distintas precisiones, ya que no se dispone de datos de alternativas equivalentes de reconstruccion 3D corporal con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- No se han publicado metricas de calidad de reconstruccion 3D, solo de cuantizacion; el impacto real del SQNR de 21,57 dB en la precision de la malla es desconocido.
- La cuantizacion de 4 bits puede degradar la precision en articulaciones finas (manos, dedos) aunque los tensores sensibles se mantengan en BF16/F32.
- Modelo de vision sin capacidades linguisticas; no aplica soporte multilingue ni de agentes.
- Dependencia exclusiva del ecosistema MLX y Apple Silicon; no es portable a CUDA sin conversion.
- Riesgo de sesgos en la reconstruccion segun la distribucion del dataset de entrenamiento original (no documentada): posibles fallos en cuerpos atipicos, oclusiones o posturas extremas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- El autor no documenta el proceso de conversion ni scripts de reproduccion, lo que dificulta la auditoria del esquema PV-MACaQ.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/sam-3d-body-dinov3-PV-MACaQ-4bit-Affine-MLX
- Checkpoint base: https://huggingface.co/mlx-community/sam-3d-body-dinov3-bf16
- Informe SQNR por capas (referenciado en la model card): `sqnr_report.md` dentro del repositorio
