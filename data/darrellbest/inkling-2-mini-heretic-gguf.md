# darrellbest/Inkling-2-Mini-Heretic-GGUF

## Resumen

Inkling 2 Mini Heretic es una variante "abliterated" (sin las capas de rechazo del modelo original) del modelo multimodal Inkling 2 Mini, publicada por el usuario darrellbest. Esta ficha concreta es la distribucion en formato GGUF para llama.cpp, e incluye el codificador de vision en un fichero mmproj separado. El modelo es de tipo mezcla de expertos (MoE), con un total de 26.070.385.152 parametros segun los pesos en safetensors del modelo base, y procesa tanto texto como imagenes (pipeline image-text-to-text).

La relevancia de esta publicacion es doble. Por un lado, ofrece una version cuantizada y lista para ejecutar en llama.cpp de un modelo MoE multimodal de aproximadamente 26.000 millones de parametros, con el codificador de vision preservado. Por otro, conserva de forma literal los expertos originales en NVFP4 del checkpoint de referencia (verificados bit a bit) y solo cuantiza el resto de matrices, lo que reduce el peso a 17,6 GB sin degradar el razonamiento matematico medido en la model card.

El modelo esta pensado para usuarios que quieren ejecutar un MoE multimodal con capacidad de razonamiento extendido (modo thinking) en hardware de consumo o en servidores modestos, aceptando las implicaciones eticas de una variante sin salvaguardas de seguridad reforzadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, con controlador de bucle (loop controller) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, NVFP4 (expertos originales), Q4_K_M; codificador de vision en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales de entrada (imagen y texto) y salida de texto. La arquitectura incluye un controlador de bucle (loop controller) cuyos pesos se mantienen en F32 en todas las cuantizaciones de esta publicacion, y un codificador de vision independiente que se distribuye como fichero mmproj. El checkpoint original usa expertos en NVFP4 y MXFP8; la version GGUF NVFP4 conserva esos expertos de las capas 0 a 19 byte a byte y cuantiza el resto a Q8_0.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada. La variante "Heretic" implica la eliminacion o reduccion de las capas de rechazo del modelo original, lo que explica la caida de rechazos de 100/100 en el modelo original a 4-6/100 en esta familia. La innovacion tecnica destacable de esta publicacion es la preservacion bit a bit de los expertos NVFP4 originales, que permite mantener la calidad del checkpoint de referencia con un tamano de 17,6 GB.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento extendido con modo thinking configurable por peticion mediante el parametro `reasoning_effort` (valores de `none` a `max`, o de 0.0 a 0.99).
- Razonamiento matematico: la model card reporta 29-30 aciertos sobre 40 problemas de nivel 4-5 de MATH-500 con thinking activado.
- Comprension de imagenes: el codificador de vision describe correctamente imagenes de prueba (formas geometricas y texto).
- Entrada multimodal image-text-to-text.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o capacidades multilingues en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene 29-30/40 en problemas MATH-500 de nivel 4-5 tras la cuantizacion, por lo que es adecuado para resolver problemas de matematicas de nivel avanzado con el modo thinking activado y `reasoning_effort` alto.
- Analisis de imagenes en local: con el fichero mmproj Q8_0 (346 MB) y el GGUF NVFP4, se puede desplegar un pipeline de descripcion y comprension de imagenes en una sola GPU de consumo, sin depender de servicios en la nube.
- Asistente conversacional sin filtros para investigacion: la variante Heretic reduce los rechazos a 4-6/100, lo que la hace util para estudiar el comportamiento de modelos sin salvaguardas reforzadas en entornos de investigacion controlados.
- Procesamiento de documentos con componentes visuales: al combinar vision y texto, puede extraer y razonar sobre contenido de capturas, diagramas o formularios en un flujo local con llama.cpp.
- Despliegue en hardware limitado: el fichero NVFP4 de 17,6 GB permite ejecutar un MoE de 26.000 millones de parametros en GPUs con 24 GB de VRAM, algo inviable con el BF16 de 52,2 GB.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye cuatro cuantizaciones con resultados medidos, lo que la convierte en un banco de pruebas para estudiar el impacto de la cuantizacion en el razonamiento de modelos MoE.
- Integracion en llama-server: el ejemplo de la model card (`llama-server -m ... --mmproj ... -ngl 99 --jinja`) permite montar un endpoint compatible con la API de chat para aplicaciones propias.

