# changh95/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture-of-experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha corresponde a un paquete de despliegue publicado por el usuario changh95 que porta el modelo base `Qwen/Qwen4-35B-A3B` (revisión `c06f0c19`) al stack tt-metal/ttnn de Tenstorrent, con los expertos enrutados cuantizados a BF4 mediante GPTQ y el resto de pesos en BF8.

El paquete está pensado para ejecutarse sobre hardware Tenstorrent p300x2 con paralelismo tensorial sobre 4 chips, e incluye decodificación especulativa DFlash2 (modelo `RadixArk/Qwen4-35B-A3B-Dflash2`). Expone un servidor HTTP propio compatible con el endpoint `/v1/chat/completions` de OpenAI, orientado a un único usuario simultáneo, con contexto nativo de 1.048.576 tokens y soporte de modo thinking con niveles de esfuerzo configurables.

Su relevancia radica en que demuestra la viabilidad de servir un MoE de 35B con contexto de 1M tokens sobre aceleradores Tenstorrent, con perfiles de servicio ajustables (32K, 256K y 1M de contexto) y métricas publicadas de throughput y precisión (GSM8K 96,5% en el perfil ctx-32k).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 de atención lineal gated-delta-net y 10 de atención dispersa con indexador de bloques aprendido) |
| Parametros totales | 35B |
| Parametros activos | 3B por token (256 expertos enrutados, top-8, más un experto compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo); perfiles de servicio de 32.768, 262.144 y 1.048.576 |
| Tipos de cuantizacion | Expertos enrutados en GPTQ-BF4 (overlay `gptq-bf4-experts/`), pesos densos en BF8; perfil alternativo con expertos redondeados a BF4 (rtn) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Checkpoint del modelo base más overlay GPTQ-BF4 de expertos; cachés convertidas por perfil (BF4 experts, componentes, kernels) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combinan 30 capas de atención lineal gated-delta-net y 10 capas de atención dispersa con un indexador de bloques aprendido. Dispone de 256 expertos enrutados con activación top-8 más un experto compartido, embeddings de n-gramas con hashing (PLE) y una ventana de contexto nativa de 1.048.576 tokens. El checkpoint original incluye una torre de visión que este paquete no sirve: la inferencia es solo de texto.

