# geoffsym/Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt

## Resumen

Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt es un paquete de pesos cuantizados en formato Basalt del modelo Gryphe/Gemma-4-26B-A4B-StyleTune-V2, un fine-tune de google/gemma-4-26B-A4B-it. El paquete lo publica el usuario geoffsym y sigue la misma receta de cuantizacion que jesdga/Gemma-4-Basalt: expertos enrutados en NVFP4, atencion, MLP y cabeza en FP8, torre de vision en BF16 y un drafter de decodificacion especulativa (google/gemma-4-26B-A4B-it-assistant).

Se trata de un modelo de arquitectura MoE (Mixture of Experts) multimodal de tipo image-text-to-text, con 26B de parametros totales y 4B activos segun la nomenclatura A4B. El paquete ocupa 17,16 GiB (18.425.224.687 bytes) y esta pensado para servirse con el motor Basalt 0.6.0 o superior sobre GPU NVIDIA Blackwell (sm_120), con soporte de contexto de hasta 262.144 tokens.

Su relevancia practica reside en que permite ejecutar un modelo MoE multimodal de 26B en una GPU de consumo de 16 GB mediante cuantizacion agresiva y decodificacion especulativa, con un rendimiento medido de 107,2 tokens/s en decodificacion y 1.703,9 tokens/s en prefill. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); cuantizacion NVFP4 en expertos enrutados, FP8 en atencion/MLP/cabeza, BF16 en torre de vision |
| Parametros totales | 26B (segun nomenclatura del modelo base) |
| Parametros activos | 4B (segun nomenclatura A4B) |
| Longitud de contexto | 262.144 tokens (configuracion de ejemplo y benchmark) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (atencion, MLP, cabeza), BF16 (torre de vision); KV cache en fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), fichero `Gryphe_Gemma-4-26B-A4B-StyleTune-V2-NVFP4-F8.basalt` |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de estilo (StyleTune v2) sobre google/gemma-4-26B-A4B-it, un modelo MoE multimodal que procesa texto e imagenes. La arquitectura combina una torre de vision y un tronco MoE con 26B de parametros totales y 4B activos por token. El paquete Basalt no modifica la arquitectura: aplica cuantizacion por componentes (NVFP4 en los expertos enrutados, FP8 en atencion, MLP y cabeza, y BF16 en la torre de vision) y anade un drafter de decodificacion especulativa, google/gemma-4-26B-A4B-it-assistant, para acelerar la generacion.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el fine-tune de estilo empleo RLHF o DPO; esa informacion no aparece en la model card proporcionada. La innovacion tecnica destacable del paquete es la combinacion de cuantizacion NVFP4/FP8 con decodificacion especulativa, que permite servir un modelo de 26B en 16 GB de VRAM con una tasa de aceptacion del borrador del 57,0%.

## Capacidades

- Generacion de texto y razonamiento en el tronco MoE de Gemma 4.
- Procesamiento multimodal image-text-to-text: entrada de imagenes junto con texto.
- Ajuste de estilo (StyleTune v2) heredado del modelo base Gryphe/Gemma-4-26B-A4B-StyleTune-V2.
- Contexto largo de hasta 262.144 tokens.
- Decodificacion especulativa mediante el drafter google/gemma-4-26B-A4B-it-assistant.
- Soporte de vision dinamica en el motor Basalt (`--vision dynamic`).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible (no se documenta en la informacion proporcionada).

## Casos de uso

