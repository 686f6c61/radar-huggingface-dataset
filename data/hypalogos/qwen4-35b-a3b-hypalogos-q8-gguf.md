# hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF

## Resumen

Qwen4-35B-A3B-Hypalogos-Q8 es una cuantización de 8 bits en formato GGUF del modelo Qwen4-35B-A3B del equipo Qwen, publicada por Hypalogos (marca de Token Forge Ltd.) y optimizada para su motor de inferencia propietario. El modelo base es un transformer MoE con 55.518.065.792 parámetros totales según los safetensors del repositorio original, aunque la nomenclatura comercial lo etiqueta como "35B-A3B" (35.000 millones de parámetros totales y 3.000 millones activos por token, según la convención de nombres de Qwen). Esta build concreta contiene únicamente el modelo de lenguaje: la entrada de visión del original no está incluida.

La propuesta de valor del repositorio es la fidelidad respecto al modelo en BF16: 0.021 de divergencia KL a 2K tokens de contexto y 0.024 a 16K, con una coincidencia del 94,4% y 95,9% en el token más probable respectivamente. Para ello se cuantizan todas las matrices de pesos en Q8_0 (incluidos los expertos enrutados), salvo excepciones documentadas: la tabla de embeddings N-gram en IQ4_NL, las puertas de atención lineal, routers, convoluciones y normas en F32, y las proyecciones del indexer de atención dispersa en BF16.

