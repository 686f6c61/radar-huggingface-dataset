# loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom

## Resumen

`loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` del autor HauhauCS (un fine-tune "uncensored" de Qwen3.5-2B) en forma de programas `.loom` y una tarjeta `model.json`, generados automáticamente con la herramienta `loom-port` (sin LLM en el bucle).

El interés de este repositorio es la infraestructura: ofrece una alternativa de inferencia nativa sobre GPU AMD (en concreto Strix Halo, gfx1151) con API compatible con OpenAI (`/v1/chat/completions`), pensada para competir con llama.cpp en ese hardware. El modelo subyacente es un transformer denso de 2B parámetros, cuantizado en Q4_K_M, con contexto configurado de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Conviene señalar que se trata de un paquete en estado de borrador ("draft runtime"): requiere una versión de `loom-serve` compilada desde un commit concreto de `loom-port`, y las mediciones de rendimiento y las compuertas de corrección aún no se han vuelto a medir en Strix Halo. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-2B, transformer denso según la nomenclatura del checkpoint; no confirmado en la información proporcionada) |
| Parámetros totales | 2B (según el nombre del checkpoint `Qwen3.5-2B`) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (configuración del preset de Loom) |
| Tipos de cuantización | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado en programas `.loom` y `weights.loom` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |
| Hardware objetivo | AMD Strix Halo (gfx1151), Ryzen AI Max+ 395 |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no hay datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del checkpoint Qwen3.5-2B. Lo único que puede afirmarse es que el modelo subyacente es un Qwen3.5-2B con un fine-tune posterior del autor HauhauCS orientado a eliminar restricciones de contenido ("Uncensored-HauhauCS-Aggressive"), cuantizado a Q4_K_M.

La capa que sí está documentada es la de despliegue: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF y los compila contra el runtime `ROCm/hrx-system` (commit `4804a0259e`). El paquete incluye `model.json` con hashes SHA-256 de los ficheros fuente, `tokenizer.json`, `llm_config.json`, `info.json` con evidencias de las compuertas de corrección y `REPORT.md` con la metodología de medición. Las compuertas cubren pruebas de kernels, comparación greedy token a token contra llama.cpp, divergencia KL respecto a la matemática exacta del modelo en f32, consistencia bajo concurrencia, decodificación especulativa, bucle agéntico de tool calling y comportamiento del muestreo.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI.
- Contexto de hasta 40.960 tokens por petición, adecuado para documentos largos o conversaciones multi-turno extensas.
- Tool calling: marcado como "not determined" en la tarjeta; existe una compuerta `agent` de bucle multi-turno de tool calling, pero sin medición registrada.
- Razonamiento / thinking: marcado como "not determined"; el esfuerzo de razonamiento figura como "not applicable".
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la soporta según la tarjeta.
- Entrada/salida de audio: no determinado.
- Muestreo (temperature, top_k, seed, min_p, penalizaciones): no determinado; hay compuerta `sampling` sin medición registrada.
- Decodificación especulativa: no aplicable en este paquete.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: el paquete expone `/v1/chat/completions` y se puede levantar con `loom-serve` o con Lemonade (`lemonade pull`), lo que permite integrar un endpoint compatible con OpenAI en una estación de trabajo con Ryzen AI Max+ 395 sin depender de CUDA.
- Evaluación comparativa de runtimes: las compuertas de corrección (`golden`, `compare`, `kl`) están diseñadas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF, por lo que el paquete sirve como banco de pruebas para validar kernels generados.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición y 4.096 de salida, puede resumir o extraer información de documentos extensos en un entorno sin conexión a servicios en la nube.
- Prototipado de asistentes conversacionales sin filtros de contenido: al tratarse de un fine-tune "uncensored", encaja en entornos de investigación donde se necesita estudiar el comportamiento de modelos sin las restricciones habituales de alineación, siempre bajo la responsabilidad del operador.
- Integración en pipelines de desarrollo con Lemonade: el comando `lemonade pull` permite desplegar el paquete como servidor local para pruebas de aplicaciones que consumen una API de chat compatible con OpenAI.
- Reproducción de resultados de inferencia: los ficheros `info.json` y `REPORT.md` documentan versiones, comandos y valores de cada ejecución, lo que facilita auditar y reproducir mediciones en un entorno de I+D.
- Base para fine-tunes posteriores: al estar bajo licencia MIT y en formato GGUF Q4_K_M, el checkpoint de origen puede reutilizarse como punto de partida en experimentos de ajuste o cuantización adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que los resultados de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las compuertas de corrección figuran como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (2B en Q4_K_M, del orden de 1,5-2 GB de pesos) más el contexto de 40.960 tokens, el consumo será moderadamente superior al de los pesos, pero no se publican cifras.
- GPU objetivo: AMD Strix Halo (gfx1151), en concreto Ryzen AI Max+ 395. El runtime se invoca con `--device=amdgpu://`.
- GPU consumer: no se documenta compatibilidad con GPU NVIDIA ni con GPU AMD de escritorio; el paquete está orientado a Strix Halo.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `40c6eb6cf9` de `loom-port` con Bazel, ya que hrx-loom 0.3.0 y Lemonade publicados aún no sirven estos programas) y Lemonade para la descarga del paquete.
- Ajustes de ejecución: `completion_spin_ns=4294967295` activa espera activa de finalizaciones en GPU (consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` reserva el pool de memoria por adelantado.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo están pendientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue | Rendimiento |
|---|---|---|---|---|---|
| HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom | 2B | 40.960 tokens (preset Loom) | MIT | `.loom` + GGUF Q4_K_M, runtime Loom sobre AMD | Sin mediciones registradas |
| HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive (base) | 2B | no disponible | MIT | GGUF Q4_K_M, ejecutable con llama.cpp | Referencia usada por las compuertas de Loom |
| Qwen3.5-2B (upstream) | 2B | no disponible | no disponible en la información | safetensors / GGUF según distribución | no disponible |

La comparativa se limita a estos tres elementos porque la información proporcionada no incluye datos de modelos alternativos de la misma categoría. La diferencia clave entre el paquete Loom y el checkpoint base no es el modelo sino el runtime: Loom ofrece kernels generados para AMD Strix Halo con API OpenAI, mientras que el checkpoint base se ejecuta con llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade publicados; es necesario compilar `loom-serve` desde ese commit.
- Sin evidencias de corrección: todas las compuertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no se han publicado cifras de latencia ni throughput en Strix Halo.
- Concurrencia limitada a 1 petición simultánea.
- Sin soporte de imagen en Loom, aunque el modelo upstream sí lo tenga.
- Tool calling, razonamiento y muestreo marcados como "not determined": no se puede asumir su funcionamiento en producción.
- Modelo "uncensored": el fine-tune elimina restricciones de contenido, lo que incrementa el riesgo de generar respuestas inapropiadas o dañinas; el operador debe aplicar sus propias salvaguardas.
- Riesgo de alucinación propio de un modelo de 2B parámetros cuantizado a Q4_K_M; no hay evaluación publicada que lo cuantifique.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento en castellano.
- Licencia MIT: permite uso comercial, pero el paquete depende de componentes del ecosistema Loom y ROCm/hrx-system cuyas condiciones deben verificarse por separado.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni soporte activo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/HauhauCS-Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-loom
- Modelo base: https://huggingface.co/HauhauCS/Qwen3.5-2B-Uncensored-HauhauCS-Aggressive
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
