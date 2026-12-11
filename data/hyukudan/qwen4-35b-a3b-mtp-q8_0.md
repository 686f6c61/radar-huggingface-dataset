# hyukudan/Qwen4-35B-A3B-MTP-Q8_0

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino la capa de prediccion multi-token (MTP, multi-token prediction) del modelo Qwen4-35B-A3B extraida como un GGUF independiente en cuantizacion Q8_0. La publica el usuario hyukudan como componente auxiliar para su motor de inferencia strix-halo-engine-lab, orientado a hardware AMD Strix Halo (Radeon 8060S, arquitectura gfx1151) sobre ROCm/HIP. Su funcion es actuar como drafter en decodificacion especulativa: propone varios tokens por ciclo que el modelo objetivo (Qwen4-35B-A3B) verifica despues, de modo que la salida final es exactamente la del objetivo.

El artefacto pesa unos 883 MiB y contiene 32 tensores y 48 claves de metadatos, con los tensores fusionados `hc_*_down_inject` separados en rangos de filas `hc_*_down` e `hc_*_inject`, y con `output.weight` y `token_embd.weight` eliminados porque el drafter los lee del modelo objetivo. No se ha recuantizado ningun valor: cada tensor es byte a byte identico a sus filas de origen, segun el recibo de relayout incluido.

