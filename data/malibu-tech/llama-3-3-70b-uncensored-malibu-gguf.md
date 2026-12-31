# malibu-tech/Llama-3.3-70B-Uncensored-Malibu-GGUF

## Resumen

Llama-3.3-70B-Uncensored-Malibu-GGUF es una build cuantizada en GGUF del modelo unsloth/Llama-3.3-70B-Instruct, distribuida por malibu-tech. Se trata de una variante "abliterated" (sin rechazos) obtenida mediante abliteración ortogonal con restricción KL (herramienta heretic) y posterior cuantización con imatrix. El objetivo declarado por el autor es eliminar los rechazos del modelo base sin degradar demasiado la calidad, manteniendo intactas las capacidades de tool calling y el formato de salida estructurado.

El modelo conserva la arquitectura y el tamaño del Llama 3.3 70B original (70.553.706.560 parámetros), con una ventana de contexto máxima verificada de 32.768 tokens en la build Q4_K_M. Es relevante porque ofrece un modelo de 70B "sin censura" listo para servir con llama.cpp y compatible con la API de OpenAI, orientado a casos donde los rechazos del modelo base resultan limitantes (agentes de programación, roleplay, generación creativa).

La build se publicó el 28 de diciembre de 2026 y se actualizó el 31 de diciembre de 2026; a fecha de esta ficha registra 27 descargas y 1 like en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.3 70B Instruct) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (max ctx verificado en file Q4_K_M) |
| Tipos de cuantizacion | GGUF Q4_K_M (única build publicada en el repo); cuantización con imatrix |
| Idiomas soportados | no disponible (la model card no los detalla; el modelo base Llama 3.3 es multilingüe) |
| Licencia | llama3.3 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.3 70B Instruct de Meta, sobre el que unsloth publica una versión de referencia. Sobre ese modelo base, malibu-tech aplica una **abliteración ortogonal con restricción KL** usando la herramienta `heretic`: se ejecutan 60 trials de Optuna y se selecciona una configuración con divergencia KL de 0,022 respecto al modelo original. El objetivo de la restricción KL es minimizar la pérdida de capacidades al intervenir sobre las direcciones de representación responsables de los rechazos.

Tras la abliteración, los pesos se cuantizan a GGUF en formato `Q4_K_M` con calibración `imatrix`. El autor verifica la build en una NVIDIA A100-SXM4-80GB con `llama.cpp` build 13741 (1.2.0-dev). No se indica en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base, más allá de que deriva de Llama 3.3 70B Instruct.

## Capacidades

- Generación de texto conversacional en un modelo de 70B parámetros con 32K de contexto.
- Tool calling en formato OpenAI, incluido streaming de deltas multi-tool con uso de tokens (verificado por el autor).
- Salida estructurada mediante `response_format: {type: 'json_object'}` (verificado).
- Comportamiento "sin rechazos": el autor reporta 0,0 % de refusal en 20 prompts de `mlabonne/harmful_behaviors` y 10/10 respuestas en `mlabonne/harmless_alpaca`.
- Capacidad de agente y razonamiento multi-paso derivada del Llama 3.3 70B Instruct base.
- Integración con front ends OpenAI-compatible (SillyTavern, OpenCode, Claude Code, Cline).
- No se reportan capacidades de visión ni audio (el modelo base es texto).
- El autor indica que la build pasa un "loop/degeneration gate" (generación greedy + prosa muestreada con comprobaciones de repetición de 8-gramas).

## Casos de uso

- **Agentes de programación locales**: el modelo se puede servir con `llama-server` usando `--jinja` y tool calling OpenAI-compatible, encajándolo en flujos de agentes tipo Cline o Claude Code sin depender de APIs de pago; la build valida streaming de tool calls y JSON forzado.
- **Asistentes de chat sin censura en front ends OpenAI-compatible**: integrable en SillyTavern o clientes propios mediante `https://api.malibu.tech/v1` o un servidor local; la licencia Llama 3.3 permite uso comercial con condiciones.
- **Generación creativa y roleplay**: la ablación reduce los rechazos en prompts sensibles mientras mantiene 32K de contexto para sesiones largas multi-turno.
- **Generación de texto estructurado (JSON)**: gracias a `response_format: json_object` verificado, sirve para extracción de datos y pipelines con salida validable.
- **Investigación sobre abliteración**: la build publica SHA-256, métricas de KL, VRAM pico, throughput y refusal rate, lo que la hace útil para reproducir o comparar metodologías de alineación.
- **Servicio de inferencia on-premise a escala media**: con 52 GB de VRAM pico en Q4_K_M y una A100-80GB se obtiene un servidor dedicado OpenAI-compatible que cubre casos donde no se quiere usar un tercero.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (A100-SXM4-80GB, `llama.cpp` b13741):

