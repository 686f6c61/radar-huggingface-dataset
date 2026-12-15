# loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom

## Resumen

`loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom` es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF`, en su variante `RVN-Q4_K_M.gguf`. No es un modelo entrenado desde cero, sino un artefacto de despliegue que empaqueta los pesos del GGUF original junto con kernels generados para ejecutarse sobre la pila ROCm/hrx-system en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete lo publica el usuario `loom-draft` mediante la herramienta `loom-port` (commit `40c6eb6cf9`), sin intervención de un LLM en el bucle de generación. Su relevancia es acotada pero específica: ofrece una vía de ejecución de un modelo de 27B cuantizado en Q4_K_M sobre hardware AMD Strix Halo con una API compatible con OpenAI (`/v1/chat/completions`), algo que las pilas habituales (llama.cpp, vLLM) no cubren de forma nativa en esa plataforma.

El estado del paquete es de borrador: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, y la propia tarjeta advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin compilar `loom-serve` desde el commit indicado. Las mediciones de rendimiento y las puertas de corrección aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (checkpoint `RVN-Q4_K_M.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` y `weights.loom` |
| Tamano del repositorio | 0.0 GB |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |
| Decodificacion especulativa | no aplicable |
| Plataforma objetivo | AMD ROCm / hrx-system, gfx1151 (Strix Halo) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: solo se conoce su denominacion (Qwen3.8-27B) y que el checkpoint de partida es un GGUF cuantizado en Q4_K_M. No se aportan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras fases de alineamiento. El sufijo "Heretic-Abliterated-Uncensored" del nombre del checkpoint sugiere una variante con modificaciones de alineamiento o censura, pero la tarjeta no documenta el proceso.

Lo que si documenta el paquete es la capa de ejecucion: `loom-port` genera programas `.loom` y kernels a partir de `llm_config.json`, y `loom-serve` los ejecuta sobre ROCm/hrx-system. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con el detalle de mediciones y versiones. El ajuste `completion_spin_ns=4294967295` activa espera activa en las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de crecer de forma elastica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion y salida de hasta 4.096 tokens.
- Tool calling: estado "not determined" en la tabla de caracteristicas del paquete.
- Razonamiento / modo thinking: estado "not determined".
- Esfuerzo de razonamiento (reasoning effort): estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada o salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de la pila Loom en Strix Halo: el paquete sirve para probar `loom-serve` y los kernels generados por `loom-port` sobre un modelo de 27B en Q4_K_M, midiendo latencia y correccion frente a la referencia de llama.cpp.
- Asistente conversacional local en un APU AMD: con 40.960 tokens de contexto y API OpenAI, se puede integrar en un cliente tipo chat que consuma `/v1/chat/completions` en local, sin depender de GPU NVIDIA.
- Prototipado de pipelines de generacion de texto en entornos ROCm: util para validar prompts y flujos antes de migrar a un despliegue con mayor concurrencia, dado que el paquete solo admite una peticion simultanea.
- Pruebas de integracion con Lemonade: el flujo `lemonade pull loom-draft/...` permite incorporar el modelo a un entorno Lemonade una vez que la version de `hrx-loom` incluya la revision necesaria.
- Banco de pruebas de cuantizacion Q4_K_M: permite comparar la calidad de salida del GGUF Q4_K_M frente a la referencia f32 del mismo checkpoint mediante las puertas `golden`, `compare` y `kl` descritas en la tarjeta.
- Investigacion sobre variantes sin censura: el checkpoint de origen esta etiquetado como "Uncensored", por lo que el paquete puede emplearse en estudios comparativos de comportamiento de modelos con y sin alineamiento, siempre que se cumplan las condiciones de la licencia MIT y las politicas aplicables.
- Despliegue en entornos con restricciones de memoria: al ser Q4_K_M y ejecutarse sobre memoria unificada de un APU, encaja en escenarios donde no hay VRAM dedicada de gran capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento para Strix Halo "are not yet re-measured", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 27B, por lo que el peso de los pesos ronda el orden de 15-17 GB, aunque la tarjeta no confirma la cifra.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es la plataforma objetivo documentada. No se mencionan otras GPU.
- GPU de consumo: el paquete esta orientado a un APU con memoria unificada, no a tarjetas graficas discretas; no se documenta compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: `loom-serve` (via `hrx-loom[hf]==0.3.0` o compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Nota de despliegue: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete todavia; hay que compilar `loom-serve` desde el commit indicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos, y el paquete es un artefacto de despliegue especifico de la pila Loom, sin equivalentes documentados en la busqueda web realizada (los resultados de busqueda corresponden a productos no relacionados con IA: Loom video messaging y la marca de ropa Loom).

## Limitaciones y advertencias

- Estado de borrador: el paquete no es servible con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade; requiere compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin evidencia de correccion: todas las puertas de la tarjeta figuran como "not yet re-measured", por lo que no hay evidencia registrada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas de trabajo con varios usuarios concurrentes.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento, muestreo y esfuerzo de razonamiento sin determinar.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens, ambos fijados por el preset.
- El checkpoint de origen esta etiquetado como "Uncensored" y "Abliterated"; no se documenta que filtros de seguridad conserva, lo que supone un riesgo para despliegues en produccion orientados al publico.
- Licencia MIT declarada en la tarjeta, pero el modelo base tiene su propia licencia que no se detalla en la informacion proporcionada; conviene verificar la del checkpoint `xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF` antes de uso comercial.
- Repositorio con 0.0 GB y sin descargas ni likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos e idiomas soportados: no disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/xannie1-Qwen3.8-27B-Heretic-Abliterated-Uncensored-loom
- Modelo base (GGUF): https://huggingface.co/xannie1/Qwen3.8-27B-Heretic-Abliterated-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
