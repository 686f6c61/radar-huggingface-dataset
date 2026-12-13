# conjugate-lab/Inkling-2-Mini-Uncensored-TT-2xP150a

## Resumen

Inkling-2-Mini Uncensored (TT-2xP150a) es un paquete de despliegue comunitario publicado por conjugate-lab que permite ejecutar el modelo multimodal Inkling-2-Mini de Thinking Machines Lab con la LoRA "uncensored" de AtomicChat sobre aceleradores Tenstorrent Blackhole P150a. No se trata de un modelo nuevo, sino de un runtime TTNN autocontenido que integra el checkpoint base (revision `7a67ae2314b44ef05c87fd1d4d311c58aaeb18f6`) con una LoRA rank-1 FP32 de 44 MB que elimina los rechazos del modelo original. El repositorio no contiene pesos: el script de arranque descarga el checkpoint upstream y la LoRA por separado.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con capacidades de vision (ViT de 23 capas ejecutado en el propio dispositivo Blackhole) y contexto largo. El runtime soporta dos topologias: TP=2 sobre dos tarjetas (hasta 32 usuarios concurrentes y 1.048.576 tokens de contexto mediante pool compartido) y DP=2 (dos instancias TP=1 tras un router prefix-sticky). Incorpora decodificacion especulativa con `m=3` borradores, cache de prefijos en el modelo y tool calling nativo compatible con la API de OpenAI.

La relevancia de esta ficha es doble: por un lado documenta una de las pocas integraciones publicas de vLLM sobre hardware Tenstorrent (via `vllm-tt-plugin`), y por otro muestra el patron de "abliteracion" via LoRA aplicada en el propio dispositivo, incluyendo la compatibilidad hibrida con los expertos GPTQ BFP4 de Lottolabs para los presets de alto rendimiento. Es una release comunitaria, no oficial de Thinking Machines Lab, AtomicChat ni Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (ViT de 23 capas para vision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE, sin cifra publicada en la informacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (TP=2, pool compartido); 262.144 por usuario en presets DP=2 |
| Tipos de cuantizacion | BFP8 (preset quality), GPTQ BFP4 en expertos `gate_up` + LoRA en `down_proj` (presets speed/speed+), L20–23 en BFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No incluidos en el repo; se descargan en safetensors (checkpoint base) y GGUF (LoRA FP32 y expertos GPTQ opcionales) |
| Hardware objetivo | 2 × Tenstorrent Blackhole P150a en un mismo host Linux |
| Runtime | vLLM 0.32.0 + vllm-tt-plugin (commit 6a3482a) + TTNN 0.82.0 |
| Topologias | TP=2 (2 tarjetas) y DP=2 (2 × TP=1 con router prefix-sticky) |
| Decodificacion especulativa | Si, `m=3` borradores |
| Tool calling | Nativo, compatible con la API de OpenAI |
| Requisitos de host | 32 GB+ RAM, ~120 GB de disco, Python 3.12, `uv` |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer de mezcla de expertos (MoE) con torre de vision. La informacion disponible no detalla el numero de parametros totales ni activos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Lo que si se documenta es que la LoRA de AtomicChat es de rango 1, precision FP32 y 44 MB, y que modifica tres familias de tensores: `embed_tokens.weight` (fusionada en BF16 por bloques de 16K filas para limitar el uso de RAM del host), `self_attn.o_proj.linear.weight` en las 24 capas, y el `down_proj` de los expertos MoE (aplicado de forma perezosa en FP32 y convertido a BF16/BFP8 al construir la cache TTNN). Los expertos `gate_up` (`w13`) no se tocan, lo que permite combinarla con los expertos GPTQ BFP4 de Lottolabs en los presets `speed` y `speed+`.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: kernels personalizados para Blackhole, un lector GGUF v3 en Python puro (sin dependencia del paquete `gguf`), cache de prefijos en el propio modelo, decodificacion especulativa con `m=3` borradores, router prefix-sticky para DP=2 y un plugin de configuracion vLLM especifico (`models/`) que registra los IDs de modelo servidos (`AtomicChat/Inkling-2-Mini-Uncensored`, alias `thinkingmachines/Inkling-2-Mini`, y las variantes `inkling-fast`, `inkling-code`, `inkling-deep`). El ViT de 23 capas se ejecuta en el dispositivo via TTNN, sin offload a CPU.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1.048.576 tokens en TP=2).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con ViT de 23 capas ejecutado en el acelerador.
- Tool calling / function calling nativo con esquema compatible con OpenAI.
- Agentes y razonamiento multi-paso: los presets `agent` usan plantilla de agente y decodificacion especulativa para reducir latencia.
- Modo "uncensored": la LoRA de AtomicChat elimina los rechazos del modelo base en las capas densas y en `down_proj` de los expertos.
- Servicio multi-usuario: hasta 32 usuarios concurrentes en TP=2 con pool de contexto compartido, o 16 usuarios en DP=2 (`atomic-dp2-sp8`).
- Niveles de esfuerzo de razonamiento expuestos como IDs de modelo (`inkling-fast` = low, `inkling-code` = medium, `inkling-deep` = high).
- Compatibilidad con presets de precision: `quality` (BFP8 completo), `speed` (GPTQ `gate_up` + LoRA `down`), `speed+` (ademas L20–23 en BFP8).

## Casos de uso

