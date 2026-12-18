# loom-draft/0bserverx-Muse-Glimmer-30B-Heretic-Uncensored-loom

## Resumen

`loom-draft/0bserverx-Muse-Glimmer-30B-Heretic-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` + `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `0bserverx/Muse-Glimmer-30B-Heretic-Uncensored-GGUF` (variante Q4_K_M). No es un modelo entrenado desde cero, sino una reempaquetadura del GGUF original para el runtime Loom sobre GPUs AMD, especificamente el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete se publica como borrador ("Draft runtime"): los programas generados corresponden a un commit concreto de `loom-port` combinado con backports de `ROCm/hrx-system`, y ni la version publicada de `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia. El modelo base tiene 30B de parametros (indicado en el nombre), cuantizacion Q4_K_M, soporte de contexto de 40.960 tokens por peticion y un limite de salida de 4.096 tokens segun la configuracion del preset.

Su relevancia es acotada: sirve como muestra tecnica del ecosistema Loom para ejecutar GGUF en hardware AMD con un runtime propio, pero no aporta pesos nuevos ni resultados de rendimiento medidos (las metricas de Strix Halo aparecen como "not yet re-measured"). La licencia declarada es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF de 30B; el paquete Loom no describe la arquitectura interna) |
| Parametros totales | 30B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura del modelo base (tipo de transformer, atencion, capas, cabezas, etc.). El paquete Loom contiene `llm_config.json` con la configuracion desde la que se generaron los programas, `tokenizer.json` y los programas `.loom` generados por `loom-port` (commit `2f95d7bbcc`), compilados contra `ROCm/hrx-system` (`4804a0259e`) con backports del runtime.

No hay datos de entrenamiento, numero de tokens, composicion del dataset ni proceso de alineacion (RLHF/DPO) en la informacion proporcionada. El sufijo "Heretic-Uncensored" del modelo base sugiere un ajuste orientado a eliminar rechazos, pero no se documenta el metodo. La generacion del paquete Loom se hizo con `loom-port` "the generator alone, no LLM in the loop", es decir, sin intervencion de un LLM en el proceso de portado.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion y maximo de 4.096 tokens de salida (preset `max_tokens`).
- Concurrencia: 1 peticion concurrente.
- Tool calling: estado "not determined" (no verificado).
- Razonamiento / thinking: no aplicable segun la tabla de features del paquete.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "not determined".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue experimental de un LLM de 30B en APU AMD Strix Halo: el paquete permite servir un GGUF Q4_K_M mediante `loom-serve` con backend `amdgpu://`, util para validar el runtime Loom en hardware integrado AMD sin GPU dedicada.
- Pruebas de integracion con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, frameworks de agentes) contra el servidor local para pruebas de humo.
- Evaluacion comparativa de runtimes: las gates de `loom-benchmark` (kernel_tests, golden, compare, kl, consistency, sampling, logits, decision) estan disenadas para comparar Loom contra llama.cpp sobre el mismo GGUF, lo que lo hace util como banco de pruebas de correctitud numerica.
- Chat local de contexto largo: con 40.960 tokens de ventana y 4.096 de salida, admite conversaciones multi-turno con documentos extensos (hasta 1k-32k tokens en las pruebas golden descritas), aunque la concurrencia de 1 limita el uso multiusuario.
- Generacion de texto sin filtros de contenido: al tratarse de una variante "Uncensored" del modelo base, puede emplearse en tareas creativas o de analisis donde los modelos alineados rechazan peticiones, siempre que se asuma el riesgo asociado.
- Investigacion sobre portado de modelos a runtimes alternativos: el paquete documenta el flujo completo (`loom-fetch`, `loom-serve`, `model.json.lock` con hashes sha256), util para estudiar como se genera y verifica un port de GGUF a un runtime propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento en Strix Halo (gfx1151) "are not yet re-measured" y que todas las gates de correctitud aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput/latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 30B en Q4_K_M ocupa del orden de 17-19 GB de pesos, pero el paquete no publica la cifra ni el uso de memoria del runtime.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), APU con memoria unificada.
- Compatibilidad con GPUs consumer: no documentada; el backend es `amdgpu://` y el runtime Loom esta orientado a ROCm, no se mencionan RTX 4090 ni otras GPUs NVIDIA.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull loom-draft/0bserverx-Muse-Glimmer-30B-Heretic-Uncensored-loom`). Nota: la version publicada de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; hay que compilar `loom-serve` desde el commit `2f95d7bbcc` de `loom-port` con Bazel.
- Ajustes de ejecucion recomendados por el autor: `completion_spin_ns=4294967295` (espera activa de completions en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles (no re-medidos).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparaciones con otros modelos de 30B (por ejemplo, variantes GGUF de la misma familia o de otros autores). La unica comparacion mencionada es funcional, frente a llama.cpp como referencia de correctitud, pero sin valores numericos publicados.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit de `loom-port` con backports y no son servibles por las versiones publicadas de hrx-loom 0.3.0 ni Lemonade; requiere compilacion manual con Bazel.
- Correctitud no verificada: todas las gates (kernel_tests, golden, compare, kl, vision, consistency, spec, agent, sampling, logits, decision) figuran como "not yet re-measured"; no hay evidencia registrada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling y sampling aparecen como "not determined"; no se debe asumir que funcionen en produccion.
- Sin soporte de vision en Loom aunque el modelo upstream la tenga; sin soporte de audio; sin razonamiento/thinking; sin decodificacion especulativa.
- Concurrencia limitada a 1 peticion simultanea, lo que impide servir a varios usuarios a la vez.
- Modelo "Uncensored": el ajuste del modelo base elimina filtros de rechazo, con el consiguiente riesgo de generar contenido inapropiado o danino; requiere moderacion externa si se expone a usuarios.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks que lo midan.
- Idiomas soportados no documentados; no se garantiza un buen rendimiento en castellano.
- Licencia MIT declarada, pero se hereda del modelo base y no se detallan restricciones adicionales del checkpoint original.
- Repo de 0.0 GB y 0 descargas: el paquete puede estar incompleto o ser meramente una ficha de borrador; conviene verificar los archivos antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/0bserverx-Muse-Glimmer-30B-Heretic-Uncensored-loom
- Modelo base GGUF: https://huggingface.co/0bserverx/Muse-Glimmer-30B-Heretic-Uncensored-GGUF
- Repositorio loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/2f95d7bbcc8e5c508c38e3cda603508d387caba8
- Ecosistema Loom: https://loom-fun.github.io/loom-dev/
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Lemonade (instalacion): https://lemonade-server.ai/docs/guide/install/
