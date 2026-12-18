# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. Se trata de una conversión automática al formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización con trellis que reduce el modelo a una tasa efectiva de 2,01 bits por peso (bpw), ocupando 27,13 GB en disco.

El objetivo declarado del checkpoint es caber en un presupuesto de 24 GiB de VRAM con una ventana de contexto de 128k tokens y KV cache en cuantización q8, manteniendo portabilidad hardware entre runtimes CUDA (sm_70 en adelante) y Apple Metal. El modelo base es un MoE de 95B de parámetros totales con 7B activos (según la nomenclatura A7B), orientado a generación de texto.

Su relevancia radica en que permite ejecutar un modelo de 95B parámetros en GPUs de consumo de 24 GB (como la RTX 4090) mediante una cuantización agresiva de 2 bpw, algo que con cuantizaciones tradicionales de 4 bits requeriría aproximadamente el doble de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), según nomenclatura del modelo base; detalles internos no disponibles |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base) |
| Longitud de contexto | 128k tokens (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 2,01 bpw efectivos, KV cache q8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .fitq (formato propietario FITQ 1.0, hardware-neutral) |

## Arquitectura y entrenamiento

El checkpoint es una derivación cuantizada del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, que por su nomenclatura corresponde a una arquitectura Mixture of Experts con 95B parámetros totales y 7B activos por token. No se dispone de información detallada sobre la arquitectura interna (número de capas, dimensión de atención, número de expertos, mecanismo de enrutamiento) ni sobre el proceso de entrenamiento del modelo base (tokens de entrenamiento, composición del dataset, uso de RLHF o DPO).

La innovación técnica de este checkpoint concreto es el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización con trellis que logra 2,01 bits por peso de forma determinista y hardware-neutral. Según la model card, el mismo archivo .fitq se ejecuta sin reconversión en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, así como en Apple Metal. La conversión se realizó en una máquina EPYC2 con 3× Tesla V100 (sm_70) usando el fork público wjsghk7664/fitq-Volta, derivado de Morrowmake/fitq (Apache-2.0). La integridad del archivo se verificó con `fitq verify PASS` y un SHA-256 registrado en SHA256SUMS.txt.

## Capacidades

- Generación de texto autoregresiva (pipeline: text-generation).
- Razonamiento y procesamiento de contexto largo: ventana objetivo de 128k tokens según la conversión.
- Capacidad MoE con 7B parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 95B.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en la ficha).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo de 24 GB: el checkpoint está dimensionado para caber en 24 GiB de VRAM con KV q8, lo que permite ejecutar un modelo de 95B parámetros (7B activos) en una RTX 4090 o similar sin necesidad de hardware de datacenter.
- Procesamiento de documentos largos: la ventana de 128k tokens permite analizar contratos, informes o bases de código extensas en una sola pasada, siempre que la calidad de la cuantización a 2 bpw sea aceptable para la tarea.
- Despliegue en entornos con restricciones de memoria: el formato .fitq hardware-neutral permite mover el mismo archivo entre máquinas con CUDA (Ampere, Ada, Hopper, Blackwell, Volta) y Apple Metal sin reconversión, útil en flotas heterogéneas.
- Prototipado e investigación de cuantización: el checkpoint sirve como caso de estudio reproducible (verificación SHA-256, conversión determinista) para evaluar el impacto de 2 bpw en un MoE de 95B frente a cuantizaciones de 4 u 8 bits.
- Evaluación comparativa de formatos: al ser un derivado directo de un modelo base identificado, permite comparar calidad de salida entre el original y la versión FITQ 2,01 bpw en tareas de generación de texto.
- Servicio de generación de texto con presupuesto de VRAM ajustado: integrable en servidores de inferencia que prioricen densidad de modelo por GPU sobre precisión numérica, aceptando la degradación inherente a 2 bpw.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24 GiB con KV cache en q8 y contexto de 128k, según el presupuesto declarado en la model card.
- Tamaño en disco: 27,13 GB (tamaño del repositorio), con tasa efectiva de 2,01 bpw.
- GPU recomendadas: RTX 4090 (24 GB) como objetivo principal; también compatible con A100, H100, RTX 30 (Ampere), RTX 50 (Blackwell), V100 (Volta) y Apple Metal según la especificación FITQ 1.0.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: runtime FITQ (librería `fitq`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw | 95B totales / 7B activos | 128k | FITQ 1.0, 2,01 bpw | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | pesos originales (presumiblemente 16-bit) | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Alternativas de 95B MoE cuantizadas a 4 bits | 95B totales / 7B activos | variable | 4 bpw típico | variable | no disponible en la información proporcionada |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base del que deriva.

## Limitaciones y advertencias

- La cuantización a 2,01 bpw es extremadamente agresiva; es esperable degradación de calidad frente al modelo base, aunque no se han publicado métricas que la cuantifiquen.
- El checkpoint tiene 0 descargas y 0 likes, y fue publicado en diciembre de 2026; no hay evidencia comunitaria de su funcionamiento en producción.
- El formato .fitq requiere el runtime FITQ, que no es un estándar ampliamente adoptado como GGUF o safetensors; la compatibilidad con herramientas habituales (vLLM, llama.cpp, Ollama) no está confirmada.
- La licencia mistral-5-ecosystem-open-weight-license impone términos específicos de uso; es necesario revisar LICENSE.md antes de cualquier uso comercial.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar el rendimiento multilingüe.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en contextos de 128k reales.
- El modelo base es una versión "Preview", lo que sugiere que puede no ser una versión final estable.
- La conversión se realizó en hardware Volta (V100) mediante un fork comunitario del conversor FITQ; aunque se declara bit-exact respecto a la especificación, conviene verificar la integridad con SHA256SUMS.txt.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ: https://github.com/Morrowmake/fitq
- Fork Volta de FITQ: https://github.com/wjsghk7664/fitq-Volta
- Licencia (LICENSE.md): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw/blob/main/LICENSE.md
- Verificación de integridad (SHA256SUMS.txt): https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-2.0bpw/blob/main/SHA256SUMS.txt