- Servicio de chat multi-usuario con contexto largo: con `atomic-q32` (TP=2, 32 × 1.048.576) se puede atender a 32 conversaciones simultaneas manteniendo historiales de un millon de tokens, util para asistentes con memoria documental extensa.
- Agente autonomo con tool calling: los presets `atomic-dp2-*` con plantilla `agent` y decodificacion especulativa `m=3` permiten cadenas de llamadas a funciones con latencia reducida, adecuadas para automatizacion de tareas de backoffice.
- Analisis de documentos e imagenes: el ViT on-device permite procesar capturas, diagramas o formularios junto con texto en un mismo prompt, sin depender de un servidor de vision externo.
- Razonamiento profundo por lotes: el ID `inkling-deep` (esfuerzo alto) sobre DP=2 sirve para tareas de analisis que toleran mayor latencia a cambio de calidad, como revision de contratos o sintesis de informes.
- Generacion de codigo en pipelines internos: el ID `inkling-code` (esfuerzo medio) con tool calling encaja en flujos de CI/CD que necesitan parchear tests o generar migraciones, aunque el contexto de 262.144 tokens por usuario limita el tamano del repositorio inyectado.
- Despliegue on-premise en hardware no-NVIDIA: organizaciones con tarjetas Blackhole P150a pueden servir un modelo multimodal sin depender de CUDA, usando `vllm-tt-plugin` y los presets incluidos.
- Investigacion sobre "abliteracion": el paquete permite comparar el comportamiento del modelo base frente a la version con LoRA uncensored usando los mismos binarios y presets, aislando el efecto de la LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `conjugate-lab/Inkling-2-Mini-TT-2xP150a` para la "suite de benchmarks base", pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- Acelerador: dos tarjetas Tenstorrent Blackhole P150a en un mismo host Linux con driver de kernel y `tt-smi` operativos. No hay soporte CUDA ni ROCm en este paquete.
- Host: 32 GB o mas de RAM (la fusion de `embed_tokens` se hace por bloques de 16K filas precisamente para no disparar el consumo), ~120 GB de disco libre para el checkpoint base, la LoRA y las caches TTNN generadas.
- Software: Python 3.12, `uv`, TTNN 0.82.0 con SFPI 7.93.0 (build 1087) desempaquetado dentro del venv, arbol fuente de tt-metal v0.82.0 en `PYTHONPATH`, vLLM 0.32.0 y `vllm-tt-plugin` en el commit `6a3482a`.
- No cabe en GPU consumer: el paquete esta atado a Blackhole P150a y a TTNN; no se documenta ruta alternativa via llama.cpp, Ollama ni TGI.
- Opciones de despliegue: solo `scripts/inkling_serve.py` con los seis presets documentados (`atomic-dp2-sp1spec`, `atomic-dp2-s1spec`, `atomic-dp2-sp8`, `atomic-q1spec`, `atomic-q8`, `atomic-q32`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Uncensored (TT-2xP150a) | MoE, cifra no disponible | Hasta 1.048.576 (TP=2) | 2 × Blackhole P150a | Apache 2.0 | Runtime TTNN + vLLM, LoRA uncensored, ViT on-device |
| conjugate-lab/Inkling-2-Mini-TT-2xP150a | MoE, cifra no disponible | Hasta 1.048.576 (TP=2) | 2 × Blackhole P150a | Apache 2.0 | Mismo runtime sin la LoRA uncensored; referencia directa |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | MoE, cifra no disponible | no disponible | GPU convencional via GGUF | Apache 2.0 | Version GGUF de la LoRA uncensored, sin runtime Tenstorrent |
| thinkingmachines/Inkling-2-Mini | MoE, cifra no disponible | no disponible | no disponible | Apache 2.0 (segun este repo) | Checkpoint base oficial |

## Limitaciones y advertencias

- Modelo "uncensored": la LoRA de AtomicChat elimina los rechazos por alineamiento; en produccion exige filtros externos y politicas de contenido propias, y puede aumentar el riesgo de generar material danino o inexacto.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad en la informacion disponible; como cualquier LLM, puede inventar hechos, especialmente en contextos de un millon de tokens.
- Idiomas soportados no declarados: no hay lista oficial de lenguas cubiertas, por lo que el rendimiento multilingue (incluido el castellano) es incierto.
- Acoplamiento hardware-software muy estricto: TTNN 0.82.0, SFPI 7.93.0 (build 1087), tt-metal v0.82.0 y `vllm-tt-plugin` en `6a3482a`; cualquier desviacion puede romper el runtime.
- El repositorio no incluye pesos: el despliegue depende de la disponibilidad de `thinkingmachines/Inkling-2-Mini` y de la revision concreta de la LoRA (`08c8d66f...`), lo que introduce riesgo de deriva si upstream cambia.
- Release comunitaria: no es oficial de Thinking Machines Lab, AtomicChat ni Tenstorrent; sin garantias de soporte ni mantenimiento.
- Contexto maximo solo alcanzable en TP=2 con pool compartido; en DP=2 el limite por usuario baja a 262.144 o 131.072 tokens segun preset.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia de los datos de entrenamiento del modelo base no se detalla en la informacion disponible, lo que puede ser relevante para auditorias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/conjugate-lab/Inkling-2-Mini-Uncensored-TT-2xP150a
- Release base (sin LoRA uncensored): https://huggingface.co/conjugate-lab/Inkling-2-Mini-TT-2xP150a
- LoRA uncensored (GGUF): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Checkpoint base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plugin vLLM para Tenstorrent: https://github.com/tenstorrent/vllm-tt-plugin
- Arbol fuente tt-metal (v0.82.0): https://github.com/tenstorrent/tt-metal
- Herramienta `uv`: https://github.com/astral-sh/uv
