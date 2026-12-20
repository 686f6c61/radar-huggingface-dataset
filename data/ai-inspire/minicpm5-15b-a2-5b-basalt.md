# ai-inspire/MiniCPM5-15B-A2.5B-Basalt

## Resumen

MiniCPM5-15B-A2.5B-Basalt es un paquete de inferencia experimental publicado por el usuario ai-inspire que empaqueta, en un unico fichero de formato Basalt, el modelo MiniCPM5-15B-A2.5B de OpenBMB cuantizado a NVFP4 (por Xylolabs) junto con su drafter DSpark para decodificacion especulativa. El modelo base es un transformer de tipo mixture-of-experts con 15.000 millones de parametros totales y 2.500 millones activos, orientado a generacion de texto en ingles y chino.

La relevancia de este paquete es operativa: no es un checkpoint de Transformers ni un GGUF, sino un artefacto listo para el motor Basalt que combina pesos FP4 (con atencion, embeddings, cabeza de salida y routers en BF16/FP32) y el drafter en un solo fichero de 11.156.270.288 bytes. Su proposito es reducir la huella de memoria del modelo y acelerar la decodificacion mediante propuestas especulativas de hasta siete tokens, apuntando a GPU NVIDIA Blackwell.

El soporte de MiniCPM5 en Basalt esta en revision (PR #3129), por lo que el paquete requiere una compilacion de esa rama concreta. La licencia heredada de las fuentes es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 15.000 millones (15B, segun el nombre del modelo) |
| Parametros activos | 2.500 millones (2.5B, segun el nombre del modelo) |
| Longitud de contexto | Configurable en el servidor; el ejemplo de ejecucion usa 8.192 tokens |
| Tipos de cuantizacion | NVFP4 (pesos) con atencion, embeddings, cabeza de salida y routers en BF16/FP32; KV cache FP16 por defecto e INT8 experimental |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (fichero unico `MiniCPM5-15B-A2.5B-NVFP4-DSpark.basalt`, 11.156.270.288 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente, MiniCPM5-15B-A2.5B de OpenBMB, es un transformer con arquitectura mixture-of-experts de 15B parametros totales y 2,5B activos. El paquete Basalt no incluye informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica del paquete reside en la conversion: Xylolabs cuantizo el checkpoint original mediante OBS/GPTQ a compressed-tensors NVFP4, manteniendo atencion, embeddings, cabeza de salida y routers en BF16/FP32. Basalt importa los codigos FP4 y sus escalas e incorpora el checkpoint BF16 del drafter DSpark, que actua como modelo especulativo. Con `--spec 8`, DSpark propone hasta siete tokens por paso de verificacion, y `--spec 0` desactiva el drafting. El conversor se ejecuto desde el commit `0c4196776bfa812726dfa60120e3b62bcfcaad89` de Basalt.

## Capacidades

- Generacion de texto en ingles y chino.
- Modo chat conversacional.
- Modo de razonamiento (thinking), segun la model card.
- Soporte de tool calling / function calling.
- Decodificacion especulativa mediante el drafter DSpark incluido en el paquete.
- Vision no soportada explicitamente por la model card.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades de audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles o chino: el modelo gestiona peticiones de chat con un contexto configurable (8.192 tokens en el ejemplo de ejecucion), adecuado para turnos multi-intercambio en atencion al cliente o asistentes internos.
- Automatizacion con tool calling: al soportar function calling, puede integrarse en flujos donde el modelo decide que herramienta invocar y con que argumentos, por ejemplo consultas a bases de datos o APIs internas.
- Razonamiento con modo thinking: para tareas que requieren trazas de razonamiento antes de la respuesta final, como analisis de problemas tecnicos o generacion de planes estructurados.
- Despliegue en estaciones de trabajo con GPU Blackwell: el formato NVFP4 y la colocacion de expertos en RAM del sistema permiten ejecutar el modelo en una unica GPU con memoria limitada, como una RTX 5060 Laptop de 8 GB.
- Aceleracion de inferencia interactiva: con `--spec 8`, el drafter DSpark reduce la latencia percibida en generacion de texto largo, util para interfaces de chat en tiempo real.
- Prototipado de pipelines de IA generativa en investigacion: el fichero unico Basalt simplifica la distribucion y el arranque del servidor (`python3 -m serve.server`), adecuado para entornos de evaluacion reproducibles.
- Servicio local de generacion de texto en Linux o Windows: el servidor Basalt expone una API en `127.0.0.1:18957` con alias de modelo, apta para integrarse en aplicaciones de escritorio o backends locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en una RTX 5060 Laptop con 8.151 MiB de VRAM reportados y 31 GiB de RAM del sistema, una ejecucion CLI de 32 tokens con contexto FP16 de 8.192 tokens midio un pico muestreado de 7.456 MiB de memoria GPU total con `--spec 0` y 7.430 MiB con `--spec 8`.
- GPU recomendadas: NVIDIA Blackwell (requisito del motor Basalt). El fabricante no lista modelos concretos adicionales.
- Cabe en GPU de consumo: si, segun la observacion anterior en una RTX 5060 Laptop de 8 GB; la configuracion de 8 GB de VRAM mas 8 GB de RAM no ha sido verificada.
- Opciones de despliegue: motor Basalt (`python3 -m serve.server --model ... --engine-bin bin/basalt`), con soporte de colocacion de expertos en RAM del sistema. No es compatible con Transformers ni GGUF.
- Latencia y throughput: no disponibles; solo se reportan picos de memoria (RSS de proceso de 3.224.584 KiB con `--spec 0` y 4.146.148 KiB con `--spec 8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Basalt | 15B totales / 2,5B activos | Configurable (ejemplo 8.192) | No disponible | Apache-2.0 | Paquete Basalt experimental |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales / 2,5B activos | No disponible | No disponible | Apache-2.0 | Checkpoint original en Hugging Face |
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15B totales / 2,5B activos | No disponible | No disponible | Apache-2.0 | Checkpoint NVFP4 en Hugging Face |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | No disponible (drafter) | No disponible | No disponible | Apache-2.0 | Checkpoint drafter en Hugging Face |

## Limitaciones y advertencias

- Experimental: el soporte de MiniCPM5 en Basalt esta en revision (PR #3129); las versiones upstream de Basalt pueden no soportar el paquete.
- Requiere GPU NVIDIA Blackwell en Linux o Windows; no funciona en GPU anteriores ni en CPU.
- No es un checkpoint de Transformers ni un GGUF: no puede cargarse con vLLM, llama.cpp, Ollama o TGI.
- La vision no esta soportada.
- Solo ingles y chino; no hay soporte declarado de otros idiomas.
- El KV cache se asigna al arrancar el servidor y depende del contexto solicitado, por lo que contextos largos incrementan el consumo de memoria.
- El KV cache INT8 es experimental; el valor por defecto es FP16.
- La configuracion de 8 GB de VRAM mas 8 GB de RAM no ha sido verificada.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones de los avisos de las fuentes (LICENSE y NOTICE de Xylolabs).

## Enlaces

- Hugging Face: https://huggingface.co/ai-inspire/MiniCPM5-15B-A2.5B-Basalt
- Modelo original: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/tree/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6
- Checkpoint NVFP4: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/tree/2b8e8b8d3e41491fb5e475f94e24a0571498b612
- Drafter DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark/tree/085c6980b4773cfb99335368ea07603f66559505
- PR de Basalt: https://github.com/jesdga95/basalt/pull/3129
- Guia del modelo en Basalt: https://github.com/dendec/basalt/blob/minicpm5/docs/models/minicpm5.md
