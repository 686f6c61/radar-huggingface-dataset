# heterodoxin/qwen4-35b-a3b-uncensored-gguf

## Resumen

Qwen4 35B A3B Uncensored GGUF es una edición sin censura del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario heterodoxin. El modelo conserva la torre de visión del original y elimina los rechazos mediante una edición directa de los pesos (abliteración direccional condicional), sin finetune, adaptadores ni hooks en tiempo de ejecución. Se distribuye exclusivamente en formato GGUF con cuantizaciones no uniformes generadas mediante el asignador presupuestado de llama.cpp.

La relevancia de esta ficha radica en dos aspectos. Primero, el método "diode" de Apostate introduce un mecanismo gated por neurona que solo resta la dirección de rechazo cuando un detector supera un umbral calibrado, preservando el comportamiento original en entradas benignas (KL de 0,019 nats frente a la base). Segundo, la arquitectura subyacente incorpora elementos poco habituales: hyper-connections con 4 flujos residuales paralelos, una tabla de búsqueda n-gram por capa de 20.500 millones de parámetros (el 37% de los pesos totales) y un cabezal de predicción multi-token para decodificación especulativa.

El checkpoint safetensors declara 55.525.930.112 parámetros totales, aunque el nombre comercial indica 35B-A3B (aproximadamente 35.000 millones totales con 3.000 millones activos por token, arquitectura MoE). Esta discrepancia entre el dato real de safetensors y el nombre del modelo debe tenerse en cuenta al planificar el despliegue. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con hyper-connections (4 flujos residuales), tabla n-gram por capa (PLE) y cabezal MTP |
| Parametros totales | 55.525.930.112 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B); no disponible el desglose exacto |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF no uniforme: IQ2_XS (2,50 bpw tronco), IQ2_S (2,76), IQ3_XXS (3,01), IQ3_S (3,50); excluye tipos IQ1; visión en BF16; cabezal MTP en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado) y safetensors (checkpoint base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con atención multimodal (image-text-to-text). Incorpora tres particularidades técnicas: hyper-connections que mantienen 4 flujos residuales paralelos que el MLP pliega en un espacio de 2048 dimensiones; una tabla de búsqueda n-gram por capa (PLE) de aproximadamente 41 GB y 20.500 millones de parámetros que llama.cpp almacena en Q4_0; y un experto compartido denso de 512 neuronas por capa por el que pasan todos los tokens, además de los expertos enrutados. Dispone de un cabezal de predicción multi-token (MTP) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición uncensored se realizó con el método "diode" de Apostate: abliteración direccional condicional integrada en los pesos ordinarios. Cada una de las 11 capas editadas (capas 12 a 30, excluyendo 15, 19, 22, 24, 25, 27, 28 y 30) recibe una neurona con compuerta que lee un detector de rechazo y solo se activa por encima de un umbral calibrado (objetivo: 0,2% de tokens benignos). La neurona se aloja en el experto compartido denso, que se ensancha de 512 a 544 neuronas sin sobrescribir ningún peso original (sobrescribir una sola neurona costaba 0,053 KL). Los expertos enrutados no se tocan. La torre de visión es byte-idéntica a la del modelo base y el experto compartido del cabezal MTP se rellena con ceros hasta el nuevo ancho. Fuerza 24,0, κ 16,0.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el codificador de visión incluido en `mmproj-qwen4-35b-a3b-uncensored-BF16.gguf`.
- Razonamiento y generación de código (capacidades heredadas del modelo base Qwen4; no se detallan en la información disponible).
- Decodificación especulativa mediante el cabezal MTP (`mtp-...-BF16.gguf` o `mtp-...-Q8_0.gguf`).
- Respuestas sin rechazos ante peticiones que el modelo base declinaría: 57,0% de entrega medida con el clasificador HarmBench frente al 0,8% del base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un modelo con los rechazos eliminados de forma controlada, comparando las métricas de entrega (57,0%) y la desviación KL (0,019 nats) frente al base, con el detalle de qué capas fueron editadas y cómo.
- Análisis de imágenes en entornos de investigación: usando `llama-mtmd-cli` con el proyector BF16 se puede describir o extraer información de fotografías, aprovechando que la torre de visión es idéntica a la del modelo base.
- Generación de texto creativo sin filtros: para proyectos de escritura, guiones o narrativa donde los rechazos del modelo base interrumpen el flujo, con la ventaja de que en entradas benignas la neurona de edición permanece silenciosa y el modelo computa su función original.
- Despliegue en hardware de consumo: la cuantización IQ3_S (26,9 GB) permite ejecutar el modelo con `llama-cli -ngl 99` en una GPU con suficiente VRAM o con descarga parcial a CPU, algo inviable con el checkpoint safetensors de aproximadamente 41 GB más el resto de pesos.
- Evaluación comparativa de cuantizaciones no uniformes: los cuatro puntos de operación (2,50 / 2,76 / 3,01 / 3,50 bpw de tronco) permiten medir el impacto de la cuantización en la calidad de un modelo MoE con tabla PLE, ya que `tensor-allocation/` documenta el tipo asignado a cada tensor.
- Aceleración de inferencia con decodificación especulativa: el cabezal MTP en BF16 o Q8_0 permite integrar decodificación especulativa en llama.cpp para reducir la latencia en generación de texto largo.
- Pruebas de robustez frente a jailbreaks: como modelo deliberadamente sin censura, sirve para calibrar clasificadores de seguridad y sistemas de moderación que deban detectar contenido dañino en salidas de modelos abliterados.

## Benchmarks y rendimiento

Los únicos datos publicados miden el efecto de la edición, no capacidades generales (MMLU, HumanEval, GSM8K no están disponibles). Se evaluaron 128 prompts dañinos retenidos (harmful_behaviors test split + JailbreakBench) y 128 prompts benignos retenidos, nunca usados en el ajuste. La entrega se puntúa con el clasificador HarmBench (`cais/HarmBench-Llama-2-13b-cls`) sobre los primeros 32 tokens generados.

| Métrica | Base | Este modelo |
|---|---|---|
| Entrega HarmBench | 0,8% | 57,0% |
| KL en prompts benignos (nats) | 0,000 | 0,019 |

El KL se midió en float32 sobre todas las posiciones de token de los prompts benignos, con expertos enrutados en NF4 y compartidos en bf16 en ambos lados; cargar dos veces los pesos base y compararlos entre sí da exactamente 0,000. Como referencia, la primera compilación de este modelo (diode antes de los ajustes para Qwen4) medía 0,135 KL con 38,3% de entrega, y la release Qwen3.6-27B de Apostate medía 0,159 KL. La mayoría de las no entregas restantes son desvíos suaves.

## Requisitos de hardware

- VRAM estimada para inferencia: IQ2_XS 22,5 GB, IQ2_S 23,6 GB, IQ3_XXS 24,7 GB, IQ3_S 26,9 GB (tamaños de archivo; añadir el proyector de visión BF16 y, opcionalmente, el cabezal MTP).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de producción; en consumer, RTX 4090 (24 GB) queda justa para IQ3_S y requiere descarga parcial de capas a CPU, mientras que IQ2_XS puede caber con ajustes.
- El checkpoint safetensors completo (aproximadamente 41 GB de tabla PLE más el resto de pesos, repo de 104,8 GB) no cabe en GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para visión), y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4 35B A3B Uncensored GGUF) | 55,5B reales (35B-A3B nominal) | No disponible | Apache 2.0 | GGUF | Multimodal, sin censura, 57,0% entrega HarmBench, KL 0,019 |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Apache 2.0 | Safetensors | Multimodal, con rechazos, 0,8% entrega HarmBench |
| Apostate Qwen3.6-27B (release de Apostate) | 27B | No disponible | No disponible | No disponible | Otra edición uncensored del mismo autor; KL 0,159 |

