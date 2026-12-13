# DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF

## Resumen

Reap-Qwen4-27B-A3B-V1-Censored-GGUF es una conversión a formato GGUF de una poda de expertos del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario DRYGLYPH. La poda aplica la técnica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999, Cerebras), que reduce los expertos enrutados de cada capa MoE de 256 a 192, manteniendo un cómputo activo de clase A3B (top-8 enrutados más un experto compartido). No es un lanzamiento oficial de Qwen.

El modelo conserva la postura de rechazo del modelo base sin cirugía de alineación adicional (de ahí la etiqueta "Censored" en el nombre), y está pensado para servir localmente en llama.cpp con un consumo de recursos reducido respecto al original. Se distribuye en tres niveles de cuantización: Q4_K_M como suelo, Q8_0 y BF16.

La relevancia de esta ficha radica en que documenta una vía de compresión local de un MoE grande con contexto teórico de 400.000 tokens, soporte nativo de tool calling y modo de razonamiento activado por defecto, todo bajo licencia Apache 2.0. No obstante, el autor advierte que el rendimiento real depende del hardware y que las cuantizaciones por debajo de 4 bits fueron descartadas por incoherencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, poda REAP de expertos enrutados |
| Parametros totales | 48.116.926.336 (según safetensors del modelo base); la poda reduce expertos por capa de 256 a 192 |
| Parametros activos | Clase A3B (top-8 enrutados más experto compartido) |
| Longitud de contexto | 400.000 tokens en la configuración Stage-A (nativo del base: 1.048.576); ~200.192 probado en carga real |
| Tipos de cuantizacion | Q4_K_M (suelo), Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts. Esta versión aplica una poda de expertos en un solo paso mediante REAP, que pondera la activación de cada experto por el router para decidir cuáles eliminar. Se reducen los expertos enrutados de 256 a 192 por capa, conservando el experto compartido y una selección top-8 en tiempo de inferencia, lo que mantiene un cómputo activo de clase A3B. El autor indica que la capacidad de tool calling y agentes del modelo base sobrevivió intacta a la poda en la práctica, aunque no se re-ejecutaron los benchmarks del base sobre este build.

Los archivos GGUF incluyen los pesos MTP (multi-token prediction) internamente (tensores `blk.40.nextn.*`, `nextn_predict_layers = 1`), lo que permite decodificación especulativa sin archivo auxiliar. El chat template embebido fija `reasoning_effort="high"` y `preserve_thinking`, de modo que el razonamiento está activado por defecto y no requiere toggle. También se incluyen metadatos de muestreo (`general.sampling.temp = 1.0`, `top_k = 20`, `top_p = 0.95`). No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset de la poda.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Razonamiento explícito con etiquetas think activadas por defecto; el esfuerzo es ajustable vía `reasoning_effort` (`xhigh` / `high` / `low` / `off`; `enable_thinking=False` equivale a off).
- Tool calling y function calling nativos, heredados del post-entrenamiento de Qwen4.
- Flujos de agente multi-paso sin andamiaje adicional (probado en stacks tipo LM Studio/Bionic).
- Decodificación especulativa mediante pesos MTP embebidos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión (no se incluyen tensores `mmproj`).

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener sesiones de hasta ~200.000 tokens en configuraciones probadas, adecuado para analizar documentos extensos o historiales de conversación largos sin truncar.
- Servicio de agentes con tool calling: al heredar el soporte nativo de function calling de Qwen4, puede integrarse en pipelines que planifican, invocan herramientas y mantienen estructura multi-paso, por ejemplo en automatización de tareas de oficina o consultas a APIs.
- Generación de código asistida en local: con Q4_K_M en una GPU de consumo más offload a RAM, permite autocompletado y refactorización sin depender de la nube, útil en entornos con requisitos de privacidad.
- Razonamiento matemático y analítico: el modo thinking por defecto favorece respuestas con cadena de razonamiento en problemas de varios pasos, útil para tutoría o verificación de cálculos.
- Despliegue en estaciones de trabajo con VRAM limitada: la poda REAP y la opción `--n-cpu-moe` permiten servir un MoE de ~48.000 millones de parámetros en un rig con RTX 4090 de 24 GB y 192 GB de RAM, como documenta el autor.
- Prototipado e investigación sobre compresión de MoE: sirve como referencia práctica de hasta dónde aguanta la poda REAP a 0,25 de ratio antes de perder coherencia (el autor descartó Q2_K y Q3_K_M).
- Evaluación de decodificación especulativa: los pesos MTP embebidos permiten medir ganancias de throughput en llama.cpp sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los benchmarks agénticos del modelo base no se re-ejecutaron sobre este build y que deben tratarse como heredados, no medidos aquí.

