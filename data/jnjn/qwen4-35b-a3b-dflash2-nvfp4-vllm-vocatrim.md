# jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim

## Resumen

`jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim` es un checkpoint de borrador (*draft*) para decodificacion especulativa DFlash2 sobre el modelo objetivo Qwen4-35B-A3B, publicado por el usuario jnjn. No es un modelo autonomo: propone tokens en paralelo que el modelo objetivo verifica, de modo que se acelera la generacion sin alterar la distribucion de salida del modelo grande. El repositorio combina el checkpoint del borrador con un plugin necesario para servirlo con vLLM.

La build es local y especifica para vLLM (no SGLang) sobre NVIDIA DGX Spark (GB10, SM121a). Frente a la tarjeta upstream `RadixArk/Qwen4-35B-A3B-Dflash2`, el autor aplica tres cambios: cuantizacion NVFP4 (`W4A16_NVFP4`, group_size 16) en las capas transformer del borrador, recorte de vocabulario del borrador de 248320 a 98304 entradas con un tensor `d2t` de remapeo y re-cuantizacion de la `lm_head` a NVFP4 en la version v0.4 (2026-12-11). El repositorio ocupa 2.0 GB en total y acumula 563 descargas y 1 like en el momento de la consulta.

Su relevancia es practica: en GPUs con memoria limitada, el borrador cuantizado y con vocabulario recortado reduce la huella de memoria del componente especulativo (el fichero del borrador pasa de 665 MiB a 575 MiB entre v0.3 y v0.4) manteniendo la consistencia de logits con la cabeza cuantizada del modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa `DFlash2DraftModelVocaTrimJ` (config.json); modelo objetivo Qwen4-35B-A3B con arquitectura declarada `Qwen4Exp` segun los hooks del plugin |
| Parametros totales | No disponible (el alcance del recuento de parametros de la model card no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 `W4A16_NVFP4` (FP4 E2M1, group_size 16, escalas de grupo FP8-E4M3 y escala global FP32) en capas del borrador y en la `lm_head` desde v0.4; MXFP8 (E4M3, group_size 32) en la `lm_head` de la v0.3, ya superada |
| Idiomas soportados | No disponible (no se indica; el soporte linguistico depende del modelo objetivo Qwen4-35B-A3B) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria declarada: vllm) |

Detalles de formato de la `lm_head` en v0.4: `uint8 [98304, 1024]` empaquetado, escalas `float8_e4m3fn [98304, 128]` y escala global `float32 [1]`. Vocabulario del borrador: 98304 entradas sobre las 248320 del objetivo; se conservan las filas base BPE `[0, 98028)` y el rango especial final `[248044, 248320)`, y se elimina el bloque intermedio `[98028, 248044)` (150016 ids). El tensor `d2t` (int64, longitud 98304, estrictamente creciente, rango `[0, 248319]`) remapea los ids recortados a los ids completos del objetivo.

## Arquitectura y entrenamiento

El checkpoint corresponde a un borrador DFlash2 para el objetivo Qwen4-35B-A3B, con cinco capas transformer de borrador (la model card se corta en "5 caus..."), cuantizadas en NVFP4 en lugar de BF16. El borrador no incluye embedding, cabeza de salida, tokenizador ni plantilla de chat: el despliegue necesita el modelo objetivo, que los aporta. El recorte de vocabulario del borrador y el tensor `d2t` se anaden a ese esquema para reducir el coste de la cabeza y del vocabulario.

El plugin `qwen4-sm75-dflashvocatrimj-plugin` habilita tres elementos en tiempo de ejecucion sin parchear `site-packages`: derivaciones de estados ocultos (*hyper-connection*) del objetivo para los `target_layer_ids` `[19, 23, 27, 31, 35]`, la lista blanca del metodo DFlash en el hook de configuracion de `Qwen4Exp` y el registro de `DFlash2DraftModelVocaTrimJ` con el remapeo `d2t` en `compute_candidates`. En vLLM `dev617` o posterior, el arranque exige `aux_hidden_state` en la configuracion del borrador; el checkpoint no trae ese campo y el autor propone servirlo con `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`. El plugin es adaptativo al contenido y funciona sin cambios en compilaciones capaces de forma nativa, con inyeccion de anclas solo en compilaciones antiguas.

No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF, DPO) ni resultados de evaluacion del borrador. La `lm_head` re-cuantizada de v0.4 es identica a nivel de byte a la `lm_head` NVFP4 del modelo principal en las 98304 filas mapeadas por `d2t` (98304/98304 verificadas).

## Capacidades