Es relevante porque ejemplifica un patron de despliegue muy concreto: separar la capa MTP del modelo grande para poder distribuirla como sidecar versionado (pin qwen4-1207) y activar especulacion nativa por defecto en un motor especializado. El dato de parametros totales reportado por safetensors (858.624.768) corresponde a esta capa MTP aislada, no al modelo Qwen4-35B-A3B completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | capa MTP (multi-token prediction) de Qwen4-35B-A3B, extraida como GGUF independiente; arquitectura del modelo base no disponible en la informacion proporcionada |
| Parametros totales | 858.624.768 (capa MTP aislada, segun safetensors); parametros del modelo base Qwen4-35B-A3B no disponibles |
| Parametros activos | no disponible (el nombre del base sugiere MoE con ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible para el drafter; en las mediciones se uso contexto 8192 sobre el modelo objetivo |
| Tipos de cuantizacion | Q8_0 (unico formato publicado en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`qwen4-35b-a3b-mtp-1207-q8_0.gguf`, 926.117.504 bytes) mas recibo JSON de relayout y `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El fichero es la capa MTP oficial de Qwen/Qwen4-35B-A3B, convertida a GGUF por unsloth (version actualizada del 7 de diciembre, 2.006.805.984 bytes) y posteriormente reescrita por `tools/qwen4/mtp_relayout.py` al layout de tensores del motor strix-halo-engine-lab. El relayout afecta a 32 tensores y 48 claves de metadatos: separa los tensores fusionados `hc_*_down_inject` en `hc_*_down` e `hc_*_inject`, y elimina `output.weight` y `token_embd.weight` porque el drafter reutiliza los del objetivo. El recibo adjunto documenta, tensor a tensor, el tensor de origen, el rango de filas y el SHA-256, con una comprobacion de lectura que confirma identidad byte a byte.

No se dispone de informacion sobre el entrenamiento de la capa MTP (datos, tokens, objetivo de entrenamiento) ni sobre el del modelo base. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado y el uso: el motor admite el sidecar solo si coincide con el pin 1207, activa MTP por defecto en todos los niveles y verifica cada borrador con el objetivo, por lo que los identificadores de salida son los del objetivo. Existe una ruta de desactivacion (`--no-mtp` o `STRIX_MTP=0`) para decodificacion solo con objetivo.

## Capacidades

- Generacion de texto especulativa: propone borradores multi-token que el modelo objetivo verifica, acelerando la decodificacion sin alterar la salida.
- Autospeculacion MTP nativa sobre Qwen4-35B-A3B, integrada en `strix-hip-decode-token` y `strix-serve`.
- Descubrimiento automatico como sidecar en un directorio `MTP/` junto al GGUF objetivo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repo).
- Uso conversacional heredado del modelo base (tag `conversational`), aunque el drafter por si solo no genera respuestas finales.
- No es un modelo autonomo: no soporta por si mismo tool calling, agentes, vision ni audio; esas capacidades, si existen, pertenecen al modelo base y no se detallan en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Aceleracion de inferencia local en AMD Strix Halo: colocar el GGUF en `MTP/` junto a `qwen4-35b-a3b-q4_k.gguf` y lanzar `strix-hip-decode-token` para obtener decodificacion especulativa por defecto con verificacion del objetivo.
- Servicio HTTP de generacion de codigo: con el perfil FAST y contexto 8192 se midieron 155,38 tok/s en un prompt de codigo de 1.809 tokens, adecuado para asistentes de autocompletado en estaciones de trabajo con GPU integrada.
- Generacion de JSON estructurado: el prompt JSON alcanzo 161,22 tok/s con 222 de 231 borradores aceptados, util para pipelines que producen salidas serializadas de forma masiva.
- Redaccion de prosa o texto libre: 72,64 tok/s en un prompt corto de 32 tokens, con menor tasa de aceptacion (135 de 299), apropiado para borradores largos donde prima el throughput sobre la predictibilidad.
- Validacion de exactitud en CI: el motor incluye una comprobacion de replay de 16 filas y un cross-check contra DFlash2 que permite verificar que la ruta MTP produce los mismos identificadores que la ruta sin drafter.
- Despliegue reproducible con integridad verificable: los SHA-256 por tensor y el recibo de relayout permiten auditar que el sidecar corresponde exactamente al pin 1207 antes de admitirlo en produccion.
- Experimentacion con decodificacion especulativa: sirve como referencia para comparar estrategias de drafter (MTP frente a DFlash2) sobre el mismo objetivo.

## Benchmarks y rendimiento

Mediciones del autor en un nodo Strix Halo (Radeon 8060S, gfx1151) el 2026-12-10, build de integracion Wave 5E pre-merge, objetivo `qwen4-35b-a3b-q4_k.gguf`, perfil FAST, contexto 8192, decodificacion greedy con 256 tokens generados. El estado de energia, el kernel y `amdgpu.iommu_perfopt` no se registraron.

| Prompt | Tokens de prompt | Tiempo de generacion | tok/s | Ciclos MTP | Aceptados / propuestos |
|---|---:|---:|---:|---:|---:|
| code | 1.809 | 1.647,54 ms | 155,38 | 25 | 230 / 239 |
| json | 777 | 1.587,91 ms | 161,22 | 33 | 222 / 231 |
| prose | 32 | 3.524,17 ms | 72,64 | 120 | 135 / 299 |

Comprobaciones de exactitud: en los tres prompts los 256 identificadores de salida son identicos (256/256) a una ejecucion con drafter DFlash2 sobre el mismo objetivo, y la comprobacion de replay de 16 filas paso con un error maximo de logit de 0. No se incluyo una rama sin drafter (`--no-mtp`) en este conjunto de mediciones. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM adicional para el sidecar: unos 883 MiB en Q8_0, sumados a la memoria del modelo objetivo.
- Hardware medido: nodo Strix Halo con Radeon 8060S (gfx1151) sobre ROCm/HIP; es el entorno de referencia del motor.
- GPU dedicadas (A100, H100, RTX 4090): no hay datos de compatibilidad ni de rendimiento en la informacion proporcionada.
- No cabe plantear un despliegue independiente: el drafter necesita el GGUF objetivo en el mismo directorio padre (`MTP/`).
- Opciones de despliegue: `strix-hip-decode-token` (CLI) y `strix-serve` (HTTP, runners single y cohort). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; los valores son de un unico nodo y el autor advierte que seran sustituidos por la campana final sobre `main` fusionado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| hyukudan/Qwen4-35B-A3B-MTP-Q8_0 | drafter MTP en GGUF | 858.624.768 (capa MTP) | no disponible | 72,64-161,22 tok/s en Strix Halo | Apache-2.0 | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (MTP incluido) | GGUF del modelo completo con capa MTP | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | modelo base original | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa con otros drafters o con alternativas de la misma categoria no esta disponible en la informacion proporcionada; el unico contraste documentado es funcional (DFlash2 como drafter alternativo, con identidad de salida 256/256).

## Limitaciones y advertencias

- No es un modelo utilizable de forma autonoma: sin el GGUF objetivo y el motor strix-halo-engine-lab no produce respuestas.
- El motor solo admite el sidecar si coincide con el pin 1207; cualquier otra version sera rechazada al arrancar.
- Las mediciones provienen de un unico nodo, un build pre-merge y sin registro de estado de energia ni kernel; no deben tomarse como cifras estables de produccion.
- La tasa de aceptacion cae en prompts cortos (135/299 en prosa), lo que reduce la ganancia de velocidad frente a prompts de codigo o JSON.
- No hay datos publicados de sesgos, riesgo de alucinacion ni evaluaciones de calidad; estos dependen del modelo objetivo.
- Idiomas soportados no disponibles.
- Licencia Apache-2.0 permite uso comercial, pero la atribucion a unsloth y Qwen debe mantenerse segun la cadena de procedencia.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/hyukudan/Qwen4-35B-A3B-MTP-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor: https://github.com/hyukudan/strix-halo-engine-lab
- Documentacion de MTP en CLI: https://github.com/hyukudan/strix-halo-engine-lab/blob/main/docs/engine/speculative/mtp-native-cli.md
