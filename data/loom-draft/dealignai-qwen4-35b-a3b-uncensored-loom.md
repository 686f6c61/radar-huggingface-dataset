# loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom

## Resumen

`loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom` es un paquete de inferencia en formato `.loom` (programas `.loom` generados más una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF`, en su variante `Qwen4-35B-A3B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y no es un modelo entrenado desde cero, sino una conversión de un GGUF de terceros a un runtime específico denominado Loom, orientado a GPUs AMD (en concreto Strix Halo / gfx1151). La generación se realizó con la herramienta `loom-port` (commit `c78994a957`), sin ningún LLM en el bucle.

El interés de esta ficha es acotado: no aporta un modelo nuevo, sino un artefacto de despliegue experimental para el ecosistema Loom/hrx-system sobre ROCm. El propio autor lo etiqueta como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavía y hay que compilar `loom-serve` desde el commit indicado. Además, la tarjeta declara explícitamente que las mediciones de rendimiento y las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) no se han vuelto a medir en Strix Halo, por lo que no existe evidencia publicada de funcionamiento correcto.

El modelo subyacente se identifica por nombre como un Qwen4 de 35B de parámetros totales con 3B activos (arquitectura MoE presumible por la nomenclatura A3B), en una variante "UNCENSORED" derivada de un GGUF de `dealignai`. La licencia declarada es MIT. No hay pipeline, idiomas, ni métricas publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (nomenclatura A3B sugiere MoE; no confirmado en la informacion) |
| Parametros totales | 35B (segun el identificador del modelo; no confirmado en la informacion) |
| Parametros activos | 3B (segun el identificador del modelo; no confirmado en la informacion) |
| Longitud de contexto | 40.960 tokens por peticion (segun la tabla de features de la tarjeta) |
| Tipos de cuantizacion | Q4_K_M (unica variante empaquetada) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `weights.loom` + `tokenizer.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (gfx1151), via ROCm/hrx-system |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo subyacente más allá de lo que sugiere su nombre (`Qwen4-35B-A3B`): un transformer con mezcla de expertos de 35B parámetros totales y 3B activos por token. La tarjeta no documenta número de capas, dimensión oculta, número de expertos, ni detalles de atención. Tampoco se documenta el proceso de entrenamiento del modelo base: ni tokens de entrenamiento, ni composición del dataset, ni si hubo RLHF, DPO o alguna etapa de ajuste. La etiqueta "UNCENSORED" indica que la variante de `dealignai` ha eliminado o relajado los filtros de rechazo del modelo original, pero no se detalla la metodología empleada para ello.

Lo que sí describe la tarjeta es la capa de conversión: `loom-port` genera programas `.loom` a partir del GGUF `Qwen4-35B-A3B-Q4_K_M.gguf` (commit `0f8c356` del repositorio `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF`), produciendo kernels y un grafo de ejecución para el runtime Loom sobre ROCm/hrx-system. La tarjeta incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) cuya finalidad es verificar que la salida de Loom coincide con la de llama.cpp sobre el mismo GGUF, pero todas aparecen como "not yet re-measured" en Strix Halo. No hay innovaciones técnicas documentadas más allá de la propia conversión.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, según la tabla de features de la tarjeta.
- Salida máxima de 4.096 tokens por petición (preset `max_tokens`).
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia de que funcione.
- Razonamiento / thinking mode: estado "not determined"; la tarjeta menciona puertas `agent_think_off` y "reasoning effort" pero sin resultados.
- Decodificación especulativa: no aplicable en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene según la propia tarjeta.
- Entrada/salida de audio: no aplicable.
- Multilingüismo: no disponible; la tarjeta no lista idiomas.
- Concurrencia: 1 petición concurrente.
- Muestreo (`temperature`, `top_k`, `seed`, penalizaciones): estado "not determined".

## Casos de uso

- Evaluación del runtime Loom sobre AMD Strix Halo: el paquete sirve para probar la pila `hrx-loom` + `loom-serve` en gfx1151 con un modelo MoE de 35B en Q4_K_M, midiendo si la conversión de `loom-port` produce kernels correctos frente a la referencia de llama.cpp.
- Desarrollo de kernels y backends ROCm: los programas `.loom` generados y las puertas de corrección (`kernel_tests`, `kl`, `logits`) permiten a desarrolladores de hrx-system validar implementaciones de atención, MoE y muestreo contra implementaciones de referencia.
- Experimentación con modelos sin filtros de rechazo en entornos de investigación controlados: la variante UNCENSORED permite estudiar el comportamiento de un modelo con las salvaguardas relajadas, siempre que el investigador asuma la responsabilidad del contenido generado.
- Pruebas de integración con Lemonade: el flujo `lemonade pull` está documentado en la tarjeta, aunque el propio autor advierte que la versión publicada de Lemonade todavía no puede servir estos programas; sirve para preparar la integración futura.
- Benchmarking de latencia y throughput en APUs con memoria unificada: al tratarse de un MoE de 3B activos en Q4_K_M, es un candidato razonable para medir el rendimiento de Loom en un Ryzen AI Max+ 395, aunque las cifras de esta tarjeta están sin re-medir.
- Validación de tokenización y renderizado de chat: el paquete incluye `tokenizer.json` y `llm_config.json`, útiles para comparar el renderizado de prompts y la reutilización de historial frente a llama.cpp (puerta `agent`).
- Despliegue local de un asistente conversacional en un equipo con Strix Halo: una vez compilado `loom-serve` desde el commit indicado, el endpoint HTTP local permite integrar el modelo en aplicaciones de chat con contexto de hasta 40.960 tokens y una sola petición concurrente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La tarjeta incluye una sección "Performance vs llama.cpp" para Strix Halo (gfx1151) que indica literalmente que "the results for this package are not yet re-measured". Todas las puertas de corrección de la tabla `Correctness` aparecen como "not yet re-measured". No hay cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta. Por el tamaño del checkpoint (35B parámetros en Q4_K_M, aproximadamente 4,5 bits por peso), el peso del modelo ronda los 20 GB, aunque la cifra exacta no se publica.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) es el único hardware mencionado en la tarjeta.
- GPU consumer: no hay datos para RTX 4090, A100, H100 ni otras GPU; el runtime Loom documentado aquí es específico de AMD/ROCm.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o vía Lemonade con `lemonade pull loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom` (pendiente de compatibilidad con la versión publicada).
- Flags recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, usa CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: no disponible; las mediciones están sin re-medir.

## Comparativa con modelos similares

No hay datos de rendimiento publicados para este paquete, por lo que la comparativa se limita a parámetros y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom` | 35B totales / 3B activos (segun nombre) | 40.960 tokens | Sin datos (puertas sin re-medir) | MIT | Paquete Loom en HF; runtime draft |
| `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` | 35B totales / 3B activos (segun nombre) | no disponible | No disponible | no disponible en la informacion | GGUF en HF; es el checkpoint base |
| Qwen4-35B-A3B (modelo original, si existe) | 35B totales / 3B activos (segun nombre) | no disponible | No disponible | no disponible en la informacion | No verificado en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento con alternativas como Mixtral 8x7B, DeepSeek-MoE o Qwen3-MoE; cualquier comparación numérica sería inventada.

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay garantía publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: la sección de performance frente a llama.cpp en Strix Halo está vacía.
- Tool calling y thinking mode sin determinar: la tarjeta marca ambos como "not determined".
- Sin soporte de imagen en Loom, aunque el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición simultánea.
- Salida máxima de 4.096 tokens por petición.
- Modelo "UNCENSORED": la variante elimina o relaja los filtros de rechazo del modelo original, lo que implica riesgo de generar contenido inapropiado o dañino; no es adecuado para aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo de alucinación: no evaluado; no hay datos de benchmarks ni de comportamiento en dominios factuales.
- Idiomas soportados: no disponibles; no se puede asumir buen rendimiento en castellano.
- Licencia MIT declarada por el autor del paquete, pero la licencia del modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF` no se detalla en la información proporcionada; conviene verificar la cadena de licencias antes de uso comercial.
- Sesgos conocidos: no documentados en la información disponible.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/loom-draft/dealignai-Qwen4-35B-A3B-UNCENSORED-loom
- Checkpoint base GGUF: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Herramienta loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de búsqueda web devueltos corresponden a Loom (la herramienta de grabación de pantalla) y a la marca de ropa Loom, y no guardan relación con el runtime Loom para modelos de lenguaje descrito en esta ficha; se han descartado.
