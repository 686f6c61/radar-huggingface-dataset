# loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom

## Resumen

`loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.6-35B-A3B-uncensored-heretic.i1-Q4_K_M.gguf`, publicado por el usuario `mradermacher`. El modelo subyacente es un Qwen3.6 de 35.000 millones de parámetros totales con 3.000 millones activos (arquitectura Mixture-of-Experts), afinado para eliminar restricciones de contenido ("uncensored-heretic") y cuantizado a Q4_K_M.

El paquete no contiene pesos nuevos: reproduce el GGUF original como programas Loom ejecutables sobre el runtime `hrx-loom`/`loom-serve` para GPUs AMD (en concreto, Strix Halo / gfx1151). Su relevancia es de infraestructura: permite servir el modelo con una API compatible con OpenAI (`/v1/chat/completions`) en hardware AMD mediante el stack ROCm y Lemonade, en lugar de llama.cpp.

El repositorio se publicó el 15 de diciembre de 2026, tiene 0 descargas, 0 likes y un tamaño de 0,0 GB, y se marca explícitamente como "draft runtime": las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlo sin recompilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, heredada de Qwen3.6 (detalle de capas no disponible) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones, segun el sufijo A3B) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF i1) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas Loom (`.loom`, `weights.loom`) |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Modelo base | `mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF` |
| Generador | loom-port `40c6eb6cf9`, contra ROCm/hrx-system `4804a0259e` |
| Esquema de tarjeta | `loom-card/3` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.6-35B-A3B: un transformer con mezcla de expertos de 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente. Sobre esa base se aplicó un ajuste fino de tipo "uncensored/heretic" (eliminación de rechazos y filtros de contenido) y posteriormente una cuantización i1 a Q4_K_M en formato GGUF, realizada por `mradermacher`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación de este repositorio no está en el modelo sino en el empaquetado: `loom-port` traduce el GGUF a programas Loom (kernels generados y un `model.json` con los ficheros fuente fijados por sha256) que `loom-serve` ejecuta sobre AMD GPU mediante ROCm. El paquete incluye `tokenizer.json`, `llm_config.json`, `info.json` y `REPORT.md` con la metodología de medida. No se aplican decodificación especulativa ni "reasoning effort" (marcados como no aplicables).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Razonamiento y modo "thinking": estado no determinado en la tarjeta del paquete (el modelo base Qwen3.6 lo soporta; el paquete Loom no lo verifica).
- Tool calling / function calling: estado no determinado.
- Capacidades de agente multi-turno: existen gates de corrección (`agent`, `agent_think_off`) definidos, pero sin mediciones registradas.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene (gate `vision` definido, sin medir).
- Entrada/salida de audio: no aplicable.
- Multilingüe: no disponible (no se listan idiomas en la ficha).
- Muestreo configurable (temperature, top_k, seed, min_p, penalizaciones): estado no determinado.
- Contexto de hasta 40.960 tokens por petición y hasta 4.096 tokens de salida.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: desplegar el modelo con `loom-serve` o Lemonade y exponer una API compatible con OpenAI para un asistente conversacional en estación de trabajo, aprovechando el formato MoE (3B activos) para mantener el coste por token bajo en hardware de consumo.
- Sustitución de llama.cpp en pipelines ROCm: equipos que ya sirven GGUF en GPUs AMD pueden migrar a Loom para obtener kernels generados específicos y comparar latencia y fidelidad de logits frente a la referencia de llama.cpp (gates `golden`, `compare`, `kl`).
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, resumir o extraer información de informes, contratos o transcripciones de hasta ~30.000 palabras en una sola pasada.
- Generación de texto sin filtros de contenido en entornos de investigación: el ajuste "uncensored-heretic" permite estudiar respuestas sin rechazos en tareas de red teaming, evaluación de sesgos o generación creativa, siempre asumiendo los riesgos de seguridad asociados.
- Prototipado de agentes con tool calling: aunque el soporte no está verificado, la API OpenAI y el gate `agent` previsto permiten integrar el modelo en bucles multi-turno con herramientas una vez validado el comportamiento.
- Evaluación comparativa de runtimes: usar los gates de corrección (`kernel_tests`, `sampling`, `logits`, `consistency`, `decision`) para medir la equivalencia numérica de Loom frente a llama.cpp sobre el mismo GGUF.
- Inferencia en un único equipo con 1 petición concurrente: adecuado para uso personal o demos, no para servicios con múltiples usuarios simultáneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y todos los gates de corrección aparecen como "not yet re-measured". Tampoco hay datos de MMLU, HumanEval, GSM8K ni similares para el modelo base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa para un GGUF Q4_K_M de 35B totales, el peso de los pesos ronda los 20-22 GB; el paquete Loom usa un pool de memoria fijo (`--pool_backing=fixed`) cuyo tamaño no se detalla.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan otras GPU.
- GPU recomendadas: no disponible (el paquete está generado contra ROCm/hrx-system y no se documenta compatibilidad con A100, H100 ni RTX 4090).
- Cabe en GPU de consumo: Strix Halo es un APU con memoria unificada; no hay confirmación para GPUs de consumo discretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y `loom-fetch` para descargar el paquete. Requiere recompilar `loom-serve` desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` mientras no exista una release de hrx-loom con esa revisión.
- Latencia y throughput: no disponible. La tarjeta menciona que las mediciones de rendimiento usan `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU), pero no publica cifras.
- Concurrencia: 1 petición simultánea.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, las alternativas directas serían otros empaquetados del mismo GGUF (por ejemplo, el propio `mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF` servido con llama.cpp) y otros modelos MoE de tamaño similar; sin embargo, no hay cifras verificables para comparar parámetros activos, contexto, rendimiento ni latencia.

