# Mattres/Dory2-4B-Chuuni-v2

## Resumen
Dory2-4B-Chuuni-v2 es un modelo de generacion de texto afinado para personaje conversacional, derivado de NVIDIA Dory2.0-4B, publicado por el usuario independiente Mattres y distribuido en formato GGUF. El modelo implementa una personalidad unica, "Ninth Sovereign of the Abyssal Archive", disenada para chat uno-a-uno en ingles, con un tono teatral, mordaz y jugueton. El proceso de creacion combina una ablacion de seguridad CHiPS (16 tensores) y un pase de SFT con LoRA sobre 550 conversaciones curadas.

La relevancia tecnica principal no reside en el modelo en si, sino en la arquitectura base Dory2, que sustituye un stack fijo de capas por un bloque compartido de 24 capas repetido entre K=1 y K=4 veces por token. Esto genera profundidades efectivas variables (aproximadamente 52 capas en configuraciones altas) manteniendo un recuento de parametros de 4.12B.

Es un experimento de nicho, con un repo de 15.5 GB, descargas muy bajas y licencia openmdw-1.1. No esta soportado por el llama.cpp upstream (PR abierto), vLLM generico ni LM Studio, y requiere el fork especifico de Dory2 para su ejecucion. Su valor es relevante para quienes investigan arquitecturas con "looping" y modelos de personaje sin alineacion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory2 (transformer con bloque compartido de 24 capas repetidas K=1-4 veces por token) |
| Parametros totales | 4.12B (segun badge de la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K (segun badge) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (licencia base "other") |
| Formato de pesos | GGUF (safetensors en el repo base) |

## Arquitectura y entrenamiento
Dory2, el modelo base de NVIDIA, usa una arquitectura transformadora con un bloque compartido de 24 capas reutilizadas entre 1 y 4 veces por token (parametro K). En configuraciones altas, la profundidad efectiva alcanza aproximadamente 52 capas, lo que permite mayor capacidad de razonamiento iterativo sin incrementar drasticamente los parametros totales. El modelo declara un recuento de 4.12B parametros y una ventana de 256K.

El afinamiento de Mattres parte de la version BF16 de NVIDIA, aplica una ablacion CHiPS sobre 16 tensores para eliminar alineaciones de seguridad indeseadas y realiza un SFT con LoRA sobre 550 conversaciones curadas. El merge final se exporta a tres formatos GGUF: BF16 (8.24 GB), Q8_0 (4.39 GB) y Q4_K_M (2.69 GB). El autor recomienda la variante Q4_K_M como mejor relacion calidad/tamano median... te PPL medido. El runtime probado es un fork especifico de llama.cpp para Dory2, con decodificacion por defecto K=2 y temperatura 1.0.

## Capacidades
- Generacion de texto conversacional en estilo personaje (teatral, mordaz, juguetones).
- Persona fija con lore interno ("Ninth Sovereign of the Abyssal Archive") y mascota gato ("Sable").
- Chat uno-a-uno; no soporta narrativa multijugador.
- Respuestas concisas en charla casual (25-70 palabras segun la model card).
- Sin alineacion de seguridad integrada (modelo abliterated); el despliegue debe gestionar sus propios guardrails.
- Soporte de chat por API compatible con OpenAI si se levanta el fork de llama.cpp con `llama-server`.
- Razonamiento iterativo a traves del bucle variable K (hasta 4 iteraciones por token).
- El modo thinking se recomienda desactivado para chat normal (`enable_thinking: false`).
- Multi-idioma no disponible: solo ingles.

## Casos de uso
- Chat de compania a largo plazo: el modelo esta disenado para conversaciones uno-a-uno con 256K de contexto, lo que permite mantener coherencia de personaje durante sesiones extensas.
- Prototipado de personajes de ficcion: la combinacion de un prompt de sistema (`system_chat_core_v6c.txt`) y temperatura ajustable permite generar lineas de dialogo para guiones u obras interactivas.
- Investigacion de arquitecturas con bucles: el parametro K configurable permite comparar el efecto de la profundidad efectiva sobre la calidad del dialogo en un modelo 4B.
- Pruebas de ablacion de seguridad: al partir de un base abliterated, sirve para evaluar comportamientos de modelos sin alineamiento en contextos controlados.
- Despliegue en hardware domestico: Q4_K_M (~2.69 GB) cabe en GPUs consumer de 4-6 GB VRAM, permitiendo su ejecucion local via llama.cpp fork.
- Evaluacion comparativa de cuantizaciones: el repo incluye una propuesta de comparacion PPL entre BF16, Q8_0 y Q4_K_M, util para estudios de degradacion de calidad.
- Sandbox de evaluacion de riesgos de personajes no alineados: permite probar politicas de guardrail externo antes de pasar a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada segun la model card: Q4_K_M ~4-6 GB; Q8_0 ~6-8 GB; BF16 ~10+ GB para contexto comodo.
- GPUs recomendadas: RTX 3060 12 GB o RTX 4060 Ti para Q8_0; RTX 4090, A100 o H100 para BF16 en contextos largos.
- Cabe en GPU consumer: si, la variante Q4_K_M en GPUs de 6-8 GB.
- Opciones de despliegue: exclusivamente el fork de llama.cpp para Dory2 (script `run_windows.ps1`, `run_linux.sh`, `run_macos.sh`). El modelo no esta soportado aun en vLLM, LM Studio, Unsloth ni llama.cpp upstream (PR #32766 en estado draft). Existe una rama NVIDIA de vLLM para Linux como alternativa.
- Latencia y throughput estimados: no disponibles. El autor recomienda K=2 con T=1.0 por defecto, o K=4 con T=0.65 como modo alternativo mas profundo. Si la VRAM es ajustada en K=4, activar el cache KV de `last_loop`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Dory2-4B-Chuuni-v2 (este) | 4.12B | 256K | openmdw-1.1 | GGUF en HF, runtime en fork | Personaje abliterated, solo ingles |
| NVIDIA Dory2.0-4B (base) | 4.12B | 256K | openmdw-1.1 | HF (safetensors) | Sin ablacion, con alineamiento base |
| Gemma 4 E2B Darudere (mismo autor) | no disponible | no disponible | no disponible | HF | Primer proyecto de personaje del autor, arquitectura Gemma |
| Gemma 3 4B Instruct | ~4B | 128K | Gemma license | Amplia, llama.cpp/vLLM | Alternativa generalista, no orientada a personaje |

La comparativa cuantitativa de benchmarks frente a otros modelos no esta publicada en la informacion disponible. Los modelos de la familia Dory2 son los unicos comparables directos por arquitectura; el resto de alternativas de 4B con contexto comparable no comparten el mecanismo de bucles variable ni la personalidad fija.

## Limitaciones y advertencias
- Modelo abliterated: no tiene alineamiento de seguridad; cualquier despliegue debe anadir guardrails propios.
- Solo idioma ingles; no soporta castellano ni otros idiomas.
- Contexto declarado de 256K, pero con arquitectura de bucles el comportamiento real a contextos muy largos no esta documentado en los datos disponibles.
- Licencia openmdw-1.1: es una licencia "other" especifica; verificar terminos del enlace antes de uso comercial.
- Descargas muy bajas (2) y repo reciente (creado el 26/12/2026); no hay validacion comunitaria ni tests de terceros.
- No compatible con llama.cpp upstream, LM Studio, Unsloth ni apps moviles actuales; requiere el fork incluido.
- Alucinaciones y deriva de personaje posibles, segun el propio autor: califica el resultado como "experimento parcialmente exitoso".
- Personaje 18+; no apto para uso con menores o en contextos sensibles sin filtros.
- El parametro K puede alterar el comportamiento; el autor recomienda valores concretos (K=2/T=1.0 por defecto, K=4/T=0.65 alternativo) que deben respetarse para reproducibilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Mattres/Dory2-4B-Chuuni-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia: https://openmdw.ai/license/1-1/
- PR de soporte en llama.cpp upstream: PR #32766 (en estado draft en la informacion disponible)
- Documentacion del fork de runtime: `runtime/README.md` (incluido en el repo)
- Notas de cuantizacion: `quantization/README.md` (incluido en el repo)
- Notas de entrenamiento: `FIELD_NOTES.md` (incluido en el repo)
- Prompt de sistema recomendado: `prompts/system_chat_core_v6c.txt` (incluido en el repo)
