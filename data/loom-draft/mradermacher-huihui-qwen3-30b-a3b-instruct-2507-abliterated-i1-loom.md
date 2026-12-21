# loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF cuantizado en Q4_K_M `Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated.i1.gguf`, publicado por mradermacher. El paquete lo produce loom-port, una herramienta que traduce los grafos de un GGUF a programas ejecutables sobre el runtime ROCm/hrx-system de AMD, sin intervención de un LLM en el proceso de generación.

El modelo subyacente es un Qwen3-30B-A3B-Instruct (variante de julio de 2025) en su versión "abliterated" de Huihui-AI, es decir, con las direcciones de rechazo eliminadas mediante ablación de pesos. Se trata, por tanto, de una arquitectura Mixture-of-Experts de 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, pensada para inferencia eficiente en hardware de consumo.

Su relevancia es fundamentalmente de infraestructura: muestra la ruta para ejecutar un MoE de 30B cuantizado en GPUs AMD integradas tipo Strix Halo (gfx1151) mediante un runtime alternativo a llama.cpp. El paquete se publica como borrador (etiqueta `loom-draft`) y sus mediciones de rendimiento y correctitud aún no se han vuelto a medir en el hardware objetivo, por lo que debe considerarse material experimental y no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen3-30B-A3B-Instruct-2507) |
| Parametros totales | 30B (aproximadamente, segun el nombre del checkpoint base) |
| Parametros activos | 3B (aproximadamente, segun el nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta Loom) |
| Tipos de cuantizacion | Q4_K_M (unica variante incluida en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado en programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB reportados en Hugging Face (los pesos van en el paquete Loom) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API expuesta | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts de Qwen3 con 30B de parámetros totales y 3B activos, en la revisión Instruct-2507. La variante "abliterated" de Huihui-AI aplica ablación de direcciones de rechazo sobre los pesos del modelo instruct original, una técnica de edición de pesos que elimina la dirección responsable de las negativas sin reentrenamiento completo. Sobre ese checkpoint, mradermacher generó la cuantización Q4_K_M en formato GGUF mediante su pipeline `i1`.

El paquete Loom no modifica los pesos: loom-port compila el grafo del GGUF a programas `.loom` ejecutables sobre el runtime ROCm/hrx-system, y el repositorio incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la configuración y el método de medición. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La tarjeta tampoco declara innovaciones de decodificación especulativa ni atención lineal: la decodificación especulativa figura como "no aplicable" en la tabla de características del paquete.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": el paquete lo marca como "no determinado"; el modelo base Qwen3-30B-A3B-Instruct-2507 soporta razonamiento, pero no hay evidencia registrada en esta tarjeta.
- Tool calling / function calling: marcado como "no determinado" en la tabla de características.
- Agentes y razonamiento multi-paso: existe una puerta de correctitud `agent` y `agent_think_off` definida, pero sin ejecución registrada.
- Capacidades multilingües: no disponible.
- Visión y audio: no aplicables en este paquete (entradas de imagen y audio marcadas como "no aplicable").
- Muestreo configurable (temperature, top_k, seed): marcado como "no determinado".
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida.
- La variante abliterated reduce los rechazos del modelo instruct, lo que amplía el rango de respuestas generadas.

## Casos de uso

- Evaluación de runtimes alternativos en AMD: el paquete sirve para medir y comparar el rendimiento de Loom frente a llama.cpp sobre un MoE de 30B en GPUs Strix Halo (gfx1151), ejecutando las puertas de correctitud `golden`, `compare` y `kl`.
- Prototipado de asistentes conversacionales locales: la API compatible con OpenAI permite conectar clientes existentes (por ejemplo, interfaces de chat o SDKs de OpenAI) contra `loom-serve` en `127.0.0.1:8080` sin reescribir el código del cliente.
- Investigación sobre edición de pesos y seguridad: la combinación de cuantización Q4_K_M y ablación de rechazo permite estudiar cómo la cuantización afecta al comportamiento de un modelo abliterated en tareas sensibles.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y 4.096 de salida, el modelo puede resumir o extraer información de documentos de decenas de miles de tokens en una única petición, siempre que el hardware lo permita.
- Desarrollo de pipelines de razonamiento en hardware de consumo: el MoE con 3B activos reduce el coste por token frente a un modelo denso de 30B, lo que lo hace candidato para experimentos de agentes y cadenas de razonamiento en equipos con memoria unificada.
- Banco de pruebas de cuantización: comparar la salida greedy del paquete Loom con la referencia de llama.cpp sobre el mismo GGUF para cuantificar divergencias y su impacto en la calidad.
- Generación de código asistida en entornos aislados: aunque el tool calling no está verificado, el modelo base Qwen3-30B-A3B está orientado a código y matemáticas, por lo que puede usarse en entornos sin conexión para autocompletado y explicación de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explícitamente que los resultados para este paquete "no se han vuelto a medir" en Strix Halo (gfx1151), y todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Para un MoE de 30B en Q4_K_M, la estimación habitual ronda los 17-19 GB de pesos, pero este dato no está confirmado en la información proporcionada.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada; es el hardware para el que se generó el paquete.
- GPU recomendadas: no disponible; el paquete está orientado a AMD ROCm/hrx-system y no se declara compatibilidad con NVIDIA.
- Cabe en GPU de consumo: sí, en principio, en equipos con memoria unificada de al menos 32 GB como Strix Halo; no hay confirmación de otros modelos.
- Opciones de despliegue: `loom-serve` (con `loom-fetch` y `hrx-loom[hf]==0.3.0`), Lemonade (`lemonade pull`), y compilación manual de `loom-serve` desde el commit `85a695125d` de loom-port con Bazel. Se advierte que la versión publicada de hrx-loom 0.3.0 y Lemonade aún no pueden servir estos programas.
- Latencia y throughput: no disponibles; las mediciones de rendimiento frente a llama.cpp están pendientes de repetir.
- Configuración recomendada por el autor: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Loom, Qwen3-30B-A3B abliterated Q4_K_M) | 30B totales / 3B activos | 40.960 tokens | MIT | `.loom` + GGUF origen | Borrador, sin mediciones |
| mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF | 30B totales / 3B activos | no disponible | MIT (heredada) | GGUF | Publicado, base de este paquete |
| huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated | 30B totales / 3B activos | no disponible | MIT (heredada) | safetensors (presumible) | Publicado, modelo original abliterated |
| Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos | no disponible en esta ficha | Apache 2.0 (modelo base de Qwen) | safetensors, GGUF | Publicado por Alibaba |

