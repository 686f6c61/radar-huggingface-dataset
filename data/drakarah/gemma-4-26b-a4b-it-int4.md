# drakarah/gemma-4-26B-A4B-it-INT4

## Resumen

`drakarah/gemma-4-26B-A4B-it-INT4` es un checkpoint derivado de `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, la version instruction-tuned del modelo de mezcla de expertos (MoE) Gemma 4 de Google. El autor, drakarah, ha cuantizado los expertos enrutados a INT4 en formato de contenedor GPTQ y ha eliminado las torres de vision y audio, dejando un modelo estrictamente de texto a texto. El objetivo es doble: reducir el peso en disco respecto a los 51,6 GB del BF16 original y evitar repetir la conversion cada vez que se construye un motor de TensorRT Edge-LLM en hardware Jetson.

La arquitectura subyacente es un MoE con 128 expertos, top-8 y 30 capas, con 3,8B de parametros activos por token. El checkpoint pesa 17,1 GB en el repositorio y esta pensado para el flujo de trabajo `tensorrt_edgellm.builder.cli` del fork `drakarah/TensorRT-Edge-LLM` (rama `dev`), con decodificacion especulativa mediante el asistente MTP de Google. La licencia es Apache-2.0, heredada del modelo base, aunque el autor advierte de que no cuenta con el aval de Google.

Es relevante ahora porque demuestra una via practica de llevar un MoE de gran tamano a una placa Jetson AGX Orin de 32 GB con contexto de hasta 49.152 tokens y velocidades de decodificacion de decenas de tokens por segundo, algo que con el checkpoint BF16 completo seria inviable en ese hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (128 expertos, top-8, 30 capas) |
| Parametros totales | 26B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3,8B |
| Longitud de contexto | Hasta 49.152 tokens en capacidad de KV cache (verificado con needle hasta 45k) |
| Tipos de cuantizacion | INT4 en expertos enrutados (RTN simetrico, grupo 64); atencion, MLP denso, router, normas y embeddings en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (se menciona una prueba en neerlandes) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, con tensores `qweight` (int32, layout AutoGPTQ), `scales` (fp16) y `qzeros` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Google con 128 expertos, top-8 y 30 capas, con 3,8B de parametros activos. Los tensores fusionados de expertos `experts.gate_up_proj` [128, 1408, 2816] y `experts.down_proj` [128, 2816, 704] se han descompuesto en `gate_proj`, `up_proj` y `down_proj` por experto. La cuantizacion es round-to-nearest, simetrica, con tamano de grupo 64 (elegido porque 704 no es divisible por 128). No es GPTQ calibrado: los pesos de partida son los pesos QAT (quantisation-aware training) de la release INT4 de Google, por lo que no se usa conjunto de calibracion; "GPTQ" describe unicamente el formato del contenedor. El error de reconstruccion relativo RMS frente a los pesos BF16 (capa 3, experto 0) es de 0,081.

Un detalle tecnico importante: el `router.per_expert_scale` del modelo original se ha plegado en `down_proj` antes de cuantizar (de forma exacta) y se ha reiniciado a unos, porque el plugin MoE INT4 de TensorRT Edge-LLM no acepta esa entrada. El script de conversion es `scripts/quantize_gemma4_moe.py` del fork `drakarah/TensorRT-Edge-LLM`, rama `dev`. No se han publicado detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens ni si hubo RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo instruction-tuned (variante `-it`).
- Razonamiento multi-paso con parser de razonamiento `gemma4` en el servidor de TensorRT Edge-LLM (etiquetas think).
- Decodificacion especulativa mediante el asistente MTP `google/gemma-4-26B-A4B-it-assistant` (no incluido en el repo).
- Recuperacion de informacion en contexto largo: needle-in-a-haystack verificado en 8k, 16k, 33k y 45k tokens.
- Capacidades multilingues: no documentadas en la informacion disponible; la unica prueba mencionada es un prompt en neerlandes.
- Sin vision ni audio: las torres correspondientes han sido eliminadas.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.

## Casos de uso

- Inferencia en el borde (Jetson AGX Orin 32 GB): el checkpoint esta preparado para construir un motor de TensorRT Edge-LLM en unos 4 minutos y ejecutar decodificacion a 29-46 tok/s con muestreo (temperatura 1.0, top-k 64, top-p 0.95), lo que permite desplegar un MoE de 26B en una placa embebida sin GPU de datacenter.
- Informes de negocio y generacion de documentos largos: con capacidad de KV cache de 49.152 tokens y recuperacion fiable hasta 45k, es adecuado para redactar informes que requieran consultar documentacion extensa en el mismo prompt.
- Sistemas de preguntas y respuestas sobre corpus extensos: el rendimiento verificado en needle-in-a-haystack a 8k-45k tokens lo hace apto para RAG con muchos fragmentos concatenados.
- Asistentes de texto en entornos con restricciones de memoria: al ocupar unos 26 GB de memoria de la placa con capacidad de 49.152 tokens, cabe en dispositivos de 32 GB donde un BF16 de 51,6 GB no cabria.
- Pipelines de generacion acelerada con decodificacion especulativa: la integracion con el asistente MTP y la configuracion `mtp` del servidor permiten reducir la latencia en cargas de un solo stream.
- Prototipado rapido de motores TensorRT: al incluir ya todo lo que necesita el builder de checkpoint-direct, evita descargar y convertir los 51,6 GB del BF16 en cada iteracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas por el autor son:

| Metrica | Valor | Entorno |
|---|---|---|
| Velocidad de decodificacion | 29-46 tok/s | Jetson AGX Orin 32 GB, MAXN, single stream, KV cache INT8, asistente MTP, tree 16 |
| Tiempo de construccion del motor | ~4 minutos | Desde este checkpoint |
| Recuperacion needle-in-a-haystack | Correcta en 8k, 16k, 33k y 45k tokens | Mismo entorno |
| Memoria del servidor | ~26 GB | Capacidad de 49.152 tokens |
| Error de reconstruccion (RMS relativo) | 0,081 | Capa 3, experto 0, frente a BF16 |

## Requisitos de hardware

- VRAM/memoria estimada: el servidor ocupa aproximadamente 26 GB de memoria en una Jetson AGX Orin de 32 GB con capacidad de 49.152 tokens y KV cache INT8. El repositorio pesa 17,1 GB en disco.
- GPU recomendadas: Jetson AGX Orin 32 GB es el entorno validado por el autor. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos que lo confirmen; el modelo esta orientado a TensorRT Edge-LLM y al plugin MoE INT4, no a llama.cpp u Ollama.
- Opciones de despliegue: TensorRT Edge-LLM (fork `drakarah/TensorRT-Edge-LLM`, rama `dev`), con `tensorrt_edgellm.builder.cli` y `tensorrt_edgellm.server`. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: 29-46 tok/s en decodificacion con muestreo en Jetson AGX Orin 32 GB, single stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `drakarah/gemma-4-26B-A4B-it-INT4` | 26B totales, 3,8B activos (MoE) | Hasta 49.152 tokens en KV cache | 29-46 tok/s en Jetson AGX Orin 32 GB; needle correcto hasta 45k | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento del registro) |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` | 26B totales, 3,8B activos (MoE) | No disponible | No disponible | Apache-2.0 | Hugging Face (modelo base oficial) |
| `google/gemma-4-26B-A4B-it-assistant` | No disponible | No disponible | Asistente MTP para decodificacion especulativa | No disponible | Hugging Face (no incluido en este repo) |

