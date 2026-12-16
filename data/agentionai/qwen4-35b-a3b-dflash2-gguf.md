# agentionai/Qwen4-35B-A3B-DFlash2-GGUF

## Resumen

`agentionai/Qwen4-35B-A3B-DFlash2-GGUF` es una conversión a GGUF del drafter DFlash2 de RadixArk para el modelo Qwen4-35B-A3B, junto con una variante "Agent" afinada por AgentionAI para trabajo de agente de código. No es un modelo de chat autónomo: es un modelo auxiliar de decodificación especulativa que propone varios tokens por adelantado para que el modelo objetivo (Qwen4-35B-A3B) los verifique en una sola pasada, acelerando así la inferencia sin alterar la salida.

El repositorio contiene dos ficheros: el drafter original de RadixArk en cuantización Q8_0 (431 MB) y una versión Agent en Q4_K_M (337 MB) afinada por AgentionAI sobre llamadas a herramientas, ediciones, código y turnos de agente. La arquitectura y los nombres de tensores son idénticos al original; el afinado solo modifica los pesos. La licencia es Apache-2.0, heredada del drafter de RadixArk.

Su relevancia práctica radica en que permite acelerar la decodificación de Qwen4-35B-A3B en runtimes compatibles con DFlash2 (llama.cpp b10658 o superior) con un coste de memoria adicional de apenas unos cientos de megabytes, manteniendo la salida idéntica a la decodificación sin drafter según las pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DFlash2) sobre Qwen4-35B-A3B; arquitectura concreta no disponible |
| Parametros totales | 395.158.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q8_0 (drafter original), Q4_K_M (versión Agent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificación especulativa DFlash2: un modelo pequeño que predice varios tokens futuros que el modelo objetivo Qwen4-35B-A3B valida en una única pasada de verificación. Los pesos del drafter original provienen de RadixArk/Qwen4-35B-A3B-Dflash2 (revisión `162f0a55`), convertidos a GGUF con `convert_hf_to_gguf.py` de llama.cpp sin modificar los pesos más allá de la conversión. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La variante Agent fue afinada por AgentionAI sobre el drafter de RadixArk para trabajo de agente de código (llamadas a herramientas, ediciones, código y turnos de agente). Según el autor, adivina más tokens del objetivo en llamadas a herramientas y respuestas cortas de agente, y es aproximadamente igual de rápida que el original en texto general y razonamiento largo. Mantiene la misma arquitectura y nombres de tensores, pero el autor indica que aún no la ha medido en llama.cpp y que la ganancia allí podría ser menor.

## Capacidades

- Decodificación especulativa: propone varios tokens por adelantado para que el modelo objetivo los verifique en una pasada.
- No es un modelo de chat autónomo; requiere emparejarse con un GGUF de Qwen4-35B-A3B.
- Variante Agent orientada a llamadas a herramientas, ediciones de código y turnos de agente.
- Compatible con runtimes que soportan drafters DFlash2 (llama.cpp b10658 o posterior).
- La decodificación con drafter produce, según el autor, salida idéntica a la decodificación sin drafter en sus ficheros AP y Gyro de Qwen4.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Aceleración de inferencia de Qwen4-35B-A3B en local: emparejar el drafter Q8_0 con un GGUF del modelo objetivo en llama-server con `--spec-type draft-dflash2` para reducir la latencia de decodificación manteniendo la salida idéntica.
- Agente de código en producción: usar la variante Agent Q4_K_M junto a Qwen4-35B-A3B en pipelines de edición de código y llamadas a herramientas, donde el drafter acierta más tokens en turnos cortos de agente.
- Asistentes de programación interactivos: reducir el tiempo por token en sesiones multi-turno con contexto de hasta 32k tokens (según el ejemplo de configuración del autor).
- Despliegue en estaciones de trabajo con GPU consumer: el drafter añade solo 337-431 MB de memoria, por lo que cabe junto al modelo objetivo en GPUs con VRAM limitada.
- Evaluación de decodificación especulativa: comparar el drafter original frente a la variante Agent en tareas de agente para medir la tasa de aceptación de tokens.
- Servidores de inferencia con `llama-server`: integración directa mediante los flags `-md`, `--spec-type draft-dflash2`, `--jinja`, `-ngl 999`, `-fa on` y `-c 32768` documentados por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta cualitativamente que la variante Agent acierta más tokens en llamadas a herramientas y respuestas cortas de agente, y que es aproximadamente igual de rápida que el original en texto general y razonamiento largo; no se han medido métricas en llama.cpp.

## Requisitos de hardware

- VRAM del drafter: 431 MB (Q8_0) o 337 MB (Agent Q4_K_M), adicionales a la VRAM del modelo objetivo Qwen4-35B-A3B.
- GPU recomendadas: no disponibles de forma específica; el ejemplo del autor usa `-ngl 999` (todas las capas en GPU) y `-fa on` (flash attention).
- Cabe en GPU consumer: sí, el drafter por sí solo ocupa menos de 0,5 GB; el requisito real lo marca el modelo objetivo.
- Opciones de despliegue: llama.cpp / llama-server con soporte DFlash2 (b10658 o posterior). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| agentionai/Qwen4-35B-A3B-DFlash2-GGUF (Q8_0) | 395.158.784 | no disponible | no disponible | Apache-2.0 | GGUF en Hugging Face |
| agentionai/Qwen4-35B-A3B-DFlash2-GGUF (Agent Q4_K_M) | 395.158.784 | no disponible | no disponible (mejor tasa de aceptación en agente según el autor) | Apache-2.0 | GGUF en Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Apache-2.0 | Pesos originales en Hugging Face |

No se dispone de datos de benchmarks ni de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat: no debe usarse de forma autónoma, solo como drafter emparejado a Qwen4-35B-A3B.
- Requiere un runtime con soporte DFlash2 (llama.cpp b10658 o posterior); en versiones anteriores no funcionará.
- La variante Agent no se ha medido en llama.cpp; la ganancia real allí podría ser menor que la reportada en las pruebas del autor.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica de forma directa, ya que el modelo objetivo verifica los tokens propuestos; el autor afirma que la salida es idéntica a la decodificación sin drafter.
- Idiomas soportados: no disponibles.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio ocupa 0,8 GB y tiene 365 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 2026-12-12).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/agentionai/Qwen4-35B-A3B-DFlash2-GGUF
- Modelo base (drafter original): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Revisión concreta del drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ficheros AP de Qwen4-35B-A3B de AgentionAI: https://huggingface.co/agentionai/Qwen4-35B-A3B-AP-GGUF
