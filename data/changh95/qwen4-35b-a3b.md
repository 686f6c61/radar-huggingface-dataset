# changh95/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, con 35.000 millones de parametros totales y 3.000 millones activos por token. El paquete publicado por changh95 en Hugging Face no contiene los pesos originales, sino un port de inferencia para hardware Tenstorrent p300x2 basado en tt-metal y ttnn, con paralelismo tensorial sobre cuatro chips y un servidor HTTP propio compatible con el formato de chat de OpenAI. Los pesos se sirven sin modificar, con los expertos enrutados en BF4 y los pesos densos en BF8.

La relevancia de esta ficha es doble: por un lado documenta las especificaciones del modelo base Qwen4-35B-A3B (arquitectura hibrida con atencion lineal gated-delta-net, atencion dispersa con indexador de bloques aprendido, 256 expertos enrutados con top-8, embeddings hashed n-gram PLE y contexto nativo de 1.048.576 tokens); por otro, describe un despliegue alternativo sobre aceleradores Tenstorrent, orientado a un unico usuario, con perfiles de servicio que priorizan contexto o velocidad.

El modelo esta pensado para chat de un solo usuario, respuesta sobre documentos largos y asistencia de codigo con hasta un millon de tokens de contexto. Es texto unicamente: la torre de vision del checkpoint no se sirve en este paquete. La licencia de los pesos es Apache-2.0, igual que el codigo de servicio de tt-metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 de atencion lineal gated-delta-net y 10 de atencion dispersa con indexador de bloques aprendido) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | 1.048.576 tokens nativo; perfiles de servicio de 32.768, 262.144 y 1.048.576 tokens |
| Tipos de cuantizacion | Expertos enrutados en BF4, pesos densos en BF8 (en el port de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint original Qwen/Qwen4-35B-A3B (revision c06f0c19); caches convertidas BF4/BF8 gestionadas por tt-model-manager (manifest schema 5.1) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas que combina dos tipos de atencion: 30 capas de atencion lineal gated-delta-net y 10 capas de atencion dispersa con un indexador de bloques aprendido. La capa MoE cuenta con 256 expertos enrutados con activacion top-8 mas un experto compartido, lo que da los 3B de parametros activos sobre los 35B totales. Incorpora ademas embeddings hashed n-gram (PLE) y soporta de forma nativa un contexto de 1.048.576 tokens.

El paquete de changh95 no reentrena ni modifica los pesos: es un port de inferencia sobre tt-metal/ttnn con paralelismo tensorial en malla (1, 4) sobre cuatro chips p300x2, con los expertos enrutados cuantizados a BF4 y los pesos densos a BF8. El servidor expone el endpoint `/v1/chat/completions` con mensajes de rol `system`, `developer`, `user`, `assistant` y `tool`, admite streaming y un parametro `reasoning_effort` con valores `off`, `low`, `high` (por defecto) y `xhigh`; `enable_thinking: false` equivale a `off`. El contenido de razonamiento se devuelve en el campo `reasoning_content`. En cada arranque se ejecuta un conjunto de aceptacion greedy contra salidas de referencia en CPU y el servidor se niega a servir si el registro `json` no coincide en 96/96 tokens. No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`off`, `low`, `high`, `xhigh`), con la salida de razonamiento separada en `reasoning_content`.
- Respuesta sobre documentos largos: contexto nativo de 1.048.576 tokens, verificado con la prueba de aguja en pajar (15/15 aciertos hasta 1.048.000 tokens).
- Asistencia de codigo y matematicas: GSM8K zero-shot con 97,5% en modo thinking off y 97,0% con effort low.
- Tool calling / function calling: soporta `tools` y `tool_calls` en el formato de la plantilla de chat de Qwen4.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `max_tokens`, `stop`, `ignore_eos`, y modo greedy con `temperature: 0`.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision: el checkpoint incluye torre de vision, pero no se sirve en este paquete (solo texto).

## Casos de uso

- Chat de un solo usuario con contexto largo: el perfil `ctx-256k` o `ctx-1m` permite mantener conversaciones multi-turno sobre documentos extensos, con decodificacion de 58,6 tok/s en 256k y 36,4 tok/s en 1M.
- Preguntas y respuestas sobre documentacion tecnica o legal: con 1.048.576 tokens de contexto se puede cargar un corpus completo y formular preguntas concretas; la prueba de aguja confirma recuperacion fiable a lo largo de todo el contexto.
- Asistencia de codigo en local: el soporte de tool calling y el rendimiento en GSM8K lo hacen util para tareas de generacion y revision de codigo en un entorno controlado, sin dependencia de la nube.
- Prototipado e investigacion en hardware alternativo: sirve para evaluar el rendimiento de modelos MoE grandes sobre aceleradores Tenstorrent p300x2 y comparar perfiles de contexto frente a GPU.
- Analisis de repositorios o expedientes completos: el perfil `ctx-1m` admite prompts de hasta 1.048.000 tokens con un TTFT de 1.535,8 s, adecuado para procesos por lotes donde la latencia no es critica.
- Evaluacion de calidad de cuantizacion: al comparar contra la referencia bf16 en CPU, el paquete permite medir el impacto de BF4 en expertos y BF8 en pesos densos sobre tareas concretas.
- Servicio de inferencia interno de baja concurrencia: al ser monousuario y sin batching, encaja en estaciones de trabajo o entornos de demostracion donde no se requiere atender a varios clientes a la vez.

