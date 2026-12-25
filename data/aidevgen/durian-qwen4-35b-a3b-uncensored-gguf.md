# aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Durian-Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF publicada por aidevgen el 15 de diciembre de 2026, derivada de `Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF`. El modelo base es una variante "uncensored" (abliterated) de Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4 con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del identificador. El propósito de esta release es ofrecer una versión orientada a inferencia en CPU con llama.cpp / ik_llama.cpp, con perfiles de velocidad y decodificación especulativa (drafter MTP) ajustados para hardware sin GPU.

La relevancia de esta ficha radica en que documenta un caso de cuantización "comunitaria" con licencia propia (`aidevgen-community-license-1.0`), pensada para ejecución local en CPU con requisitos de memoria reducidos frente a su modelo hermano Mango, y con un ecosistema de ejecución propio (aidevgen engine v1.2.4). El repo ocupa 29,0 GB e incluye pesos GGUF, una cabeza drafter MTP de 1,58 GB (`mtphead-Qwen4-35B-A3B_Q4_K.gguf`) y una licencia personalizada.

El dato de descargas (9.123) y la actividad reciente (actualizado el 24 de diciembre de 2026) indican adopción activa, aunque la información pública disponible es limitada: la model card está centrada en instrucciones de ejecución y no documenta detalles de entrenamiento, benchmarks ni idiomas más allá del inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), variante del modelo base Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del identificador; recuento no verificado) |
| Parametros activos | ~3B por token (según nomenclatura del identificador; no verificado) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 8192`) |
| Tipos de cuantizacion | GGUF, con cuantización Q4_K identificada en el archivo drafter (`mtphead-Qwen4-35B-A3B_Q4_K.gguf`); conjunto completo de niveles no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | aidevgen-community-license-1.0 (etiquetada como `other`) |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF de un modelo base MoE de la familia Qwen4 con 35B de parámetros totales y ~3B activos. El modelo base (`Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF`) incorpora un proceso de "abliteration" para eliminar la alineación de seguridad original, lo que da lugar a una variante "uncensored". No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF, DPO o cualquier otra etapa de ajuste posteriores al modelo base.

La contribución técnica específica de esta release de aidevgen se centra en la ejecución optimizada en CPU: incluye una cabeza drafter MTP (`mtphead-Qwen4-35B-A3B_Q4_K.gguf`) para decodificación especulativa (`--spec-type draft-mtp`), un perfil de velocidad denominado `exact_fast` (introducido en aidevgen engine v1.2.4) y un conjunto de variables de entorno (`AIDEV_RANGEKERN`, `AIDEV_FUSED_GDN`, `AIDEV_SPEC_GATE`, `AIDEV_EXPERT_CHUNK`, etc.) dirigidas a optimizaciones de kernel y gestión de expertos. Según la model card, el drafter head aporta una mejora medida de +9,4 % en velocidad de decodificación, y la v1.2.4 acelera el uso "processor-only" respecto a versiones anteriores. No se describen innovaciones de arquitectura del modelo en sí más allá del uso de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tags `conversational`).
- Ejecución local en CPU con llama.cpp, ik_llama.cpp y la engine propia aidevgen.
- Decodificación especulativa mediante cabeza drafter MTP con verificación de tokens (`--spec-draft-n-max 3`).
- Modo "uncensored"/abliterated: salida sin alineación de seguridad original, orientada a casos donde se requiere contenido sin filtros.
- Modo lazy y gestión de memoria que permite ejecutar el modelo aunque no quepa completo en RAM (`--lazy-mode on`).
- Soporte de plantillas Jinja (`--jinja`) para formateo de prompts conversacionales.
- Soporte de API compatible con OpenAI expuesta por `llama-server` (`--port 8080`, `--cors-origins localhost`).
- Tool calling, function calling, capacidades de agentes, visión, audio y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso

- **Ejecución local en equipos sin GPU dedicada**: el modelo está optimizado para inferencia en CPU con llama.cpp/ik_llama.cpp y perfiles de velocidad medidos (drafter +9,4 % de decodificación). Es adecuado para desarrolladores que quieren un MoE de 35B en un portátil o estación de trabajo sin recursos de GPU, aceptando la menor velocidad.
- **Chat conversacional privado sin filtros**: el modelo base está "abliterated" y el tag `uncensored` indica salida sin alineación de seguridad. Apropiado para investigación en seguridad de modelos, red-teaming y casos donde el modelo de referencia censura contenido legítimo.
- **Prototipado con API compatible OpenAI**: `llama-server` con `--jinja` puede integrarse con clientes que consuman la API de OpenAI en local (`localhost:8080`), permitiendo cambiar el backend sin reescribir el código cliente.
- **Despliegue en entornos con memoria limitada**: la engine aidevgen permite ejecutar aunque no quepa completo en RAM (`--lazy-mode on`), lo que abre uso en contenedores o nodos de memoria reducida frente a ejecuciones convencionales del modelo completo.
- **Evaluación comparativa frente a su hermano Mango**: la model card indica que Durian usa "notablemente menos RAM" que el finalista estándar, por lo que sirve como alternativa cuando el objetivo es minimizar el pico de memoria en tareas de generación largas.
- **Integración en pipelines de CI/CD para inferencia local**: al no requerir GPU, se puede ejecutar en runners de CI con CPU (por ejemplo, para generación de prompts de prueba o evaluaciones prompt-based) siempre que se acepte la latencia de un MoE de ~3B activos en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible como cifra explícita. El repo ocupa 29,0 GB en total (incluye pesos GGUF y el drafter de 1,58 GB). La model card indica que Durian usa "notablemente menos RAM" que el finalista estándar (Mango), sin cifras concretas.
- **GPU recomendadas**: no disponibles en la información proporcionada. La model card menciona "NVIDIA cards" en el contexto de mejoras de la engine desde la v1.2.3, pero no recomienda modelos concretos (A100, H100, RTX 4090, etc.).
- **CPU**: es el objetivo principal. El ejemplo de arranque usa `-dev none -ngl 0 -ot "per_layer_token_embd.weight=CPU" -t 8 -tb 12`, es decir, 8 hilos de CPU y 12 para la parte de batch.
- **Cabe en GPU consumer**: no disponible en la información proporcionada; no se confirma ni descarta.
- **Opciones de despliegue**: `llama-server` de aidevgen engine v1.2.4 (Windows y Linux), llama.cpp, ik_llama.cpp (mencionado en tags). No se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: la model card reporta que el drafter MTP supone "+9,4 % decode speed" y que la v1.2.4 ofrece un "speed-up for processor-only use"; no se publican tokens/s ni latencias medidas en hardware concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Durian-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / ~3B activos (no verificado) | No disponible (ejemplo con 8192) | aidevgen-community-license-1.0 | GGUF | Variante uncensored orientada a CPU, con drafter MTP |
| Mango-Qwen4-35B-A3B-GGUF (aidevgen) | 35B totales / ~3B activos (mismo modelo base) | No disponible | No disponible | GGUF | Finalista estándar de aidevgen; Durian usa menos RAM, según la model card |
| Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF (base) | 35B totales / ~3B activos | No disponible | No disponible | GGUF | Modelo base del que deriva esta cuantización |

No se dispone en la información proporcionada de otros modelos comparables fuera de la propia familia Qwen4-35B-A3B.

## Limitaciones y advertencias

- **Alineación de seguridad eliminada**: el modelo base es "abliterated" y "uncensored"; la salida puede contener contenido que las versiones alineadas rechazarían. Puede afectar a cumplimiento normativo y políticas de uso aceptable en producción.
- **Sesgos**: no documentados en la información disponible; al tratarse de una variante sin alineación, el riesgo de sesgos es potencialmente mayor.
- **Alucinación**: no se han publicado evaluaciones de fidelidad o alucinación; el riesgo es el típico de un MoE de 35B sin benchmarks documentados.
- **Idiomas**: soporta inglés (`language: en`); no se confirman capacidades multilingües. En particular, no está validado para castellano.
- **Licencia**: `aidevgen-community-license-1.0` (etiquetada como `other`). No se especifican restricciones comerciales en la información disponible; consultar el archivo `LICENSE` del repo antes de usar en producción.
- **Contexto**: no se publica la ventana nativa; el ejemplo de arranque usa 8192 tokens. No asumir contextos superiores.
- **Ejecución**: requiere aidevgen engine v1.2.4 para `--dld-profile exact_fast` y el drafter renombrado `mtphead-Qwen4-35B-A3B_Q4_K.gguf`; versiones anteriores (v1.2.1/v1.2.3) pueden fallar o descargar el archivo equivocado.
- **Bug conocido**: la model card reporta un crash corregido el 2026-12-21 por colisión del nombre `mtp-Qwen4-35B-A3B-Q4_K.gguf` con la autodetección de llama.cpp; si se usa una versión antigua, borrar el archivo cacheado o actualizar.
- **No verificado**: el recuento de parámetros del identificador (35B/3B) no está verificado, y no se publica el detalle de cuantizaciones incluidas ni el rendimiento por nivel de cuantización.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/aidevgen/Durian-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Abiray/Qwen4-35B-A3B-GSQ-RCO-Uncensored-abliterated-GGUF
- Modelo hermano (Mango): https://huggingface.co/aidevgen/Mango-Qwen4-35B-A3B-GGUF
- Motor aidevgen (engine v1.2.4): https://github.com/aiddevgen-dev/aidevgen-engine/releases/latest
- Sitio de aidevgen: https://aidevgen.org