- Atencion al cliente con documentos largos: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite incluir historiales extensos, manuales o bases de conocimiento completas en una sola ventana.
- Analisis de imagenes en pipelines de soporte: al ser image-text-to-text, puede recibir capturas de pantalla o fotografias y generar descripciones o diagnosticos textuales combinados con contexto conversacional.
- Generacion de texto con estilo controlado: el fine-tune StyleTune v2 esta orientado a ajustar el estilo de la respuesta, adecuado para asistentes de redaccion o generacion creativa con una voz definida.
- Despliegue en estaciones de trabajo con GPU de consumo: con 17,16 GiB de pesos y 11,41 GiB de VRAM medidas en el benchmark, cabe en una RTX 5060 Ti de 16 GB, lo que permite prototipado local de un MoE multimodal de 26B.
- Procesamiento por lotes de alto rendimiento: el prefill medido de 1.703,9 tokens/s y la decodificacion de 107,2 tokens/s lo hacen viable para tareas de resumen o clasificacion de documentos extensos en servidor con Blackwell.
- Investigacion sobre cuantizacion NVFP4/FP8: el paquete sirve como referencia reproducible para evaluar el impacto de la cuantizacion por componentes en modelos MoE multimodales.
- Evaluacion de decodificacion especulativa: el drafter incluido y la tasa de aceptacion del 57,0% permiten estudiar el equilibrio entre velocidad y fidelidad en generacion autoregresiva.

## Benchmarks y rendimiento

Medido en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.3.573.gaaec0942c`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion del borrador | VRAM (GiB) | RAM (GiB) | Flags |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| 262.144 | `fp16` | 2.048 | 1.703,9 | 107,2 | 57,0% | 11,41 | 11,06 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 11,41 GiB medidos en el benchmark con contexto de 262.144 tokens, KV en fp16 y vision dinamica; el fichero de pesos ocupa 17,16 GiB en disco.
- GPU recomendadas: NVIDIA Blackwell (sm_120), requisito del motor Basalt 0.6.0+; el benchmark se realizo en una RTX 5060 Ti de 16 GB.
- Cabe en GPU de consumo: si, en RTX 5060 Ti de 16 GB (y previsiblemente en cualquier Blackwell con 16 GB o mas de VRAM).
- Opciones de despliegue: motor Basalt (`basalt-inference serve`) con `--max-context 262144`, `--kv fp16`, `--vision dynamic` y `--vram-reserve-mib 1024`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: prefill de 1.703,9 tokens/s y decodificacion de 107,2 tokens/s en el hardware de referencia; RAM del sistema de 11,06 GiB en el mismo benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt | 26B totales / 4B activos | 262.144 | Basalt (NVFP4/FP8/BF16) | Apache 2.0 | Paquete cuantizado con drafter incluido |
| Gryphe/Gemma-4-26B-A4B-StyleTune-V2 | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Modelo base del paquete, sin cuantizar |
| jesdga/Gemma-4-Basalt | 26B totales / 4B activos | no disponible | Basalt | no disponible | Misma receta de cuantizacion aplicada a google/gemma-4-26B-A4B-it |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | no disponible | no disponible | Apache 2.0 | Modelo instruct original de Google |

## Limitaciones y advertencias

- Requiere Basalt 0.6.0 o superior y GPU NVIDIA Blackwell (sm_120); no es portable a otros motores de inferencia sin conversion adicional.
- El paquete esta cuantizado en NVFP4/FP8, por lo que puede presentar degradacion de calidad frente al modelo base en BF16; no se han publicado evaluaciones de calidad que lo cuantifiquen.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos especificos del fine-tune de estilo sobre este aspecto.
- Idiomas soportados no documentados en la informacion disponible.
- El modelo es un fine-tune de estilo de terceros (Gryphe) sobre Gemma 4; la licencia Apache 2.0 consta en la model card, pero conviene verificar las condiciones del modelo base de Google antes de uso comercial.
- Las cifras de rendimiento provienen de un unico benchmark en una RTX 5060 Ti de 16 GB con Basalt 0.7.3; no hay datos en otras configuraciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/Gryphe_Gemma-4-26B-A4B-StyleTune-V2-basalt
- Modelo base: https://huggingface.co/Gryphe/Gemma-4-26B-A4B-StyleTune-V2
- Modelo original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Paquete de referencia: https://huggingface.co/jesdga/Gemma-4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