| Modelo | Parametros | Contexto | Licencia | Runtime |
|---|---|---|---|---|
| Este paquete (Loom) | 35B / 3B activos | 40.960 tokens | MIT | loom-serve / Lemonade |
| GGUF base de mradermacher | 35B / 3B activos | no disponible | MIT (heredada) | llama.cpp |
| Alternativas MoE similares | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Runtime en estado draft: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir el paquete sin recompilar `loom-serve` desde un commit concreto de `loom-port`; el flujo de instalación documentado puede fallar tal cual.
- Sin evidencia de corrección: todos los gates (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured", por lo que no hay garantía publicada de equivalencia con llama.cpp.
- Sin mediciones de rendimiento: no hay cifras de latencia ni throughput en Strix Halo para este paquete.
- Concurrencia limitada a 1 petición: no apto para servicios multiusuario sin escalado horizontal.
- Salida máxima de 4.096 tokens por petición: puede truncar respuestas largas o razonamientos extensos.
- El ajuste "uncensored-heretic" elimina filtros de seguridad: mayor riesgo de contenido dañino, sesgado o inapropiado; no recomendado en producción orientada al público sin moderación adicional.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluaciones publicadas de fidelidad factual para esta variante.
- Idiomas soportados no documentados: no se puede asumir un buen rendimiento multilingüe sin evaluarlo.
- Entrada de imagen no soportada en Loom aunque el modelo upstream la tenga: la capacidad multimodal queda deshabilitada en este empaquetado.
- Tool calling y modo thinking sin verificar: no deben asumirse en producción hasta validar los gates correspondientes.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base y del ajuste fino antes de uso comercial.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día: sin comunidad ni soporte verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Qwen3.6-35B-A3B-uncensored-heretic-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Qwen3.6-35B-A3B-uncensored-heretic-i1-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (instalación): https://lemonade-server.ai/docs/guide/install/
- Los resultados de búsqueda web devueltos corresponden a Loom (herramienta de grabación de vídeo) y a la marca de ropa Loom, sin relación con este paquete.
