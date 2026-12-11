# goodmai/sam3-PV-MACaQ-4bit-Affine-MLX

## Resumen

sam3-PV-MACaQ-4bit-Affine-MLX es una cuantizacion del modelo SAM 3 (Segment Anything Model 3 Video + Detector) publicada por el usuario goodmai sobre el checkpoint base jetjodh/sam3. Se trata de un modelo de segmentacion de imagenes y video que genera mascaras a partir de prompts visuales o textuales, convertido a 4 bits mediante la tecnica PV-MACaQ (block-64 Walsh-Hadamard con pre-escalado y PV-polish) para su uso en Apple Silicon a traves de la libreria MLX y el runtime Basalt.

El modelo conserva la arquitectura original de SAM 3 en su variante de video (model_type sam3_video) con 860.573.752 parametros totales, pero reduce el peso de 3,20 GB en BF16/F32 a 0,55 GB gracias a la cuantizacion de 626 modulos lineales, manteniendo 1171 modulos en precision completa (embeddings, normas, convoluciones y cabezas). La compresion alcanzada es de 5,81x.

Su relevancia radica en que hace viable la inferencia de un modelo de segmentacion de video de casi mil millones de parametros en hardware consumer de Apple, con una perdida de calidad medida de solo 1,08 dB de SQNR respecto al original y una reduccion del 22 % del error cuadratico medio frente a una cuantizacion RTN de 4 bits ingenua. Es una publicacion reciente (diciembre de 2026) con cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 variante video (sam3_video, runtime Basalt), transformer con cabezas de deteccion y segmentacion |
| Parametros totales | 860.573.752 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine PV-MACaQ (bloques g64/g32, Walsh-Hadamard pre_scale + PV-polish); modulos protegidos en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX, 1 shard) |
| Modulos cuantizados | 626 modulos lineales a 4 bits; 1171 modulos protegidos en BF16/F32 |
| Huella en disco | 0,55 GB (frente a 3,20 GB del checkpoint fuente) |
| Compresion | 5,81x |
| SQNR medio | 21,78 dB (frente a 20,70 dB de RTN 4-bit) |
| Reduccion de MSE | -22,0 % frente a RTN 4-bit |

## Arquitectura y entrenamiento

El modelo base es SAM 3 en su variante de video, un transformer disenado para segmentacion promptable de objetos en imagenes y secuencias de video, con modulos de deteccion y generacion de mascaras. La cuantizacion no altera la topologia: mantiene las 626 capas lineales en 4 bits y preserva en BF16/F32 las 1171 capas sensibles (embeddings, normas, convoluciones y cabezas de prediccion), lo que evita degradar las partes del modelo mas vulnerables a la cuantizacion.

La innovacion tecnica de esta publicacion es el esquema PV-MACaQ: una cuantizacion affine por bloques de 64 y 32 elementos que aplica una rotacion Walsh-Hadamard (pre_scale) antes de cuantizar, seguida de un paso de refinamiento PV-polish sobre los pesos. Segun la model card, este proceso eleva el SQNR medio de 20,70 dB (RTN 4-bit) a 21,78 dB, con una contribucion de +0,22 dB atribuible al polish. No se dispone de informacion sobre el dataset de entrenamiento original de SAM 3 ni sobre si hubo fases de RLHF o DPO, ya que la model card solo documenta el proceso de cuantizacion.

## Capacidades

- Generacion de mascaras de segmentacion a partir de prompts (pipeline mask-generation).
- Segmentacion promptable en imagenes, heredada de SAM 3.
- Procesamiento de video: la variante sam3_video permite seguir y segmentar objetos a lo largo de secuencias.
- Deteccion de objetos integrada en el modelo base (SAM 3 Video + Detector).
- Ejecucion nativa en Apple Silicon mediante MLX y el runtime Basalt.
- Inferencia con pesos de 4 bits, apta para equipos con memoria unificada limitada.
- Soporte de tool calling, agentes, razonamiento textual o capacidades multilingues: no disponible (el modelo es de vision y segmentacion, no de lenguaje).

## Casos de uso

