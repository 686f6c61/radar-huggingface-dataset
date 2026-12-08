# edgebites/LFM2.5-230M-Q8-NPU

## Resumen

LFM2.5-230M-Q8-NPU es un paquete de pesos optimizado para la unidad de procesamiento neuronal (NPU) del Qualcomm Snapdragon 8 Gen 2 (SM8550, HTP v73), derivado del modelo base LiquidAI/LFM2.5-230M de Liquid AI. Lo publica el usuario edgebites bajo el pipeline de exportacion litert-torch `npu_export` y se distribuye en formato LiteRT-LM (`.litertlm`), no en safetensors ni GGUF. El interes es practico: permite ejecutar un modelo de lenguaje de 230 millones de parametros directamente en la NPU de un telefono movil con latencias y tasas de decodificacion muy superiores a las de una ejecucion en CPU.

El modelo hereda la arquitectura hibrida de la familia LFM2.5, que combina convoluciones cortas con atencion, y se ofrece en tres variantes de cuantizacion: cabecera LM en int4 o int8, y pesos procedentes del checkpoint QAD (quantization-aware distilled) o del checkpoint base sin QAT. Los tamanos van de 279 a 313 MB, lo que lo hace apto para despliegue en dispositivos con memoria limitada.

Su relevancia actual reside en que demuestra que un LLM pequeno puede compilarse y ejecutarse en el acelerador NPU de un SoC comercial con un rendimiento medido (hasta 1243 tokens/s en prefill y 71 tokens/s en decodificacion) y una calidad de perplejidad razonable (PPL de 11.89 a 13.28 segun variante). Es, por tanto, una pieza util para quienes investigan inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con convoluciones cortas y atencion (LFM2.5) |
| Parametros totales | 230 M (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 pesos, int16 activaciones, embedding int8, cabecera LM int8 o int4 |
| Idiomas soportados | no disponible |
| Licencia | other (LFM 1.0 de Liquid AI) |
| Formato de pesos | LiteRT-LM (`.litertlm`), compilado para SM8550/HTP v73 |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM2.5-230M emplea una arquitectura hibrida que intercala bloques de convolucion corta con bloques de atencion, un diseno habitual en la familia LFM2 de Liquid AI para reducir el coste computacional en secuencias largas manteniendo capacidad de modelado. El paquete publicado no entrena el modelo desde cero: parte de dos checkpoints de Liquid AI, el QAD en FP32 (destilado con reconocimiento de cuantizacion para despliegue Q4_0) y el base publico en FP16 sin QAT, y los somete a un pipeline de exportacion propio.

Ese pipeline (`npu_export` de litert-torch) consta de cuatro etapas: exportacion, calibracion, SRQ (static range quantization) y compilacion QNN. El autor indica que uso un builder personalizado para adaptar la arquitectura hibrida conv/atencion al compilador de Qualcomm. Un dato relevante es que la receta no exige una fuente QAT: segun las mediciones del autor, el checkpoint base sufre la misma penalizacion de calidad (+4.0% de perplejidad) que el QAD, aunque con mejor perplejidad absoluta.

## Capacidades

- Generacion de texto autoregresiva en el dispositivo, con calidad coherente segun las pruebas del autor (respuestas correctas a "17+25" = 42, poemas coherentes sobre la lluvia, listas de colores que incluyen Indigo y Violet).
- Razonamiento aritmetico basico y tareas de conocimiento general sencillas.
- Ejecucion en la NPU del Snapdragon 8 Gen 2 mediante LiteRT-LM, con prefill y decodificacion acelerados por hardware.
- Soporte de chat mediante ruta raw: el motor de plantillas jinja del runtime rechaza la plantilla de chat de LFM2.5, por lo que el prompt debe renderizarse en el host y pasarse con `--raw`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el paquete es solo de texto.

## Casos de uso

- Asistentes de texto embebidos en aplicaciones moviles: el modelo se ejecuta en la NPU del SM8550 con 71 tokens/s de decodificacion, suficiente para respuestas conversacionales fluidas sin salir del dispositivo y sin coste de API.
- Autocompletado y sugerencias en teclados o editores moviles: con 279 MB de pesos y un consumo de memoria de pico de unos 583-623 MB, cabe en telefonos de gama alta sin desplazar otras aplicaciones.
- Clasificacion y etiquetado de texto en el borde: resumen de notas, extraccion de entidades o categorizacion de mensajes sin enviar datos a la nube, lo que ayuda con requisitos de privacidad.
- Pruebas de inferencia en NPU para investigacion: el paquete sirve como referencia reproducible (con checksums SHA-256) para medir prefill, decodificacion y consumo de memoria en HTP v73.
- Generacion de respuestas cortas en asistentes de voz o domotica local: la latencia baja de decodificacion permite integrarlo en flujos de turno corto donde la respuesta debe llegar en menos de un segundo.
- Prototipado de pipelines LiteRT-LM: util para validar la cadena exportacion-calibracion-SRQ-QNN antes de portar modelos mayores de la familia LFM2 a otros SoC Qualcomm.

## Benchmarks y rendimiento

Mediciones del autor en SM8550/HTP v73 con `bench-npu -p 128 -d 256 --runs 3`:

| Bundle | Fuente | Tamano | Prefill (t/s) | Decode (t/s) | PPL host (delta vs fuente) | Memoria pico |
|---|---|---|---|---|---|---|
| QAD_Q8_out4 | QAD fp32 | 279.5 MB | 1243.3 | 71.1 | 13.28 (+4.1%) | ~583 MB |
| base_Q8_out4 | base bf16 | 279 MB | 1129 | 69.9 | 11.92 (+4.0%) | ~596 MB |
| base_Q8 | base bf16 | 313 MB | 1131 | 65.4 | 11.89 (+3.7%) | ~623 MB |

En FP32, el modelo base obtiene mejor perplejidad que el QAD (11.46 frente a 12.76). Los grafos derivados de la fuente base son aproximadamente un 9% mas lentos en prefill por partir de bf16. La variante con cabecera int4 ahorra 34 MB y gana 4.5 t/s de decodificacion frente a la de cabecera int8.

## Requisitos de hardware

- NPU Qualcomm Snapdragon 8 Gen 2 (SM8550, HTP v73). El paquete esta compilado exclusivamente para esta plataforma.
- Runtime LiteRT-LM 0.19.0.dev y QAIRT 2.50, con las librerias de despacho y compilacion de Qualcomm instaladas.
- Memoria: pico de `MemAvailable` de aproximadamente 583-623 MB durante la ejecucion, liberada al salir.
- No es ejecutable en GPU de escritorio (A100, H100, RTX 4090) ni en CPU convencional mediante llama.cpp, Ollama, vLLM o TGI: el formato `.litertlm` esta ligado al backend NPU de Qualcomm.
- Throughput medido: hasta 1243 t/s de prefill y 71 t/s de decodificacion en la variante QAD con cabecera int4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Plataforma | Licencia |
|---|---|---|---|---|---|
| LFM2.5-230M-Q8-NPU (este) | 230 M | no disponible | LiteRT-LM | NPU SM8550 | LFM 1.0 |
| LiquidAI/LFM2.5-230M (base) | 230 M | no disponible | safetensors (FP16/FP32) | CPU/GPU generica | LFM 1.0 |
| Otros modelos de 200-300 M en LiteRT-LM para NPU | no disponible | no disponible | LiteRT-LM | NPU Qualcomm | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta compilado solo para SM8550/HTP v73; no funciona en otros SoC Qualcomm ni en hardware de escritorio.
- El motor jinja del runtime rechaza la plantilla de chat de LFM2.5, por lo que el chat exige renderizar el prompt en el host y usar la ruta raw.
- Existe un fallo conocido en el grafo de prefill: el estado de convolucion se toma de las ultimas posiciones de la ventana (posiciones fijas, sin canal de mascara valida), de modo que prompts de turno corto o vacio pueden emitir eos. Los prompts con semilla son mas robustos.
- La licencia es "other" (LFM 1.0 de Liquid AI); el uso comercial esta sujeto a los terminos de dicha licencia, que no se detallan en la informacion disponible.
- Riesgo de alucinacion y sesgos: no hay evaluaciones publicadas en la informacion proporcionada; con 230 M de parametros es esperable una fiabilidad limitada en conocimiento factual.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible.
- La perplejidad aumenta entre un 3.7% y un 4.1% respecto a la fuente tras la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/edgebites/LFM2.5-230M-Q8-NPU
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-230M
- LiteRT-LM: no disponible en la informacion proporcionada
- QAIRT 2.50: no disponible en la informacion proporcionada
- Paper o blog de LFM2.5: no disponible en la informacion proporcionada
