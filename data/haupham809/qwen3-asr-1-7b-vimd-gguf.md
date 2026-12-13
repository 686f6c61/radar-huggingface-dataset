# haupham809/qwen3-asr-1.7b-vimd-GGUF

## Resumen

Qwen3-ASR-1.7B ViMD (GGUF) es una conversión al formato GGUF del ajuste fino completo `duclvQ/qwen3-asr-1.7b-vimd-full`, que a su vez parte del modelo de reconocimiento automático de voz Qwen3-ASR-1.7B de Alibaba Qwen. El ajuste fino se ha realizado sobre el corpus ViMD de dialectos vietnamitas (regiones Norte y Centro), de modo que el modelo está especializado en transcribir habla vietnamita con acentos regionales que el modelo base reconoce peor.

Este repositorio, publicado por el usuario haupham809, empaqueta el modelo en dos ficheros GGUF: el backbone de texto cuantizado a Q5_K_M (1,2 GB) y el codificador de audio cuantizado a Q8_0 (340 MB). El objetivo es permitir la inferencia del sistema ASR completo en llama.cpp, incluyendo hardware de gama baja, sin necesidad de GPU de datacenter.

La relevancia es doble: por un lado, demuestra que los modelos ASR multimodales de la familia Qwen3 pueden ejecutarse en llama.cpp mediante el soporte `Qwen3ASRTextModel`/`Qwen3ASRMmprojModel`; por otro, ofrece una alternativa ligera y de licencia Apache-2.0 para transcripción de vietnamita con variación dialectal, aunque con la advertencia de que el corpus de entrenamiento tiene licencia CC-BY-NC-ND-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR multimodal: codificador de audio + backbone de lenguaje tipo transformer (Qwen3-ASR) |
| Parametros totales | 1.720.574.976 (1,72 B en safetensors); la model card del ajuste fino original indica 2,04 B incluyendo codificador de audio y LLM |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (backbone de texto), Q8_0 (codificador de audio, mmproj) |
| Idiomas soportados | vietnamita (vi); otros idiomas pueden rendir peor que el modelo base |
| Licencia | Apache-2.0 (pesos base); el corpus de ajuste fino ViMD es CC-BY-NC-ND-4.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un sistema ASR multimodal compuesto por un codificador de audio y un backbone de lenguaje derivado de Qwen3. El ajuste fino es completo (audio encoder + LLM) sobre el corpus ViMD, un conjunto de voz vietnamita con dialectos de las regiones Norte y Centro. Según la model card, el ajuste fino utiliza embeddings de entrada/salida atados (tied), por lo que el GGUF resultante no incluye un `output.weight` separado y ocupa menos que el GGUF del modelo base con la misma cuantización.

La conversión se realizó con `convert_hf_to_gguf.py` de llama.cpp master, con soporte para `Qwen3ASRTextModel` y `Qwen3ASRMmprojModel`, y la cuantización del backbone con `llama-quantize --allow-requantize` a Q5_K_M. El modelo emite la etiqueta `language <lang>` seguida de la transcripción, igual que el modelo base. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz (ASR) en vietnamita, con especial atención a dialectos del Norte y Centro.
- Transcripción con etiqueta de idioma de salida (`language <lang>` seguida del texto).
- Ejecución en llama.cpp mediante `llama-server`, con soporte de endpoints compatibles.
- Inferencia en hardware de gama baja: la model card reporta ~80 tok/s en una GTX 1650 Ti de 4 GB con límite de potencia a 50 W.
- Capacidad conversacional declarada en las etiquetas del repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá del propio ASR ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de reuniones y entrevistas en vietnamita: el ajuste fino sobre ViMD mejora la precisión en hablantes con acento del Norte y Centro, adecuado para documentación interna y subtitulado.
- Subtitulado automático de vídeo y pódcast: el modelo puede generar transcripciones con etiqueta de idioma, integrable en pipelines de postproducción.
- Atención al cliente en vietnamita: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, ejecutable en servidores modestos gracias al tamaño de 1,2 GB del backbone.
- Investigación lingüística y dialectología: evaluación comparativa de reconocimiento entre variantes regionales, usando las métricas WER reportadas como referencia.
- Despliegue en dispositivos de borde: con 1,2 GB + 340 MB en GGUF, cabe en GPU consumer de 4 GB o en CPU, útil para aplicaciones de dictado o asistentes locales.
- Prototipado rápido de ASR en llama.cpp: sirve como ejemplo de integración de modelos ASR multimodales Qwen3 en `llama-server` con endpoints compatibles.
- Generación de datasets de voz etiquetados: transcripción masiva de audio vietnamita para entrenar o evaluar otros sistemas.