## Benchmarks y rendimiento

Resultados publicados en la model card del paquete:

| Evaluacion | Este paquete | Referencia (Transformers bf16, CPU) | Items |
|---|---|---|---|
| GSM8K, zero-shot chat, greedy, thinking off | 97,5% | ~94% (estimacion pareada: 25 items reejecutados en CPU) | 200 |
| GSM8K, zero-shot chat, greedy, effort low | 97,0% | — | 100 |
| Needle in a haystack (passcode a 10-90% de profundidad) | 15/15 hasta 1.048.000 tokens | — | 15 |
| Aceptacion greedy, registro `json` | 96/96 tokens | 96/96 | 1 |

Rendimiento por perfil de servicio (medido en QuietBox 2 con `tools/needle.py`, respuestas greedy tras prompt largo):

| Perfil | ISL | OSL | Concurrencia | TTFT | Prefill tok/s/u | Decode tok/s/u | E2EL |
|---|---|---|---|---|---|---|---|
| ctx-32k | 4.096 | 8 | 1 | 2,3 s | 1.780 | 70,8 | 2,4 s |
| ctx-32k | 32.000 | 8 | 1 | 11,0 s | 2.910 | 70,5 | 11,1 s |
| ctx-256k | 4.096 | 8 | 1 | 3,3 s | 1.240 | 58,6 | 3,4 s |
| ctx-256k | 65.536 | 8 | 1 | 38,9 s | 1.685 | 57,4 | 39,0 s |
| ctx-256k | 262.000 | 8 | 1 | 152,7 s | 1.716 | 58,6 | 152,9 s |
| ctx-1m | 4.096 | 8 | 1 | 6,8 s | 605 | 37,1 | 7,0 s |
| ctx-1m | 262.144 | 8 | 1 | 384,1 s | 683 | 36,8 | 384,3 s |
| ctx-1m | 1.048.000 | 8 | 1 | 1.535,8 s | 682 | 36,4 | 1.536,1 s |

La decodificacion con prompt corto en la reproduccion de aceptacion del arranque es de 64,3 / 52,8 / 32,8 tok/s para ctx-32k / ctx-256k / ctx-1m respectivamente.

## Requisitos de hardware

- Hardware especifico: Tenstorrent p300x2 (cuatro chips en malla (1, 4)); no es un despliegue sobre GPU convencional.
- Disco: aproximadamente 115 GB para el checkpoint (descargado en el primer arranque) y unos 27 GB por perfil para las caches convertidas (expertos BF4, componentes, kernels), en el directorio de cache del paquete.
- RAM de host: 64 GB.
- Tiempos de arranque: unos 10 minutos tras la descarga en el primer inicio y unos 3 minutos en arranques posteriores.
- Software: Tenstorrent CLI (`uv tool install tenstorrent`) o `tt-model` directamente, mas Docker.
- Despliegue: `tt serve changh95/Qwen4-35B-A3B` o `tt-model serve changh95/Qwen4-35B-A3B`; el servidor escucha en el puerto 20000 (o el siguiente libre) y esta listo cuando registra `"event": "ready"`.
- VRAM en GPU, modelos comparables o soporte en vLLM, llama.cpp, Ollama o TGI: no disponible; este paquete no esta pensado para esas plataformas.
- Throughput y latencia: ver tabla de benchmarks; el rendimiento depende del contexto asignado, no de la longitud real del prompt, porque cada token puntua todos los bloques del indexador reservados.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este paquete, port Tenstorrent) | 35B | 3B | 1.048.576 | Apache-2.0 | Hugging Face, hardware p300x2 |
| Qwen/Qwen4-35B-A3B (modelo base original) | 35B | 3B | 1.048.576 | Apache-2.0 | Hugging Face (revision c06f0c19) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de otros modelos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Monousuario: no hay batching, por lo que no es adecuado para servir a varios clientes concurrentes.
- El rendimiento depende del contexto asignado, no del prompt: conviene elegir el perfil mas pequeno que cubra la necesidad (ctx-32k, ctx-256k o ctx-1m).
- Los expertos enrutados estan en BF4: el texto greedy sigue a la referencia bf16 solo durante los primeros tokens en la mayoria de prompts; la precision en tareas se mantiene (los fallos en GSM8K van en ambas direcciones frente a la referencia).
- Solo texto: la torre de vision del checkpoint no se sirve.
- La decodificacion especulativa MTP no esta habilitada en esta version.
- El servidor expone el endpoint `/v1/chat/completions`, pero con las formas de peticion y respuesta propias del modelo, no una API de chat de OpenAI estandar; hay que consultar las notas del autor para el payload esperado.
- Dependencia de hardware Tenstorrent p300x2 y de Docker; no es desplegable en GPU convencional.
- Idiomas soportados: no disponible; no se puede confirmar el alcance multilingue.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas en la informacion disponible; deben asumirse los riesgos habituales de un modelo de lenguaje.
- Licencia Apache-2.0 tanto para los pesos (Qwen) como para el codigo de servicio (tt-metal), lo que permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/changh95/Qwen4-35B-A3B
- Discusiones del paquete: https://huggingface.co/changh95/Qwen4-35B-A3B/discussions
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision de pesos servida: c06f0c19d9411aba77f8d5948f69ae825c7161cb
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
