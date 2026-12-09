# geoffsym/gemma-4-12B-it-NVFP4-F8-basalt

## Resumen

Gemma 4 12B NVFP4-MLP for Basalt es un empaquetado cuantizado del modelo google/gemma-4-12B-it, publicado por el usuario geoffsym. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos originales de Google a un formato propietario del motor de inferencia Basalt, con cuantización NVFP4 en las capas MLP (W4A4 sobre tensor cores FP4) y FP8 en atención y cabeza de salida. El pack incorpora además el drafter google/gemma-4-12B-it-assistant para decodificación especulativa.

El modelo base es un transformer de 12 000 millones de parámetros, de tipo text-only (sin torre de visión), y el pack está pensado para exprimir hardware NVIDIA Blackwell (sm_120) mediante el motor Basalt 0.6.0 o superior. Su relevancia radica en que permite servir un modelo de 12B con ventanas de contexto de hasta 262 144 tokens en una GPU de consumo de 16 GB, algo que el pack F8 oficial no consigue (no cabe en 128k con KV FP8 en 16 GB).

La ficha se centra en el artefacto cuantizado tal como se distribuye: un único fichero de 9,94 GiB con licencia Apache 2.0, heredada del modelo base de Google. No hay información publicada sobre el proceso de entrenamiento original de Gemma 4 más allá de lo que declare la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 12B), empaquetado para el motor Basalt |
| Parametros totales | 12 000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | hasta 262 144 tokens (configuración de servicio del pack) |
| Tipos de cuantizacion | NVFP4 en capas MLP (W4A4, tensor cores FP4); FP8 en atención y cabeza; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | pack propietario `.basalt` (fichero único de 9,94 GiB / 10 669 981 512 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 12B parámetros de la familia Gemma 4 de Google, en variante instruction-tuned (sufijo `-it`) y text-only, sin torre de visión. Sobre esa base, el pack aplica una cuantización selectiva: las capas MLP se convierten a NVFP4 (pesos y activaciones en 4 bits sobre tensor cores FP4), mientras que la atención y la cabeza de salida se mantienen en FP8. La caché KV también se sirve en FP8, lo que reduce el coste de memoria en contextos largos.

El pack incluye el drafter google/gemma-4-12B-it-assistant para decodificación especulativa, con una tasa de aceptación del draft de entre el 54,8 % y el 56,6 % según la profundidad de contexto medida. El proceso de conversión se realiza con la herramienta `tools/convert/convert.py` del repositorio Basalt, invocada con el flag `--mlp-nvfp4`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto en modo instruction-tuned, heredada del modelo base Gemma 4 12B IT.
- Contexto largo: el pack está configurado para servir hasta 262 144 tokens con KV en FP8.
- Decodificación especulativa integrada mediante el drafter assistant, con tasas de aceptación cercanas al 55 %.
- Inferencia text-only: no incluye torre de visión ni capacidades multimodales.
- Tool calling y function calling: no confirmado en la información disponible para este pack.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la model card del pack).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat de contexto largo en GPU de consumo: con 262 144 tokens de ventana y 10,01 GiB de VRAM en una RTX 5060 Ti de 16 GB, se puede desplegar un asistente que mantenga conversaciones o documentos extensos sin truncar, algo inviable con el pack F8 oficial a 128k.
- Procesamiento de documentos técnicos y contratos: la ventana de 256k permite analizar manuales, expedientes o código fuente completo en una sola pasada, con prefill medido de ~4900 t/s y decode de ~86 t/s en el hardware de referencia.
- Generación de código asistida en local: el modelo base instruction-tuned es adecuado para autocompletado y refactorización; el pack permite ejecutarlo en estaciones de trabajo con GPU Blackwell de 16 GB.
- Prototipado de agentes y pipelines de razonamiento: la decodificación especulativa con drafter reduce la latencia por token, lo que mejora la experiencia en flujos multi-paso aunque el soporte de tool calling deba validarse empíricamente.
- Evaluación de cuantización NVFP4 en investigación: el pack sirve como referencia reproducible para medir el impacto de W4A4 en MLP frente a FP8, con métricas publicadas de prefill, decode y VRAM.
- Despliegue edge o en estaciones sin GPU de datacenter: al caber en 16 GB de VRAM y requerir solo ~4 GiB de RAM del sistema, es viable en equipos de desarrollo con una sola GPU consumer Blackwell.
- Benchmarking de motores de inferencia: útil para comparar Basalt frente a vLLM o llama.cpp en escenarios de contexto largo con cuantización agresiva.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.1.327.g516d7ade4:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación draft | VRAM (GiB) | RAM (GiB) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 65 536 | fp8 | 2 048 | 4942,6 | 85,6 | 55,3 % | 9,63 | 4,08 |
| 131 072 | fp8 | 2 048 | 4934,5 | 85,5 | 54,8 % | 9,76 | 4,08 |
| 262 144 | fp8 | 2 048 | 4903,0 | 86,5 | 56,6 % | 10,01 | 4,08 |