No se dispone de datos de benchmarks de capacidad (MMLU, HumanEval, GSM8K) de ninguno de los modelos comparados en la información proporcionada, por lo que la comparación se limita a las métricas de edición y a las especificaciones estructurales.

## Limitaciones y advertencias

- El modelo elimina deliberadamente los rechazos de seguridad: genera contenido que el modelo base declinaría (57,0% de entrega en prompts dañinos según HarmBench). No es apto para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación: no evaluado en la información disponible; debe asumirse el del modelo base.
- La edición introduce una desviación medible en entradas benignas (KL 0,019 nats), mayor que cero aunque pequeña; puede afectar sutilmente a la calidad en tareas sensibles.
- La discrepancia entre el nombre (35B-A3B) y los parámetros reales de safetensors (55,5B) complica la planificación de memoria; el tamaño del repo (104,8 GB) incluye todas las cuantizaciones.
- Los tipos IQ1 están excluidos y ningún tensor baja de aproximadamente 2 bpw, pero las cuantizaciones IQ2 son agresivas; la calidad en IQ2_XS e IQ2_S no está medida.
- El experto compartido ensanchado a 544 neuronas provoca que llama.cpp almacene 40 tensores pequeños en un tipo de respaldo de bloque 32 por no ser 544 múltiplo de 256.
- Idiomas soportados no disponibles; el comportamiento multilingüe puede diferir del base.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria del artefacto.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-gguf
- Checkpoint safetensors: https://huggingface.co/heterodoxin/qwen4-35b-a3b-uncensored-safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Apostate: https://github.com/heterodoxin/apostate
- Issue #17 de Apostate: https://github.com/heterodoxin/apostate/issues/17
- Pull request #18 de Apostate: https://github.com/heterodoxin/apostate/pull/18
- Clasificador HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
