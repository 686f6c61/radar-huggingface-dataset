# 1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

Este repositorio es un espejo (re-host) del archivo GGUF Q4_K_M generado por bartowski para el modelo DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario 1bit-MONSTER. No se trata de un modelo nuevo ni de una cuantizacion propia: los bytes son identicos a los de bartowski en la revision `9cc28b17e86fa2415fcb070f8ee5ec27c965aa61`, y el autor lo redistribuye junto con mediciones de rendimiento para su propio motor de inferencia (1bit engine) sobre hardware Strix Halo. El modelo subyacente es un destilado de razonamiento de DeepSeek sobre la base Qwen2.5-1.5B, con 1.777.088.000 parametros.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de razonamiento de 1,5B parametros que cabe en cualquier GPU de consumo y en equipos con memoria unificada. Por otro, el propio autor advierte de que la cuantizacion Q4_K_M incluida queda por debajo de su umbral de calidad: mide un 76,9 % de coincidencia top-1 (KLD media 0,1837) frente al BF16 del modelo original, cuando su criterio para una cuantizacion anunciada es del 95 %. Para uso en produccion, la recomendacion del autor es emplear Q8_0 o superior.

El interes practico esta en el ecosistema: es un punto de entrada ligero a la familia DeepSeek-R1 con licencia MIT, util para prototipado de cadenas de razonamiento, pruebas de motores de inferencia alternativos y despliegue en equipos sin GPU dedicada de gran capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B, destilado de razonamiento DeepSeek-R1); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); el autor recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base) |
| Formato de pesos | GGUF (`DeepSeek-R1-Distill-Qwen-1.5B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, un destilado de la familia DeepSeek-R1 sobre la arquitectura de Qwen2.5-1.5B. La model card de este repositorio no aporta detalles sobre la composicion del dataset de destilacion, el numero de tokens de entrenamiento ni las etapas de RLHF o DPO; esa informacion corresponderia a la model card del modelo original de DeepSeek, no incluida aqui. La etiqueta `reasoning` indica que el modelo esta entrenado para producir cadenas de razonamiento antes de la respuesta final, con etiquetas think en la salida.

La innovacion tecnica documentada en este repositorio no esta en el modelo, sino en la infraestructura de medicion: el autor publica resultados de rendimiento del motor 1bit sobre un AMD Ryzen AI Max+ 395 (Radeon 8060S) usando la ruta GGUF de llama.cpp con `--device HRX0 -ngl 99`. La cuantizacion Q4_K_M es la estandar de llama.cpp con matriz de importancia (imatrix), aunque el autor no confirma haberla generado el mismo.

## Capacidades

- Generacion de texto con razonamiento explicito: produce cadenas de pensamiento antes de la respuesta, con etiquetas think.
- Razonamiento matematico y logico de nivel basico-medio, limitado por el tamano de 1,5B parametros.
- Generacion de codigo sencillo y explicaciones paso a paso.
- Conversacion multi-turno (etiqueta `conversational`).
- Compatible con endpoints (etiqueta `endpoints_compatible`), lo que facilita su integracion en servidores de inferencia con API.
- Capacidades multilingues: no documentadas en la informacion disponible.
- Tool calling, function calling y agentes: no documentados en la informacion proporcionada.
- Vision y audio: no soportados.

## Casos de uso

- Prototipado de razonamiento en local: sirve para validar pipelines de chain-of-thought y formateo de etiquetas think en un equipo de sobremesa antes de escalar a modelos mayores de la familia R1.
- Pruebas de motores de inferencia alternativos: el repositorio esta pensado explicitamente para el motor 1bit sobre Strix Halo, por lo que es util para comparar throughput y calidad frente a llama.cpp estandar u Ollama.
- Despliegue en hardware con memoria unificada: con 1,1 GB de repositorio y un unico archivo Q4_K_M, cabe en equipos tipo mini-PC con APU y permite inferencia a 176 tok/s de generacion en el hardware medido.
- Asistente de razonamiento para tareas acotadas: clasificacion con justificacion, resolucion de problemas aritmeticos simples y explicaciones didacticas en entornos sin GPU dedicada.
- Educacion e investigacion: material ligero para estudiar el efecto de la destilacion de razonamiento en modelos pequenos y para reproducir mediciones de KLD entre cuantizaciones.
- Evaluacion de calidad de cuantizaciones: el propio autor lo usa como caso de prueba para su umbral de calidad (76,9 % top-1 frente a BF16), lo que lo convierte en un ejemplo practico de auditoria de GGUF.
- Base para fine-tuning ligero: al ser MIT y tener 1,5B parametros, es viable ajustarlo en una sola GPU de consumo para dominios especificos, aunque no se documenta soporte oficial de entrenamiento en este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo publica mediciones de rendimiento de inferencia y de fidelidad de la cuantizacion:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 frente a BF16 | 76,9 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD media frente a BF16 | 0,1837 | mismas condiciones |
| Umbral de calidad del autor | 95 % top-1 | criterio interno para cuantizaciones anunciadas |
| pp512 (prefill) | 7.032 ± 90 tok/s | Strix Halo, motor 1bit, llama.cpp build 5776842df |
| tg128 (generacion) | 176 ± 0,7 tok/s | mismas condiciones, `llama-bench -p 512 -n 128 -r 3` |
| pp512 (backend Vulkan retirado) | 1.643 tok/s | medicion de 2026-09 |
| tg128 (backend Vulkan retirado) | 86,7 tok/s | medicion de 2026-09 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,1 GB para el archivo Q4_K_M; con overhead de contexto y cache KV, entre 1,5 y 2,5 GB segun longitud de contexto.
- Cabe en cualquier GPU de consumo con 4 GB o mas (GTX 1650, RTX 3050, RX 6600) y en iGPU con memoria compartida.
- GPU recomendadas para mayor throughput: RTX 4090, RTX 3090, A100 o H100, aunque el modelo esta sobredimensionado para ellas y el cuello de botella sera el propio modelo, no el hardware.
- Hardware medido por el autor: AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada), 176 tok/s de generacion.
- Opciones de despliegue: llama.cpp (ruta documentada), motor 1bit (`1bit serve -m ... --device hrx`), y por compatibilidad de formato GGUF, Ollama, LM Studio o llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa sin conversion.
- Latencia: no disponible de forma desagregada; el throughput medido sugiere respuestas cortas en menos de un segundo en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (BF16) | 1,78B | no disponible | MIT | safetensors | Referencia de calidad; el GGUF Q4_K_M solo alcanza 76,9 % top-1 frente a el |
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (bartowski) | 1,78B | no disponible | MIT | GGUF | Origen real de los bytes de este repositorio; incluye multiples cuantizaciones |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun model card publica de Qwen) | Apache 2.0 | safetensors, GGUF | Sin destilacion de razonamiento; mas rapido en respuestas directas |
| DeepSeek-R1-Distill-Llama-8B | 8,03B | no disponible | MIT | safetensors, GGUF | Misma familia, mayor calidad de razonamiento a costa de ~5x mas memoria |

## Limitaciones y advertencias

- Calidad de cuantizacion insuficiente segun el propio autor: 76,9 % de coincidencia top-1 frente a BF16, muy por debajo de su umbral del 95 %. No usar Q4_K_M si la fidelidad de razonamiento es critica.
- El repositorio es un espejo: no hay garantia de mantenimiento ni de actualizacion respecto al original de bartowski; conviene verificar la revision antes de fijar una dependencia.
- Riesgo de alucinacion alto por el tamano (1,5B) y por el estilo de razonamiento extendido, que puede producir cadenas de pensamiento plausibles pero incorrectas.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada en esta ficha; no asumir la ventana de Qwen2.5 sin comprobarla en el modelo base.
- Sin soporte documentado de tool calling, agentes o vision; no apto para pipelines que requieran esas capacidades.
- Licencia MIT permite uso comercial sin restricciones de atribucion mas alla de conservar el aviso, pero el modelo hereda los sesgos del dataset de destilacion de DeepSeek, no auditados aqui.
- El rendimiento medido (176 tok/s) corresponde a un hardware concreto y a un motor propietario; no es extrapolable a otras configuraciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/1bit-MONSTER/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Cuantizacion original de bartowski: https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Motor 1bit: https://github.com/1bit-MONSTER/engine
- Familia de modelos del autor: https://huggingface.co/1bit-MONSTER#families
