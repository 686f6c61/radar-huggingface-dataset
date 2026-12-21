# doth4580/MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw

## Resumen

MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw es un checkpoint cuantizado del modelo multimodal XiaomiMiMo/MiMo-V2.6-Flash-MOPD, publicado por el usuario doth4580. Se trata de un modelo MoE (mixture of experts) de 309.000 millones de parametros totales con 15.000 millones activos, disenado para razonamiento omni-modal (texto, vision y audio) con una ventana de contexto de hasta 1 millon de tokens.

La particularidad de esta publicacion es la tecnica de cuantizacion VeloQ1, que comprime los 36.096 matrices de expertos MoE enrutados a 2,50 bits por peso (bpw) mediante trellis bitshift de L=16 bits con calibracion Hessiana, mientras mantiene intacto en precision nativa upstream (FP8 bloque-128, BF16, FP32) todo el nucleo denso, la atencion hibrida, el decodificador especulativo MTP y los modulos multimodales de vision y audio. El resultado ocupa 101,71 GiB en disco, aproximadamente 1,63 veces menos que la version FP8/MXFP4 original (165,56 GiB) y unas 5,7 veces menos que un equivalente denso en BF16.

Es relevante porque permite desplegar un modelo de 309B parametros con contexto de 1M en hardware relativamente asequible como un DGX Spark (GB10, 128 GiB de memoria unificada coherente), incluso en configuracion de un solo nodo o con tensor parallelism de 2 a 8 rangos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: 48 capas (9 de Global Attention + 39 de SWA-128 con QK=192 / V=128 asimetricos), capa L00 con FFN denso y 47 capas MoE dispersas con 256 expertos top-8, SwiGLU, decodificador especulativo MTP de 3 capas |
| Parametros totales | 309.000 millones (7.961.128.320 pesos completos segun metadatos del Hub) |
| Parametros activos | 15.000 millones |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | VeloQ1 (trellis Asym-TFQ5 variable-rate, 2,50 bpw en expertos MoE enrutados); nucleo denso, atencion, MTP y modulos multimodales en FP8 bloque-128 / BF16 / FP32 nativos |
| Idiomas soportados | Ingles, chino y codigo |
| Licencia | MIT |
| Formato de pesos | Safetensors (25 shards nonmoe-00001..00025-of-00025) + contenedores binarios TFP5 v5 (47 archivos moe_L01.tffp5..moe_L47.tffp5) + codebook PWV5 v5 (pw_v5_tables.bin) + directorio audio_tokenizer |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer MoE con atencion hibrida: 9 capas de Global Attention y 39 capas de Sliding Window Attention con ventana de 128 tokens (SWA-128), usando dimensiones asimetricas QK=192 y V=128. La capa L00 tiene un FFN denso y las 47 capas restantes son MoE dispersas con 256 expertos y top-8 enrutamiento, con activacion SwiGLU. Incluye un decodificador especulativo MTP (Multi-Token Prediction) de 3 capas para acelerar la generacion, un codificador de vision MiMo Vision ViT de 28 capas y 681M parametros, un codificador de audio de 6 capas y 127M parametros, embeddings de voz y un tokenizador de audio de 24 capas y 308M parametros.

La cuantizacion VeloQ1 aplicada en este checkpoint calibra los expertos MoE enrutados contra las activaciones secuenciales completas de cada capa, preservando el resto del modelo en precision nativa. Se usan varias tecnicas combinadas: RTAQ (asignacion variable de tasa por experto con umbral tau=0,80, tasas de 2,0 a 4,0 bpw segun sensibilidad Hessiana), CMPQ (atenuacion de deriva secuencial con lambda=0,05), JointQ (re-solucion acoplada de escalas con busqueda Viterbi de trellis L=16 en SMEM, calibracion post-cuantizacion de SwiGLU y equilibrado Sinkhorn FP16 + FWHT-128 bilateral) y GHA (permutacion de signos Hadamard aprendida offline, absorbida en las escalas sin coste en tiempo de ejecucion). Los 188 expertos criticos para la terminacion del razonamiento (etiquetas think, id=151668) se fijan a 3,50 bpw para proteger las trayectorias de parada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think).
- Generacion de codigo en ingles, chino y lenguajes de programacion.
- Capacidades multimodales: vision (codificador ViT de 681M parametros) y audio (codificador de 127M parametros, embeddings de voz y tokenizador de audio de 308M parametros).
- Contexto largo de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones multi-turno largas.
- Decodificacion especulativa mediante MTP de 3 capas para reducir latencia de generacion.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo incluye modo de pensamiento, pero no se detalla soporte explicito de agentes.
- Capacidades multilingues limitadas a ingles, chino y codigo.

## Casos de uso

