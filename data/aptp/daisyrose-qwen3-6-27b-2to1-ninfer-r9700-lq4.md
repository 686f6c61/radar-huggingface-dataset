# aptp/DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4

## Resumen

DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4 es una cuantización en formato LQ4 del modelo fusionado DaisyRose-Qwen3.6-27B-2to1, publicada por el usuario aptp. El modelo base es un merge que combina dos tercios de DaisyRose-27B (RadixArk) con un tercio de Qwen3.6-27B (Qwen), lo que da como resultado un transformer denso de 27 mil millones de parámetros orientado a generación de texto y razonamiento.

La particularidad de esta release no es el modelo en sí, sino el artefacto de despliegue: un fichero de 16,75 GB en formato propietario `.ninfer`, generado con la receta de conversión LQ4 del motor ninfer-amd-r9700, un port para AMD ROCm del motor NInfer. El objetivo declarado es servir muchas sesiones de agente simultáneas en una única GPU AMD Radeon AI PRO R9700 (32 GB, gfx1201), con decodificación especulativa y caché KV cuantizada.

Es relevante para quien trabaje con hardware AMD de consumo o workstation y quiera evaluar alternativas a llama.cpp/vLLM en ese ecosistema. El artefacto solo carga en ese motor concreto sobre gfx1201; no es GGUF ni safetensors, y la licencia es Apache-2.0, igual que todos los componentes de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo fusionado; arquitectura base de la familia Qwen3.6, no detallada en la información disponible) |
| Parametros totales | 27B (según el nombre del modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 114.688 tokens configurados en el ejemplo de servicio (`--max-context 114688`) |
| Tipos de cuantizacion | LQ4 (formato propietario del motor ninfer-amd-r9700); existe una versión GGUF del modelo base en aptp/DaisyRose-Qwen3.6-27B-2to1-GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (no es GGUF ni safetensors); 16.752.796.160 bytes |

## Arquitectura y entrenamiento

El modelo base es un merge de pesos: dos tercios de RadixArk/DaisyRose-27B y un tercio de Qwen/Qwen3.6-27B. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; el autor remite a la model card del modelo en BF16 para los detalles del merge y los benchmarks.

La innovación técnica de esta release está en el plano del despliegue. El motor ninfer-amd-r9700 implementa decodificación especulativa con dos modos: MTP (multi-token prediction, 4 drafts) y DFlash2, un drafter entrenado específicamente sobre sesiones de agente de este mismo modelo y distribuido en un repositorio aparte. Además, el artefacto soporta caché KV cuantizada (`tq-k4-v3`), un tier de caché KV en RAM del sistema (`--kv-ram-capacity`) y plantillas de sistema fijadas en RAM (`--kv-ram-system-prompts`), pensadas para mantener muchos agentes concurrentes con contextos largos sin agotar los 32 GB de VRAM.

## Capacidades

- Generación de texto y razonamiento, heredados del merge de DaisyRose-27B y Qwen3.6-27B.
- Modo de razonamiento con presupuesto de tokens configurable (`--default-thinking-token-budget 6144` en el ejemplo); el autor recomienda esfuerzo de razonamiento bajo para cargas de agente.
- Soporte de decodificación especulativa en dos variantes: MTP con 4 drafts y DFlash2 con drafter dedicado.
- Servicio concurrente multi-agente: hasta 12 sesiones simultáneas con 112k tokens de contexto cada una en una sola GPU.
- Caché KV cuantizada y offload parcial a RAM del sistema para sostener contextos largos.
- Capacidades multilingües: no disponible.
- Tool calling, function calling y otras capacidades específicas del modelo base: no disponibles en la información proporcionada.

## Casos de uso

- Enjambre de agentes de código sobre una sola GPU: el ejemplo de servicio arranca 12 agentes con 114.688 tokens de contexto cada uno, lo que permite mantener varias sesiones de un asistente de programación (por ejemplo, opencode, mencionado en la card) sin necesidad de un clúster multi-GPU.
- Evaluación de motores alternativos en AMD: sirve para medir el rendimiento real de ninfer-amd-r9700 frente a llama.cpp o vLLM sobre una Radeon AI PRO R9700 antes de comprometerse con ese stack.
- Automatización de tareas de larga duración: con 112k tokens de contexto por sesión, el modelo puede mantener el estado de un agente que trabaja sobre un repositorio grande o una conversación de soporte extensa sin truncar.
- Procesamiento por lotes interactivo: el modo DFlash2 alcanza 127 tok/s en una sesión única con 8K de contexto, adecuado para asistentes de escritura o resumen donde importa la latencia percibida.
- Servicio de razonamiento con esfuerzo controlado: el presupuesto de tokens de pensamiento configurable permite ajustar coste y latencia por petición según la dificultad de la tarea.
- Despliegue en estaciones de trabajo con hardware AMD: al caber en una GPU de 32 GB, es una opción para equipos de desarrollo que no tienen acceso a A100/H100 pero sí a Radeon profesional.
- Reproducción de benchmarks de decodificación especulativa: el artefacto y el drafter DFlash2 permiten comparar MTP frente a DFlash2 con las cifras publicadas por el autor.

## Benchmarks y rendimiento

El autor publica velocidades de decodificación, no resultados de calidad:

| Especulacion | 1 sesion, contexto 8K | 12 sesiones, 32K cada una (total) |
|---|---:|---:|
| MTP, 4 drafts | 70-96 tok/s | 495-541 tok/s |
| DFlash2 | 127 tok/s | 502 tok/s |

Notas: MTP corresponde a siete mediciones y DFlash2 a una sola. En texto de agente, DFlash2 aceptó 4,09 tokens por ronda frente a 2,84 de MTP. El autor indica que las tablas completas de prefill y decode para 1 a 16 agentes con contextos de 8K, 32K y 64K están en la card del release blend, y que son aplicables a este modelo porque la velocidad depende casi solo de la arquitectura.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- GPU: una AMD Radeon AI PRO R9700 (gfx1201, 32 GB de VRAM). El artefacto solo carga en esta arquitectura con el motor ninfer-amd-r9700.
- VRAM: el fichero de pesos ocupa 16,75 GB; el resto de los 32 GB queda para caché KV cuantizada y estados de decodificación especulativa.
- RAM del sistema: necesaria para el tier de caché KV en RAM (`--kv-ram-capacity 16384` en el ejemplo) y para los prompts de sistema fijados; DFlash2 requiere más memoria de host fijada que MTP.
- GPU de consumo: no hay información sobre compatibilidad con GPUs de consumo AMD o NVIDIA; el motor está compilado para gfx1201.
- Opciones de despliegue: exclusivamente `ninfer-serve` del repositorio ninfer-amd-r9700. No es compatible con vLLM, llama.cpp, Ollama ni TGI. Para llama.cpp existe la versión GGUF del modelo base.
- Throughput: 495-541 tok/s agregados con 12 sesiones a 32K de contexto (MTP) y 502 tok/s (DFlash2); 70-96 tok/s en sesión única con MTP y 127 tok/s con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| DaisyRose-Qwen3.6-27B-2to1 LQ4 (este) | 27B | 114.688 configurado | `.ninfer` | Apache-2.0 | Radeon AI PRO R9700 (gfx1201) |
| DaisyRose-Qwen3.6-27B-2to1 (BF16) | 27B | No disponible | No disponible | Apache-2.0 | Multi-GPU / GPU de datacenter |
| DaisyRose-Qwen3.6-27B-2to1-GGUF | 27B | No disponible | GGUF | Apache-2.0 | llama.cpp, CPU y GPU variadas |
| Qwen3.8-3.6-27B-blend LQ4 (aptp) | 27B | No disponible | `.ninfer` | Apache-2.0 | Radeon AI PRO R9700 (gfx1201) |

La comparación de rendimiento de calidad entre estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo carga en ninfer-amd-r9700 sobre gfx1201; no es portable a otros motores ni a otras GPUs. No es GGUF ni safetensors.
- El motor y el formato LQ4 son proyectos de un único desarrollador (jmander11), con el respaldo de una comunidad pequeña; el número de descargas del repositorio es de 19 y no tiene likes, lo que sugiere poca validación externa.
- El modelo base es un merge experimental de dos modelos; no hay benchmarks de calidad publicados en esta card, por lo que el rendimiento real en tareas downstream es desconocido.
- Las cifras de velocidad de DFlash2 provienen de una sola medición, frente a siete de MTP; la comparación entre ambos modos tiene poca base estadística.
- La cuantización LQ4 puede degradar la calidad frente al BF16; no se documenta la pérdida medida.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento correcto en castellano sin evaluación previa.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables por herencia de los modelos base.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias y atribuciones de los componentes (RadixArk/DaisyRose-27B, Qwen/Qwen3.6-27B, drafter DFlash2, NInfer y ninfer-amd-r9700), todas declaradas Apache-2.0 en la card.
- El autor recomienda esfuerzo de razonamiento bajo para cargas de agente; usarlo fuera de ese régimen puede alterar el comportamiento observado en las pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4
- Modelo base (BF16): https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Versión GGUF del modelo base: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-GGUF
- Drafter DFlash2: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-DFlash2
- Release blend de referencia: https://huggingface.co/aptp/Qwen3.8-3.6-27B-blend-ninfer-R9700-LQ4
- Motor ninfer-amd-r9700: https://github.com/jmander11/ninfer-amd-r9700
- Motor NInfer original: https://github.com/dylanbrodiefafard/ninfer
- DaisyRose-27B (RadixArk): https://huggingface.co/RadixArk/DaisyRose-27B
- Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