Este repositorio no entrena el modelo, sino que publica un port a tt-metal/ttnn con paralelismo tensorial sobre 4 chips (malla `(1, 4)`), expertos enrutados cuantizados a BF4 con GPTQ, pesos densos en BF8 y decodificación especulativa DFlash2 con decodificación greedy. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en modo chat con plantilla de conversación Qwen4 (roles `system`, `developer`, `user`, `assistant` y `tool`).
- Modo thinking con niveles de esfuerzo configurables mediante `reasoning_effort` (`off`, `low`, `high` por defecto, `xhigh`); `enable_thinking: false` equivale a `off`. El razonamiento se devuelve en el campo `reasoning_content`.
- Soporte de tool calling / function calling con el formato `tools` / `tool_calls` de OpenAI en la plantilla de chat de Qwen4.
- Razonamiento matemático evaluado con GSM8K (96,5% zero-shot greedy en ctx-32k con DFlash2).
- Recuperación en contextos muy largos: prueba needle-in-a-haystack superada hasta 1.048.000 tokens (15/15 con expertos RTN) y 64K con expertos GPTQ.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`, `max_tokens`, `stop`, `ignore_eos`; modo greedy con `temperature: 0`.
- Streaming de respuestas en `/v1/chat/completions`.
- Verificación de aceptación greedy contra referencias en CPU (registro `json` 96/96) antes de servir.
- Capacidades multilingües: no disponible.
- Visión y audio: no soportados en este paquete (la torre de visión del checkpoint no se sirve).

## Casos de uso

- Asistencia de programación interactiva: el modelo puede mantener conversaciones de código con hasta 1M tokens de contexto, útil para analizar repositorios completos o ficheros de configuración extensos en una sola sesión.
- Preguntas y respuestas sobre documentos largos: el perfil `ctx-1m` permite cargar contratos, informes o libros completos y hacer preguntas con recuperación verificada hasta 1.048.000 tokens (needle-in-a-haystack 15/15).
- Chat monousuario de propósito general: el servidor está diseñado para un usuario simultáneo, adecuado para entornos de desarrollo local o laboratorio donde se prioriza contexto largo sobre concurrencia.
- Razonamiento matemático asistido: con GSM8K al 96,5% en modo greedy y thinking desactivado, es adecuado para resolución de problemas aritméticos paso a paso con el modo thinking activado cuando se requiere mayor esfuerzo.
- Agentes con tool calling: el soporte de `tools` / `tool_calls` en el formato de la plantilla Qwen4 permite integrar el modelo en flujos de agente que invocan funciones externas (APIs, bases de datos, ejecución de código).
- Evaluación de precisión en hardware Tenstorrent: el paquete incluye verificación de aceptación greedy (96/96) y perfiles comparables (DFlash2 frente a decodificación plana, GPTQ frente a RTN), útil para validar despliegues en p300x2.
- Servicio de inferencia de baja concurrencia con contexto extremo: perfiles `ctx-256k` y `ctx-1m` con prefill de ~2.100-3.300 tokens/s permiten procesar prompts muy largos en un solo paso.

## Benchmarks y rendimiento

| Evaluación | Este paquete | Referencia (Transformers bf16, CPU) | Ítems |
|---|---|---|---|
| GSM8K, zero-shot chat, greedy, thinking off (ctx-32k, DFlash2) | 96,5% (193/200) | ~94% (estimación pareada: 25 ítems re-ejecutados en CPU) | 200 |
| GSM8K con DFlash2 vs decodificación plana (ctx-256k) | 29/30 ambos, 30/30 completions idénticas | — | 30 |
| GSM8K, zero-shot chat, greedy, effort low (expertos RTN, rc3) | 97,0% | — | 100 |
| Needle in a haystack (passcode a 10-90% de profundidad) | 15/15 hasta 1.048.000 tokens (expertos RTN, rc3); 64K encontrado con expertos GPTQ en ctx-256k, ctx-1m, plano y DFlash2 | — | 15 |
| Aceptación greedy, registro `json` | 96/96 tokens | 96/96 | 1 |

| Perfil | ISL | OSL | Concurrencia | N | TTFT | Prefill tok/s/u | Decode tok/s/u | E2EL |
|---|---|---|---|---|---|---|---|---|
| ctx-32k, DFlash2, GSM8K | ~107 | ~236 | 1 | 200 | 0,2 s | — | 163,7 (rc4; rc5 GSM8K-30: 165,0) | 1,4 s |
| ctx-32k, DFlash2, 12 prompts mixtos | 48-445 | 96 | 1 | 12 | 0,1-0,4 s | — | — | — |

Rendimiento medio por perfil (según la tabla de perfiles de servicio): ctx-256k ~102 tok/s de media (53 en decodificación plana), GSM8K 139 tok/s, prefill ~3.300 tokens/s; ctx-32k ~118 tok/s de media (64 en plano), GSM8K 164 tok/s; ctx-1m ~61 tok/s de media (33-37 en plano), GSM8K 87 tok/s, prefill ~2.100-3.000 tokens/s.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent p300x2 (malla `(1, 4)`, paralelismo tensorial sobre 4 chips). No es un paquete para GPU convencionales.
- Disco: ~132 GB para el checkpoint y el overlay GPTQ-BF4 de expertos (17 GB, descargado en el primer arranque), más ~27 GB por perfil para las cachés convertidas (expertos BF4, componentes, kernels).
- RAM de host: 64 GB.
- Software: Tenstorrent CLI (`tt`, instalable con `uv tool install tenstorrent`), Docker y `tt-model-manager` 0.1.0 (esquema de manifiesto 5.1).
- Primer arranque: ~10 minutos tras la descarga (compilación de kernels y construcción de la caché de expertos BF4); arranques posteriores ~3 minutos.
- Despliegue: `tt serve changh95/Qwen4-35B-A3B` o `tt-model serve changh95/Qwen4-35B-A3B`; servidor HTTP propio en el puerto 20000 (o el siguiente libre).
- Perfiles seleccionables con `--profile`: `ctx-256k` (por defecto), `ctx-32k`, `ctx-1m`, `ctx-256k-plain` y `ctx-256k-rtn`.
- Existe un port bare-metal de tt-lab para p300x2 en `changh95/Qwen4-35B-A3B-p300x2`, con 2,5-3,2x más velocidad de decodificación y 1,15-1,35x mejor TTFT en prefill de 32K-1M.
- VRAM en GPU consumer: no aplica (el paquete está ligado a hardware Tenstorrent p300x2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (paquete changh95) | 35B totales / 3B activos | 1.048.576 tokens | apache-2.0 | Hugging Face (este repo) | Port a Tenstorrent p300x2, expertos GPTQ-BF4, DFlash2 |
| Qwen4-35B-A3B (modelo base, Qwen) | 35B totales / 3B activos | 1.048.576 tokens | apache-2.0 | Hugging Face (`Qwen/Qwen4-35B-A3B`) | Checkpoint original con torre de visión; inferencia en Transformers/GPU |
| changh95/Qwen4-35B-A3B-p300x2 | 35B totales / 3B activos | según perfil | apache-2.0 | Hugging Face | Port bare-metal tt-lab, 2,5-3,2x más rápido en decodificación |
| Otros MoE de ~35B (alternativas de la misma categoría) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- El paquete expone un servidor HTTP propio, no una API de chat compatible con OpenAI en sentido estricto: las formas de petición y respuesta son las del modelo, según advierte la model card.
- Orientado a un único usuario simultáneo; no está pensado para cargas concurrentes.
- Solo texto: la torre de visión del checkpoint no se sirve.
- La cuantización de expertos a BF4 (GPTQ o RTN) introduce una pérdida de precisión respecto al checkpoint bf16; la aceptación greedy verificada (96/96) y los resultados de GSM8K son las únicas garantías publicadas.
- El perfil `ctx-256k-rtn` usa redondeo a BF4 en lugar del overlay GPTQ, con posible degradación adicional.
- Dependencia de hardware Tenstorrent p300x2 y de la CLI `tt`; no hay instrucciones para GPU convencionales.
- El primer arranque requiere ~132 GB de disco, 64 GB de RAM y varios minutos de compilación de kernels.
- Riesgo de alucinación: no se han publicado evaluaciones de sesgo ni de robustez más allá de GSM8K y needle-in-a-haystack.
- Idiomas soportados no disponibles en la información proporcionada.
- Licencia apache-2.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base y del modelo especulativo DFlash2.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/changh95/Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo especulativo DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Port bare-metal tt-lab: https://huggingface.co/changh95/Qwen4-35B-A3B-p300x2
- tt-lab: https://github.com/tenstorrent/tt-lab
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
