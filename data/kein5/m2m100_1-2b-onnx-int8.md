# kein5/m2m100_1.2B-onnx-int8

## Resumen

Este repositorio contiene una conversion a ONNX con cuantizacion dinamica int8 del modelo de traduccion `facebook/m2m100_1.2B`, desarrollado originalmente por Meta AI (FAIR). La conversion la ha realizado el usuario kein5 para integrarla en la herramienta de traduccion local de VRCT-VOX (`native/translate-onnx`), un proyecto de traduccion de voz en tiempo real. No se trata de una publicacion oficial de Meta AI ni cuenta con su respaldo.

El modelo base es un transformer encoder-decoder de traduccion multilingue con 1.200 millones de parametros, capaz de traducir entre 100 idiomas mediante un tokenizador SentencePiece compartido y tokens de identificacion de idioma de origen y destino. Esta version ONNX divide el modelo en dos grafos (encoder y decoder con cache fusionada) y aplica cuantizacion dinamica int8 a todas las matrices de pesos de las operaciones MatMul, reduciendo el peso total del repositorio a 1,3 GB.

La relevancia de esta ficha es acotada: es una conversion de un modelo de 2020 orientada a un caso de uso muy especifico (traduccion local en escritorio), con licencia MIT heredada del modelo original. Resulta util para quien necesite ejecutar traduccion multilingue sin GPU dedicada ni conexion a servicios en la nube, pero no aporta mejoras de calidad respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (M2M100), exportado a ONNX en dos grafos |
| Parametros totales | 1.200 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base M2M100 usa 1024 tokens) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime `quantize_dynamic`) sobre pesos de MatMul |
| Idiomas soportados | 100 idiomas en el modelo base; el repositorio no lista idiomas explicitamente |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | ONNX (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`, `vocabulary.data`) |

## Arquitectura y entrenamiento

El modelo subyacente es M2M100, un transformer encoder-decoder con atencion multi-cabeza estandar y tokenizador SentencePiece. La traduccion se controla mediante tokens especiales de idioma de origen y destino, lo que permite un unico modelo para las 100 direcciones de idioma soportadas. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado adicional.

La innovacion tecnica de esta conversion concreta es el proceso de exportacion: los grafos se generaron con `torch.onnx.export`, fusionando el primer paso del decoder y los pasos con cache en un unico grafo controlado por `use_cache_branch`. La exportacion se valido contra el forward pass de `transformers`, con una diferencia maxima de 8,1e-06. La matriz de vocabulario (embeddings y capa de salida transpuesta) se almacena una sola vez en `vocabulary.data` para evitar duplicar 131 MB. Las herramientas usadas fueron onnx 1.23.2, onnxruntime 1.32.0, onnxscript 0.7.2, sentencepiece 0.2.3, tokenizers 0.23.3, torch 2.15.0+cpu y transformers 5.22.1.

## Capacidades

- Traduccion automatica multilingue entre 100 idiomas del modelo base M2M100.
- Traduccion directa entre cualquier par de idiomas soportados sin modelos intermedios.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Inferencia con cache de decoder para generacion autoregresiva eficiente.
- Tokenizacion compatible con el modelo original (`tokenizer.json` y `vocab.json` producen los mismos ids).
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento extendido ni capacidades de agente.
- Sin capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Traduccion local en aplicaciones de escritorio: el modelo esta pensado para integrarse en VRCT-VOX (`native/translate-onnx`), permitiendo traducir conversaciones de voz en tiempo real sin enviar datos a servicios externos.
- Traduccion offline en entornos sin conectividad: al ejecutarse sobre ONNX Runtime en CPU, puede desplegarse en equipos aislados o con restricciones de red, manteniendo la funcionalidad de traduccion.
- Procesamiento por lotes de documentos multilingues: el modelo puede traducir grandes volumenes de texto entre pares de idiomas arbitrarios en pipelines automatizados, aprovechando la ejecucion en CPU para escalar horizontalmente sin GPUs.
- Subtitulado y localizacion de contenido: integrado en herramientas de postproduccion, permite generar subtitulos traducidos a multiples idiomas a partir de transcripciones, con la ventaja de no depender de APIs de terceros.
- Traduccion en aplicaciones de mensajeria o chat: con una ventana de contexto de 1024 tokens en el modelo base, puede gestionar conversaciones multi-turno y mensajes de longitud moderada en tiempo real.
- Prototipado e investigacion en traduccion automatica: sirve como baseline reproducible en formato ONNX para comparar tecnicas de cuantizacion o estrategias de decodificacion sin necesidad de infraestructura GPU.
- Despliegue en dispositivos de borde: el tamano reducido tras la cuantizacion int8 (1,3 GB) permite ejecutarlo en equipos de gama media, incluyendo portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la validacion de la exportacion ONNX frente al forward pass original (diferencia maxima de 8,1e-06), sin metricas de calidad de traduccion como BLEU, chrF o COMET para esta version cuantizada.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en CPU; en GPU, el modelo int8 ocupa aproximadamente 1,1 GB de pesos (suma de los dos grafos ONNX) mas memoria para activaciones y cache del decoder.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria puede ejecutar la version int8; para mayor throughput se recomienda RTX 3060 o superior, A10, L4, A100 o H100.
- Compatibilidad con GPU de consumo: si, cabe en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (principal, con soporte de CPU y GPU), integracion en aplicaciones nativas mediante las APIs de onnxruntime; no se distribuye en formato GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kein5/m2m100_1.2B-onnx-int8 | 1,2B | no disponible (base: 1024) | 100 (modelo base) | MIT | ONNX int8 |
| facebook/m2m100_1.2B | 1,2B | 1024 | 100 | MIT | PyTorch safetensors |
| facebook/nllb-200-distilled-600M | 600M | 1024 | 200 | CC-BY-NC-4.0 | PyTorch safetensors |
| Helsinki-NLP/opus-mt-* | ~75M por par | 512 | pares especificos | CC-BY-4.0 | PyTorch safetensors |

Frente al modelo original, esta version ofrece el mismo tamano de parametros con menor huella de memoria y ejecucion en CPU, a costa de una posible perdida de calidad por la cuantizacion int8. NLLB-200 distilled 600M cubre el doble de idiomas con la mitad de parametros, pero su licencia CC-BY-NC restringe el uso comercial. Los modelos OPUS-MT son mucho mas ligeros pero requieren un modelo distinto por par de idiomas, lo que complica el despliegue multilingue.

## Limitaciones y advertencias

- Es una conversion no oficial: Meta AI no ha participado ni respaldado esta version, por lo que no hay garantias de soporte ni mantenimiento.
- La cuantizacion dinamica int8 puede degradar la calidad de traduccion respecto al modelo original en fp32; no se han publicado metricas que cuantifiquen esta perdida.
- El modelo base M2M100 es de 2020 y su calidad esta por debajo de modelos de traduccion mas recientes como NLLB-200 o los sistemas actuales basados en LLM.
- Riesgo de alucinacion y de traducciones incorrectas en idiomas de bajos recursos o en textos especializados (juridico, medico, tecnico).
- La ventana de contexto del modelo base (1024 tokens) limita la traduccion de documentos largos, que deben fragmentarse.
- No se documentan sesgos especificos en la informacion proporcionada, pero el modelo base hereda los sesgos de sus datos de entrenamiento.
- La licencia MIT permite uso comercial, pero al ser una obra derivada se deben mantener los avisos de copyright y la atribucion correspondiente.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion indicada (2026-12-02) es futura respecto a la mayoria de referencias, lo que conviene verificar antes de adoptarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kein5/m2m100_1.2B-onnx-int8
- Modelo base: https://huggingface.co/facebook/m2m100_1.2B
- Paper M2M-100: https://arxiv.org/abs/2010.11125
- Proyecto VRCT-VOX (referenciado en la model card, sin URL directa en la informacion proporcionada)
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de cuantizacion de ONNX Runtime: https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html
