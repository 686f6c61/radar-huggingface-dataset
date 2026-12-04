# moonbox-dev/IndexTTS-2.5-TensorRT

## Resumen

IndexTTS 2.5 TensorRT es una conversión a motores TensorRT del modelo de síntesis de voz IndexTTS 2.5, desarrollado originalmente por el equipo IndexTeam de bilibili y empaquetado para GPUs NVIDIA RTX por moonbox-dev. Se trata de un sistema text-to-speech con clonación de voz zero-shot que acepta audio de referencia y genera habla en la voz clonada, orientado a despliegues de baja latencia en hardware de consumo. El repositorio no contiene pesos en formato PyTorch, sino motores TensorRT precompilados en precisión fp16 junto con un runner mínimo basado en numpy, TensorRT y Polygraphy que elimina la dependencia de PyTorch en inferencia.

La relevancia de este paquete es de ingeniería: ofrece motores compilados con compatibilidad de hardware (Ampere y posteriores, es decir, RTX 30, 40 y 50) y compatibilidad de versión (cualquier TensorRT 10.x desde 10.13 mediante el runtime lean), de modo que no es necesario recompilar para cada GPU. El coste es una ligera pérdida de velocidad frente a un motor compilado para un modelo concreto de tarjeta. El repositorio ocupa 4,5 GB y se distribuye bajo la bilibili Model Use License Agreement, con las restricciones comerciales que esa licencia impone.

El modelo subyacente está especializado en clonación de voz zero-shot en chino e inglés, según las etiquetas del repositorio. No se dispone de información sobre el número de parámetros, la arquitectura interna detallada ni la longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base IndexTTS 2.5; el paquete contiene motores TensorRT por etapas: semantic, campplus, emovec, estimator, estimator_long, prefix, regulator, decoder_0, decoder_1, vocoder, codec, embed) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (unica precision publicada en el repositorio) |
| Idiomas soportados | chino e ingles (segun etiquetas del repositorio); lista oficial de idiomas no disponible |
| Licencia | bilibili-model-use-license (bilibili Model Use License Agreement) |
| Formato de pesos | motores TensorRT (.engine) fp16, mas tokenizer.json, tokenizer.tiktoken y scripts Python (trt_runner.py, pipeline.py, pipeline_trt.py, device_chain.py) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base IndexTTS 2.5 ni sus datos de entrenamiento. Lo que sí revela la estructura de ficheros es un pipeline por etapas: un codificador semántico (semantic.engine), un extractor de embeddings de hablante (campplus.engine), un vectorizador de emoción (emovec.engine), estimadores de duración o prosodia (estimator.engine y estimator_long.engine), módulos de prefijo y regulación (prefix.engine, regulator.engine), dos decodificadores (decoder_0.engine, decoder_1.engine), un vocoder y un codec. Esta descomposición es coherente con un sistema TTS de dos fases (predicción de tokens acústicos y síntesis de forma de onda) con condicionamiento por hablante y emoción.

En el plano técnico, la aportación del paquete es la compilación TensorRT con compatibilidad de hardware y versión. Los motores se construyen para Ampere y posteriores y funcionan con TensorRT 10.x desde 10.13 a través del runtime lean, lo que evita recompilaciones por tarjeta. El runner (trt_runner.py) usa numpy, TensorRT y Polygraphy, sin PyTorch. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Síntesis de voz text-to-speech a partir de texto.
- Clonación de voz zero-shot: genera habla en la voz de un audio de referencia.
- Condicionamiento por emoción, inferido de la presencia del módulo emovec y de los estimadores en el pipeline.
- Soporte de chino e inglés según las etiquetas del repositorio.
- Inferencia sin PyTorch mediante TensorRT y Polygraphy.
- Compatibilidad de hardware con GPUs Ampere y posteriores (RTX 30, 40 y 50) y de versión con TensorRT 10.x desde 10.13.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la referencia de voz.

## Casos de uso

- Clonación de voz para locución sintética: el pipeline acepta un audio de referencia y sintetiza texto nuevo con esa voz, adecuado para generar narraciones con una identidad vocal consistente sin reentrenamiento.
- Doblaje y localización de contenido: al soportar chino e inglés y clonación zero-shot, permite generar pistas de voz en ambos idiomas a partir de una muestra del hablante original.
- Asistentes de voz en tiempo real: el paquete reporta un RTF de 0,65 en fp16 frente a 1,16 en ONNX fp16, lo que indica síntesis más rápida que tiempo real y lo hace viable en pipelines interactivos.
- Despliegue en estaciones de trabajo con RTX: los motores están compilados para RTX 30, 40 y 50, de modo que se pueden servir en GPUs de consumo sin recompilar por tarjeta.
- Generación de audiolibros y contenido accesible: la clonación de voz permite mantener una voz estable a lo largo de textos largos, apoyándose en los módulos estimator_long y decoder_split para secuencias extensas.
- Integración en servicios sin PyTorch: el runner basado en numpy, TensorRT y Polygraphy simplifica el empaquetado en contenedores ligeros donde no se quiere arrastrar el stack de PyTorch.
- Prototipado de voces para videojuegos y avatares: la clonación zero-shot permite generar variantes de voz a partir de muestras cortas antes de comprometerse a un casting definitivo.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al build fp16 y comparan con ONNX fp16. Se presentan tal cual, con la métrica y el valor de referencia entre paréntesis.

