# HorizonWg/ASC-Qwen3-Omni-30B-A3B

## Resumen

ASC-Qwen3-Omni-30B-A3B es un ajuste fino del modelo omni-modal Qwen3-Omni-30B-A3B-Instruct de Alibaba Qwen, desarrollado por HorizonWg (Wang et al.) para la compresion de tokens en comprension de video. El modelo implementa Anchor-Segment Consolidation (ASC), una tecnica presentada en el paper homonimo aceptado en AAAI 2027 que utiliza la saliencia audio-visual para determinar los limites de segmentos de video, poda parches redundantes antes del codificador visual y consolida los tokens de audio alrededor de anclas relevantes. El checkpoint esta pensado para reducir el coste computacional de la inferencia sobre video sin degradar la calidad de las respuestas.

La propuesta es relevante porque ataca uno de los cuellos de botella practicos de los modelos omni-modales: el enorme numero de tokens que genera un video largo al pasar por el ViT y el codificador de audio. En el punto de operacion reportado, ASC retiene el 50% de los tokens visuales y el 50% de los tokens de audio, lo que se traduce en una reduccion del tiempo hasta el primer token (TTFT) de 1.650 ms a 750 ms en una NVIDIA H200, un speedup de 2,20x, manteniendo practicamente identicas las puntuaciones en cinco benchmarks de video.

