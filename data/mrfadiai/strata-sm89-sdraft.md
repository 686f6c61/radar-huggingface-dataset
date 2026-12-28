# MrFadiAi/strata-sm89-sdraft

## Resumen

`MrFadiAi/strata-sm89-sdraft` es un repositorio de motor de inferencia, no un conjunto de pesos de modelo. Consiste en un árbol modificado del motor Strata (MIT, commit base `bf17265`, rama `muse-glimmer15-sm86`) que añade "sdraft": decodificación especulativa cuyo paso de aceptación/rechazo reproduce exactamente la decodificación *muestreada* (no solo greedy) para Muse-Glimmer-1.5-30B en GPU de la clase RTX 40 (sm_89). Lo publica MrFadiAi el 28 de diciembre de 2026 con licencia MIT y cero descargas en el momento de la consulta.

El problema que resuelve es la brecha entre la matemática del speculative sampling (Leviathan et al. 2023) y su implementación real en un motor con CUDA graphs fusionados: paridad de logits brutos, semántica de fronteras top-k/min_p/top-p idéntica al sampler serie, residuales restringidos al soporte del sampler serie, ruta correcta para temperatura 0 y un espejo en tiempo de recorrido para que el paso de verificación lea el pool de candidatos del momento de redacción. Según las cifras del autor, en una RTX 4080 16GB con Muse-Glimmer-1.5-30B GSQ-RCO IQ3_XXS y un drafter DFlash Q4_K, el rendimiento pasa de 40 tok/s a 161 tok/s (4x) en decodificación agrupada a temperatura 1.0, manteniendo 18/20 en un gate de matemáticas con los mismos fallos.