La comparativa se limita a la cadena de derivación del propio modelo, ya que la información proporcionada no incluye datos de rendimiento de alternativas. La diferencia clave de este paquete frente a los GGUF de mradermacher es el runtime: Loom compila el grafo a programas nativos para ROCm/hrx-system en lugar de interpretar el GGUF con llama.cpp.

## Limitaciones y advertencias

- Estado de borrador: el paquete se publica con la etiqueta `loom-draft` y requiere compilar `loom-serve` desde un commit concreto de loom-port; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavía.
- Sin evidencia de correctitud: ninguna de las puertas de correctitud (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene ejecución registrada en Strix Halo, por lo que no hay garantía de que la salida coincida con la referencia de llama.cpp.
- Sin mediciones de rendimiento: no hay datos de throughput ni latencia frente a llama.cpp en el hardware objetivo.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir que funcionen en producción sin verificarlos.
- Concurrencia limitada a una petición simultánea y salida máxima de 4.096 tokens, lo que restringe su uso en servicios con carga concurrente.
- Modelo abliterated: la eliminación de direcciones de rechazo reduce las salvaguardas del modelo instruct original; puede producir contenido que el modelo base rechazaría, con implicaciones de seguridad y cumplimiento.
- Cuantización Q4_K_M: introduce pérdida de precisión respecto al modelo en punto flotante; el impacto en tareas de razonamiento y código no está medido en este paquete.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base Qwen3 y de la variante abliterated debe verificarse por separado antes de uso comercial.
- Idiomas soportados no disponibles; el modelo base Qwen3 es multilingüe, pero no hay confirmación en esta tarjeta.
- Riesgo de alucinación no evaluado en este paquete; no hay datos de benchmarks que permitan estimarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-loom
- Modelo base (GGUF): https://huggingface.co/mradermacher/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated-i1-GGUF
- Modelo original abliterated (referenciado en la petición de ejemplo): huihui-ai/Huihui-Qwen3-30B-A3B-Instruct-2507-abliterated
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
