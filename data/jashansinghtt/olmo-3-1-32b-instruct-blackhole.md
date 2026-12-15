# jashansinghTT/olmo-3.1-32b-instruct-blackhole

## Resumen

`jashansinghTT/olmo-3.1-32b-instruct-blackhole` es un paquete de despliegue para Tenstorrent Blackhole del modelo `allenai/Olmo-3.1-32B-Instruct` de AI2, sin modificaciones en los pesos. El repositorio no contiene un modelo nuevo: empaqueta los pesos originales (descargados en tiempo de ejecución desde Hugging Face) junto con una imagen Docker, código de servidor vLLM y perfiles de servicio preconfigurados para ejecutar el modelo sobre hardware Tenstorrent p150, p300 y p300x2.

El modelo subyacente es un decoder denso de 32.000 millones de parámetros con atención híbrida (sliding-window y atención completa) y una ventana de contexto de 65.536 tokens. El paquete expone un servidor compatible con la API de OpenAI en el puerto 20000, con soporte de tool calling mediante el parser `olmo3_tt`, y está pensado para chat general y asistencia con llamadas a herramientas.

Su relevancia es de nicho pero concreta: permite servir un modelo abierto de 32B en aceleradores Tenstorrent (no GPU NVIDIA/AMD) con perfiles validados de contexto y concurrencia, algo poco habitual en el ecosistema. La licencia Apache 2.0 y el origen completamente abierto de la familia Olmo facilitan su evaluación y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atención híbrida (sliding-window / atención completa) |
| Parametros totales | 32B (32.000 millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens (16.384 en el perfil `p150`) |
| Tipos de cuantizacion | No disponible (el perfil `p150` usa MLP en bfp4; no se detallan otras cuantizaciones) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos originales de `allenai/Olmo-3.1-32B-Instruct` (descargados en runtime, revisión `ac0587e4a7744a551c059d8cd17ba220bc940dae`); empaquetado como imagen Docker con plugin vLLM para Tenstorrent |

## Arquitectura y entrenamiento

El modelo base es Olmo 3.1 32B Instruct, un decoder denso de 32B parámetros desarrollado por AI2 con atención híbrida que combina ventanas deslizantes con capas de atención completa, lo que permite una ventana de contexto de 65.536 tokens. Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están incluidos en la información proporcionada y remiten a la model card original de `allenai/Olmo-3.1-32B-Instruct`.

El repositorio añade la capa de despliegue: una imagen Docker construida con `tt-metal` (commit `262a2382c7d638f2cb66eb231ae15fa8ad69fbc4`, árbol con cambios sin commitear), vLLM v0.26.0 y un plugin `vllm-tt-plugin` de checkout local sin commit publicado. El empaquetado se realizó con `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1). Se ofrecen tres perfiles de servicio con distintos grados de paralelismo tensorial: `p150` (TP1, un chip Blackhole, MLP en bfp4, 16k de contexto), `p300` (TP2, dos chips, 64k) y `p300x2` (TP4, cuatro chips, 64k). La primera ejecución compila kernels para el dispositivo, lo que tarda varios minutos.

## Capacidades

- Generación de texto conversacional y completado de texto mediante API compatible con OpenAI (`/v1/chat/completions`, `/v1/completions`, `/v1/models`).
- Tool calling / function calling: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`, usando el parser `olmo3_tt`.
- Asistencia en modo chat con contexto largo: hasta 65.536 tokens en `p300` y `p300x2`, y 16.384 en `p150`.
- Razonamiento, matemáticas y código: el paquete no reporta evaluaciones propias en estas áreas; las capacidades heredadas del modelo base no están detalladas en la información disponible.
- Multilingüismo: no disponible en la información proporcionada.
- Solo texto: no admite entrada de imagen ni audio.
- Concurrencia configurable: `max_num_seqs` de 32 en los tres perfiles.

## Casos de uso

- Asistencia de chat con contexto largo: en los perfiles `p300` y `p300x2` el modelo puede mantener conversaciones con hasta 65.536 tokens de contexto, adecuado para análisis de documentos extensos o sesiones multi-turno largas.
- Agentes con llamadas a herramientas: el soporte nativo de `tool_calls` permite integrar el modelo en flujos de agente que invocan APIs externas, con el parser `olmo3_tt` ya configurado en el servidor.
- Despliegue en infraestructura Tenstorrent: equipos con p150, p300 o QuietBox 2 pueden servir el modelo sin GPU NVIDIA, usando `tt serve` y la API de OpenAI como interfaz estándar.
- Evaluación comparativa de hardware: los perfiles y las tablas de latencia publicadas permiten medir TTFT, prefill y decode en Blackhole frente a referencias en GPU.
- Backend de aplicaciones compatibles con OpenAI: al exponer la API estándar en el puerto 20000, cualquier cliente que hable con OpenAI puede apuntar a `http://127.0.0.1:20000/v1` cambiando solo la URL base.
- Procesamiento por lotes con concurrencia moderada: con `max_num_seqs` de 32 y prompts cortos (128 tokens de entrada y salida), el perfil `p300x2` mantiene 22,7 tok/s por usuario a 32 usuarios concurrentes.
- Servicio de instrucciones con formato estricto: el resultado de IFEval (89,4 en prompt-level strict con 0-shot) indica buen cumplimiento de instrucciones verificables, útil para tareas de extracción o transformación con formato fijo.

## Benchmarks y rendimiento

Precisión (única métrica reportada):

| Eval | Este paquete (`p150`) | Referencia (model card original) | Prompts |
|---|---|---|---|
| IFEval (0-shot, prompt-level strict) | 89,4 | 88,8 | 151 |

Medido con lm-evaluation-harness 0.4.10 a través del endpoint de chat, una muestra por prompt, semilla 42.

Rendimiento (barrido de latencia en QuietBox 2 con cuatro chips Blackhole p300c, septiembre de 2026):

| Perfil | ISL | OSL | Concurrencia | N | TTFT (ms) | Prefill tok/s/u | Decode tok/s/u | E2EL (s) |
|---|---|---|---|---|---|---|---|---|
| `p150` | 128 | 128 | 1 | 4 | 177 | 723 | 10,8 | 11,89 |
| `p150` | 128 | 128 | 32 | 128 | 2.465 | 52 | 10,6 | 14,49 |
| `p150` | 1.024 | 256 | 1 | 4 | 472 | 2.168 | 7,4 | 34,91 |
| `p150` | 4.096 | 256 | 1 | 4 | 1.873 | 2.187 | 3,7 | 70,02 |
| `p300` | 128 | 128 | 1 | 4 | 123 | 1.042 | 14,6 | 8,80 |
| `p300` | 128 | 128 | 32 | 128 | 1.598 | 80 | 14,5 | 10,35 |
| `p300` | 4.096 | 256 | 1 | 4 | 1.208 | 3.391 | 7,6 | 34,57 |
| `p300` | 32.768 | 256 | 1 | 1 | 15.952 | 2.054 | 4,1 | 77,95 |
| `p300x2` | 128 | 128 | 1 | 4 | 80 | 1.601 | 22,9 | 5,63 |
| `p300x2` | 128 | 128 | 32 | 128 | 993 | 129 | 22,7 | 6,58 |
| `p300x2` | 4.096 | 256 | 1 | 4 | 711 | 5.763 | 13,4 | 19,74 |
| `p300x2` | 32.768 | 256 | 1 | 1 | 8.537 | 3.838 | 7,6 | 41,95 |

No se han publicado resultados de benchmarks de matemáticas, razonamiento o código en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: aceleradores Tenstorrent Blackhole p150, p300 o p300x2 (QuietBox 2 con cuatro chips p300c). No se documenta ejecución en GPU NVIDIA/AMD desde este paquete.
- Perfil `p150`: un chip Blackhole (TP1), MLP en bfp4, contexto máximo 16.384, 32 secuencias concurrentes. Es el perfil de compatibilidad más amplia.
- Perfil `p300`: una placa p300 con dos chips (TP2), contexto 65.536. Requiere host P300; en QuietBox 2 debe usarse `p300x2`.
- Perfil `p300x2`: dos placas p300 o QuietBox 2, cuatro chips (TP4), contexto 65.536, 32 usuarios.
- Software: CLI `tt` (`uv tool install tenstorrent`), Docker y acceso a Hugging Face para descargar los pesos (11,4 GB de repositorio; los pesos se descargan aparte de la imagen).
- Despliegue: `tt serve jashansinghTT/olmo-3.1-32b-instruct-blackhole` o `tt-model serve`. El servidor escucha en el puerto 20000 (o el siguiente libre).
- Latencia y throughput: ver tabla de la sección de benchmarks. En `p300x2` con prompts de 128/128 y un usuario, TTFT de 80 ms y 22,9 tok/s por usuario; con 32 usuarios concurrentes, 993 ms de TTFT y 22,7 tok/s por usuario.
- Arranque: la primera ejecución compila kernels y tarda varios minutos; el servidor está listo cuando aparece `Application startup complete` en el log.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `jashansinghTT/olmo-3.1-32b-instruct-blackhole` | 32B denso | 65.536 (16.384 en `p150`) | Apache 2.0 | Tenstorrent Blackhole p150/p300/p300x2 | Paquete de despliegue; pesos idénticos a Olmo 3.1 32B Instruct |
| `allenai/Olmo-3.1-32B-Instruct` | 32B denso | 65.536 | Apache 2.0 | GPU (vLLM, etc.) | Modelo original de AI2; referencia de precisión (IFEval 88,8) |
| Alternativas de 32B denso (p. ej. Qwen2.5-32B-Instruct, Gemma 2 27B) | 27B-32B | Variable | Variable (Apache 2.0 / Gemma) | GPU | No se dispone de datos comparativos en la información proporcionada |

La comparativa con modelos de la misma categoría fuera de la familia Olmo no está disponible en la información proporcionada; no se han incluido cifras de rendimiento de terceros.

## Limitaciones y advertencias

- En el perfil `p150`, con prompts de unos 1.000 tokens y 32 usuarios concurrentes, o prompts de 4.000 tokens con 8 o más usuarios, el motor deja de devolver tokens. Conviene mantener baja la concurrencia con prompts largos en ese perfil o usar `p300`/`p300x2`.
- Los prompts por encima de 16k tokens solo se midieron con un usuario; en `p300` con 16k tokens y 32 usuarios, una petición tarda unos 317 s de extremo a extremo.
- Solo se midió IFEval como métrica de precisión; no hay datos de matemáticas, razonamiento ni código.
- Solo texto: no admite imagen ni audio.
- Límite duro de contexto: 16.384 tokens en `p150` y 65.536 en `p300` y `p300x2`.
- El paquete depende de una imagen Docker con `tt-metal` construido desde un árbol con cambios sin commitear y un `vllm-tt-plugin` de commit no publicado, lo que reduce la reproducibilidad exacta del binario.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y los términos del modelo base `allenai/Olmo-3.1-32B-Instruct` para el caso de uso concreto.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada; son los propios de un modelo de lenguaje de 32B sin datos de evaluación de seguridad publicados en este paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un paquete reciente y poco validado por la comunidad.
- El identificador de modelo que debe enviarse en las peticiones es `allenai/Olmo-3.1-32B-Instruct`, no el nombre del paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jashansinghTT/olmo-3.1-32b-instruct-blackhole
- Discusiones del paquete: https://huggingface.co/jashansinghTT/olmo-3.1-32b-instruct-blackhole/discussions
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Instruct
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
- tt-metal (commit usado): https://github.com/tenstorrent/tt-metal/commit/262a2382c7d638f2cb66eb231ae15fa8ad69fbc4
- vLLM v0.26.0: https://github.com/vllm-project/vllm/releases/tag/v0.26.0
