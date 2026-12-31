# MrFadiAi/strata-sm89-sdraft

## Resumen

strata-sm89-sdraft es un árbol modificado del motor de inferencia Strata (MIT, commit base `bf17265`, rama `muse-glimmer15-sm86`) que implementa "sdraft": decodificación especulativa cuyo paso de aceptación/rechazo reproduce de forma exacta la decodificación *muestreada* (no solo greedy). El repositorio lo publica el usuario MrFadiAi y está orientado a GPU de clase RTX 40 (arquitectura compute capability sm_89), con resultados medidos sobre un RTX 4080 de 16 GB sirviendo el modelo Muse-Glimmer-1.5-30B cuantizado en GSQ-RCO IQ3_XXS junto a un drafter DFlash Q4_K.

No es un modelo de pesos en sí, sino un *fork* de motor más su tooling, parches, recetas de compilación y "receipts" (evidencias de medición). Su relevancia está en que demuestra decodificación especulativa exacta a temperaturas de chat en hardware de consumo: hasta 4x de velocidad de decodificación (161 tok/s frente a 40 tok/s en serial) manteniendo una paridad de calidad verificada de 18/20 en una puerta MATH a temperatura 1.0. Incluye además mediciones de escalado de contexto (128K, 512K y 1M tokens), receta para Tundra en Windows nativo (85 tok/s sin WSL) y un parche para fusionar el adaptador "Thinkingless" directamente en el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (fork del motor de inferencia Strata; tecnica de speculative sampling / decodificacion especulativa) |
| Parametros totales | No disponible (el repo no contiene pesos de modelo; modelo objetivo: Muse-Glimmer-1.5-30B) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1M tokens medido en el fork del motor (512K sin compromisos, 128K y 512K en tarjeta; 1M con spill de KV a RAM) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) para el modelo objetivo; Q4_K para el drafter DFlash; Q8_0 tras fusión del adaptador |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo y drafter); el repo distribuye codigo, parches y recetas, no pesos |

## Arquitectura y entrenamiento

El componente técnico central es la construcción de *speculative sampling* estándar (Leviathan et al. 2023): con distribución objetivo `p` y distribución del drafter `q`, se acepta el borrador con probabilidad `min(1, p/q)` y se añade la distribución residual `(p - q)+` a la propuesta. El trabajo del repositorio consiste en hacer que un motor con CUDA graphs fusionados respete esto de extremo a extremo: paridad de logits crudos, semántica de fronteras top-k / min_p / top-p idéntica al muestreador serial, residuales restringidos al soporte del muestreador serial, una ruta correcta para temperatura 0 y un espejo en tiempo de walk para que el paso de verificación lea el pool de candidatos del momento del borrado. Los detalles están en `PATCHES.md`.

