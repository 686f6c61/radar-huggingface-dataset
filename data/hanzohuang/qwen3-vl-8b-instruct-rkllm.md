# HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM

## Resumen

Qwen3-VL-8B-Instruct-RKLLM es una conversion del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen al formato RKLLM, pensada para ejecutarse en las NPU de los SoC Rockchip RK3588. El trabajo lo publica el usuario HanzoHuang y no entrena un modelo nuevo: toma el checkpoint original (texto e imagen a texto), lo cuantiza a W8A8 y lo empaqueta junto a un codificador visual en formato RKNN para que pueda correr en placas de placa única y equipos embebidos con RK3588.

El interes practico esta en llevar un VLM de 8.000 millones de parametros a hardware de bajo consumo sin GPU dedicada. La model card documenta dos exportaciones: una estable con contexto de 8.192 tokens y una preview con contexto de 16.384 tokens que usa tres nucleos NPU y una cuantizacion W8A8_G512. El repositorio ocupa 19,1 GB e incluye los pesos del modelo de lenguaje y el codificador de vision.

La relevancia es doble: por un lado demuestra que un VLM de esta escala es desplegable en RK3588 dentro de unos 10 GB de memoria en ejecucion; por otro, los propios datos del autor muestran los limites reales del hardware, con velocidades de decodificacion de unos 2,5 tokens por segundo y tiempos de prefill muy altos en contextos largos. Es una ficha de despliegue, no de un modelo con benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL): modelo de lenguaje + codificador visual, convertido a RKLLM/RKNN |
| Parametros totales | 8.000 millones (heredados de Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (v1.3.1-8k); 16.384 tokens (v1.3.1-16k preview, recall cercano al limite no validado) |
| Tipos de cuantizacion | W8A8 (8K); W8A8_G512 (16K preview) |
| Idiomas soportados | no disponible en la model card de la conversion; los del modelo base Qwen3-VL-8B-Instruct |
| Licencia | Apache-2.0 |
| Formato de pesos | .rkllm (modelo de lenguaje) y .rknn (codificador visual) |

## Arquitectura y entrenamiento

La conversion no aporta entrenamiento propio: parte de Qwen/Qwen3-VL-8B-Instruct y lo transforma con RKLLM Toolkit 1.3.1. El resultado son dos artefactos que deben usarse emparejados, un fichero de lenguaje .rkllm cuantizado a 8 bits en pesos y activaciones y un codificador visual .rknn de 1,11 GiB. La model card indica que no se registro la revision exacta del checkpoint original empleada en la conversion.

La innovacion tecnica no esta en el modelo sino en el proceso de despliegue. La variante 16K usa una cuantizacion W8A8_G512 y reparte la carga entre tres nucleos NPU del RK3588, y el runtime se ejecuta en un contenedor Docker con API compatible con OpenAI. El autor documenta las sumas SHA-256 de cada fichero y advierte que el codificador visual es identico en ambas exportaciones. No se detallan datos de entrenamiento, tokens, RLHF ni DPO, porque corresponden al modelo base y no se reproducen aqui.

## Capacidades

- Comprension conjunta de texto e imagen: la pipeline declarada es image-text-to-text.
- Generacion de texto a partir de imagenes: descripcion, respuesta a preguntas visuales y extraccion de informacion.
- Conversacion multi-turno con contexto de hasta 8.192 o 16.384 tokens segun la exportacion.
- Capacidades heredadas del modelo base Qwen3-VL-8B-Instruct: razonamiento, codigo, matematicas y multilingueismo, aunque la model card de la conversion no las verifica.
- Servicio mediante API compatible con OpenAI en el puerto 8001 del contenedor.
- Soporte de streaming en las comprobaciones del autor (HTTP 200 en pruebas de texto, imagen y streaming).
- Tool calling y comportamiento agentico: no documentados en la model card de la conversion.

## Casos de uso

- Inspeccion visual en el borde: procesar imagenes de camaras o sensores en una placa RK3588 y devolver descripciones o alertas sin enviar datos a la nube, aprovechando que el codificador visual corre en NPU.
- Digitalizacion de documentos y formularios: extraer texto y campos de imagenes escaneadas en un dispositivo local, con contexto suficiente para varias paginas cortas.
- Asistente de accesibilidad: describir el entorno o leer texto de una imagen capturada por un dispositivo portatil, con la API compatible con OpenAI como interfaz.
- Control de calidad industrial: clasificar y describir defectos en imagenes de linea de produccion con un modelo desplegado junto a la camara.
- Prototipado de robots y drones: integrar comprension visual en plataformas con RK3588 donde no cabe una GPU, aceptando la latencia documentada de varios minutos en prompts largos.
- Demostraciones y docencia: montar un VLM completo en hardware de bajo coste con un unico comando Docker, util para ensenar cuantizacion y despliegue en NPU.
- Procesamiento por lotes de baja frecuencia: tareas donde 2,5 tokens por segundo son suficientes, como etiquetado nocturno de imagenes o generacion de descripciones archivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye comprobaciones de despliegue y rendimiento del runtime:

| Prueba | Resultado |
|---|---|
| Smoke test texto, imagen y streaming (RK3588, runtime 1.3.1) | HTTP 200, tres nucleos NPU de vision, embed_flash=1, contexto de servidor 16.384 |
| Recuperacion exacta de marcador, 5.916 tokens nativos (5.926 totales) | Correcta en 264,01 s |
| Peticion de relleno de 6.013 tokens | HTTP 200 en 263,12 s (sin prueba de recuperacion exacta) |
| Prompt de 84.508 caracteres (~14,8K tokens estimados) | Timeout a los 1.800 s sin respuesta |
| Diagnostico a contexto 2.048 | 2,470 tok/s, 9,842 GB de memoria al arranque, 9,849 GB estable; descartado por swap de 0,027525 GB |

El autor senala que no hay ningun benchmark aceptado de la variante G512 y que el limite de recall cercano a 16K no esta validado.

## Requisitos de hardware

- Placa objetivo: Rockchip RK3588 (la model card no menciona soporte para RK3576 en esta conversion).
- Memoria: unos 9,85 GB estables en ejecucion medidos a contexto 2.048, ademas de los 8,26-8,44 GiB del fichero de lenguaje y 1,11 GiB del codificador visual; se necesita una placa con RAM suficiente y margen para no hacer swap.
- NPU: tres nucleos NPU para la variante 16K preview.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato .rkllm/.rknn esta atado a las NPU Rockchip.
- Despliegue: contenedor Docker ghcr.io/hanzo-huang/rkllm-docker:env-latest con `serve --max_context_len 16384`; la variante 16K no tiene imagen Docker especifica.
- Latencia: 2,470 tok/s de decodificacion a contexto 2.048; prefill de aproximadamente 264 s para unos 5.900 tokens, lo que implica varios minutos con prompts largos.
- vLLM, llama.cpp, Ollama y TGI no son compatibles con este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct-RKLLM (esta ficha) | 8B | 8.192 / 16.384 | .rkllm + .rknn, NPU RK3588 | Apache-2.0 | Hugging Face, 12 descargas |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible en esta ficha | safetensors, GPU | Apache-2.0 | Hugging Face |
| Alternativas cuantizadas para GPU (GGUF de Qwen3-VL-8B) | 8B | no disponible | GGUF, llama.cpp | Apache-2.0 | no verificado en la informacion disponible |
| Otros VLM en RKLLM para RK3588 | variable | variable | .rkllm, NPU RK3588 | variable | no verificado en la informacion disponible |

La comparacion de rendimiento con el modelo base no es posible porque la model card no publica benchmarks de calidad; la diferencia medible es de despliegue, no de precision.

## Limitaciones y advertencias

- Rendimiento muy bajo: 2,470 tok/s de decodificacion y prefill de cientos de segundos hacen inviable la interaccion en tiempo real con prompts largos.
- El recall cercano a los 16.384 tokens no esta validado; un prompt de unos 14,8K tokens provoco timeout a los 1.800 s.
- No hay benchmark aceptado de la variante G512; el unico diagnostico de velocidad se descarto por exceso de swap.
- La revision exacta del checkpoint base no se registro, lo que dificulta reproducir la conversion bit a bit.
- Solo funciona en NPU Rockchip RK3588; no es portable a GPU ni a otros runtimes.
- La model card no documenta idiomas soportados, sesgos, tasas de alucinacion ni comportamiento de tool calling de esta conversion.
- Licencia Apache-2.0 permisiva para uso comercial, pero las condiciones del modelo base deben verificarse en su propia model card.
- La variante 16K es una preview sin imagen Docker especifica y con memoria ajustada; conviene reservar RAM y evitar swap.
- El repositorio ocupa 19,1 GB, lo que exige espacio de almacenamiento considerable en el dispositivo de descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Runtime RKLLM Docker: https://github.com/Hanzo-Huang/rkllm-docker
- Guia de despliegue reComputer AI Lab (RK3588): https://sensecraft.seeed.cc/ai-lab/en/models?device=rk3588
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Checksums 8K: https://huggingface.co/HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM/blob/main/v1.3.1-8k/SHA256SUMS
- Checksums 16K preview: https://huggingface.co/HanzoHuang/Qwen3-VL-8B-Instruct-RKLLM/blob/main/v1.3.1-16k/SHA256SUMS
