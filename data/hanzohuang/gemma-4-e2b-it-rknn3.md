# HanzoHuang/Gemma-4-E2B-it-RKNN3

## Resumen

Gemma 4 E2B IT RKNN3 es una conversion del modelo instructivo Gemma 4 E2B de Google, realizada por HanzoHuang para ejecutarse en la NPU Rockchip RK3572 mediante el formato RKNN3. El paquete incluye unicamente la torre de texto (text tower) en cuantizacion W4A16, sin encoders de imagen ni de audio, y esta pensado para despliegue en placa (board-validated) con un contexto compilado de 1.024 tokens.

El modelo base es `google/gemma-4-E2B-it`, de arquitectura disponible en la model card original, e incorpora licencia Apache-2.0. La relevancia de esta publicacion radica en que permite ejecutar un modelo instructivo de Google en hardware Rockchip de 4 GiB de RAM sin GPU dedicada, con un consumo medido de aproximadamente 1,46 GiB en contenedor y una generacion de ~8,7 tokens/s en una prueba aislada.

El repositorio ocupa 6,9 GB y se distribuye con manifiesto SHA256SUMS, grafo, pesos, tokenizer, embeddings de tokens, RoPE externo y embeddings por capa, que deben mantenerse juntos. Requiere RKNN3 1.1.x.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card solo indica torre de texto del modelo base Gemma 4 E2B IT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.024 tokens (contexto compilado en la conversion RKNN3) |
| Tipos de cuantizacion | W4A16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | RKNN3 (grafo y pesos convertidos), con tokenizer, embeddings y RoPE externo; el repo tambien etiqueta gguf |
| Tamano del repositorio | 6,9 GB |
| Revision del modelo base | 4adf15748de9e1a0097b6274cee9c15836c41c37 |
| Toolkit / API probado | RKNN3 1.1.0, RKLLM3 Server 1.1.0p1, driver rknpu3 1.1.3 |

## Arquitectura y entrenamiento

El modelo original es Gemma 4 E2B IT, un modelo instructivo de Google. La model card de esta copia no detalla la arquitectura interna del modelo base (tipo de transformer, número de capas, dimensiones de atencion, ni datos de entrenamiento como volumen de tokens, composicion del dataset o si hubo RLHF/DPO). Toda esa informacion debe consultarse en la model card de `google/gemma-4-E2B-it`.

La contribucion especifica de este repositorio es la conversion y validacion en hardware: una cuantizacion W4A16 de la torre de texto para NPU Rockchip RK3572 usando RKNN3. Se incluyen embeddings por capa y RoPE externo, que deben mantenerse junto con el grafo y los pesos. El paquete fue probado en una RK3572 de 4 GiB. No incluye encoders de imagen ni de audio, por lo que solo se cubre la modalidad de texto.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Uso del formato instructivo del modelo base (multiturno segun tokenizer; aparece un posible `<|im_end|>` inicial en la salida).
- Ejecucion en NPU Rockchip RK3572 mediante RKNN3 1.1.x.
- Compatible con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multimodales del modelo base (imagen/audio) no disponibles en este paquete: los encoders no estan incluidos.
- Tool calling, function calling, agentes, modo thinking, vision, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en placa Rockchip RK3572: desplegar el modelo en un dispositivo embebido con NPU RK3572 y 4 GiB de RAM para generacion de texto local. Adecuado porque la conversion esta validada en placa y consume ~1,46 GiB.
- Asistentes locales en kiosco o terminal: conversaciones breves (el contexto compilado es de 1.024 tokens) en entornos sin GPUs dedicadas.
- Pruebas de humo y prototipado en contenedor: la imagen Docker permitida (`ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16`) permite validar la API RKLLM3 en entornos reproducibles.
- Procesamiento de lenguaje en dispositivos IoT/edge con restricciones de memoria: la cuantizacion W4A16 y los ~1,46 GiB de RAM permiten ejecutar el modelo en placas de 4 GiB.
- Evaluacion comparativa de NPU frente a GPU: servir como referencia de rendimiento (~8,7 tokens/s de decodificacion) frente a despliegues alternativos.
- Integracion en pipelines locales de agentes de texto: como un endpoint compatible con endpoints estandar en la placa, aunque limitado por el contexto de 1.024 tokens.
- Aplicaciones de privacidad local: ejecutar generacion instructiva en dispositivo sin enviar datos a la nube, por su despliegue on-board.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