Comparativa con el pack F8 oficial a 64k de contexto: 4213,6 t/s de prefill, 67,9 t/s de decode y 13,38 GiB de VRAM; no cabe a 128k con KV FP8 en 16 GB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,63 GiB a 64k, 9,76 GiB a 128k y 10,01 GiB a 256k con KV FP8, más una reserva de 1024 MiB configurable.
- RAM del sistema: ~4,08 GiB en las mediciones del autor.
- GPU: requiere NVIDIA Blackwell (sm_120); el autor reporta funcionamiento en RTX 5060 Ti de 16 GB.
- Cabe en GPU consumer: sí, en RTX 5060 Ti 16 GB y presumiblemente en otras Blackwell de 16 GB o más (RTX 5070 Ti, 5080, 5090); no hay datos publicados para estas.
- Despliegue: exclusivamente mediante el motor Basalt (versión 0.6.0 o superior; benchmarks con 0.7.1), con el comando `basalt-inference serve`. No compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.basalt` es propietario.
- Latencia y throughput: prefill de ~4900 t/s y decode de ~86 t/s en la configuración medida; el rendimiento en GPUs de gama superior no está publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | VRAM a 64k | Licencia |
|---|---|---:|---|---:|---|
| geoffsym/gemma-4-12B-it-NVFP4-F8-basalt | 12B | 262 144 | `.basalt` / Basalt | 9,63 GiB | Apache 2.0 |
| Pack F8 oficial de Gemma 4 12B (referencia del autor) | 12B | 64k medido (no cabe 128k fp8 en 16 GB) | F8 / Basalt | 13,38 GiB | Apache 2.0 |
| google/gemma-4-12B-it (modelo base) | 12B | no disponible | safetensors / varios | no disponible | Apache 2.0 |

La comparativa se limita a las variantes citadas en la información proporcionada; no se dispone de datos de otros modelos de 12B comparables en esta ficha.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: el pack no es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers estándar; requiere Basalt 0.6.0+ y GPU NVIDIA Blackwell (sm_120).
- Restricción de hardware: no funciona en GPUs Ampere, Ada ni en hardware no NVIDIA, lo que limita su portabilidad.
- Cuantización agresiva: W4A4 en MLP puede degradar la calidad frente al modelo en FP16/BF16; no se han publicado evaluaciones de calidad (perplejidad, MMLU) que cuantifiquen esa pérdida.
- Riesgo de alucinación: inherente al modelo base; no hay datos específicos del pack.
- Idiomas: no declarados en la model card del pack; deben validarse antes de uso multilingüe en producción.
- Tool calling y modo thinking: no confirmados para este pack; conviene probarlos empíricamente antes de integrarlos en agentes.
- Trazabilidad: el pack lo publica un usuario individual (geoffsym), no Google; la licencia Apache 2.0 se hereda del modelo base, pero la conversión no está avalada oficialmente por el autor original.
- Adopción muy baja: 44 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de robustez en producción.
- Fecha de creación del repositorio: 2026-12-05, con última actualización el 2026-12-08.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/geoffsym/gemma-4-12B-it-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Gemma 4: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
- Pack de referencia del mismo autor: https://huggingface.co/jesdga/Gemma-4-Basalt