| Metrica | TensorRT fp16 | ONNX fp16 (referencia) |
|---|---|---|
| WER | 0,45 % | 0,15 % |
| CER | 0,5 % | 0,0 % |
| Similitud de hablante (metrica 1) | 0,955 | 0,956 |
| Similitud de hablante (metrica 2) | 0,637 | 0,630 |
| DNSMOS (metrica 1) | 3,20 | 3,13 |
| DNSMOS (metrica 2) | 3,12 | 3,11 |
| RTF | 0,65 | 1,16 |

No se han publicado resultados de benchmarks del modelo base IndexTTS 2.5 (tipo MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 4,5 GB en disco; la suma de los motores fp16 publicados (semantic 947,6 MB, decoder_0 624,6 MB, vocoder 569,6 MB, decoder_1 483,9 MB, estimator 447,3 MB, estimator_long 446,1 MB, emovec 390,5 MB, prefix 201,7 MB, campplus 141,1 MB, embed 70,0 MB, regulator 66,3 MB, codec 121,8 MB) da una referencia del orden de magnitud de los pesos, aunque el consumo real en VRAM depende de las activaciones y no se documenta.
- GPUs compatibles: Ampere y posteriores, es decir, RTX 30, 40 y 50 series, según la model card.
- Cabe en GPU de consumo: sí, según la declaración de compatibilidad con RTX 30/40/50; no se especifica la VRAM mínima por tarjeta.
- Opciones de despliegue: TensorRT 10.x desde 10.13 con el runtime lean (`tensorrt-cu12>=10.13,<11`, `tensorrt-lean-cu12>=10.13,<11`), Polygraphy y numpy. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,65 en fp16 frente a 1,16 en ONNX fp16, es decir, aproximadamente un 44 % menos de tiempo de proceso por segundo de audio generado. No se publican cifras absolutas de latencia ni de throughput en segundos de audio por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndexTTS 2.5 TensorRT (este) | no disponible | no disponible | RTF 0,65 fp16; WER 0,45 %; similitud 0,955/0,637; DNSMOS 3,20/3,12 | bilibili-model-use-license | Hugging Face, motores TensorRT fp16 |
| IndexTTS 2.5 (base, IndexTeam) | no disponible | no disponible | no disponible en esta ficha | bilibili-model-use-license | Hugging Face |
| ONNX fp16 (referencia de la propia model card) | no disponible | no disponible | RTF 1,16; WER 0,15 %; similitud 0,956/0,630; DNSMOS 3,13/3,11 | no disponible | no disponible |

No se dispone de información sobre otros modelos TTS comparables (por ejemplo, de otras familias) en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia bilibili-model-use-license impone restricciones comerciales: si el producto o servicio del usuario o sus afiliados superó los 100 millones de usuarios activos mensuales en el mes natural anterior, o ingresos anuales superiores a 1000 millones de RMB en el año natural anterior, se necesita una licencia separada de bilibili antes de cualquier uso (sección 2.2).
- La model card indica que no se permite usar el modelo ni obras derivadas para mejorar otro modelo (texto truncado en la información disponible).
- Los motores están compilados para Ampere y posteriores; GPUs anteriores (Turing, Volta) no están soportadas.
- Requiere TensorRT 10.x desde 10.13 y el runtime lean; versiones anteriores de TensorRT no son compatibles.
- La compilación hardware-compatible implica una ligera pérdida de velocidad frente a un motor compilado para una GPU concreta.
- El WER y el CER del build TensorRT son peores que los de la referencia ONNX fp16 (0,45 % frente a 0,15 % y 0,5 % frente a 0,0 %), lo que sugiere una degradación de fidelidad lingüística en esta conversión.
- Solo se publica precisión fp16; no hay motores fp8, int8 ni fp32 en el repositorio.
- Solo se declaran chino e inglés; no hay lista oficial de idiomas ni evaluación multilingüe.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; en TTS los riesgos típicos son pronunciación incorrecta, artefactos prosódicos y reproducción de sesgos presentes en la voz de referencia.
- El uso de clonación de voz plantea riesgos de suplantación de identidad y requiere consentimiento explícito del hablante cuya voz se clona; la licencia y la model card no detallan salvaguardas adicionales.
- El modelo base IndexTTS 2.5 no documenta en esta información su arquitectura, número de parámetros ni datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera de los benchmarks publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/IndexTTS-2.5-TensorRT
- Modelo base: https://huggingface.co/IndexTeam/IndexTTS-2.5
- Licencia (archivo en el repositorio): https://huggingface.co/moonbox-dev/IndexTTS-2.5-TensorRT/blob/main/LICENSE
- Referencia arXiv citada en las etiquetas: arxiv:2601.03888 (no se dispone de URL verificada en la información proporcionada)