- Analisis de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes legales o bases de codigo enteras en una sola pasada sin necesidad de fragmentacion ni recuperacion externa.
- Asistente multimodal de atencion al cliente: al combinar vision y audio con contexto largo, puede gestionar conversaciones multi-turno donde el usuario envia imagenes o grabaciones de voz, manteniendo el historial completo de la interaccion.
- Generacion de codigo en produccion: el soporte de ingles, chino y codigo permite integrarlo en pipelines de desarrollo para autocompletado, revision de codigo y generacion de tests, con la ventaja de que el checkpoint cuantizado cabe en hardware de un solo nodo.
- Razonamiento matematico y cientifico con modo de pensamiento: las etiquetas think permiten cadenas de razonamiento explicitas; los expertos criticos para la terminacion estan protegidos a mayor precision para evitar respuestas truncadas.
- Procesamiento de audio y transcripcion: el codificador de audio y el tokenizador de 308M parametros permiten tareas de comprension de voz y audio dentro del mismo modelo, sin necesidad de un pipeline separado de ASR.
- Despliegue en clusters de bajo presupuesto: al ocupar 101,71 GiB, el modelo cabe en configuraciones TP=2 (~51 GiB por rango), TP=4 (~25,5 GiB por rango) o TP=8 (~12,7 GiB por rango) sobre DGX Spark GB10, lo que facilita servir un modelo de 309B en infraestructura modesta.
- Investigacion sobre cuantizacion de MoE: el checkpoint sirve como referencia reproducible de la tecnica VeloQ1, con distribucion documentada de tasas por matriz y metricas de H_SNR por capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 101,71 GiB (109,22 GB) en disco para los pesos; el espacio adicional para KV cache depende de la longitud de contexto, con margen para 256K-1M tokens en configuraciones multi-GPU.
- GPU recomendadas: NVIDIA DGX Spark (GB10, sm_121a, 128 GiB de memoria unificada coherente), en configuraciones TP=2, TP=4 o TP=8.
- Cabe en una sola GPU GB10 de 128 GiB con longitudes de contexto moderadas.
- No cabe en GPUs de consumo como RTX 4090 (24 GiB) ni en A100 de 80 GiB en configuracion de un solo dispositivo.
- Opciones de despliegue: runtime veloGB10 (en desarrollo); el soporte de vLLM, llama.cpp, Ollama o TGI para este checkpoint no esta disponible en la informacion proporcionada.
- Latencia y throughput: no disponible; el autor indica que los comandos de lanzamiento son plantillas asumidas y que se actualizaran con benchmarks verificados cuando se complete la integracion del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw | 309B totales / 15B activos | 1M tokens | MIT | Hugging Face, 101,71 GiB |
| XiaomiMiMo/MiMo-V2.6-Flash-MOPD (base) | 309B totales / 15B activos | 1M tokens | MIT | Hugging Face, 165,56 GiB (FP8/MXFP4) |
| Equivalente denso en BF16 | ~309B | 1M tokens | no disponible | ~5,7x mayor que el checkpoint cuantizado |

El checkpoint cuantizado mantiene la licencia MIT del modelo base y reduce el espacio en disco aproximadamente 1,63 veces respecto a la version FP8/MXFP4. No se dispone de datos de rendimiento comparativo entre el checkpoint cuantizado y el base.

## Limitaciones y advertencias

- El runtime veloGB10 para servir este checkpoint esta en desarrollo; los comandos de lanzamiento publicados son plantillas asumidas y no estan verificados.
- No se han publicado benchmarks de calidad que cuantifiquen la perdida de rendimiento frente al modelo base FP8/MXFP4.
- La cuantizacion a 2,50 bpw en expertos MoE introduce error de cuantizacion; aunque se aplican tecnicas de calibracion Hessiana y proteccion de expertos criticos, el impacto en tareas especificas no esta medido.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en la informacion disponible.
- Idiomas soportados limitados a ingles, chino y codigo; el rendimiento en castellano no esta documentado.
- La licencia MIT permite uso comercial, pero el modelo base y las dependencias del runtime deben verificarse por separado.
- El checkpoint requiere hardware con memoria unificada coherente (GB10) o configuraciones multi-GPU con tensor parallelism; no es desplegable en GPUs de consumo estandar.
- El repositorio ocupa 116,1 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- No se dispone de informacion sobre sesgos conocidos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/MiMo-V2.6-Flash-MOPD-VeloQ1-2.50bpw
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-MOPD
- Metodologia VeloQ1: https://veloengine.ai/veloq.html
- Runtime veloGB10: https://github.com/sf-stav/veloGB10
- Paper SealKV: https://arxiv.org/abs/2612.02036
- Paper GHA: https://arxiv.org/abs/2612.01389
- Paper adicional: https://arxiv.org/abs/2611.22019
