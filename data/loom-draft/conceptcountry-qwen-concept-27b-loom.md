# loom-draft/ConceptCountry-qwen-concept-27b-loom

## Resumen

ConceptCountry-qwen-concept-27b-loom es un paquete de despliegue para el runtime Loom (AMD ROCm/hrx-system) que empaqueta el checkpoint GGUF cuantizado Q4_K_M del modelo ConceptCountry/qwen-concept-27b. No se trata de un modelo nuevo ni de un fine-tune adicional: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` generados automáticamente con la herramienta loom-port, orientada a ejecutar el modelo en GPUs AMD, específicamente en el SoC Strix Halo (gfx1151).

El paquete lo publica el usuario loom-draft bajo licencia MIT y expone una API compatible con OpenAI (`/v1/chat/completions`) mediante `loom-serve`. Su relevancia es de nicho: permite servir un modelo de 27B cuantizado en hardware AMD integrado sin depender de llama.cpp, aunque el propio autor advierte de que el runtime es un borrador y de que las mediciones de rendimiento y las puertas de corrección todavía no se han vuelto a medir en Strix Halo.

La información disponible sobre el modelo base (arquitectura, datos de entrenamiento, benchmarks) es muy limitada: la model card solo describe el empaquetado Loom y remite al repositorio del GGUF original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen de 27B; detalles no publicados en la información disponible) |
| Parametros totales | 27B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite configurado en el preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` y `weights.loom` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del paquete Loom no describe el modelo base, solo el proceso de conversión: loom-port `40c6eb6cf9` genera los programas `.loom` a partir del GGUF `gguf/qwen-concept-27b-Q4_K_M.gguf` del repositorio ConceptCountry/qwen-concept-27b (commit `4c96373`), sin intervención de un LLM en el bucle.

El empaquetado incluye `tokenizer.json`, `llm_config.json` (configuración desde la que se generaron los programas), `info.json` (mediciones y evidencia de puertas) y `REPORT.md` (metodología de medición). La decodificación especulativa no es aplicable en este paquete. El runtime se construyó contra ROCm/hrx-system `4804a0259e` con backports de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavía.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Concurrencia: 1 petición concurrente.
- Salida máxima: 4.096 tokens (preset `max_tokens`).
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat en Strix Halo: el paquete está pensado para ejecutarse en el SoC AMD Ryzen AI Max+ 395 (gfx1151) con `loom-serve` o Lemonade, ofreciendo un endpoint compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions` para aplicaciones locales que ya hablan el protocolo OpenAI.
- Prototipado de pipelines de IA en hardware AMD: permite validar integraciones con un modelo de 27B cuantizado en Q4_K_M sin salir del ecosistema ROCm/hrx-system, útil para equipos que desarrollan sobre GPUs AMD y quieren evitar la dependencia de llama.cpp.
- Procesamiento de documentos de hasta 40.960 tokens: el preset admite ventanas de contexto de 40k tokens por petición, adecuado para resumir o consultar documentos largos en un entorno de un solo usuario.
- Evaluación comparativa de runtimes: las puertas de corrección (`golden`, `compare`, `kl`, `agent`, `sampling`, `logits`) están diseñadas para comparar el comportamiento de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas para medir la fidelidad numérica del runtime.
- Generación de texto con salida acotada: el límite de 4.096 tokens de salida encaja en tareas de resumen, extracción de datos o respuestas de chat donde no se requiere una generación muy larga.
- Despliegue de un solo usuario con memoria fija: la opción `--pool_backing=fixed` reserva el pool de memoria por adelantado, lo que resulta útil en entornos donde se quiere evitar el crecimiento elástico de memoria durante la inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; un modelo de 27B en Q4_K_M ocupa aproximadamente 15-16 GB de pesos, pero la model card no publica la cifra exacta.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; el paquete está etiquetado con `strix-halo`.
- GPU consumer: no hay datos de compatibilidad con GPUs NVIDIA o AMD discretas; el runtime está orientado a ROCm/hrx-system y al dispositivo `amdgpu://`.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade (`lemonade pull loom-draft/ConceptCountry-qwen-concept-27b-loom`). Las versiones publicadas de hrx-loom 0.3.0 y Lemonade no sirven estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y no funcionan con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade; es necesario compilar `loom-serve` desde el commit indicado.
- Sin evidencia de corrección: todas las puertas de corrección figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento, sampling y esfuerzo de razonamiento están marcados como "not determined".
- Sin soporte de imagen: aunque el modelo original tiene capacidad de visión, Loom no la soporta en este paquete.
- Concurrencia limitada a 1 petición simultánea.
- Salida máxima de 4.096 tokens por petición.
- Contexto limitado a 40.960 tokens por petición.
- Sin información sobre sesgos, alucinación o idiomas del modelo base.
- Licencia MIT declarada en el paquete; no se detallan restricciones adicionales del modelo base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño de 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente publicados o indexados.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ConceptCountry-qwen-concept-27b-loom
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
