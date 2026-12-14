# Jiwawa/Jiwawa1.2-3B

## Resumen

Jiwawa1.2-3B es un modelo de lenguaje de 3.010 millones de parametros (3,01B) especializado en razonamiento matematico, desarrollado por el equipo Jiwawa como una release experimental de investigacion. El modelo se construye comprimiendo el backbone de texto del modelo hibrido abierto Qwen3.5-4B (4,21B parametros) hasta 3,01B mediante la sustitucion de 18 capas feed-forward densas por capas MixT de red tensorial (tensor-network), seguidas de destilacion contra el profesor original y cinco etapas de SFT.

La propuesta tecnica es doble. Por un lado, demuestra que es posible reducir un modelo en aproximadamente un 28% de parametros manteniendo capacidades de razonamiento matematico de nivel competicion. Por otro, se publica como "open-recipe release": no solo los pesos finales, sino todos los checkpoints intermedios, la mezcla de datos publica al 100%, los manifiestos curados, los logs de entrenamiento en W&B, el plugin de servicio vLLM en BF16 y un informe tecnico con especificacion completa para reimplementar el pipeline.

La arquitectura combina atencion lineal y atencion completa (24 capas Gated DeltaNet y 8 capas de atencion completa) con 18 FFN MixT y 14 FFN SwiGLU densas. El modelo esta pensado para desplegarse en una sola GPU de consumo (RTX 5090 de 32 GB) en BF16, lo que lo hace accesible para laboratorios con recursos limitados. Su licencia Apache 2.0 permite uso comercial, aunque el autor lo posiciona explicitamente como modelo de investigacion y no como producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal Gated DeltaNet + atencion completa) con FFN MixT de red tensorial |
| Parametros totales | 3,01B (2.931.731.456 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE; las FFN MixT son densas) |
| Longitud de contexto | 262.144 posiciones de capacidad; SFT entrenado a <=128K; calidad mas alla de 128K no validada |
| Tipos de cuantizacion | no disponible (la model card solo menciona BF16) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); requiere plugin vLLM, `transformers` standalone no soportado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer hibrido con 24 capas Gated DeltaNet (atencion lineal) y 8 capas de atencion completa. El proceso de compresion identifica las 18 FFN densas con menor "block influence" medida y las reemplaza una a una por capas MixT de red tensorial; tras cada sustitucion, los modulos comprimidos se entrenan para igualar la distribucion de salida del profesor Qwen3.5-4B congelado antes de pasar a la siguiente capa. El resultado son 18 FFN MixT y 14 FFN SwiGLU densas.

El post-entrenamiento consta de cinco etapas de SFT, desde razonamiento matematico en cadena de pensamiento (CoT) puro hasta uso de Python como herramienta (TIR, tool-integrated reasoning) y ajuste fino sobre soluciones verificadas. En total se procesaron 41,2B tokens en aproximadamente 10.800 horas-acelerador sobre aceleradores Sugon 8000, con un coste estimado de 54.000 RMB (unos 8.000 USD). La model card menciona etiquetas think como parte del formato de razonamiento, y el modelo soporta tanto CoT puro como TIR con estado Python. El repositorio ocupa 51,5 GB, coherente con la publicacion de checkpoints por etapa.

## Capacidades

- Razonamiento matematico de nivel competicion, tanto en cadena de pensamiento pura como en razonamiento integrado con herramienta (TIR) con Python con estado.
- Generacion de texto conversacional y text-generation general.
- Razonamiento multi-paso con soporte de etiquetas think para modos de pensamiento.
- Uso de Python como herramienta para calculo y verificacion de soluciones.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de vision, audio ni tool calling generico fuera del uso de Python.

## Casos de uso

