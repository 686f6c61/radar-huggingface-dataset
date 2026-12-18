# loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` programs y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` (concretamente la variante `RVN-Q4_K_M.gguf`). No es un modelo entrenado desde cero, sino una portabilidad del checkpoint existente al runtime Loom de ROCm/hrx-system, orientada a GPUs AMD, en particular el Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete expone un servidor con API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por petición, concurrencia de 1 petición simultánea y un límite de salida de 4.096 tokens definido en el preset. Su relevancia es acotada pero específica: permite ejecutar un modelo de 27B en cuantización Q4_K_M sobre hardware AMD integrado mediante un runtime alternativo a llama.cpp, aunque la propia tarjeta advierte de que el runtime publicado (hrx-loom 0.3.0 y Lemonade) todavía no puede servirlo y requiere compilar `loom-serve` desde un commit concreto de `loom-port`.

El estado del proyecto es claramente de borrador ("draft runtime"): la mayoría de las puertas de corrección y las mediciones de rendimiento en Strix Halo figuran como no re-medidas, y varias capacidades (tool calling, razonamiento, muestreo) están marcadas como "no determinadas".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Qwen3.8-27B; no se detalla en la información disponible) |
| Parametros totales | 27B (según el nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (`RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint origen) empaquetado como programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición simultánea |
| API | OpenAI-style `/v1/chat/completions` |
| Plataforma objetivo | AMD gfx1151 (Strix Halo / Ryzen AI Max+ 395) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna ni el proceso de entrenamiento del checkpoint subyacente: el paquete Loom es un artefacto de portabilidad generado por `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (commit `4804a0259e`), sin LLM en el bucle de generación. El checkpoint origen es `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, del que se toma la variante `RVN-Q4_K_M.gguf` sin modificar. Por el nombre se infiere que deriva de un modelo Qwen de 27B con ajustes de "abliteración" (eliminación de rechazos) y "uncensored", pero no se aportan datos sobre tokens de entrenamiento, composición del dataset, ni si hubo RLHF o DPO.

La innovación técnica del paquete no está en el modelo sino en el runtime: Loom genera kernels y programas específicos para la GPU objetivo (gfx1151) a partir de la configuración del modelo (`llm_config.json`, `tokenizer.json`), con opciones de ejecución como `completion_spin_ns=4294967295` (espera activa de completions en GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). La decodificación especulativa figura como "no aplicable" y la entrada de imagen no está soportada por Loom, aunque el modelo upstream sí la tenga.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Tool calling / function calling: estado "no determinado" en la tarjeta del paquete (no hay evidencia registrada).
- Razonamiento / thinking mode: estado "no determinado" (el checkpoint upstream probablemente lo soporta, pero no está verificado en Loom).
- Esfuerzo de razonamiento (reasoning effort): estado "no determinado".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Entrada de imagen: no soportada por Loom (el modelo upstream sí la soporta).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingües: no disponible.
- Decodificación especulativa: no aplicable en este paquete.

## Casos de uso

- Asistente conversacional local en un equipo con Ryzen AI Max+ 395: el paquete permite servir un modelo de 27B en Q4_K_M sobre la GPU integrada (gfx1151) con una API compatible con OpenAI, útil para prototipos y uso personal sin GPU dedicada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición se pueden resumir o analizar contratos, informes o expedientes completos en una sola llamada, siempre que la salida no exceda los 4.096 tokens configurados.
- Evaluación de runtimes alternativos a llama.cpp: el paquete incluye puertas de corrección (`golden`, `compare`, `kl`, `consistency`, `sampling`, `logits`, `agent`) pensadas para comparar Loom frente a llama.cpp sobre el mismo GGUF, lo que lo convierte en un banco de pruebas para medir fidelidad numérica y divergencias token a token.
- Integración en Lemonade: el flujo `lemonade pull loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` está documentado para desplegar el modelo desde el gestor de Lemonade (aunque la tarjeta advierte de que la versión publicada aún no puede servirlo).
- Investigación sobre modelos "uncensored"/abliterated: al eliminar los rechazos del checkpoint base, puede emplearse en estudios sobre comportamiento de modelos sin salvaguardas, análisis de sesgos o evaluación de riesgos, en entornos controlados.
- Servicio de chat de un solo usuario con baja concurrencia: la limitación de 1 petición concurrente lo hace apto para uso individual o demos, no para atención al cliente multiusuario en producción.
- Benchmarking de cuantización Q4_K_M en hardware AMD: permite medir latencia y throughput de un 27B cuantizado en Strix Halo frente a otras configuraciones (aunque las cifras de rendimiento de este paquete aún no se han re-medido).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta del paquete indica explícitamente que los resultados de rendimiento en Strix Halo (gfx1151) "no se han re-medido todavía", y todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". Tampoco se aportan resultados de MMLU, HumanEval, GSM8K ni similares para el checkpoint base.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 27B en Q4_K_M ocupa del orden de 15-17 GB de pesos, más overhead de contexto (40.960 tokens) y del pool de memoria; el paquete está pensado para la memoria unificada de Strix Halo (Ryzen AI Max+ 395), no para VRAM dedicada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se documenta soporte para A100, H100 ni RTX 4090 en esta tarjeta.
- GPU de consumo: el paquete está orientado a hardware AMD integrado de gama alta (Strix Halo); no hay datos sobre su funcionamiento en GPUs consumer NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado vía `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), o Lemonade (`lemonade pull ...`). La tarjeta advierte de que hrx-loom 0.3.0 y Lemonade publicados no pueden servir estos programas y que hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Latencia y throughput: no disponibles (no re-medidos).
- Concurrencia máxima: 1 petición simultánea.
- Contexto por petición: 40.960 tokens; salida máxima 4.096 tokens.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|---|
| loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom | 27B | 40.960 tokens | Q4_K_M | MIT | Loom (AMD gfx1151), runtime en borrador |
| xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF (checkpoint origen) | 27B | no disponible | GGUF (varias, incluye Q4_K_M) | MIT | llama.cpp y otros runners GGUF |
| Modelos Qwen3 de 27B (familia base) | 27B | no disponible | GGUF, safetensors | según variante | Amplia disponibilidad en llama.cpp, vLLM, Ollama |

El paquete Loom se diferencia del checkpoint origen únicamente en el runtime y el formato de empaquetado (`.loom` + `model.json`), no en los pesos ni en el rendimiento del modelo en sí; frente al checkpoint GGUF original, la ventaja potencial es la ejecución nativa en AMD gfx1151, a costa de un ecosistema mucho más inmaduro y de funcionalidades aún no verificadas.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra un commit concreto de `loom-port` (`c78994a957`) y de ROCm/hrx-system (`4804a0259e`); las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos y es necesario compilar `loom-serve` manualmente.
- Ausencia de evidencia de corrección: todas las puertas de corrección y las mediciones de rendimiento en Strix Halo figuran como no re-medidas; no hay garantía publicada de que la salida coincida con la de llama.cpp.
- Capacidades clave sin determinar: tool calling, razonamiento/thinking, esfuerzo de razonamiento y muestreo están marcados como "no determinados", lo que impide usarlo con confianza en pipelines de agentes o producción.
- Sin soporte de visión en Loom: aunque el modelo upstream tiene entrada de imagen, el runtime Loom no la soporta.
- Concurrencia limitada a 1 petición: no apto para cargas multiusuario.
- Límite de salida de 4.096 tokens por petición: puede truncar respuestas largas o razonamientos extensos.
- Modelo "uncensored"/abliterated: el checkpoint base ha sido modificado para eliminar rechazos, por lo que puede generar contenido inapropiado, peligroso o sesgado sin salvaguardas; requiere supervisión y filtros externos en cualquier uso real.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad del checkpoint; como cualquier LLM de 27B cuantizado en Q4_K_M, puede alucinar, y la cuantización introduce una pérdida adicional de precisión numérica.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del inglés.
- Licencia MIT: permite uso comercial, pero el modelo deriva de un checkpoint de terceros cuya procedencia y condiciones de entrenamiento no se detallan; conviene revisar la licencia del modelo Qwen base antes de un despliegue comercial.
- Tamaño del repositorio de 0.0 GB y 99 descargas: indicios de un artefacto muy reciente y poco validado por la comunidad.
- La información de la búsqueda web no es relevante: los resultados encontrados corresponden a Loom (la herramienta de grabación de vídeo) y a la marca de ropa Loom, no al runtime Loom de ROCm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Checkpoint base: https://huggingface.co/xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