El paquete incluye además un archivo separado con la cabeza de predicción multi-token (MTP) del modelo original, que el motor Hypalogos usa como drafter para decodificación especulativa. El modelo se distribuye bajo licencia Apache 2.0, igual que el original, y está pensado para despliegues con dos GPU o una GPU con parte del modelo en RAM del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal/dispersa (arquitectura Qwen4; detalles finos no disponibles) |
| Parametros totales | 55.518.065.792 (safetensors del modelo base); etiquetado comercial "35B" |
| Parametros activos | 3.000 millones (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | 262.144 tokens por defecto en las recetas Hypalogos; hasta 1.000.000 tokens con la configuración de compatibilidad |
| Tipos de cuantizacion | Q8_0 (matrices de pesos y expertos enrutados), IQ4_NL (tabla de embeddings N-gram `per_layer_token_embd`), F32 (puertas de atención lineal `ssm_beta_alpha`, routers `ffn_gate_inp*`, convoluciones, normas), BF16 (proyecciones del indexer de atención dispersa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo de 48.849.448.128 bytes; drafter MTP de 937.975.744 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora mecanismos de atención lineal (los tensores `ssm_beta_alpha` sugieren componentes de tipo state-space o atención lineal con puertas) y atención dispersa mediante un indexer con proyecciones propias. La cuantización conserva estas estructuras en precisión alta (F32 y BF16) precisamente porque son sensibles a la cuantización, mientras que las matrices grandes de los expertos se mantienen en Q8_0. La tabla de embeddings N-gram se degrada a IQ4_NL y el runtime puede mantenerla en RAM del sistema, junto con el embedding de tokens.

El proceso de cuantización se realizó con `llama-quantize` de llama.cpp, partiendo del GGUF en BF16 de Unsloth y de la importance matrix de ggml-org, con recorte de 40 capas (`--prune-layers 40`) y una receta de tipos por tensor (`recipe/Hypalogos-Q8.txt`). El tiempo de construcción documentado es de unos 4 minutos en 16 hilos de CPU. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen y no están incluidos en la información proporcionada. La innovación destacable de esta build es la separación de la cabeza MTP en un archivo independiente para habilitar decodificación especulativa en el motor Hypalogos.

## Capacidades

- Generación de texto conversacional y de código, orientada según la model card a "transcripciones de programación agéntica".
- Razonamiento multi-paso con modo "thinking" (la model card menciona "thinking off" como condición de benchmark, lo que implica que existe un modo de razonamiento activable).
- Predicción multi-token mediante la cabeza MTP incluida como drafter, que acelera la decodificación especulativa.
- Soporte de contexto largo: 262K tokens por defecto y hasta 1M con configuración específica.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidad de visión: no incluida en esta build (el archivo es solo texto; la entrada de visión del modelo original no está en el GGUF).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes de programación agéntica: el modelo está medido sobre transcripciones de coding agéntico y mantiene alta fidelidad al BF16 en ese dominio, por lo que es adecuado para agentes que editan código en múltiples pasos dentro de un IDE o pipeline.
- Generación de código en producción con contexto largo: con 262K tokens por defecto puede ingerir repositorios medianos o historiales de conversación extensos sin truncar, y el modo Q8 preserva la distribución del modelo original.
- Despliegue en estaciones de trabajo con dos GPU de 24-32 GB: la receta `qwen4-q8-2gpu` requiere dos GPU y 32 GB de RAM de sistema, lo que encaja en Workstations con dos Radeon AI PRO R9700 o equivalentes NVIDIA.
- Servicio de chat con throughput moderado: el benchmark documentado de ~129 tokens/s en dos Radeon AI PRO R9700 con thinking desactivado y decodificación greedy permite atender conversaciones interactivas de un solo usuario con latencia aceptable.
- Procesamiento de documentos largos y resúmenes: la ventana de hasta 1M tokens (con configuración de compatibilidad) habilita análisis de contratos, informes o bases de código completas en una sola pasada.
- Evaluación y comparación de cuantizaciones: el repositorio publica métricas KL y de coincidencia de token frente a BF16, lo que lo convierte en referencia para validar otras cuantizaciones del mismo modelo base.
- Investigación sobre decodificación especulativa: la cabeza MTP separada permite experimentar con drafters y comparar aceleraciones sin reentrenar el modelo principal.

## Benchmarks y rendimiento

| Metrica | Hypalogos Q4 | Hypalogos Q8 (este) |
|---|---|---|
| Divergencia KL, contexto 2K | 0.034 | 0.021 |
| Divergencia KL, contexto 16K | 0.035 | 0.024 |
| Coincidencia de token top, 2K | 92,7% | 94,4% |
| Coincidencia de token top, 16K | 94,7% | 95,9% |

| Metrica de serving | Valor |
|---|---|
| Throughput en 2x AMD Radeon AI PRO R9700 | ~129 tokens/s (thinking off, greedy, ~2.000 tokens de código en conversación) |
| Contexto de conversación por defecto | 262.144 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son de fidelidad de cuantización y de serving, no de calidad de tarea.

## Requisitos de hardware

- Pesos en GPU: aproximadamente 36,8 GB; adicionalmente unos 12,1 GB (tabla N-gram y embedding de tokens) que el runtime puede mantener en RAM del sistema.
- VRAM estimada: ~37 GB en GPU para la receta de dos GPU; en la receta de una GPU, parte del modelo va a RAM del sistema.
- RAM de sistema: 32 GB para la receta `qwen4-q8-2gpu`; 96 GB para `qwen4-q8-1gpu`, o 64 GB elevando el límite del driver.
- GPU recomendadas: dos AMD Radeon AI PRO R9700 (configuración medida); no se documentan pruebas con A100, H100 ni RTX 4090 en la información disponible.
- ¿Cabe en GPU de consumo? No de forma completa: los ~37 GB de pesos superan los 24 GB de una RTX 4090; sería necesario repartir entre GPU y RAM o usar varias GPU.
- Opciones de despliegue: Hypalogos Inference Engine (motor propietario, con recetas `qwen4-q8-2gpu` y `qwen4-q8-1gpu` y comando de verificación `hypalogos-check`); llama.cpp en builds con soporte de Qwen4-35B-A3B (añadido en diciembre de 2026). El archivo drafter está en el formato que carga el motor Hypalogos.
- Latencia y throughput: ~129 tokens/s en 2x Radeon AI PRO R9700 con thinking desactivado y decodificación greedy; no hay datos de latencia por token ni de throughput con thinking activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Hypalogos-Q8 (este) | 55,5B totales (etiqueta 35B-A3B) | 262K por defecto, 1M configurable | Q8_0 con excepciones | Apache 2.0 | Requiere motor Hypalogos o llama.cpp reciente; incluye drafter MTP |
| Qwen4-35B-A3B-Hypalogos-Q4 | 55,5B totales (etiqueta 35B-A3B) | mismo base | Q4 (detalles no disponibles) | Apache 2.0 | Una GPU; KL 0.034 a 2K; más rápido en chat individual |
| Qwen4-35B-A3B (BF16 original) | 55,5B totales | mismo base | BF16 | Apache 2.0 | Referencia de calidad; incluye visión; mayor huella de memoria |

No se dispone de datos de benchmarks de tarea para comparar con otros modelos de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- La build no incluye la entrada de visión del modelo original; cualquier caso de uso multimodal requiere el modelo base completo.
- La cuantización introduce desviaciones respecto al BF16: 0.021 de KL a 2K y 0.024 a 16K, con un 94,4% y 95,9% de coincidencia en el token top; no es una réplica exacta.
- El rendimiento medido (~129 tokens/s) corresponde a una configuración concreta (2x Radeon AI PRO R9700, thinking off, greedy) y no es extrapolable a otras GPU.
- El motor Hypalogos Inference Engine es software propietario de pago; los archivos del modelo son gratuitos bajo Apache 2.0, pero el flujo recomendado depende de una licencia comercial del motor.
- El archivo drafter debe descargarse junto al modelo y colocarse en la misma carpeta; sin él, la decodificación especulativa no funciona en el motor Hypalogos.
- El soporte en llama.cpp requiere builds posteriores a diciembre de 2026; versiones anteriores no cargarán el archivo.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación en la documentación proporcionada; deben evaluarse empíricamente antes de usar en producción.
- La receta de una GPU exige 96 GB de RAM de sistema (o 64 GB con ajuste del driver), lo que limita el despliegue a equipos con memoria abundante.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene revisar el archivo NOTICE y PROVENANCE por las modificaciones declaradas respecto al modelo de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q8-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Q4 de Hypalogos: https://huggingface.co/hypalogos/Qwen4-35B-A3B-Hypalogos-Q4-GGUF
- Motor Hypalogos: https://hypalogos.ai
- Benchmarks de Hypalogos: https://hypalogos.ai/benchmarks.html
- Guía de inicio: https://hypalogos.ai/getting-started.html
- Descargas del motor: https://hypalogos.ai/download.html
