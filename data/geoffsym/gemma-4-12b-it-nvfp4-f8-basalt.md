# geoffsym/gemma-4-12B-it-NVFP4-F8-basalt

## Resumen

`geoffsym/gemma-4-12B-it-NVFP4-F8-basalt` es un empaquetado cuantizado del modelo `google/gemma-4-12B-it` para el motor de inferencia Basalt, publicado por el usuario geoffsym. El pack aplica cuantizacion NVFP4 en las capas MLP (W4A4 sobre tensor cores FP4) y mantiene atencion y cabeza en FP8, ademas de incluir el drafter `google/gemma-4-12B-it-assistant` para decodificacion especulativa.

El modelo base es un transformer de 12.000 millones de parametros de la familia Gemma 4 en su variante instruct. Este pack concreto es solo texto: no incluye el embedder unificado de vision y audio del modelo original, por lo que debe servirse sin flags de vision. Su relevancia practica es que reduce el peso del modelo a 9,94 GiB y permite servir hasta 262.144 tokens de contexto en una GPU consumer de 16 GB (RTX 5060 Ti) con FP8 KV cache, algo que el pack F8 oficial no consigue a partir de 128k.

La licencia declarada es Apache 2.0, heredada del modelo base. Requiere Basalt 0.6.0 o superior y hardware NVIDIA Blackwell (`sm_120`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), capas MLP cuantizadas en NVFP4 y atencion/cabeza en FP8 |
| Parametros totales | 12B (modelo base `google/gemma-4-12B-it`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens (configuracion de ejemplo con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 W4A4 en MLP (tensor cores FP4) + FP8 en atencion y cabeza; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario `.basalt` (`Gemma-4-12B-it-NVFP4-F8.basalt`, 10.669.981.512 bytes / 9,94 GiB) |

## Arquitectura y entrenamiento

El pack deriva del modelo instruct `google/gemma-4-12B-it` y conserva su arquitectura transformer. La modificacion respecto al original es exclusivamente de cuantizacion: las capas MLP se convierten a NVFP4 con activaciones y pesos en 4 bits (W4A4) ejecutados sobre tensor cores FP4, mientras que la atencion y la cabeza de salida permanecen en FP8. El pack incluye tambien el drafter `google/gemma-4-12B-it-assistant` para decodificacion especulativa, lo que explica las tasas de aceptacion de draft del 54,8-56,6 % reportadas.

No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La innovacion tecnica destacable de este pack es la combinacion de cuantizacion NVFP4 en MLP con KV cache FP8, que reduce el consumo de VRAM hasta 10,01 GiB a 262k de contexto y permite superar los 85 tokens/s de decodificacion en una GPU de 16 GB.

## Capacidades

- Generacion de texto en modo instruct (pipeline `text-generation`).
- Razonamiento y conversacion multi-turno con ventanas de hasta 262.144 tokens.
- Decodificacion especulativa mediante el drafter incluido (`gemma-4-12B-it-assistant`), con tasas de aceptacion del 54,8-56,6 %.
- Capacidades de codigo y matematicas heredadas del modelo base (no detalladas en la documentacion del pack).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Sin capacidades de vision ni audio: el pack es text-only y no incluye el embedder unificado del modelo original.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos: con 262.144 tokens de contexto y solo 10,01 GiB de VRAM, el modelo puede procesar libros completos, expedientes o bases de codigo extensas en una unica pasada sobre una GPU consumer de 16 GB.
- Asistentes conversacionales de contexto extendido: la combinacion de KV cache FP8 y decodificacion especulativa mantiene 85-86 tokens/s de generacion incluso a 262k de contexto, adecuado para chat multi-turno con historial largo.
- Procesamiento de codigo en local: el modelo base es instruct y el pack cabe en una RTX 5060 Ti, lo que permite generar y revisar codigo en estaciones de trabajo sin GPU de datacenter.
- Inferencia de bajo coste en Blackwell consumer: el requisito `sm_120` lo orienta a GPUs RTX 50xx; con 9,63 GiB de VRAM a 64k de contexto deja margen para otras tareas en la misma GPU.
- Pipelines de resumen y extraccion sobre corpus grandes: el prefill de ~4.900 tokens/s permite digerir prompts muy largos con latencia de prefill reducida.
- Evaluacion y prototipado de cuantizacion NVFP4: sirve como referencia reproducible (SHA-256 y comando de build publicados) para comparar el rendimiento de W4A4 frente al pack F8 oficial.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt `0.7.1.327.g516d7ade4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 65.536 | fp8 | 2.048 | 4942,6 | 85,6 | 55,3 % | 9,63 | 4,08 |
| 131.072 | fp8 | 2.048 | 4934,5 | 85,5 | 54,8 % | 9,76 | 4,08 |
| 262.144 | fp8 | 2.048 | 4903,0 | 86,5 | 56,6 % | 10,01 | 4,08 |

Comparacion con el pack F8 oficial a 64k de contexto: 4213,6 t/s de prefill y 67,9 t/s de decode con 13,38 GiB de VRAM; el pack F8 no cabe a 128k con KV FP8 en 16 GB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 9,63 GiB a 64k de contexto, 9,76 GiB a 128k y 10,01 GiB a 262k, con KV cache FP8 y `--vram-reserve-mib 1024`.
- GPU requerida: NVIDIA Blackwell (`sm_120`), es decir, serie RTX 50xx o equivalente. No funciona en arquitecturas anteriores.
- Cabe en GPU consumer: si, en RTX 5060 Ti de 16 GB (medido por el autor). El pack F8 oficial no cabe a 128k en 16 GB.
- Memoria del sistema: 4,08 GiB de RAM adicionales en las mediciones del autor.
- Despliegue: exclusivamente mediante Basalt 0.6.0 o superior (`basalt-inference serve`), con flags `--max-context 262144`, `--kv fp8` y `--vram-reserve-mib 1024`. No hay versiones GGUF, safetensors ni soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Rendimiento estimado: prefill ~4.900-4.942 t/s y decode ~85,5-86,5 t/s en RTX 5060 Ti 16 GB segun las mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Prefill / Decode (64k) | VRAM (64k) | Licencia | Motor |
|---|---|---|---|---|---|---|
| gemma-4-12B-it-NVFP4-F8-basalt | 12B | 262.144 | 4942,6 / 85,6 t/s | 9,63 GiB | Apache 2.0 | Basalt (Blackwell) |
| Pack F8 oficial de Gemma 4 12B | 12B | 64k en 16 GB (128k no cabe) | 4213,6 / 67,9 t/s | 13,38 GiB | Apache 2.0 | Basalt (Blackwell) |
| `google/gemma-4-12B-it` (original) | 12B | no disponible | no disponible | no disponible | Apache 2.0 | Multiples (no Basalt) |

La comparativa se limita al ecosistema Gemma 4 12B porque no hay datos de modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: el pack no incluye el embedder unificado de vision y audio; debe servirse sin flags de vision.
- Dependencia de hardware: requiere NVIDIA Blackwell (`sm_120`) y Basalt 0.6.0+; no es portable a GPUs Ampere, Ada ni a hardware no NVIDIA.
- Formato propietario `.basalt`: no compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en infraestructuras estandar.
- Sin datos de calidad: no se han publicado benchmarks de precision (MMLU, HumanEval, GSM8K) para verificar el impacto de la cuantizacion NVFP4 en la calidad de salida.
- Idiomas no documentados: la model card no detalla el soporte multilingue del pack.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluaciones publicadas especificas del pack.
- Sesgos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-12B-it` en su propia model card.
- Repositorio de terceros: el pack lo publica el usuario geoffsym, no Google; la trazabilidad depende del SHA-256 publicado (`1ea4bcbfd1c4182d475e8d48125893cf8257ab7c0353c649ae530c39748d5c25`).

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/gemma-4-12B-it-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Pack de referencia del autor: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
