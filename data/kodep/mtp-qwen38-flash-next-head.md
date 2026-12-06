# Kodep/mtp-qwen38-flash-next-head

## Resumen

MTP Head Fix es un artefacto de inferencia publicado por Kodep en Hugging Face que resuelve un fallo concreto del decodificador especulativo (speculative decoding) de tipo MTP (multi-token prediction) en llama.cpp al usarlo con el modelo Qwen3.8-Flash-Next. El problema original: el draft autocontenido `mtp-Qwen3.8-Flash-Next-selfcontained-Q8_0.gguf` incluía el tensor de embeddings de entrada (`token_embd.weight`) pero no la cabeza LM (`output.weight`), de modo que la compilación oficial de llama.cpp (b13001) calculaba los logits del draft contra la matriz equivocada y el modelo objetivo rechazaba el 100 % de los tokens propuestos (aceptación 0.00000), degradando el rendimiento de ~42 t/s a ~21 t/s.

La solución consiste en un script (`inject_output_weight.py`) que realiza cirugía de bytes sobre el GGUF para copiar el tensor `output.weight` del modelo objetivo dentro del draft, dejando un fichero resultante de 3,7 GB con 34 tensores. Con el draft reparado, la aceptación sube a 0,778 (77 de 99 tokens aceptados) y el throughput alcanza 59,4 t/s, aproximadamente un 40 % por encima del baseline sin MTP.

El repositorio no contiene un modelo entrenado por el autor, sino un draft auxiliar y las herramientas de parcheo, junto con el script de arranque del servidor y los resultados de benchmark. Está pensado para usuarios de llama.cpp que quieran activar MTP sobre Qwen3.8-Flash-Next con la build oficial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Draft MTP para decodificación especulativa sobre Qwen3.8-Flash-Next (transformer, derivado del modelo objetivo) |
| Parámetros totales | 3.878.549.248 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens (configurada en el script de servidor del modelo objetivo) |
| Tipos de cuantización | Q8_0 (draft); el objetivo usa IQ4_XS y Q8_0 en distintos tensores |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (34 tensores, 3,7 GB) |

## Arquitectura y entrenamiento

El artefacto no es un modelo entrenado de forma independiente, sino un draft MTP derivado de Qwen3.8-Flash-Next y empaquetado en GGUF. La arquitectura subyacente corresponde al transformer del modelo objetivo, con una cabeza de predicción multi-token que propone tokens candidatos que el modelo grande verifica después. El punto crítico es la separación entre embeddings de entrada y cabeza de salida: en Qwen3.8-Flash-Next estos tensores están desacoplados (untied), con `output.weight` en IQ4_XS (tipo 14) y `token_embd.weight` en Q8_0 (tipo 8).

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que el autor no entrena el modelo, sino que repara un draft existente. La innovación técnica documentada es el procedimiento de inyección de `output.weight` mediante manipulación directa de bytes del GGUF (`inject_output_weight.py`), que evita la ruta de préstamo en tiempo de ejecución (`qwen4exp_shared_model(..., "output.weight")`) presente en el fork b11098 y ausente en la build oficial b13001. El repositorio incluye también `inject_token_embd.py`, una herramienta previa que añadía `token_embd` al draft.

## Capacidades

- Decodificación especulativa MTP: propone tokens candidatos que el modelo objetivo valida, con una tasa de aceptación medida de 0,778.
- Aceleración de inferencia: eleva el throughput de ~42 t/s (sin MTP) a 59,4 t/s con el draft reparado.
- Compatibilidad con llama.cpp build b13001 mediante `--spec-type draft-mtp` y `--spec-draft-model`.
- Integración con servidor llama-server: el repositorio incluye `v3-server.sh` con la configuración completa (contexto 262.144, `-fa on`, `-ngl 99`, `--load-mode mmap`, `--fit off`).
- Soporte de multimodalidad en el modelo objetivo a través de `--mmproj mmproj-F16.gguf` y `--image-min-tokens 1024`.
- Modo razonamiento configurable en el objetivo (`--reasoning on`, `--reasoning-budget -1`, `reasoning_effort` en `low`).
- Gestión de caché KV cuantizada (`-ctk q8_0 -ctv q8_0`).
- No se documentan capacidades propias de generación de texto, código o matemáticas, ya que el draft solo opera como auxiliar del modelo objetivo.

## Casos de uso