El checkpoint de drakarah se diferencia del base en el formato de los expertos (INT4 con contenedor GPTQ frente a BF16), en la eliminacion de vision y audio y en el plegado de `per_expert_scale`. No se dispone de datos de rendimiento del modelo base en el mismo hardware para comparar directamente.

## Limitaciones y advertencias

- Solo texto: no acepta imagenes ni audio.
- El asistente MTP (`google/gemma-4-26B-A4B-it-assistant`) es de Google y no esta incluido en el repositorio; hay que descargarlo aparte.
- La cuantizacion de expertos es RTN sin calibracion; el autor no ha ejecutado benchmarks mas alla de las comprobaciones descritas, por lo que el impacto en calidad frente al BF16 no esta cuantificado.
- Riesgo de alucinacion: el propio autor advierte de que el modelo puede inventar y recomienda verificar cualquier cifra contra los datos de origen.
- `router.per_expert_scale` esta neutralizado a proposito (plegado en `down_proj`); no se debe cargar este checkpoint con codigo que vuelva a aplicarlo.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Licencia Apache-2.0 heredada del modelo base, con la advertencia de que Gemma es marca de Google y este checkpoint derivado no cuenta con su aval.
- El modelo tiene 0 descargas y 0 likes en el momento del registro, lo que indica un checkpoint muy reciente y sin validacion comunitaria.
- No hay informacion sobre idiomas soportados ni sobre soporte de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/drakarah/gemma-4-26B-A4B-it-INT4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Asistente MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Fork de TensorRT Edge-LLM: https://github.com/drakarah/TensorRT-Edge-LLM (rama `dev`)
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
