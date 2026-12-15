# loom-draft/prism-ml-Ternary-Bonsai-8B-loom

## Resumen

`loom-draft/prism-ml-Ternary-Bonsai-8B-loom` es un paquete de despliegue para el runtime Loom de AMD, generado a partir del checkpoint GGUF `prism-ml/Ternary-Bonsai-8B-gguf` (concretamente el fichero `Ternary-Bonsai-8B-F16.gguf`). No es un modelo nuevo: es una conversión del GGUF original a programas `.loom` y una tarjeta `model.json`, producida con la herramienta `loom-port` en su commit `40c6eb6cf9`, sin intervención de un LLM en el proceso de generación.

El paquete está orientado a la ejecución del modelo en GPUs AMD, en particular el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151), mediante `loom-serve` y el stack `hrx-system` de ROCm. Expone una API compatible con OpenAI (`/v1/chat/completions`) con un límite de 40.960 tokens de contexto por petición y 4.096 tokens de salida máxima, y una concurrencia de una sola petición.

Su relevancia es acotada y experimental: se trata de un "draft runtime" cuyos programas no pueden servirse todavía con la versión publicada de `hrx-loom` 0.3.0 ni con Lemonade, y la propia tarjeta indica que las mediciones de rendimiento y las puertas de corrección en Strix Halo aún no se han vuelto a medir. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `prism-ml/Ternary-Bonsai-8B-gguf`; el nombre sugiere pesos ternarios, sin confirmar en la informacion disponible) |
| Parametros totales | no disponible (el nombre del checkpoint indica 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | no disponible (el checkpoint de origen es F16, segun el nombre del fichero `Ternary-Bonsai-8B-F16.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en el checkpoint de origen; el paquete distribuye programas `.loom` y `weights.loom` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Version de tarjeta | `loom-card/3` |
| Generador | `loom-port` commit `40c6eb6cf9`; `hrx-system` commit `4804a0259e` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre tipo de transformer, número de capas, dimensiones, tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. El único indicio es el nombre del checkpoint, `Ternary-Bonsai-8B`, que apunta a un modelo de 8.000 millones de parámetros con pesos ternarios, y el sufijo `F16` del fichero GGUF, que indica que los pesos se almacenan en precisión de 16 bits.

Lo que sí documenta la tarjeta es la capa de ejecución: los programas `.loom` se generaron automáticamente con `loom-port` a partir del GGUF sin modificar, y se compilaron contra `ROCm/hrx-system` en el commit `4804a0259e` con backports de runtime propios de `loom-port`. El paquete incluye `model.json` con los hashes SHA-256 de los ficheros fuente (verificados por `loom-fetch`), `program/*.loom`, `weights.loom`, `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medición.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición, adecuado para documentos largos y conversaciones multi-turno extensas.
- Salida limitada a 4.096 tokens por respuesta.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia registrada.
- Razonamiento / modo thinking: estado "not determined"; el campo `reasoning effort` figura como "not applicable".
- Decodificación especulativa: "not applicable".
- Entrada de imagen: "not applicable".
- Entrada o salida de audio: "not applicable".
- Muestreo (`temperature`, `top_k`, `seed`): estado "not determined".
- Capacidades multilingües: no disponible.
- Concurrencia: una única petición simultánea; las peticiones concurrentes no están soportadas más allá de ese límite.

## Casos de uso

- Evaluación de la pila Loom sobre hardware AMD: el paquete sirve para probar `loom-serve` y el stack `hrx-system` en un APU Strix Halo con un modelo de 8B, midiendo latencia y corrección frente a la referencia de llama.cpp.
- Desarrollo de kernels y backends para ROCm: los programas `.loom` generados y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) permiten validar la fidelidad numérica de los kernels generados frente a implementaciones de referencia.
- Asistente conversacional local en un equipo con APU AMD: con 40.960 tokens de contexto y una API compatible con OpenAI, se puede integrar en un cliente de chat local sin depender de servicios en la nube.
- Procesamiento de documentos largos en local: el contexto de 40.960 tokens permite resumir o extraer información de documentos de decenas de miles de tokens, siempre que la salida quepa en 4.096 tokens.
- Banco de pruebas para comparativas de runtime: la tarjeta define puertas de corrección (`golden`, `compare`, `kl`, `sampling`, `logits`, `decision`) que permiten comparar Loom con llama.cpp sobre el mismo GGUF, token a token.
- Integración en pipelines de CI para validar portabilidad de modelos: `loom-port` y `loom-fetch` permiten regenerar y verificar el paquete de forma reproducible (hashes SHA-256 en `model.json.lock`).
- Prototipado de agentes multi-turno con tool calling: aunque el estado de tool calling es "not determined", la puerta `agent` está definida para validar bucles de llamadas a herramientas frente a llama.cpp; sirve como banco de pruebas, no como caso de producción confirmado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para este paquete en Strix Halo (gfx1151) "not yet re-measured", y que todas las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint de origen es un GGUF F16 de un modelo de 8B, lo que en la práctica implica del orden de 16 GB solo para pesos en F16, pero la tarjeta no publica cifras de memoria del paquete Loom.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), según las mediciones y la configuración de la tarjeta. No se mencionan otras GPU.
- Compatibilidad con GPU de consumo: no confirmada. El paquete está generado contra `ROCm/hrx-system` y el dispositivo se selecciona con `--device=amdgpu://`; no hay evidencia de funcionamiento en GPUs NVIDIA ni en GPUs AMD de escritorio.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/prism-ml-Ternary-Bonsai-8B-loom`). La tarjeta advierte de que la versión publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavía; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Opciones de configuración relevantes: `completion_spin_ns=4294967295` activa la espera activa de finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` reserva el pool de memoria por adelantado en lugar de usar backing elástico.
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `loom-draft/prism-ml-Ternary-Bonsai-8B-loom` | 8B (segun nombre del checkpoint) | 40.960 tokens | MIT | `.loom` + `weights.loom` | Paquete de runtime para AMD Loom; draft, sin mediciones |
| `prism-ml/Ternary-Bonsai-8B-gguf` | 8B (segun nombre) | no disponible | no disponible en la informacion | GGUF (F16) | Checkpoint de origen, sin modificar; es el modelo base |
| Otras alternativas de 8B | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para establecer comparación con modelos de la misma categoría |

La comparación útil se limita al propio checkpoint base: este paquete no cambia los pesos, solo el formato de ejecución y el runtime. No se dispone de datos de rendimiento de ninguno de los dos como para comparar calidad.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` en el commit `40c6eb6cf9` y no pueden servirse con `hrx-loom` 0.3.0 ni con Lemonade; requieren compilar `loom-serve` desde ese commit.
- Sin mediciones: todas las puertas de corrección y el rendimiento en Strix Halo figuran como "not yet re-measured"; no hay evidencia de que la salida coincida con la referencia de llama.cpp.
- Tool calling, razonamiento y muestreo sin determinar: la tarjeta marca estos apartados como "not determined", por lo que no deben asumirse en producción.
- Concurrencia limitada a una petición: no es adecuado para servir a múltiples usuarios simultáneos.
- Salida máxima de 4.096 tokens: restringe tareas de generación larga aunque el contexto de entrada sea de 40.960 tokens.
- Sin soporte de imagen, audio ni decodificación especulativa: descartados explícitamente como "not applicable".
- Idiomas no especificados: no hay información sobre cobertura multilingüe ni sobre sesgos lingüísticos.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un modelo de 8B sin datos de benchmarks publicados, no hay base para estimar su fiabilidad.
- Licencia MIT: permite uso comercial, pero la licencia del checkpoint base (`prism-ml/Ternary-Bonsai-8B-gguf`) no se detalla en la información proporcionada y conviene verificarla antes de un uso comercial.
- Repositorio sin tracción: 0 descargas y 0 likes; el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar completos o que las métricas no se han actualizado.
- Dependencia de hardware concreto: el paquete está orientado a gfx1151 y no hay evidencia de portabilidad a otras GPU.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/prism-ml-Ternary-Bonsai-8B-loom
- Checkpoint base: https://huggingface.co/prism-ml/Ternary-Bonsai-8B-gguf
- Herramienta de generación `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Stack `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