El checkpoint tiene 31.719.223.920 parametros totales (arquitectura MoE con aproximadamente 3B activos, segun el sufijo A3B del modelo base), un repositorio de 63,5 GB en safetensors y esta publicado como finetune del modelo instruct de Qwen3-Omni. Incluye embeddings de frame aprendidos (`frame_embeddings.safetensors`) que deben conservarse junto a los shards de pesos y los ficheros del procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer omni-modal MoE (qwen3_omni_moe) con ViT para video, encoder de audio y LLM de lenguaje |
| Parametros totales | 31.719.223.920 |
| Parametros activos | aproximadamente 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible en la model card; el fichero LICENSE reproduce la licencia upstream de Qwen |
| Formato de pesos | safetensors (mas `frame_embeddings.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Omni-30B-A3B-Instruct, un transformer omni-modal con mezcla de expertos que integra un codificador visual (ViT), un codificador de audio y un modelo de lenguaje. Sobre esa base, el ajuste ASC introduce un mecanismo de consolidacion por segmentos ancla: la saliencia de audio y video determina los limites de segmentos, se podan parches redundantes antes del ViT y los parches supervivientes de cada segmento se codifican conjuntamente. Ademas, los tokens de audio se consolidan alrededor de las anclas salientes. El checkpoint incorpora embeddings de frame aprendidos especificos de ASC-ViT.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en este ajuste. La innovacion tecnica documentada es la compresion de tokens en la entrada (50% visual y 50% audio en el punto de operacion), que reduce el computo del ViT de 124,6 TFLOPs a 82,2 TFLOPs y la latencia del ViT de 318 ms a 174 ms en H200.

## Capacidades

- Comprension de video con razonamiento sobre el contenido temporal, apoyada en la consolidacion de segmentos por saliencia audio-visual.
- Procesamiento omni-modal: integra entrada visual (video) y audio en un unico modelo.
- Generacion de texto y respuesta a preguntas sobre video (video question answering).
- Inferencia eficiente en tokens: retiene la mitad de tokens visuales y de audio en el punto de operacion reportado.
- Capacidades heredadas del modelo base Qwen3-Omni-30B-A3B-Instruct (generacion de texto, razonamiento, codigo y tool calling), aunque la model card no las detalla ni las valida para este checkpoint.
- Capacidades multilingues: no documentadas especificamente para este ajuste.

## Casos de uso

- Analisis de video de vigilancia o monitorizacion: el modelo puede procesar secuencias largas con menor coste de tokens, lo que permite describir eventos y responder preguntas sobre clips extensos en pipelines automatizados.
- Moderacion de contenido audiovisual: la consolidacion de tokens de audio alrededor de anclas salientes facilita detectar fragmentos relevantes (habla, sonidos) sin procesar el video completo a maxima resolucion.
- Asistentes de accesibilidad: generar descripciones y resumenes de video para personas con discapacidad visual, aprovechando la reduccion de latencia (TTFT de 750 ms en H200) para respuestas casi interactivas.
- Indexado y busqueda semantica de archivos de video: el modelo puede generar descripciones y metadatos por segmentos, adecuado para construir indices sobre grandes videotecas con coste de inferencia contenido.
- Analisis de reuniones y clases grabadas: responder preguntas sobre contenido hablado y visual combinando los tokens de audio consolidados con los visuales.
- Investigacion en eficiencia de modelos omni-modales: sirve como checkpoint de referencia para reproducir los resultados del paper ASC y comparar estrategias de compresion de tokens.
- Prototipado de agentes que razonan sobre video: al reducir el coste por frame, permite iteraciones multi-paso sobre el mismo video dentro de un presupuesto de computo razonable.

## Benchmarks y rendimiento

Resultados reportados en la model card (paper AAAI 2027), comparando tokens completos frente a ASC:

| Benchmark | Full Tokens | ASC |
|---|---:|---:|
| VideoMME | 75,7 | 75,8 |
| VideoMME v2 | 35,2 | 35,0 |
| DailyOmni | 73,4 | 73,5 |
| WorldSense | 53,9 | 54,0 |
| OmniVideoBench | 43,5 | 43,6 |
| Media de los cinco | 56,3 | 56,4 |

Metricas de eficiencia medidas en una NVIDIA H200 (141 GB):

| Metrica | Full Tokens | ASC |
|---|---:|---:|
| Latencia ViT | 318 ms | 174 ms |
| TTFT total solo GPU | 1.650 ms | 750 ms |
| Speedup solo GPU | 1,00x | 2,20x |
| Computo ViT | 124,6 TFLOPs | 82,2 TFLOPs |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 31,7B parametros en safetensors y un repositorio de 63,5 GB, la inferencia en precision completa requiere varios aceleradores de alta memoria. Las mediciones del paper se realizaron en una NVIDIA H200 de 141 GB.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones); por tamano, se espera que requiera GPUs de clase A100/H100 o superiores para precision completa. No se documentan requisitos para GPUs de consumo.
- GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPUs consumer en ninguna cuantizacion, dado que no se publican formatos cuantizados.
- Opciones de despliegue: el autor proporciona un script de inferencia (`infer.py`) desde el repositorio ASC-Token-Compress; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFT de 750 ms (solo GPU, entradas preparadas) y latencia ViT de 174 ms en H200 con ASC; no se reporta throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ASC-Qwen3-Omni-30B-A3B | 31,7B (MoE, ~3B activos) | no disponible | Omni-modal con compresion de tokens ASC | no disponible (upstream Qwen) | Hugging Face, 31 descargas |
| Qwen3-Omni-30B-A3B-Instruct (base) | 30B clase (MoE, ~3B activos) | no disponible | Omni-modal sin compresion de tokens | licencia Qwen | Hugging Face, ampliamente disponible |
| ASC-Qwen2.5-Omni-7B (companion) | clase 7B | no disponible | Omni-modal con ASC | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de benchmarks cruzados con otras alternativas omni-modales en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos ni evaluaciones de seguridad especificas para este ajuste.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documenta mitigacion adicional en este checkpoint.
- La compresion al 50% de tokens visuales y de audio puede degradar el rendimiento en escenarios con detalles finos o audio poco saliente; el paper solo reporta el punto de operacion evaluado.
- La licencia no esta indicada de forma explicita en la model card; el fichero LICENSE reproduce la licencia upstream de Qwen, por lo que las restricciones de uso comercial dependen de dicha licencia y deben verificarse antes de produccion.
- Idiomas soportados no documentados para este ajuste.
- Requiere conservar `frame_embeddings.safetensors` junto a los shards y ficheros del procesador; una copia local incompleta rompe la inferencia.
- El codigo de inferencia depende del repositorio ASC-Token-Compress; no hay integracion documentada con frameworks de serving estandar.
- Modelo de investigacion con muy pocas descargas (31) y un unico like; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonWg/ASC-Qwen3-Omni-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Checkpoint companion: https://huggingface.co/HorizonWg/ASC-Qwen2.5-Omni-7B
- Codigo: https://github.com/HorizonWg/ASC-Token-Compress
- Paper: Wang et al., "Anchor-Segment Consolidation for Token-Efficient Omni-Model Video Understanding", AAAI 2027 (referencia en la model card, sin URL directa disponible)
