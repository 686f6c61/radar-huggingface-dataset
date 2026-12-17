# johnlockejrr/ThinkingCap-Qwen4-35B-A3B-ht4-HGN

## Resumen

ThinkingCap-Qwen4-35B-A3B-ht4-HGN es un paquete de pesos cuantizados en formato nativo Halogen (`.hgn`) del modelo ThinkingCap-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B orientado a eficiencia de tokens en razonamiento. Lo publica el usuario johnlockejrr y esta disenado especificamente para servirse en GPUs integradas AMD Strix Halo (arquitectura `gfx1151`) mediante el servidor `halogen-flash-server`.

El modelo subyacente es un Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. La cuantizacion aplicada es HT4 (trellis-coded a 4 bits por peso) con codebook id 3 (`pk16`), lo que reduce el checkpoint principal a 18,4 GB. El paquete incluye ademas una tabla n-gram de 20,5 GB, una cabeza drafter de 510 MB para decodificacion especulativa y una torre de vision opcional de 893 MB.

Su relevancia radica en que permite ejecutar un modelo MoE de 35B en hardware de consumo con memoria unificada (Ryzen AI / Strix Halo), un escenario tradicionalmente inviable con pesos BF16. No obstante, los pesos solo cargan en `halogen-flash-server`, no en Transformers, vLLM ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe) |
| Parametros totales | 35B (segun nomenclatura del modelo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | HT4 (4 bits/peso, trellis-coded, codebook id 3 / pk16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Halogen `.hgn` (nativo, no compatible con safetensors/GGUF) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura Mixture-of-Experts de 35B parametros totales y 3B activos. Sobre el se aplico el fine-tune ThinkingCap de BottleCap AI, orientado a reducir el numero de tokens consumidos en modo razonamiento manteniendo la calidad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion se realizo con la herramienta `bf16-to-hgn 0.1.0` (build CUDA) usando el perfil `ht4` y la politica `bf16-hgn-ht4-pk16-rtn-nf4-signed-rms-trellis-v1`. El tronco y los expertos enrutados se codifican con trellis a 4 bits por peso. El paquete incorpora decodificacion especulativa mediante una cabeza drafter (`drafter-v2`) que propone tokens y deja la verificacion al modelo principal. La tabla n-gram se lee a traves de cache de fichero y no se mantiene completamente residente en memoria.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante `reasoning_effort` en la plantilla de chat.
- Soporte de tool calling / function calling heredado del comportamiento de Qwen4.
- Razonamiento multi-paso y uso en agentes, segun la plantilla de chat del modelo base.
- Capacidad de vision opcional mediante la torre `qwen4-35b-a3b-vision.hgn` (requiere halogen 0.22.2+ y `HALOGEN_VISION_TOWER=1`).
- Decodificacion especulativa acelerada con la cabeza drafter incluida (halogen 0.22.4+).
- Eficiencia de tokens en modo thinking, objetivo declarado del fine-tune ThinkingCap.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en PC con Ryzen AI / Strix Halo: el modelo cabe en memoria unificada con el checkpoint de 18,4 GB y ofrece una API compatible con OpenAI en el puerto 8731, ideal para un asistente personal sin dependencia de la nube.
- Razonamiento con presupuesto de tokens ajustado: el fine-tune ThinkingCap reduce el consumo de tokens en modo thinking, lo que abarata tareas de razonamiento repetitivas en local.
- Automatizacion con tool calling: la plantilla de chat de Qwen4 soporta function calling, permitiendo integrar el modelo en flujos que invocan APIs o herramientas externas.
- Analisis de imagenes en local: activando la torre de vision opcional se pueden procesar imagenes junto con texto en el mismo servidor, util para clasificacion o extraccion de informacion de capturas y documentos.
- Generacion de codigo asistida en entornos sin conexion: el modelo puede servir como backend de un asistente de codigo local en una estacion de trabajo AMD.
- Prototipado de agentes multi-paso: la decodificacion especulativa con drafter mejora el throughput en cargas de generacion larga tipicas de bucles de agente.
- Evaluacion de cuantizaciones: util para investigadores que comparan la calidad de HT4 frente a BF16 en el mismo fine-tune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras de calidad BF16 y eficiencia de tokens del fine-tune estan en la ficha de `bottlecapai/ThinkingCap-Qwen4-35B-A3B`, y que las cifras de throughput del motor para este layout HT4 estan en la ficha de `peonist-ai/halogen-qwen4-35b-a3b-ht4`. Este repositorio es una recuantizacion, no una nueva medicion.

## Requisitos de hardware

- VRAM/memoria estimada: ~18,4 GiB para el checkpoint principal, hasta ~20,5 GiB de cache para la tabla n-gram, ~510 MiB para la cabeza drafter y ~893 MiB para la torre de vision opcional. En total, planificar en torno a 20-22 GiB de memoria unificada.
- GPU recomendadas: AMD Strix Halo (`gfx1151`, Ryzen AI). No esta pensado para A100, H100 ni RTX 4090, ya que el formato `.hgn` no carga en esos entornos con las herramientas habituales.
- GPU de consumo: si, en equipos con Ryzen AI / Strix Halo con memoria unificada suficiente.
- Opciones de despliegue: exclusivamente `halogen-flash-server` (0.22.0+, recomendado 0.22.4) en contenedor Podman o Docker con acceso a `/dev/kfd` y `/dev/dri`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en esta ficha; consultar la ficha de peonist para numeros de referencia del layout HT4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-ht4-HGN | 35B (3B activos) | no disponible | Halogen `.hgn` | Apache-2.0 | Solo halogen-flash-server |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 safetensors | Apache-2.0 | Transformers y similares |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B (3B activos) | no disponible | Halogen `.hgn` | Apache-2.0 | Solo halogen-flash-server |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | safetensors | Apache-2.0 | Ecosistema amplio |

La diferencia clave frente a las alternativas es el formato y el fine-tune: este paquete combina el fine-tune ThinkingCap con la cuantizacion HT4 de Halogen para Strix Halo, mientras que el modelo original y el fine-tune en BF16 requieren mucha mas memoria y no estan optimizados para `gfx1151`.

## Limitaciones y advertencias

- Los pesos `.hgn` no cargan en Transformers, vLLM, llama.cpp ni herramientas similares; el uso esta restringido a `halogen-flash-server`.
- La cuantizacion a 4 bits introduce perdida de calidad frente al BF16 original; no se han publicado mediciones de esa degradacion en esta ficha.
- La tabla n-gram de 20,5 GB se lee desde cache de fichero, por lo que el rendimiento dependera del almacenamiento y de la memoria disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribucion del modelo base y del fine-tune.
- El soporte de vision requiere una version concreta del servidor (0.22.2+) y la decodificacion especulativa requiere 0.22.4+.

## Enlaces

- Hugging Face: https://huggingface.co/johnlockejrr/ThinkingCap-Qwen4-35B-A3B-ht4-HGN
- Modelo base (fine-tune): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack HT4 de referencia: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Servidor halogen-flash-server: https://github.com/peonist-ai/halogen-flash-server
- Guia de configuracion del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentacion de imagenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Web de BottleCap AI: https://www.bottlecapai.com/
- Apoyo al autor: https://ko-fi.com/johnlockejrr