| Metrica | Valor |
|---|---|
| Refusal % (harmful_behaviors, 20 prompts) | 0,0 % |
| Tool calling (single + streaming + JSON) | PASS |
| Loop / degeneration | PASS |
| Peak VRAM (Q4_K_M) | 51.933 MB |
| 1K decode | 23,64 tok/s |
| 1K prefill | 746,52 tok/s |
| TTFT | 897,2 ms |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son métricas operativas y de seguridad, no evaluaciones de capacidad.

## Requisitos de hardware

- **VRAM estimada**: 51.933 MB pico en la build Q4_K_M (≈ 52 GB) con contexto 32K.
- **GPU recomendadas**: A100-SXM4-80GB (verificada por el autor); una A100 80GB deja margen holgado. En una RTX 4090 24GB el modelo no cabe completo en Q4_K_M y requeriría offload a CPU o subdividir por capas con `-ngl`.
- **Consumer GPU**: no encaja en GPUs de consumo actuales (24GB máximos) sin offload significativo a RAM; con 128GB de RAM de sistema es posible ejecutar con `llama.cpp` aunque el rendimiento caerá por debajo de los 23,64 tok/s reportados.
- **Despliegues**: `llama.cpp` (`llama-server`), cualquier front end OpenAI-compatible (SillyTavern, OpenCode, Cline). No se menciona soporte vLLM/TGI para esta build GGUF.
- **Latencia/throughput estimados**: 23,64 tok/s decode a 1K y 746,52 tok/s prefill a 1K sobre A100-SXM4-80GB; TTFT 897,2 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal / Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Uncensored-Malibu-GGUF (este) | 70B | 32.768 (Q4_K_M) | 0,0 % refusal reportado, tool calling verificado | llama3.3 | Hugging Face, GGUF |
| unsloth/Llama-3.3-70B-Instruct (base) | 70B | 32.768 | Modelo Instruct con recusas estándar del alignment | llama3.3 | Hugging Face |
| Otras builds abliterated de Llama 3.3 70B de la comunidad | 70B | 32.768 | Refusal variable, sin métricas verificadas por el autor | llama3.3 | Hugging Face |
| Llama 3.3 70B Instruct cuantizado estándar (GGUF Q4_K_M) | 70B | 32.768 | Comportamiento del alignment original | llama3.3 | Hugging Face |

No hay benchmarks públicos de calidad (MMLU/HELM) para comparar directamente la pérdida de rendimiento frente al base; el autor solo documenta la divergencia KL (0,022) y la tasa de rechazo.

## Limitaciones y advertencias

- La abliteración es un proceso heurístico: aunque preserva tool calling y reduce rechazaos, puede degradar matices del alignment original y aumentar la tendencia a producir contenido sensible no deseado.
- El autor solo verifica 30 prompts (20 harmful + 10 harmless); no hay validación a gran escala de robustez frente a jailbreaks o de calidad general.
- La ventana de contexto verificada en la build publicada es de 32.768 tokens; no se confirma soporte extendido en la model card.
- La licencia Llama 3.3 impone restricciones: uso comercial permitido bajo condiciones (política de uso aceptable, atribución, límites de usuarios para productos derivados según la licencia); revisar el texto completo antes de producción.
- "Uncensored" no es sinónimo de "fiable": persiste el riesgo de alucinación típico de modelos de 70B y la falta de guardarraíles puede exponer contenido inapropiado en productos de cara al usuario.
- El repo solo ofrece una cuantización (Q4_K_M); no hay versiones Q8/F16 ni cuantizaciones menores para GPUs de consumo.
- Los 27 descargas y 1 like indican una build reciente con poca validación comunitaria todavía; verificar los SHA-256 publicados en cada descarga.
- La model card se apoya en la API de Malibu y en modelos propietarios de terceros (glm-5.3-flash-uncensored, deepseek-v4.1-flash-1214-uncensored, etc.) que no son objeto de esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malibu-tech/Llama-3.3-70B-Uncensored-Malibu-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Catálogo Malibu: https://malibu.tech/uncensored/
- Modelos Malibu: https://malibu.tech/models/
- Verificación y auditoría: https://malibu.tech/verify/
- Documentación de integraciones: https://malibu.tech/docs/integrations
- Guía de setup: https://malibu.tech/SETUP.md
- Leaderboard de auditoría GPU (UncensoredIndex): https://uncensoredindex.ai