- Investigacion en compresion de modelos: el modelo sirve como caso de estudio reproducible de destilacion capa a capa con red tensorial, gracias a los checkpoints por etapa y los logs de W&B publicados.
- Razonamiento matematico asistido: resolucion de problemas de competicion con CoT puro, adecuado por su entrenamiento especifico en cinco etapas de SFT sobre soluciones verificadas.
- Verificacion simbolica con Python: el modo TIR permite al modelo escribir y ejecutar codigo Python para comprobar pasos intermedios de un problema, util en entornos de investigacion que ya dispongan de un interprete aislado.
- Despliegue en una sola GPU de consumo: con 3,01B parametros en BF16 cabe en una RTX 5090 de 32 GB mediante vLLM y el plugin incluido, lo que facilita prototipado en laboratorios pequenos.
- Estudio de arquitecturas hibridas: la combinacion de Gated DeltaNet y atencion completa con contexto de 262.144 posiciones permite experimentar con tareas de contexto largo, aunque la calidad mas alla de 128K no esta validada.
- Reproduccion de pipelines de entrenamiento: el informe tecnico con especificacion completa y la mezcla de datos publica permiten a agentes de codigo o investigadores reimplementar y verificar por etapas el pipeline en stacks de entrenamiento estandar.
- Evaluacion comparativa de modelos pequenos en matematicas: util como baseline para medir cuanto razonamiento retiene un modelo de 3B frente a su profesor de 4,2B.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card incluye una figura de rendimiento en benchmarks centrales de razonamiento matematico, pero los valores no se han transcrito en el texto proporcionado, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada: en BF16, 3,01B parametros ocupan aproximadamente 6 GB de pesos; con cache KV para contexto largo la huella crece de forma considerable, aunque el modelo esta validado en una RTX 5090 de 32 GB.
- GPU recomendadas: RTX 5090 (32 GB) como referencia de despliegue single-GPU en BF16; GPUs de datacenter como A100 o H100 no se mencionan en la model card.
- Cabe en GPU de consumo: si, al menos en RTX 5090; no se documenta su comportamiento en GPUs con menos VRAM ni en cuantizaciones inferiores a BF16.
- Opciones de despliegue: vLLM con el plugin BF16 incluido en el repositorio; `transformers` standalone no esta soportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jiwawa1.2-3B | 3,01B | 262.144 (SFT <=128K) | Apache 2.0 | Hibrido con FFN MixT; solo vLLM |
| Qwen3.5-4B (profesor) | 4,21B | no disponible | no disponible | Backbone original del que se comprime |
| Alternativas de ~3B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks del modelo ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo experimental de investigacion: el autor lo declara explicitamente no comercial y no orientado a leaderboards; los benchmarks se presentan como diagnostico, no como prueba de superioridad general.
- Contexto: aunque la capacidad posicional es de 262.144 tokens, el SFT se entreno a <=128K y la calidad mas alla de 128K no esta validada.
- Idiomas: solo ingles y chino; no hay soporte documentado de castellano ni de otros idiomas.
- Despliegue restringido: requiere vLLM con el plugin incluido; no funciona con `transformers` standalone, lo que limita su integracion en stacks estandar.
- Riesgo de alucinacion: no se documentan tasas ni mitigaciones especificas; como modelo de razonamiento matematico, la verificacion de soluciones con Python (modo TIR) es recomendable en produccion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no lo posiciona como producto comercial y no ofrece garantias de calidad en ese contexto.
- Volumen de descargas y likes muy bajo (5 descargas, 0 likes), lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jiwawa/Jiwawa1.2-3B
- Blog de release (ingles): https://huggingface.co/spaces/Jiwawa/Jiwawa1.2-Blog
- Blog de release (chino): https://huggingface.co/spaces/Jiwawa/Jiwawa1.2-Blog-zh
- Datos de post-entrenamiento: https://huggingface.co/datasets/Jiwawa/Jiwawa1.2-3B-PostTrain-Data
- Logs de entrenamiento W&B: https://forge.coreweave.com/wandb/Jiwawa-ai/Jiwawa1.2-3b
