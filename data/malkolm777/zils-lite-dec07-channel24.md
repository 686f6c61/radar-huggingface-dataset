# malkolm777/zils-lite-dec07-channel24

## Resumen

zils-lite-dec07-channel24 es un modelo experimental publicado por el usuario malkolm777 en Hugging Face, derivado de Qwen/Qwen3.5-0.8B mediante técnicas de fusión de pesos y adaptación de ganancia por canal. Se enmarca en el ecosistema Zils Lite, asociado a la red Bittensor, y forma parte de una familia de candidatos generados de forma iterativa a partir de "soups" (mezclas) de modelos previos. El nombre indica que es la variante correspondiente al 7 de diciembre de 2026, canal 24.

El modelo cuenta con 852.985.920 parámetros en formato safetensors (aproximadamente 0,85 mil millones), lo que lo sitúa en la categoría de modelos pequeños optimizados para inferencia eficiente. Hereda la arquitectura de Qwen3.5-0.8B, aunque la model card no detalla las características específicas de dicha arquitectura más allá del identificador `qwen3_5` y la presencia de código personalizado (`custom_code`).

La relevancia de este modelo es limitada fuera de su contexto experimental: no dispone de descargas ni interacciones, no se han publicado benchmarks, y su model card es extremadamente escueta. Está pensado como candidato dentro de un pipeline de evaluación de la red Bittensor (Zils), no como un modelo listo para producción. La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación técnica y de evaluaciones publicadas desaconseja su adopción sin una validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5-0.8B (tag `qwen3_5`), con código personalizado (`custom_code`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85 mil millones de parámetros. El modelo incorpora código personalizado (`custom_code`), lo que implica que su carga requiere `trust_remote_code=True` y que la implementación exacta de ciertas capas puede diferir del transformer estándar de Qwen. La model card menciona una "adaptación de ganancia por canal" (channel-gain adaptation) aplicada sobre un "soup" de dos miembros del 6 de diciembre de 2026, con contribuyentes previos preservados en la base. El hash del soup padre es `a3a33d6d5f521e4ecf64bc0546075bee705658726277d5f099c4cdfcfd719459` y la base servida upstream es Qwen/Qwen3.5-0.8B en la revisión `2fc06364715b967f1860aea9cf38778875588b17`.

No se especifican datos de entrenamiento: ni número de tokens, ni composición del dataset, ni si hubo RLHF, DPO o SFT. El proceso descrito es de fusión y adaptación de pesos (model merging con ajuste de ganancias por canal), no un entrenamiento desde cero. La model card indica que "the fixed decision readout is supplied by the pool chassis", lo que sugiere que la cabeza de decisión o readout final proviene del sistema contenedor (el "chassis" del pool Zils) y no del propio modelo, un detalle relevante para cualquiera que intente usarlo de forma autónoma.

## Capacidades

- Generación de texto y razonamiento general heredados de Qwen3.5-0.8B, aunque sin evaluaciones publicadas que lo confirmen tras la fusión.
- Capacidad potencial de código y matemáticas por herencia del modelo base, no verificada.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles. La model card no menciona ninguna.
- Integración con el ecosistema Zils/Bittensor: el modelo está diseñado para operar dentro de un pool con chassis propio que aporta el readout de decisión.

## Casos de uso

- Evaluación experimental en pipelines Zils/Bittensor: el modelo está pensado como candidato a evaluar dentro de la infraestructura del pool, donde el chassis aporta la cabeza de decisión; su uso principal es servir como participante en experimentos de fusión y selección de modelos.
- Investigación sobre model merging: útil para estudiar el efecto de la adaptación de ganancia por canal sobre un soup de dos miembros, comparando su comportamiento con el soup padre (hash indicado en la model card).
- Prototipado de bajo coste en local: con ~0,85B parámetros y pesos safetensors de 1,7 GB, puede cargarse en GPUs de consumo para pruebas rápidas de generación de texto, siempre que se acepte `trust_remote_code`.
- Reproducción de experimentos de la familia Zils Lite: sirve para replicar la cadena de derivaciones (Qwen3.5-0.8B → vllm-sr/d3-lite → joamCriff123/zils-lite-l1123q → este modelo) y verificar la trazabilidad de los pesos.
- Fine-tuning posterior como base pequeña: al ser Apache 2.0 y tener menos de mil millones de parámetros, puede servir como punto de partida para ajustes específicos en tareas de clasificación o generación acotada, aunque sin garantías de calidad por falta de evaluación.
- Test de integración de `custom_code`: útil para validar que el pipeline de despliegue (por ejemplo, vLLM o transformers con `trust_remote_code`) carga correctamente modelos con código personalizado antes de pasar a variantes mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 2 y 3 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB para pesos; en 4 bits, alrededor de 0,5 GB. No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (GTX 1650, RTX 3050, RTX 4060, T4). Para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria compartida, aunque con latencia alta.
- Opciones de despliegue: transformers con `trust_remote_code=True` (imprescindible por el `custom_code`); vLLM y TGI solo si soportan el código personalizado del modelo; llama.cpp/Ollama requerirían convertir los pesos a GGUF, paso no documentado.
- Latencia y throughput estimados: no disponibles. Para un modelo de ~0,85B en una RTX 4090 en FP16, cabría esperar decenas de tokens por segundo, pero no hay mediciones publicadas para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-lite-dec07-channel24 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Experimental, sin benchmarks, requiere `custom_code` |
| Qwen/Qwen3.5-0.8B | ~0,8B | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) | Base upstream del que deriva; documentación oficial disponible en su repo |
| joamCriff123/zils-lite-l1123q | no disponible | no disponible | no disponible | Hugging Face | Contribuyente previo de la cadena de fusión |
| vllm-sr/d3-lite | no disponible | no disponible | no disponible | Hugging Face | Contribuyente previo de la cadena de fusión |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, lo que impide estimar su calidad real frente al modelo base.
- Model card mínima: no se documentan datos de entrenamiento, idiomas, contexto ni comportamiento esperado; cualquier uso en producción exige una evaluación propia.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo.
- Dependencia del "pool chassis": la model card indica que el readout de decisión lo aporta el chassis del pool, por lo que el modelo puede no funcionar de forma autónoma como un generador de texto estándar.
- Riesgo de alucinación: inherente a los modelos de ~0,8B, especialmente en tareas de razonamiento multi-paso y matemáticas; no hay evaluaciones que lo cuantifiquen.
- Sesgos: no documentados; al heredar de Qwen3.5-0.8B, arrastra los sesgos del modelo base y de los datasets usados en las fusiones previas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad legal y técnica recae en el usuario.
- Fecha de creación futura (2026-12-07): el repositorio parece generado en un entorno de experimentación con fechas no convencionales; conviene verificar la integridad de los pesos antes de usarlos.
- Sin cuantizaciones publicadas: para desplegar en entornos con poca VRAM habría que generarlas, con el riesgo de degradación no medida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malkolm777/zils-lite-dec07-channel24
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Contribuyente previo: https://huggingface.co/vllm-sr/d3-lite
- Contribuyente previo: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
