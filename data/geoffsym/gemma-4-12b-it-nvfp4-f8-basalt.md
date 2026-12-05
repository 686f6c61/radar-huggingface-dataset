# geoffsym/gemma-4-12B-it-NVFP4-F8-basalt

## Resumen

Gemma 4 12B NVFP4-MLP for Basalt es un empaquetado cuantizado del modelo google/gemma-4-12B-it, preparado por el usuario geoffsym para el runtime Basalt. Se trata de una conversión que mantiene la atención y la cabeza de salida en FP8 mientras cuantiza las capas MLP a NVFP4 (W4A4 sobre tensor cores FP4), lo que reduce el peso del checkpoint a 9,9 GB y permite ejecutar contextos largos en GPUs de 16 GB que no pueden alojar el pack F8 oficial de 13,4 GiB. El modelo base es text-only: el checkpoint no incluye torre de visión.

La relevancia de esta ficha es práctica: demuestra una ruta de despliegue para un modelo de 12B con ventana de hasta 256k tokens en hardware de consumo Blackwell (sm_120), incorporando además un drafter de decodificación especulativa (gemma-4-12B-it-assistant) que eleva el throughput de generación. No es un modelo nuevo entrenado desde cero, sino una distribución de pesos optimizada para inferencia.

Al estar construido sobre un modelo base propietario de Google publicado con licencia Apache 2.0, hereda las capacidades del Gemma 4 12B instruct original, pero cualquier evaluación de calidad debe remitirse a dicho modelo base, ya que aquí no se aportan benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), con MLP cuantizado a NVFP4 y atención/cabeza en FP8 |
| Parametros totales | 12B (según nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262144 tokens (256k) verificado en RTX 5060 Ti 16 GB con KV en FP8 |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas MLP; FP8 en atención y cabeza; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack propietario `.basalt` (Gemma-4-12B-it-NVFP4-F8.basalt, 9,9 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-12B-it, un transformer decoder-only de 12B parámetros en su variante instruct y text-only (sin torre de visión). Esta distribución no entrena el modelo: aplica una conversión con la herramienta `convert.py` de Basalt 0.6.2.560.g9c51e137b sobre el checkpoint original, cuantizando las capas MLP a NVFP4 y dejando atención y cabeza en FP8, y adjunta el drafter gemma-4-12B-it-assistant para decodificación especulativa.

La innovación técnica principal es la combinación de cuantización mixta (FP4 en MLP, FP8 en atención) con decodificación especulativa y KV cache en FP8, lo que reduce el footprint de memoria lo suficiente para alcanzar 256k de contexto en 16 GB de VRAM. El pack requiere Basalt 0.6.0 o superior y GPUs NVIDIA Blackwell (sm_120). No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto e instrucciones conversacionales (hereda el comportamiento instruct del modelo base).
- Razonamiento y matemáticas: capacidades del Gemma 4 12B instruct original, no verificadas de forma independiente en esta conversión.
- Generación de código: presumible según el modelo base, sin benchmarks publicados en esta ficha.
- Decodificación especulativa con drafter adjunto (56,6 % de aceptación de drafts medida en RTX 5060 Ti).
- Contexto largo: hasta 256k tokens con KV FP8 en 16 GB de VRAM.
- Text-only: no soporta visión (el checkpoint no incluye torre de visión y la verificación se realizó con `--no-vision`).
- Tool calling / function calling: no confirmado en la información disponible.
- Capacidades de agente y multi-step reasoning: no confirmadas en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Procesamiento de documentos largos en GPU de consumo: con 256k tokens de contexto y ~10 GiB de VRAM, permite resumir o extraer información de contratos, informes o libros completos en una RTX 5060 Ti 16 GB, algo inviable con el pack F8 oficial.
- Asistentes conversacionales de contexto extenso: el KV cache en FP8 y la ventana de 256k permiten mantener historiales multi-turno muy largos sin truncar, útil en atención al cliente o tutoría.
- Generación de código en estaciones de trabajo locales: el modelo instruct de 12B puede integrarse en editores o pipelines locales donde no se quiere depender de APIs externas, aprovechando el throughput de ~86 t/s TG.
- Prototipado e investigación en entornos con VRAM limitada: sirve para evaluar el comportamiento de Gemma 4 12B en Blackwell sin necesidad de A100/H100, con un pack de 9,9 GB fácil de mover.
- Despliegue de bajo coste con decodificación especulativa: el drafter adjunto mejora la latencia de generación, adecuado para servicios interactivos con presupuesto de hardware ajustado.
- RAG sobre corpus extensos: la ventana de 256k permite inyectar muchos fragmentos recuperados en un solo prompt, reduciendo la complejidad del pipeline de recuperación.
- Experimentación con cuantización NVFP4: útil para investigadores que quieran medir el impacto de W4A4 en MLP frente a FP8 en tareas de razonamiento y generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia en RTX 5060 Ti 16 GB:

| Metrica | NVFP4-F8 (este pack) | F8 oficial (referencia) |
|---|---|---|
| Contexto maximo verificado | 262144 (256k) | 64k (128k no cabe) |
| Prompt processing (PP) | 5263,6 t/s | 4213,6 t/s (a 64k) |
| Token generation (TG) | 85,9 t/s | 67,9 t/s (a 64k) |
| Aceptacion de draft | 56,6 % | no disponible |
| VRAM | 10,13 GiB | 13,38 GiB |
| RAM | 4,85 GiB | no disponible |

## Requisitos de hardware

- VRAM estimada: 10,13 GiB con contexto de 256k y KV FP8 (medido en RTX 5060 Ti 16 GB); el pack pesa 9,9 GB en disco.
- RAM del sistema: 4,85 GiB medidos en la verificación.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como RTX 5060 Ti 16 GB; requiere Basalt 0.6.0 o superior.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y presumiblemente en otras Blackwell de 16 GB o más; en GPUs de 16 GB no Blackwell no está soportado por el runtime.
- Opciones de despliegue: exclusivamente el runtime Basalt (formato `.basalt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5263,6 t/s de prompt processing y 85,9 t/s de generación en RTX 5060 Ti 16 GB a 256k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Gemma 4 12B NVFP4-F8 (este pack) | 12B | 256k | NVFP4 MLP + FP8 | Apache 2.0 | Basalt (Blackwell) |
| Gemma 4 12B F8 oficial (pack Basalt) | 12B | 64k en 16 GB | FP8 | Apache 2.0 | Basalt |
| google/gemma-4-12B-it (original) | 12B | no disponible | BF16/FP16 | Apache 2.0 | Múltiples |

No se dispone de datos de benchmarks que permitan comparar calidad frente a alternativas de la misma categoría; la comparación anterior se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- Modelo text-only: no procesa imágenes ni audio; el checkpoint no incluye torre de visión.
- Dependencia de hardware: requiere NVIDIA Blackwell (sm_120) y Basalt 0.6.0+; no es portable a otros runtimes ni a GPUs anteriores.
- Formato propietario `.basalt`: no compatible con ecosistemas estándar como GGUF, safetensors o vLLM.
- La cuantización NVFP4 en MLP puede degradar la calidad respecto al modelo en BF16/FP16; no se aportan evaluaciones que cuantifiquen esa pérdida.
- Riesgo de alucinación: inherente al modelo base instruct; no se han publicado evaluaciones específicas para esta conversión.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base de Google.
- Idiomas soportados: no disponibles; se desconoce la cobertura multilingüe real de esta conversión.
- Uso comercial: la licencia Apache 2.0 del pack lo permite, pero conviene verificar los términos del modelo base de Google.
- Repositorio sin descargas ni likes y creado recientemente: no hay validación comunitaria ni informes independientes de calidad.
- El contexto de 256k está verificado en un único hardware (RTX 5060 Ti 16 GB); en GPUs con menos VRAM habrá que reducirlo.

## Enlaces

- Hugging Face del pack: https://huggingface.co/geoffsym/gemma-4-12B-it-NVFP4-F8-basalt
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Drafter: https://huggingface.co/google/gemma-4-12B-it-assistant
- Pack de referencia del autor del runtime: https://huggingface.co/jesdga/Gemma-4-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Gemma 4 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/gemma4.md
