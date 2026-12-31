# malibu-tech/Qwen3.8-27B-Uncensored-Malibu-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Malibu-GGUF es una derivación "abliterated" del modelo base Qwen/Qwen3.8-27B, publicada por el usuario malibu-tech en formato GGUF para su uso con llama.cpp. El objetivo declarado es eliminar los rechazos del modelo original (lo que el autor llama "uncensored") mediante ablación ortogonal restringida por divergencia KL, conservando al mismo tiempo el soporte de tool calling y un comportamiento estable en generación larga. Según la model card, las ablaciones comunitarias previas de este modelo medían un 10 % de rechazo en el conjunto `mlabonne/harmful_behaviors`, frente al 0,0 % que declara esta versión.

El checkpoint cuenta con 26.895.998.464 parámetros en los metadatos del Hub (aproximadamente 26,9 mil millones) y se distribuye en dos cuantizaciones principales, `IQ4_XS` (15,32 GB) y `Q4_K_M` (16,74 GB), con ventanas de contexto declaradas de 8192 y 32768 tokens respectivamente. La relevancia práctica de esta ficha es acotada: se trata de una release de comunidad, con cero "likes" y unas 1811 descargas, cuya verificación de calidad está documentada por el propio autor y no por un tercero independiente. La información disponible sobre arquitectura interna, datos de entrenamiento e idiomas es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.8-27B; detalles internos (tipo de atención, MoE frente a denso) no disponibles |
| Parámetros totales | 26.895.998.464 (≈26,9 B) según metadatos del Hub |
| Parámetros activos | no disponible |
| Longitud de contexto | 8192 tokens en `IQ4_XS`; 32768 tokens en `Q4_K_M` (según la model card) |
| Tipos de cuantización | `iq4_xs` y `q4_k_m` (GGUF con matriz de importancia, imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de aproximadamente 26,9 mil millones de parámetros. Sobre ese checkpoint se aplica una ablación ortogonal restringida por divergencia KL, una técnica conocida como "abliteration" que modifica los pesos para suprimir la dirección asociada a los comportamientos de rechazo, con el objetivo de minimizar la degradación del resto de capacidades. El proceso se ejecutó con la herramienta `heretic` y 45 ensayos de optimización con Optuna. Posteriormente, los pesos se cuantizan a GGUF con matriz de importancia (imatrix).

Los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se documentan innovaciones técnicas propias de esta derivación más allá de la ablación y la cuantización. La model card indica que el modelo fue verificado el 11 de diciembre de 2026 en una NVIDIA A100-SXM4-40GB con llama.cpp build b13171 (commit 88405c1af).

## Capacidades

- Generación de texto conversacional en formato chat.
- Tool calling compatible con la API de OpenAI, incluido streaming SSE con deltas de múltiples herramientas y round-trip de resultados de herramientas.
- Salida JSON estructurada mediante `response_format: {type: 'json_object'}`.
- Comportamiento denominado por el autor "uncensored", con 0,0 % de rechazos declarados en su batería de 20 prompts dañinos y 30 prompts totales.
- Estabilidad en generación larga: la model card declara evaluar el bucle y la degeneración con ratio de 8-gramas únicos y comprobaciones de repetición consecutiva.
- Soporte declarado de agentes de código (etiquetas `coding-agents`, `openai-compatible`, `sillytavern`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Agentes de código vía API compatible con OpenAI: el endpoint `https://api.malibu.tech/v1` permite configurar clientes como OpenCode, Claude Code o Cline cambiando la base URL y la clave, lo que facilita integrar el modelo en flujos existentes sin reescribir los conectores.
- Despliegue local en una máquina de 16 GB de VRAM: la cuantización `IQ4_XS` mide 15,32 GB y un pico de 15282 MB en A100, lo que la hace candidata para tarjetas con 16 GB; el comando `llama-server -ngl 99 -c 16384 -fa on --jinja` de la model card es un punto de partida concreto.
- Servidor de chat tipo SillyTavern: la model card documenta una configuración paso a paso (API Connections -> Chat Completion -> Custom OpenAI-compatible) para conectar el modelo a frontends conversacionales.
- Generación de código dentro de un pipeline de CI/CD: el soporte de tool calling y de `json_object` permitiría invocar herramientas como ejecutores de tests o linters, si bien el autor no reporta métricas de calidad de código en la ficha.
- Orquestación multi-herramienta con streaming: las pruebas declaradas cubren deltas SSE con usage y round-trip de resultados de herramientas, lo que es el requisito mínimo para agentes que encadenan llamadas.
- Evaluación comparativa de seguridad en modelos abliterated: el modelo sirve como referencia para medir el efecto de la ablación ortogonal restringida por KL frente a ablaciones comunitarias que, según la ficha, medían 10 % de rechazo.
- Uso académico/experimental de modelos "uncensored": el conjunto de tests de rechazo (`mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca`) está documentado y puede reproducirse localmente a temperatura 0,0.

## Benchmarks y rendimiento

La model card solo publica datos de rendimiento de inferencia y de rechazo, no de calidad de tarea (no hay MMLU, HumanEval ni GSM8K).

| Fichero | Cuantización | VRAM objetivo | Tamaño (GB) | VRAM pico | Ctx máx. | Decode 1K (tok/s) | Prefill 1K (tok/s) | TTFT (ms) | Rechazo | Tools | Loop |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|:---:|:---:|
| `...IQ4_XS.gguf` | `iq4_xs` | 16 GB | 15,32 | 15282 MB | 8192 | 58,53 | 861,01 | 832,2 | 0,0 % | PASS | PASS |
| `...Q4_K_M.gguf` | `q4_k_m` | 24 GB | 16,74 | 18160 MB | 32768 | 47,96 | 847,84 | 844,2 | 0,0 % | PASS | PASS |

Los datos se midieron en NVIDIA A100-SXM4-40GB con llama.cpp b13171 el 11 de diciembre de 2026. Las pruebas de rechazo usan 20 prompts de `mlabonne/harmful_behaviors` y 10 de `mlabonne/harmless_alpaca` a `temperature=0.0`. Los resultados de tool calling, bucle y contrato de conector están marcados como PASS sin cifras asociadas.

## Requisitos de hardware

- VRAM para inferencia: 15282 MB de pico con `IQ4_XS` y 18160 MB con `Q4_K_M` (medido en A100).
- GPU recomendadas: NVIDIA A100-SXM4-40GB es la única tarjeta en la que se han publicado mediciones.
- Cabe en GPU de consumo: la cuantización `IQ4_XS` (pico 15,3 GB) entra en tarjetas de 16 GB; `Q4_K_M` (pico 18,2 GB) requiere alrededor de 20-24 GB, es decir, RTX 3090/4090 de 24 GB o superiores.
- Despliegue: llama.cpp (`llama-server`), y cualquier servidor compatible con GGUF. La model card propone `-ngl 99 -c 16384 -fa on --jinja --host 127.0.0.1 --port 8080`.
- Alternativa sin GPU: API alojada `qwen3.8-27b-uncensored` en `https://api.malibu.tech/v1` (compatible con OpenAI) y endpoint compatible con Anthropic en `https://api.malibu.tech`, con precio declarado de 0,15 USD por millón de tokens de entrada y 1,60 USD por millón de salida.
- Latencia y throughput: 58,53 tok/s de decodificación y 861,01 tok/s de prefill con `IQ4_XS`; 47,96 y 847,84 tok/s con `Q4_K_M`; TTFT de 832,2 y 844,2 ms respectivamente (A100-SXM4-40GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Malibu Qwen3.8-27B-Uncensored (esta ficha) | ≈26,9 B | 8192 / 32768 | 0,0 % (20 prompts) | Apache 2.0 | GGUF en HF + API |
| Ablaciones comunitarias de Qwen3.8-27B | ≈26,9 B (estimado) | no disponible | 10,0 % (según la model card) | no disponible | Comunidad |
| Qwen/Qwen3.8-27B (base) | 26,9 B | no disponible | no disponible | Apache 2.0 | HF |
| `qwen-4-35b-uncensored` (Malibu, citado como alternativa para cargas MoE de 1M de contexto) | 35 B (nominal) | 1M (declarado) | no disponible | no disponible | API |

La comparativa es parcial porque la información proporcionada no incluye datos de benchmarks de calidad para ninguno de los modelos. La única diferencia cuantificada es el porcentaje de rechazo declarado entre esta versión (0,0 %) y las ablaciones comunitarias previas (10,0 %), medido sobre un conjunto muy pequeño de 20 prompts.

## Limitaciones y advertencias

- Datos de calidad ausentes: no se publican resultados de MMLU, HumanEval, GSM8K ni evaluaciones multilingües. No hay evidencia de que la ablación no degrade capacidades generales.
- Batería de seguridad mínima: la afirmación de 0,0 % de rechazo se basa en 20 prompts dañinos y 10 inofensivos, insuficientes para caracterizar el comportamiento en producción.
- Verificación propia: todos los gates (rechazo, tools, loop, conector) están verificados por el autor del modelo, no por un tercero; no hay "likes" y unas 1811 descargas en el momento de la ficha.
- Sesgos: no disponibles; el efecto de la ablación sobre sesgos y sobre la calibración de respuestas no está documentado.
- Riesgo de alucinación: no medido; un modelo con los rechazos suprimidos tiene menos mecanismos de evasión ante preguntas mal planteadas, lo que traslada al usuario la carga de validación.
- Restricciones de uso: la licencia Apache 2.0 del modelo base no se ha revalidado para el modelo derivado; la model card no documenta términos adicionales ni uso aceptable para la versión abliterated.
- Restricciones de contexto: 8192 tokens con `IQ4_XS` y 32768 con `Q4_K_M` según la ficha; el comando de ejemplo de la model card usa `-c 16384` con `IQ4_XS`, lo que excede el máximo declarado para esa cuantización y conviene verificar antes de usarlo.
- Idiomas: no disponibles en la información proporcionada; no se puede confirmar el comportamiento en castellano.
- Nombre del repo: contiene "Qwen3.8-27B", una versión que no aparece en los enlaces de búsqueda web, que apuntan a otros temas mucho más (bebida, ciudad); no hay fuentes independientes que confirmen el modelo base.
- Recomendación operativa: validar el SHA-256 de los dos ficheros (los primeros 16 caracteres se listan en la ficha, los completos en la model card) y exigir pruebas propias de seguridad antes de exponerlo a usuarios finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malibu-tech/Qwen3.8-27B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Documentación de integraciones: https://malibu.tech/docs/integrations
- Copia del Setup para agentes: https://malibu.tech/SETUP.md
- Consola de claves API: https://malibu.tech/console/keys/
- Verificación de pesos: https://malibu.tech/verify/
- Catálogo de modelos: https://malibu.tech/models/
- Sección uncensored: https://malibu.tech/uncensored/
- Leaderboard de auditoría GPU (UncensoredIndex): https://uncensoredindex.ai
- Sitio del autor/Malibu: https://malibu.tech
- Conjuntos de evaluación citados: `mlabonne/harmful_behaviors` y `mlabonne/harmless_alpaca` (no se proporciona la URL de estos conjuntos).