## Benchmarks y rendimiento

Datos reportados en la model card con el GGUF Q5_K_M sobre el split de test público de ViMD (muestras pequeñas):

| Prueba | WER Qwen3-ASR-1.7B ViMD Q5_K_M | WER Qwen3-ASR-1.7B base Q8_0 |
|---|---|---|
| 12 clips Norte (Cao Bang) | 6,2 % | 13,3 % |
| 6 clips Centro (Nghe An / Thanh Hoa) | 9,9 % | 11,7 % |

Rendimiento de decodificación: ~80 tok/s en GTX 1650 Ti 4 GB con límite de potencia a 50 W. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,6 GB para los dos ficheros GGUF (1,2 GB texto Q5_K_M + 340 MB audio Q8_0), más overhead de contexto y de llama.cpp.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; la model card valida GTX 1650 Ti 4 GB. Para mayor throughput, RTX 3060/4060, RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en GTX 1650 Ti, RTX 3050/3060, RTX 4060 y superiores.
- Opciones de despliegue: llama.cpp (`llama-server` con `-hf haupham809/qwen3-asr-1.7b-vimd-GGUF:Q5_K_M`), requiere build con soporte Qwen3-ASR (PR #32571 de ggml-org/llama.cpp, probado con build b13209). No se documenta soporte en vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: ~80 tok/s en GTX 1650 Ti 4 GB a 50 W; no hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR-1.7B ViMD (este) | 1,72 B (2,04 B con encoder) | no disponible | vietnamita | Apache-2.0 (pesos); dataset ViMD CC-BY-NC-ND-4.0 | GGUF |
| Qwen3-ASR-1.7B base | 1,7 B | no disponible | multilingüe (no detallado) | Apache-2.0 | safetensors, GGUF |
| duclvQ/qwen3-asr-1.7b-vimd-full | 2,04 B | no disponible | vietnamita | Apache-2.0 (con caveat de dataset) | safetensors |

El modelo base Qwen3-ASR-1.7B obtiene peor WER en los dialectos evaluados (13,3 % y 11,7 % frente a 6,2 % y 9,9 % del ajuste fino), según los datos de la model card. No se dispone de comparación con otros sistemas ASR vietnamitas en la información proporcionada.

## Limitaciones y advertencias

- Especialización en vietnamita: otros idiomas pueden rendir peor que el modelo base Qwen3-ASR-1.7B.
- El ajuste fino se entrenó sobre el dataset ViMD, con licencia CC-BY-NC-ND-4.0; la model card original pide verificar esa licencia antes de cualquier uso comercial, aunque los pesos base sean Apache-2.0.
- Las métricas de evaluación se basan en muestras pequeñas (12 y 6 clips), por lo que la estimación de WER tiene alta incertidumbre.
- Riesgo de alucinación y errores de transcripción en audio con ruido, solapamiento de hablantes o acentos no representados en ViMD.
- No se documentan sesgos específicos ni limitaciones de contexto; el contexto máximo no está disponible.
- Requiere un build de llama.cpp con soporte Qwen3-ASR (PR #32571); versiones anteriores no cargarán el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente.
- El modelo emite la etiqueta `language <lang>` en la salida, lo que requiere postprocesado si se integra en pipelines que esperan solo texto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/haupham809/qwen3-asr-1.7b-vimd-GGUF
- Ajuste fino original: https://huggingface.co/duclvQ/qwen3-asr-1.7b-vimd-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- PR de soporte Qwen3-ASR en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32571