Datos de rendimiento medidos por el autor:

| Metrica | Valor |
|---|---|
| Tokens de decodificacion por segundo | aprox. 8,7 tokens/s |
| Uso de RAM del contenedor | 1,46 GiB |
| Prueba de humo | respuesta completa de 25 tokens |
| Hardware probado | RK3572, 4 GiB |
| Contexto compilado | 1.024 tokens |

El autor advierte explicitamente que esta prueba no es un benchmark de calidad ni de estabilidad de larga duracion, y que la salida puede incluir un marcador `<|im_end|>` inicial.

## Requisitos de hardware

- Hardware objetivo: NPU Rockchip RK3572 con driver rknpu3 1.1.3 y RKNN3 1.1.x.
- RAM: probado en una placa de 4 GiB; uso observado de ~1,46 GiB en contenedor.
- No requiere GPU dedicada (A100, H100, RTX 4090 no aplican a esta conversion).
- Opcion de despliegue: imagen Docker `ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16`, servidor RKLLM3 1.1.0p1.
- vLLM, llama.cpp, Ollama, TGI: no disponible para esta conversion RKNN3.
- Latencia y throughput: aproximadamente 8,7 tokens/s de decodificacion en la prueba aislada; solo un workload de NPU debe ejecutarse a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma 4 E2B IT RKNN3 (este) | no disponible | 1.024 (compilado) | RKNN3, NPU RK3572, W4A16 | Apache-2.0 | Incluye solo torre de texto; validado en placa |
| Gemma 4 E2B IT (modelo base) | no disponible | no disponible | checkpoint original (Google) | no disponible en la info (la model card de este paquete indica Apache-2.0) | Incluye capacidades multimodales del original |
| Otras conversiones RKNN3 del model zoo | no disponible | no disponible | RKNN3 | no disponible | Referencia: `airockchip/rknn3-model-zoo` rev. 174e44c77230735b1458946debb62b3982c1ee58 |

No se dispone de datos suficientes para comparar rendimiento con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Solo incluye la torre de texto: las capacidades de imagen y audio del modelo base no estan disponibles.
- Contexto compilado de 1.024 tokens, insuficiente para tareas de contexto largo.
- Requisito estricto de RKNN3 1.1.x; el autor probo con Toolkit/API 1.1.0, RKLLM3 Server 1.1.0p1 y driver rknpu3 1.1.3.
- Los archivos del grafo, pesos, tokenizer, embeddings de tokens, RoPE externo y embeddings por capa deben mantenerse juntos.
- Ejecutar solo un workload de NPU a la vez.
- La salida puede incluir un marcador `<|im_end|>` inicial.
- Rendimiento medido solo en una prueba de humo aislada de 25 tokens; no hay datos de estabilidad de larga duracion ni de calidad.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; aplican los del modelo base.
- Restricciones de licencia comercial: Apache-2.0 declarada para la fuente; se incluye la licencia canonica y el aviso de conversion. Revisar los terminos del modelo base original.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HanzoHuang/Gemma-4-E2B-it-RKNN3
- Instrucciones Docker y evidencias de validacion: https://github.com/Hanzo-Huang/rkllm3-docker/blob/main/docs/rk3572.md
- Imagen Docker: ghcr.io/hanzo-huang/rkllm3-docker/llm/gemma-4-e2b-it:rk3572-w4a16
- Modelo base: google/gemma-4-E2B-it (revision 4adf15748de9e1a0097b6274cee9c15836c41c37)
- Model Zoo: airockchip/rknn3-model-zoo (revision 174e44c77230735b1458946debb62b3982c1ee58)
