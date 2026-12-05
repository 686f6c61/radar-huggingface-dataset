# davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ5R-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Uncensored-Radiance-IQ5R-V4-DFlash2 es una cuantizacion empaquetada del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, una variante "abliterated" (sin los rechazos alineados del modelo original) de la familia Qwen4 con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token (de ahi el sufijo A3B). Publicada por el usuario davetha, la ficha corresponde a un contenedor en formato Radiance 2.5.0 pensado para servir el modelo en dos GPU de 32 GB con tensor parallelism de 2.

El paquete combina tres piezas: el modelo base sin censura, una cuantizacion propietaria IQ5R-V4 (expertos enrejados de 5 bits con GPTQ, tronco en int8 rotado, torre de vision conservada) y un drafter de decodificacion especulativa DFlash2 de RadixArk basado en difusion por bloques. El objetivo es ofrecer inferencia rapida en hardware de consumo AMD (ROCm, RDNA4) y CDNA2, no en el ecosistema CUDA habitual.

Es relevante porque demuestra un flujo de cuantizacion y despliegue alternativo al de llama.cpp/GGUF, con atencion a contextos de 200K y KV cache en int8. En el momento de redactar esta ficha el autor indica que las mediciones de velocidad y sanity estan pendientes, y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (hereda Qwen4-35B-A3B); incluye torre de vision y componentes SSM (`ssm_inz`) segun la receta de cuantizacion; drafter DFlash2 de difusion por bloques |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 200K (configuracion de servicio del autor, KV en int8) |
| Tipos de cuantizacion | IQ5R-V4: expertos enrutados a 5 bits (trellis GPTQ), tronco en int8 rotado, mixers E4M3, tabla n-gram; linears del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.5.0), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 35B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste de computo por inferencia a costa de memoria. La model card menciona explicitamente componentes de atencion (`attn_qg`), un modulo `ssm_inz` y "hyper-connection mixers", lo que sugiere una hibridacion entre atencion y estado recurrente, aunque no se detalla la proporcion ni el diseno exacto. Tambien se conserva la torre de vision del modelo original, por lo que el paquete mantiene capacidades multimodales.

El proceso de cuantizacion es el elemento diferencial: los expertos enrutados se ajustan con GPTQ a una enrejado de 5 bits (IQ5R-V4), las entradas del tronco se rotan con FWHT de 128 puntos y orden de activacion, y el resto del tronco pasa a int8 rotado. La calibracion usa las mismas matrices de Hessian que la build IQ4R-V4 del mismo autor. Sobre el modelo se fusiona un drafter DFlash2 de RadixArk para decodificacion especulativa con ventana adaptativa, orientado a acelerar la generacion en el contenedor Radiance. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo Qwen4 base.
- Capacidades de vision: la torre de vision se mantiene en la cuantizacion, por lo que el modelo acepta entradas de imagen.
- Modo sin censura: el modelo "abliterated" responde a peticiones que el original rechaza, segun advierte el autor.
- Decodificacion especulativa integrada mediante el drafter DFlash2, con ventana adaptativa.
- Soporte de contexto largo: la configuracion de servicio fija 200K tokens con KV cache en int8.
- Capacidades de codigo y matematicas: no confirmadas explicitamente en la informacion disponible, aunque previsibles en la familia Qwen4.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en dos GPU de 32 GB: el contenedor esta disenado para `tp: 2` y arranca con un unico comando Docker sobre ROCm; encaja en estaciones de trabajo con dos Radeon o dos aceleradores CDNA2.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, permite estudiar como se comporta el modelo ante peticiones que el original rechaza, util para auditorias de seguridad y estudios de sesgo.
- Procesamiento de documentos largos con vision: la ventana de 200K y la torre de vision permiten analizar expedientes, informes o PDF escaneados en una sola pasada.
- Prototipado de decodificacion especulativa: el drafter DFlash2 fusionado sirve para medir el impacto de la difusion por bloques en latencia frente a decodificacion autoregresiva clasica.
- Evaluacion de cuantizacion IQ5R-V4: comparar esta build con la IQ4R-V4 del mismo autor permite estudiar la perdida de calidad entre 4 y 5 bits en un MoE de 35B.
- Experimentacion en hardware AMD: para equipos con ROCm y RDNA4 que no pueden usar CUDA, este paquete ofrece una via de servicio de un modelo de 35B con contexto largo.
- Generacion de contenido sin restricciones de rechazo: en entornos editoriales o de ficcion donde el modelo original bloquea respuestas, aunque con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las mediciones de velocidad y sanity estan pendientes de anadir a la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,8 GB, por lo que el contenedor necesita al menos dos GPU de 32 GB (64 GB en total) para servir con `tp: 2` y KV cache en int8 a 200K de contexto.
- GPU recomendadas: dos aceleradores de 32 GB; el autor apunta a ROCm y RDNA4 (Radeon) y CDNA2 (Instinct MI200), no a CUDA.
- GPU de consumo: no cabe en una unica GPU de consumo de 24 GB; requiere al menos dos tarjetas de 32 GB.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 o superior mediante el contenedor `stilldeadcode/radiance:2.5.0`; no hay versiones GGUF, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; el autor aun no ha publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (IQ5R-V4 + DFlash2) | 35B totales / 3B activos | 200K | Radiance `.rad` | Apache 2.0 | Cuantizacion 5 bits, drafter especulativo, solo ROCm |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo base sin cuantizar del que deriva este paquete |
| davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4 | 35B totales / 3B activos | no disponible | Radiance `.rad` | Apache 2.0 | Misma familia, cuantizacion de 4 bits, sin drafter DFlash2 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Drafter de difusion por bloques usado en este paquete |

## Limitaciones y advertencias

- Modelo sin censura: responde a peticiones que el original rechaza; el autor declara explicitamente que la responsabilidad de uso recae en el usuario.
- Riesgo elevado de contenido danino, sesgos amplificados y alucinaciones al haberse eliminado la alineacion por rechazo.
- Cuantizacion agresiva: los expertos a 5 bits y el tronco en int8 pueden degradar calidad frente al modelo en precision completa; no hay evaluaciones publicadas que lo cuantifiquen.
- Dependencia de un runtime propietario (Radiance 2.5.0) y de hardware AMD con ROCm; no es portable a CUDA ni a ecosistemas estandar como llama.cpp o vLLM.
- Contexto declarado de 200K solo en la configuracion de servicio del autor; no se garantiza su calidad efectiva a esa longitud.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Estado del repositorio: cero descargas y cero likes en el momento de la ficha, con mediciones de velocidad pendientes; no se recomienda para produccion sin validacion propia.
- Licencia Apache 2.0 en el contenedor, pero conviene verificar la licencia del modelo base y del drafter antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ5R-V4-DFlash2
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build IQ4R-V4 del mismo autor: https://huggingface.co/davetha/Qwen4-35B-A3B-Uncensored-Radiance-IQ4R-V4
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Comunidad Launch80 (Discord): https://discord.gg/launch80