- Edicion de video asistida: el modelo permite generar mascaras de objetos a lo largo de un clip para tareas de rotoscopia o sustitucion de fondo, aprovechando su variante sam3_video y su huella de 0,55 GB que cabe en un Mac portatil.
- Prototipado rapido en macOS: desarrolladores que trabajan en Apple Silicon pueden integrar segmentacion promptable en aplicaciones locales sin depender de GPUs dedicadas, gracias al soporte nativo de MLX.
- Anotacion semiautomatica de datasets: util para preetiquetar imagenes y fotogramas de video en pipelines de entrenamiento de modelos de vision, reduciendo el trabajo manual de dibujado de mascaras.
- Herramientas de recorte y separacion de objetos: integrable en apps de diseno o fotografia que necesiten aislar sujetos con un solo prompt, con la ventaja de ejecutarse en local y sin enviar datos a la nube.
- Analisis de video de vigilancia o deportes: seguimiento de objetos o personas a lo largo de secuencias para conteo, analisis de trayectorias o extraccion de recortes, con un coste de memoria bajo.
- Demos y experimentacion educativa: al ser un checkpoint cuantizado y ligero, sirve para ensenar tecnicas de cuantizacion (Walsh-Hadamard, PV-polish) y comparar su efecto sobre la calidad de segmentacion frente a RTN.
- Investigacion en cuantizacion: el informe sqnr_report.md permite reproducir y auditar la perdida de calidad por capa, util para estudiar metodos de compresion en modelos de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de segmentacion (mIoU, IoU por conjunto de datos, etc.) en la informacion disponible. La model card solo incluye metricas de cuantizacion:

| Metrica | RTN 4-bit | PV-MACaQ 4-bit | Mejora |
|---|---|---|---|
| SQNR medio de pesos | 20,70 dB | 21,78 dB | +1,08 dB |
| Contribucion del PV-polish | - | +0,22 dB | - |
| MSE relativo a RTN 4-bit | referencia | -22,0 % | -22,0 % |
| Huella en disco | - | 0,55 GB (desde 3,20 GB) | 5,81x |

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 0,55 GB solo para los pesos; con activaciones y buffers de inferencia, un margen de 1,5 a 2,5 GB de memoria unificada es razonable para resoluciones moderadas (estimacion, no confirmada en la model card).
- GPU recomendadas: cualquier chip Apple Silicon (series M1, M2, M3, M4) con al menos 8 GB de memoria unificada; el modelo esta empaquetado especificamente para MLX.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no esta pensado para GPUs NVIDIA, ya que el formato es MLX y el runtime es Basalt.
- Opciones de despliegue: MLX con el runtime Basalt; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Huella | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sam3-PV-MACaQ-4bit-Affine-MLX (este) | 860,6 M | MLX safetensors 4-bit | 0,55 GB | No disponible | Hugging Face (goodmai) |
| jetjodh/sam3 (base) | 860,6 M (aprox., mismo origen) | BF16/F32 | 3,20 GB | No disponible | Hugging Face (jetjodh) |
| SAM 3 original (Meta) | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros checkpoints cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card; antes de cualquier uso comercial debe verificarse la licencia del modelo base jetjodh/sam3 y del SAM 3 original de Meta.
- La cuantizacion a 4 bits introduce perdida de calidad: el SQNR medio es de 21,78 dB, lo que implica ruido apreciable en los pesos y posibles degradaciones en mascaras de objetos pequenos o de bajo contraste.
- El modelo esta disenado exclusivamente para Apple Silicon y MLX/Basalt; no es portable a CUDA ni a otros runtimes sin conversion.
- No se han publicado evaluaciones de calidad de segmentacion (mIoU) tras la cuantizacion, por lo que el impacto real en la precision de las mascaras no esta cuantificado.
- Riesgo de sesgos heredados del modelo base SAM 3: el comportamiento en escenas, objetos o demografias poco representadas en los datos originales puede ser inferior.
- El repositorio tiene cero descargas y cero likes y fue creado en diciembre de 2026; se trata de una publicacion sin validacion comunitaria, por lo que conviene probarla antes de usarla en produccion.
- No hay informacion sobre idiomas ni sobre soporte de prompts textuales multilingues en esta variante.
- El uso en video puede acumular errores de seguimiento en secuencias largas, aunque no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/sam3-PV-MACaQ-4bit-Affine-MLX
- Modelo base: https://huggingface.co/jetjodh/sam3
- Informe SQNR por capa: https://huggingface.co/goodmai/sam3-PV-MACaQ-4bit-Affine-MLX/blob/main/sqnr_report.md
- Libreria MLX: https://github.com/ml-explore/mlx
- Runtime Basalt: no disponible en la informacion proporcionada
- Paper de SAM 3: no disponible en la informacion proporcionada