- Decodificacion especulativa: propone tokens en paralelo para verificacion por el modelo objetivo Qwen4-35B-A3B, con consistencia verificada entre logits del borrador y del objetivo.
- Remapeo de vocabulario recortado a vocabulario completo mediante el tensor `d2t` en el calculo de candidatos.
- Integracion con vLLM mediante cuantizacion TensorRT ModelOpt de precision mixta y un plugin ligero que expone derivaciones de estados ocultos del objetivo.
- Extraccion de estados ocultos del objetivo en las capas 19, 23, 27, 31 y 35 (mediante el plugin).
- Generacion de texto: no es una capacidad propia del borrador; la generacion la realiza el modelo objetivo al que sirve.
- Tool calling, agentes, vision, audio, modo de razonamiento y capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servidor de inferencia de baja latencia para Qwen4-35B-A3B: desplegar el borrador junto al objetivo NVFP4 en vLLM con `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` para reducir la latencia por token de las peticiones de generacion de texto.
- Entornos con memoria de GPU ajustada: el borrador en NVFP4 con vocabulario recortado y la `lm_head` de 108.0 MiB (frente a 198.0 MiB en v0.3) liberan 90 MiB del fichero del borrador (575 MiB en total), espacio util en equipos como el DGX Spark GB10.
- Verificacion de consistencia en pipelines de evaluacion de decodificacion especulativa: comparar los logits del borrador con los de la cabeza NVFP4 del modelo principal en las filas mapeadas por `d2t` antes de promover una build a produccion.
- Investigacion sobre recorte de vocabulario en borradores especulativos: el par `draft_vocab_size` = 98304 y el tensor `d2t` sirven como referencia reproducible para medir el impacto en la tasa de aceptacion de tokens entre vocabulario completo y recortado.
- Despliegue en vLLM con cuantizacion ModelOpt: el `quantization_config` de precision mixta (NVFP4 en capas del borrador, configuracion W4A16_NVFP4 con group_size 16) se integra en el flujo de vLLM sin modificar el paquete.
- Pruebas de actualizacion de vLLM: el plugin adaptativo al contenido permite validar si una nueva compilacion de vLLM (por ejemplo, dev284 a dev617) mantiene funcionando el metodo `dflash` sin editar el checkpoint.
- Integracion en infraestructura de atencion al cliente o generacion de codigo asistida: usar este borrador como acelerador de un servicio que ya sirva Qwen4-35B-A3B, siempre que la latencia de verificacion en el objetivo compense el coste del borrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones numericas del borrador; menciones a los datos de evaluacion del checkpoint BF16 upstream remiten a la tarjeta original `RadixArk/Qwen4-35B-A3B-Dflash2`, cuyos valores no estan presentes en la informacion proporcionada.

## Requisitos de hardware

- VRAM del borrador: fichero de 575 MiB (602,897,092 bytes) en v0.4, que incluye las capas transformer en NVFP4 y la `lm_head` NVFP4 de 108.0 MiB. A esto se suma la memoria del modelo objetivo Qwen4-35B-A3B, no cuantificada en la informacion disponible.
- Entorno de referencia del autor: NVIDIA DGX Spark (GB10, SM121a). No se indican otras GPU verificadas.
- GPU orientativas por perfil de despliegue: no disponibles; la informacion solo cita GB10 para esta build.
- Compatibilidad en GPU de consumo: no disponible de forma explicita; los 575 MiB del borrador son una parte pequena del total, pero la memoria total depende del modelo objetivo.
- Despliegue: vLLM (libreria declarada) con el plugin `qwen4-sm75-dflashvocatrimj-plugin` instalado con `pip install -e plugin/` y el flag `--hf-overrides '{"aux_hidden_state": "hc_mix"}'` en vLLM `dev617` o posterior. El upstream está documentado para SGLang; no se indica soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican tasas de aceptacion ni aceleraciones medidas para esta build.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Vocabulario del borrador | Entorno de servicio | Licencia |
|---|---|---|---|---|---|
| `jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim` | Borrador DFlash2 | NVFP4 W4A16 (group_size 16) | 98304 (con `d2t`) | vLLM + plugin | No disponible |
| `RadixArk/Qwen4-35B-A3B-Dflash2` (upstream) | Borrador DFlash2 | BF16 | Completo (renombrado, segun la card) | SGLang | No disponible |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | Modelo objetivo Qwen4-35B-A3B | NVFP4 | No aplica | Objetivo verificado | No disponible |

El modelo objetivo no es alternativo, sino complementario: este borrador no funciona sin el. Respecto al upstream, la diferencia es el entorno de servicio (vLLM frente a SGLang), la cuantizacion del borrador y el recorte de vocabulario con `d2t`; no hay datos de rendimiento para comparar la tasa de aceptacion entre ambos.

## Limitaciones y advertencias

- El checkpoint no es autonomo: requiere el modelo objetivo Qwen4-35B-A3B (`RadixArk/Qwen4-35B-A3B-NVFP4`) para embedding, cabeza de salida, tokenizador y plantilla de chat.
- Requiere instalar el plugin `qwen4-sm75-dflashvocatrimj-plugin`; sin el, vLLM no expone las derivaciones de estados ocultos ni registra `DFlash2DraftModelVocaTrimJ`.
- En vLLM `dev617` o posterior el arranque falla si no se pasa `--hf-overrides '{"aux_hidden_state": "hc_mix"}'`, porque la peticion del metodo `dflash` exige `aux_hidden_state` en la configuracion del borrador y el checkpoint no lo incluye.
- Build local en evolucion rapida: v0.2 (2026-12-09), v0.3 (2026-12-10), v0.4 (2026-12-11) y una actualizacion de compatibilidad el 2026-12-23; la `lm_head` de v0.3 (MXFP8) queda superada, por lo que otras build y recetas pueden referirse a formatos distintos.
- La licencia no esta indicada en la model card; antes de uso comercial hay que verificarla, sobre todo dada la dependencia del modelo base.
- La cuantizacion NVFP4 puede introducir degradacion de precision en los candidatos propuestos; el autor solo verifica la identidad byte a byte de la `lm_head` con la del modelo principal, no la calidad global de la generacion.
- El recorte de vocabulario elimina 150016 ids intermedios del borrador; cualquier discrepancia en `d2t` o en la lista de rangos conservados puede invalidar los candidatos.
- La model card disponible esta truncada (se corta en la descripcion de la arquitectura), por lo que faltan la lista completa de capas y datos de evaluacion.
- Riesgo de alucinacion, sesgos y cobertura idiomatica: no evaluables con la informacion disponible; dependen del modelo objetivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Build NVFP4 del modelo objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Repositorio del plugin y recetas de servicio: https://github.com/sunshinejnjn/qwen4-sm75-sm121a-native
- SGLang: https://github.com/sgl-project/sglang
- vLLM: https://github.com/vllm-project/vllm