- Aceleración de servidores de inferencia locales: desplegar llama-server con Qwen3.8-Flash-Next y el draft reparado para obtener 59,4 t/s en lugar de 42 t/s sin MTP, útil en estaciones de trabajo con Apple Silicon (verificado en macOS).
- Pipelines de generación con contexto largo: el script de arranque fija `-c 262144`, de modo que el draft permite mantener ventanas de 256K tokens con un throughput aceptable en hardware de consumo.
- Reproducción de benchmarks de decodificación especulativa: el repositorio incluye `bench-results.jsonl` y `ABCD.md`, útiles para comparar configuraciones de build (b11098 frente a b13001) y validar tasas de aceptación.
- Automatización de parcheo de GGUF: `inject_output_weight.py` puede reutilizarse como referencia para inyectar tensores entre ficheros GGUF en otros modelos con cabezas desacopladas.
- Despliegue de asistentes conversacionales con razonamiento: la configuración del servidor activa `--reasoning on` con `reasoning_effort` bajo, adecuada para chat multi-turno con contexto extenso.
- Inferencia multimodal sobre el modelo objetivo: el flag `--mmproj mmproj-F16.gguf` habilita entrada de imágenes siempre que el draft se use junto al modelo principal.
- Validación de integraciones en CI: los scripts y resultados permiten comprobar que una build de llama.cpp respeta el contrato de aceptación del draft antes de desplegar en producción.

## Benchmarks y rendimiento

| Configuración | t/s | draft_n | draft_n_accepted | Aceptación |
|---|---|---|---|---|
| MTP OFF (baseline) | ~42 | — | — | — |
| MTP ON, draft sin cabeza (roto) | 21,2 | 3520 | 0 | 0,00000 |
| MTP ON, draft con cabeza (reparado) | 59,4 | 99 | 77 | 0,778 |

Verificación en servidor real (macOS, Apple Silicon) con `predicted_per_second` 59,39, `draft_n` 99 y `draft_n_accepted` 77. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto no es un modelo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para el draft: ~3,7 GB en Q8_0, adicionales a la memoria del modelo objetivo.
- El modelo objetivo en IQ4_XS ocupa varios GB repartidos en tres ficheros (`-00001-of-00003.gguf`), por lo que el requisito total depende del shard completo.
- GPU recomendadas: no especificadas por el autor; la verificación se realizó en Apple Silicon (macOS), no en GPU NVIDIA.
- Cabe en GPU de consumo si el modelo objetivo cuantizado y el draft caben conjuntamente; el script usa `-ngl 99` para descargar todas las capas en GPU.
- Opciones de despliegue: llama.cpp (build b13001 o superior) mediante `llama-server`; no se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput medidos: 59,4 t/s con MTP activo y draft reparado; 21,2 t/s con draft roto; ~42 t/s sin MTP.
- Configuración de memoria: `--load-mode mmap` y `--fit off` para evitar reajustes automáticos; caché KV en q8_0.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamaño | Contexto | Throughput | Licencia |
|---|---|---|---|---|---|
| Kodep/mtp-qwen38-flash-next-head | Draft MTP reparado (GGUF) | 3,88 B parámetros, 3,7 GB | 262.144 (objetivo) | 59,4 t/s | no disponible |
| mtp-Qwen3.8-Flash-Next-selfcontained-Q8_0 | Draft MTP original (sin cabeza) | no disponible | 262.144 (objetivo) | 21,2 t/s (roto) | no disponible |
| Fork b11098 con préstamo de `output.weight` | Build de llama.cpp con ruta de préstamo | no aplica | no aplica | no disponible | no disponible |

No se dispone de datos de otros drafts MTP comparables en la información proporcionada.

## Limitaciones y advertencias

- El artefacto depende de la build oficial b13001 de llama.cpp; otras versiones pueden requerir ajustes en la ruta de carga del draft.
- El draft solo funciona emparejado con Qwen3.8-Flash-Next; no es un modelo autónomo y no genera respuestas por sí mismo.
- La licencia no está declarada, lo que impide confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo objetivo antes de desplegar.
- El autor no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas del draft; estos riesgos heredan del modelo objetivo.
- La verificación se realizó en macOS sobre Apple Silicon; no hay datos de rendimiento en GPU NVIDIA, por lo que las cifras de 59,4 t/s no son extrapolables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria adicional.
- El procedimiento de cirugía de bytes sobre GGUF es delicado: una inyección incorrecta puede producir un draft con logits inválidos y aceptación 0, como ocurrió con el fichero original.
- El contexto de 262.144 tokens exige memoria considerable; con caché KV en q8_0 y `-ngl 99` puede superar la VRAM de GPUs de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Kodep/mtp-qwen38-flash-next-head
- llama.cpp (build b13001): no disponible en la información proporcionada
- Fork b11098 con soporte de préstamo de `output.weight`: no disponible en la información proporcionada
- Paper o blog del modelo Qwen3.8-Flash-Next: no disponible en la información proporcionada