Es relevante ahora porque incluye el diagnóstico completo de un fallo de corrupción aparente de memoria GPU que en realidad era un `memcpy` con `sizeof(std::vector)` (24 bytes en lugar de los 1920 bytes del pool), además de la tubería de destilación del drafter y los recibos en bruto de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia C++/CUDA sobre Strata; decodificación especulativa (sdraft) para transformer Muse-Glimmer-1.5-30B |
| Parametros totales | No aplica al repositorio (el modelo objetivo, Muse-Glimmer-1.5-30B, tiene 30B según su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (modelo) y Q4_K (drafter DFlash); packs de pesos int4 empaquetados incluidos en el paquete de modelos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No distribuidos en este repositorio; GGUF (obtenidos de `alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata` o `ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF`) |

## Arquitectura y entrenamiento

El repositorio contiene `engine/` (árbol glimmer15 completo en C++/CUDA más scripts de servicio, con las modificaciones respecto al base `bf17265`), `tools/` (`gguf_replay.py` y la tubería de destilación del drafter: volcado, proyección y entrenamiento), `scripts/` (`build_glimmer.sh` y `serve_glimmer.sh` con modos `serial`, `sdraft`, `gate`, `serial-dump` y `sdraft-dump`), `results/` (recibos JSON y tablas oficiales de benchmark) y `docs/` (`DISTILLATION.md`, `IMATRIX_GAP.md`, `RECEIPTS.md`).

La innovación técnica es el sdraft: con distribución objetivo `p` y distribución del drafter `q`, se acepta el borrador con `min(1, p/q)` y se añade el residual `(p − q)+` a la propuesta, la construcción estándar de speculative sampling. El trabajo del autor está en que el motor fusionado con CUDA graphs lo respete de extremo a extremo. No se documentan datos de entrenamiento del modelo objetivo ni procesos de RLHF/DPO en la información disponible; la destilación del drafter se intentó pero no superó al drafter de serie en el gate real, y se publica como herramienta más resultado negativo.

## Capacidades

- Decodificación especulativa exacta con muestreo estocástico: la ruta con borrador reproduce las mismas respuestas que el muestreo serie; el gate MATH-20 a temperatura 1.0 da 18/20 en ambos modos con los mismos ítems erróneos.
- Decodificación greedy: 253,8 tok/s en serie frente a 260,6 tok/s con sdraft (nunca más lento).
- Rendimiento a temperatura de chat: 161 tok/s agrupados a temperatura 1.0 frente a 40 tok/s en serie (4x) en RTX 4080 16GB.
- Separación de temperatura del drafter respecto de la petición (`GLIMMER_DRAFT_TEMP`, 0.35 recomendado): prosa a temperatura 0.8 pasa de 57,4 a 78,5 tok/s (+37%).
- Elementos de razonamiento largo: un ítem de razonamiento largo que en serie se truncaba o fallaba completa con sdraft (5353 tokens).
- Servidor compatible con OpenAI en el puerto 8090 con modelo `muse-glimmer`.
- Interruptores de diagnóstico: `GLIMMER_NO_SAMPLED_DRAFT=1` (modo serie), `GLIMMER_SDUMP*`, `GLIMMER_HEADDUMP` y puntos de control `WATCH` compilados.
- Tool calling, capacidades de agente, visión, audio y multilingüismo: no disponible en esta información.

## Casos de uso

- Servicio de chat estocástico de baja latencia en una sola GPU: con sdraft y un drafter DFlash Q4_K, una RTX 4080 de 16GB pasa de 40 a 161 tok/s a temperatura 1.0, lo que hace viable la atención conversacional interactiva sobre un modelo de 30B cuantizado a IQ3_XXS.
- Razonamiento largo en un solo ítem: el modo con borrador completa una respuesta de 5353 tokens que el modo serie trunca o hace fallar, adecuado para cadenas de pensamiento extensas con presupuesto de tokens alto.
- Integración con clientes OpenAI: el servidor expone un endpoint compatible con OpenAI en el puerto 8090, de modo que se puede conectar a SDKs y orquestadores existentes sin adaptadores.
- Diagnóstico de motores especulativos propios: los modos `serial-dump` y `sdraft-dump`, junto con los puntos `WATCH` y `GLIMMER_SDUMP*`, permiten comparar volcados de logits y pools de candidatos entre la ruta serie y la ruta con borrador.
- Reproducción de resultados: `results/` contiene los recibos JSON y las tablas oficiales, y `scripts/serve_glimmer.sh gate` fija la configuración limpia del gate para repetir los 18/20 de MATH-20.
- Reentrenamiento del drafter: `tools/` incluye `gguf_replay.py` y la tubería de volcado, proyección y entrenamiento para quien quiera intentar un drafter propio (con el aviso de que el intento del autor no superó al de serie).
- Generación de prosa a temperatura intermedia: con la temperatura del drafter separada de la petición (0.35) se obtiene un +37% a temperatura 0.8, útil en escritura asistida o generación de contenido largo.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 4080 16GB con Muse-Glimmer-1.5-30B GSQ-RCO IQ3_XXS y drafter DFlash Q4_K:

| Metrica | Serie (sin borrador) | sdraft |
|---|---|---|
| Gate de calidad MATH-20, temp 1.0 | 18/20 | 18/20 (idéntico, mismos errores) |
| Completado de ítem de razonamiento largo | truncado/fallo | completa (5353 tokens) |
| Velocidad agrupada, temp 1.0 | 40 tok/s | 161 tok/s (4x) |
| Velocidad greedy | 253,8 tok/s | 260,6 tok/s |
| Prosa, temp 0.8 (temperatura del drafter separada) | 57,4 tok/s | 78,5 tok/s (+37%) |

## Requisitos de hardware

- GPU x86_64 de la clase RTX 40 (sm_89); la configuración de referencia es una RTX 4080 de 16GB.
- Entorno: WSL2 con Ubuntu, CUDA 13 a nivel de usuario (`~/cuda13`), OpenSSL 3.4.1 (`~/openssl-local`) y un entorno virtual de Python con las dependencias fijadas del motor.
- Compilación: `bash scripts/build_glimmer.sh` con cmake y ninja, `GLIMMER_GGUF=ON` y `sm_89`.
- Paquete de modelos de unos 30 GiB (vector de rechazo, todos los cuantos GGUF GSQ-RCO, drafter DFlash, mmproj y packs de pesos int4 empaquetados), descargado de `alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata` y enlazado simbólicamente en `~/models/strata_pack` y `~/models/gsq-rco-gguf`.
- Despliegue: motor propio (`scripts/serve_glimmer.sh` con modos `serial`, `sdraft`, `gate`, `serial-dump`, `sdraft-dump`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Motor de una sola petición; el batching continuo existe en el proyecto base pero no se ha probado aquí.
- Latencia y throughput: 161 tok/s a temp 1.0, 260,6 tok/s greedy y 78,5 tok/s en prosa a temp 0.8, todos en RTX 4080 16GB.

## Comparativa con modelos similares

| Aspecto | strata-sm89-sdraft | Strata base (bf17265) | vLLM / TGI (referencia general) |
|---|---|---|---|
| Naturaleza | Motor modificado con sdraft | Motor base con speculative decoding estándar | Servidores de inferencia generalistas |
| Muestreo especulativo exacto (no solo greedy) | Sí, con paridad verificada en gate | No documentado | No disponible para este análisis |
| Rendimiento en RTX 4080 16GB, temp 1.0 | 161 tok/s | No disponible | No disponible |
| Licencia | MIT | MIT | Apache 2.0 / otros según proyecto |
| Modelo objetivo | Muse-Glimmer-1.5-30B (Apache 2.0, linaje Qwen4 según card) | Igual | Cualquiera |
| Batching continuo | Existe upstream, no probado | Existe upstream | Sí |

## Limitaciones y advertencias

- El repositorio no incluye los pesos: son un paquete externo de ~30 GiB, y las rutas están fijadas en `scripts/serve_glimmer.sh`, por lo que hay que enlazarlas o editar el script.
- La ganancia en greedy o temperatura 0 es marginal (+2,7%): el caso peor para un drafter es el emparejamiento por argmax; el beneficio grande está en temperaturas muestreadas.
- La destilación del drafter en `tools/` no superó al drafter de serie en el gate real; se publica como resultado negativo.
- Motor de una sola petición; el batching continuo no está validado en este árbol.
- Solo se verifican GPU sm_89 (RTX 40); no hay datos para otras arquitecturas.
- Dependencia de un entorno muy concreto: WSL2, CUDA 13 a nivel de usuario, OpenSSL 3.4.1 y dependencias de Python fijadas.
- No hay datos públicos de sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinación en esta información; el gate de matemáticas de 20 ítems es una muestra pequeña.
- El modelo objetivo se distribuye con la etiqueta "Uncensored", lo que implica que no se ha aplicado un filtrado de seguridad estándar: conviene auditar salidas en producción.
- Licencia del motor MIT sin restricciones comerciales; hay que verificar por separado las licencias de Muse-Glimmer-1.5-30B (Apache 2.0 según la card) y del drafter DFlash (pesos Apache 2.0, herramientas MIT).

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/MrFadiAi/strata-sm89-sdraft
- Motor Strata (proyecto base): https://github.com/alesha-pro/Strata
- Paquete de modelos: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Cuantos GGUF y drafter (repositorio solo de cuantos): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Repositorio hermano (receta Swift/Qwen): https://github.com/MrFadiAi/qwen4-35b-a3b-16gb-recipe y https://huggingface.co/MrFadiAi/qwen4-35b-a3b-16gb-recipe