Sobre entrenamiento no hay datos: no es un modelo entrenado, sino un motor. El repositorio documenta además dos cambios de configuración relevantes: la compilación nativa de Tundra para sm_89 (v0.2.0-dev `main` más los PR de Ada #5–#8) que corrige los binarios de Windows publicados (que embeben cubins sm_86 en sm_89 y producen decodificación basura), y un script `patch_gguf.py` que fusiona el adaptador Thinkingless (edición rank-1 sin entrenamiento, 11 sitios de atención) directamente sobre el GGUF IQ3_XXS, requantizando a Q8_0 solo los 11 tensores afectados. Un hallazgo destacable es el bug de `memcpy(cands.data(), wsnap.c, sizeof(cands))`, donde `sizeof` de un `std::vector` devuelve 24 bytes en lugar de los 1920 bytes del pool, provocando aceptación automática silenciosa de todos los borradores y colapso de calidad.

## Capacidades

- Decodificación especulativa exacta a temperatura 0, 0.8 y 1.0, con paridad de logits y de semántica de muestreo respecto al muestreador serial.
- Aceleración de decodificación de hasta 4x en presiones de chat (161 tok/s frente a 40 tok/s en un RTX 4080 16 GB).
- Decodificación especulativa "nunca más lenta" en greedy (253.8 → 260.6 tok/s).
- Acoplamiento de temperatura del drafter y del objetivo (draft-temp decoupling) para prosa a temperatura 0.8: 57.4 → 78.5 tok/s (+37%).
- Contexto escalable con mediciones reales de TTFT, throughput, picos de VRAM/RAM y recall de aguja a 10% y 90% de profundidad hasta 1M tokens.
- Recuperación exacta de aguja (needle) a 128K, 512K y 1M tokens en el banco de escalado.
- Reducción de tokens de razonamiento mediante el adaptador Thinkingless fusionado: −35.8% de tokens y −25% de tiempo de pared, con velocidad de decodificación sin cambios y 4/4 tareas verificadas sin errores.
- Receta de compilación y ejecución nativa en Windows (sin WSL) para RTX 40-series.
- Capacidades multimodales (visión activada en la receta de Tundra) y ventana objetivo de 262K en la configuración de Windows.
- Tool calling / function calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat interactivo en GPU de consumo: en un RTX 4080 16 GB, con Muse-Glimmer IQ3_XXS más drafter DFlash Q4_K, la decodificación a temperatura 1.0 pasa de 40 a 161 tok/s, lo que hace viable atender concurrencia baja con latencias percibidas aceptables sin GPUs de datacenter.
- Razonamiento largo sin truncamiento: el paso de verificación con espejo en tiempo de walk hace que un ítem de razonamiento largo (5353 tokens) se complete íntegro, frente a truncamientos o caídas en la ruta serial; útil para pipelines de generación de código con planes extensos.
- Carga con contexto muy largo en una sola tarjeta: con 512K tokens el motor lee 500K en 623 s, decodifica a 84 tok/s con recall perfecto y todo en VRAM; adecuado para análisis de repositorios, resúmenes de documentación interna o revisión de contratos extensos.
- Casos de contexto de 1M tokens con presupuesto de 16 GB: el spill de KV a RAM permite leer 1.000.784 tokens en 11 h 13 m con recall exacto y 22.3/32 GB de RAM; realista para procesos batch nocturnos sobre corpus completos, no para uso interactivo.
- Despliegue en Windows nativo para estaciones de trabajo con RTX 40: la build de Tundra para sm_89 sirve 78.6–85.1 tok/s con 262K de contexto y visión activada, casi el doble del fork con WSL; encaja en equipos de desarrollo Windows sin virtualización.
- Reducción de coste de razonamiento en producción: fusionar el adaptador Thinkingless en el GGUF reduce los tokens de razonamiento un 35.8% y el tiempo de pared un 25% sin tocar la velocidad de decodificación, útil para cargas con modo de esfuerzo alto/xhigh donde el coste dominante son los tokens de pensamiento.
- Auditoría y reproducción de resultados de inferencia: el repositorio publica parches, recetas y mediciones (`PATCHES.md`, `docs/CONTEXT-SCALING.md`, `docs/THINKINGLESS.md`), lo que permite a un equipo reproducir las cifras antes de adoptar la técnica en su propio motor.

## Benchmarks y rendimiento

Resultados publicados por el autor en un RTX 4080 16 GB con Muse-Glimmer-1.5-30B GSQ-RCO IQ3_XXS y drafter DFlash Q4_K:

| Metrica | Serial (sin drafting) | sdraft (este repo) |
|---|---|---|
| Puerta de calidad MATH-20, temp 1.0 | 18/20 | 18/20 (identico, mismos fallos) |
| Finalizacion de item de razonamiento largo | truncado / crash | completa (5353 tok) |
| Velocidad de decodificacion agregada, temp 1.0 | 40 tok/s | 161 tok/s (4x) |
| Velocidad de decodificacion greedy | 253.8 tok/s | 260.6 tok/s |
| Velocidad de prosa, temp 0.8 (draft-temp decoupling) | 57.4 tok/s | 78.5 tok/s (+37%) |

Metrica adicional sobre contexto (build nativa de Tundra, misma tarjeta):

| Escenario | TTFT / lectura | Decodificacion | Recall |
|---|---|---|---|
| 128K completo | no disponible | 164 tok/s | exacto salvo anomalia no monotona a 128K exacto |
| 512K | 623 s para 500K | 84 tok/s | perfecto |
| 1M | 11 h 13 m para 1.000.784 tokens | no disponible | exacto (22.3/32 GB RAM) |

Resultado de la fusion Thinkingless en el GGUF propio (4 tareas de bake-off frente a un control solo upcast): −35.8% de tokens de pensamiento, −25% de tiempo de pared, velocidad de decodificacion sin cambios.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para servir Muse-Glimmer-1.5-30B IQ3_XXS más drafter Q4_K: encaja en 16 GB (medido en RTX 4080 16 GB); a 512K de contexto el montaje es "todo en tarjeta"; a 1M hay spill de KV a RAM con pico de 22.3/32 GB de RAM del sistema.
- GPU objetivo de la tecnica: arquitectura sm_89 (RTX 40-series). Los binarios Tundra publicados con cubins sm_86 fallan en sm_89 (decodificacion basura, tokens a cero con el drafter), por lo que la build debe compilarse nativamente para sm_89.
- Cabe en consumer GPU: sí, en RTX 4080 16 GB; el autor no publica mediciones en otras tarjetas de consumo ni en A100/H100.
- Opciones de despliegue: motor Strata (fork con sdraft), binarios Tundra (nativa en Windows sin WSL o vía WSL), con soporte de CUDA graphs fusionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 161 tok/s de decodificacion a temp 1.0, 260.6 tok/s en greedy, 78.5 tok/s en prosa a temp 0.8, 84 tok/s a 512K de contexto y 164 tok/s a 128K completo; 623 s de lectura para 500K tokens.
- Contexto en la receta Windows nativa: 262K con visión activada, 78.6–85.1 tok/s (casi 2x el fork con WSL).

## Comparativa con modelos similares

| Aspecto | strata-sm89-sdraft (Strata +sdraft) | Swift (Qwen4-35B-A3B sobre la misma tarjeta) | Strata upstream (sin sdraft) |
|---|---|---|---|
| Tipo | Fork de motor con speculative sampling exacto | Receta de servicio alternativa (repo hermano) | Motor base MIT (rama muse-glimmer15-sm86) |
| Parametros / pesos | No aplica (modelo objetivo 30B) | No disponible | No aplica |
| Velocidad de decodificacion (RTX 4080 16 GB) | 161 tok/s @ temp 1.0 | no disponible en la informacion | 40 tok/s @ temp 1.0 (serial) |
| Calidad MATH-20 @ temp 1.0 | 18/20 | no disponible | 18/20 |
| Contexto | Hasta 1M con spill a RAM | no disponible | no disponible |
| Licencia | MIT | no disponible | MIT |
| Disponibilidad | publico (GitHub + Hugging Face) | publico (GitHub + Hugging Face) | publico (GitHub) |

El autor publica una comparación cara a cara completa con Swift en `docs/swift-vs-muse.html`; las cifras concretas de esa comparación no están en la información proporcionada.

## Limitaciones y advertencias

- No contiene pesos: el repositorio es código, parches y recetas; no se puede ejecutar sin bajar Muse-Glimmer-1.5-30B, el drafter DFlash y el motor Strata.
- El modelo objetivo está medido a 30B en IQ3_XXS, cuantización de 3 bits con degradación de calidad no evaluada por el autor más allá de la puerta MATH-20.
- Anomalía de recall no monótona exactamente a 128K de contexto, reproducida con KV en fp16 (por tanto no atribuible a cuantización de KV); hay un reporte pendiente upstream.
- La puerta de calidad publicada es de 20 ítems (MATH-20): muestra pequeña, insuficiente como evidencia estadística robusta.
- El adaptador Thinkingless no se aplica con `--lora` porque el build de Tundra no lo soporta y el checkpoint BF16 fusionado ocupa 55.5 GB; la fusión obliga a requantizar 11 tensores a Q8_0 y no se ha verificado exhaustivamente fuera de las 4 tareas de bake-off.
- Los binarios Tundra publicados para Windows están roto en RTX 40-series (cubins sm_86 sobre sm_89): es necesario compilar con `-DTUNDRA_MODULAR=OFF` y el target explícito `strata-glimmer`.
- El escenario de 1M de contexto requiere más de 11 horas de lectura y spill a RAM: no es viable para cargas interactivas.
- Sesgos idiomáticos y de dominio: no disponible; el autor no publica evaluación multilingüe ni lista de idiomas.
- Licencia MIT para el código del fork, pero el uso comercial está sujeto además a las licencias de Muse-Glimmer-1.5-30B, del drafter DFlash y del adaptador Thinkingless (Apache 2.0 este último), que no se detallan en la información disponible.
- Riesgo de alucinación del modelo servido: no evaluado en la información disponible; el fork mejora la fidelidad de muestreo respecto al muestreador serial, pero no cambia la calidad intrínseca del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MrFadiAi/strata-sm89-sdraft
- Strata engine (upstream, MIT): https://github.com/alesha-pro/Strata
- Repo hermano Swift/Qwen (GitHub): https://github.com/MrFadiAi/qwen4-35b-a3b-16gb-recipe
- Repo hermano Swift/Qwen (Hugging Face): https://huggingface.co/MrFadiAi/qwen4-35b-a3b-16gb-recipe
- Issue upstream Tundra #15: https://github.com/alesha-pro/Tundra/issues/15
- PR upstream Tundra #19: https://github.com/alesha-pro/Tundra/pull/19
- Adaptador Muse-Glimmer-1.5-30B-Thinkingless: https://huggingface.co/Ash-Eriga/Muse-Glimmer-1.5-30B-Thinkingless
- Ficheros internos del repo citados en la model card: `PATCHES.md`, `docs/TUNDRA-WINDOWS.md`, `docs/CONTEXT-SCALING.md`, `docs/context-scaling-dashboard.html`, `docs/swift-vs-muse.html`, `docs/THINKINGLESS.md`, `scripts/patch_gguf.py`