## Requisitos de hardware

- VRAM estimada: el autor probó en una RTX 4090 de 24 GB con 192 GB de RAM del sistema, forzando las capas MoE de las primeras 23 capas a CPU (`--n-cpu-moe 23`). Se recomienda mantener al menos ~4 GB de VRAM libres con thinking activado.
- Tamaños de archivo: Q4_K_M 30.958.896.736 bytes (~30,9 GB), Q8_0 51.201.446.240 bytes (~51,2 GB), BF16 96.280.711.872 bytes (~96,3 GB).
- GPU recomendadas: RTX 4090 (probada por el autor); para Q8_0 y BF16 se requiere mayor VRAM o combinación con offload a RAM. No se dispone de datos para A100/H100 en la información.
- Cabe en GPU de consumo solo parcialmente: Q4_K_M requiere offload de capas MoE a RAM del sistema en una GPU de 24 GB.
- Opciones de despliegue: llama.cpp y LM Studio (probado); el repo declara compatibilidad con endpoints. vLLM, TGI y Ollama no se mencionan en la información.
- Ajustes de runtime probados: cuantización de caché K y V en Q8_0, Flash Attention activado, batch físico y de evaluación 2048/2048, 8 expertos computados (constante del diseño A3B, no subir).
- Muestreo probado: temperature 1.0, top_k 20, top_p 0.95, min_p 0.05, repeat_penalty 1.1; evitar decodificación greedy.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Reap-Qwen4-27B-A3B-V1-Censored (este) | ~48.100 M totales, A3B activos | 400.000 (Stage-A) | Apache 2.0 | GGUF | Poda REAP 0,25 sobre Qwen4-35B-A3B |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M (según nombre) | 1.048.576 nativo | Apache 2.0 | safetensors | Sin poda; mayor contexto nativo y pesos completos |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La poda REAP reduce la capacidad del modelo base; no se han medido benchmarks sobre este build, por lo que la degradación real es desconocida.
- Las cuantizaciones Q2_K y Q3_K_M fueron construidas y retiradas: Q2_K colapsó en incoherencia total y Q3_K_M mostró alucinaciones y rechazos no provocados. Q4_K_M es el suelo recomendado.
- El contexto de 400.000 tokens es teórico; el autor documenta ~200.192 tokens como cifra cómoda en su rig. Si el hardware no acompaña, el `n_ctx` real manda.
- La postura de rechazo se hereda sin modificar del modelo base; puede rechazar solicitudes legítimas en dominios sensibles.
- Riesgo de alucinación inherente a modelos de lenguaje, agravado en configuraciones de contexto muy grandes o con cuantizaciones bajas.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de la del base.
- Licencia Apache 2.0 permite uso comercial, pero al ser una poda no oficial de Qwen, la responsabilidad de validación recae en el desplegador.
- No incluye visión; es estrictamente texto.
- El nombre "Censored" no implica censura adicional aplicada por el autor, sino la postura de rechazo heredada.

## Enlaces

- Hugging Face: https://huggingface.co/DRYGLYPH/Reap-Qwen4-27B-A3B-V1-Censored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper REAP (Cerebras): https://arxiv.org/abs/2510.13999