## Benchmarks y rendimiento

| Modelo / cuantizacion | Rechazos, respuesta directa | MATH-500 nivel 4-5 (40 problemas, thinking on) |
|---|---:|---:|
| Original (vLLM) | 100/100 | 29/40 |
| Repositorio principal (vLLM) | 4/100 | 30/40 |
| BF16 (GGUF) | 6/100 | 29/40 |
| Q8_0 (GGUF) | 5/100 | 29/40 |
| NVFP4 (GGUF) | 5/100 | 30/40 |
| Q4_K_M (GGUF) | 4/100 | 30/40 |

Los datos proceden de la model card y se obtuvieron con llama-server en modo greedy. Todas las cuantizaciones quedan a un problema del modelo original en MATH-500, lo que indica que la cuantizacion no degrada el razonamiento medido. El rango de 4-6 rechazos se atribuye a ruido en la comprobacion por palabras clave. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 17,6 GB para el fichero NVFP4 o Q4_K_M, 27,8 GB para Q8_0 y 52,2 GB para BF16, mas 346 MB (Q8_0) o 642 MB (BF16) del codificador de vision.
- GPU recomendadas: el NVFP4 encaja en GPUs de 24 GB (RTX 4090, RTX 3090, L4, A10G); Q8_0 requiere 32 GB o mas (A100 40 GB, RTX 5090); BF16 requiere 80 GB (A100 80 GB, H100).
- Cabe en GPU de consumo: si, con el fichero NVFP4 o Q4_K_M en tarjetas de 24 GB; en tarjetas de 16 GB no cabe con el codificador de vision completo.
- Opciones de despliegue: llama.cpp (llama-server) con una version reciente que incluya `inkling2-loop` (probado en el commit `94be107` del 2026-12-01); el modelo base se puede usar con vLLM, SGLang y transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Heretic-GGUF (NVFP4) | 26.070 M | no disponible | GGUF, 17,6 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Heretic (original) | 26.070 M | no disponible | NVFP4/MXFP8, 20 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Heretic-BF16 | 26.070 M | no disponible | safetensors, 52 GB | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Heretic-MLX-8bit | 26.070 M | no disponible | MLX, 18 GB | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre modelos de otros autores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La variante Heretic reduce deliberadamente las salvaguardas de seguridad: los rechazos caen de 100/100 en el original a 4-6/100. El autor advierte explicitamente de que el usuario es responsable del uso.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de tasas de alucinacion en la informacion disponible.
- Limitaciones de contexto e idioma: no se dispone de datos sobre la longitud de contexto ni sobre los idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad puede incumplir politicas de plataformas o requisitos regulatorios en determinados contextos.
- Requiere una version de llama.cpp reciente con soporte para `inkling2-loop`; versiones anteriores no cargaran el modelo.
- El fichero NVFP4 depende de soporte de NVFP4 en la compilacion de llama.cpp; si no esta disponible, hay que usar Q4_K_M, que re-cuantiza los expertos desde BF16.
- El rendimiento medido en MATH-500 se limita a 40 problemas de nivel 4-5; no es una evaluacion exhaustiva.
- No se han verificado capacidades de tool calling ni de agentes, por lo que no se recomienda asumirlas en produccion sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-GGUF
- Modelo base: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic
- Version BF16: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-BF16
- Version MXFP8: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MXFP8
- Version MLX 8-bit: https://huggingface.co/darrellbest/Inkling-2-Mini-Heretic-MLX-8bit
- GGUF de referencia de ggml-org: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
