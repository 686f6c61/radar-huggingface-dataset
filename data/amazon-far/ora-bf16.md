# Amazon-FAR/Ora-BF16

## Resumen

Ora-BF16 es la exportación en precisión BF16 (sin cuantización) de Ora, un modelo visión-lenguaje-acción (VLA) de 9B parámetros desarrollado por Amazon-FAR. El modelo razona en lenguaje natural y controla dos brazos robóticos a una frecuencia de 30 Hz, resolviendo el problema de unificar percepción visual, razonamiento textual y generación de acciones motoras en una única política.

El modelo está construido como un fine-tuning de Qwen/Qwen3.5-9B y se distribuye con el procesador de cámara y los tokenizadores de texto y de acciones incluidos en el repositorio. La ficha corresponde a la variante BF16, pensada para quienes necesitan los pesos de referencia o no disponen de aceleración para FP8 o NVFP4.

Su relevancia actual radica en que los modelos VLA de código abierto con licencia Apache 2.0 y control bimanual a 30 Hz son escasos; Ora publica pesos, tokenizadores y un pipeline de robótica listo para integrarse en stacks de control.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5-9B (transformer visión-lenguaje-acción); detalles internos no disponibles |
| Parámetros totales | 9.441.393.904 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (referencia); el autor menciona FP8 y NVFP4 como alternativas en otros checkpoints |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ora se basa en Qwen3.5-9B mediante fine-tuning, según los metadatos del Hub (`base_model_relation: finetune`). El pipeline declarado es `robotics` y el repositorio incluye, además de los pesos BF16, el procesador de cámara y los tokenizadores de texto y de acciones, lo que indica un diseño de política que tokeniza las acciones motoras y las genera de forma autoregresiva junto con el razonamiento textual.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon", por lo que los detalles de arquitectura interna (más allá de la base Qwen3.5-9B) y del procedimiento de entrenamiento no están disponibles.

## Capacidades

- Razonamiento en lenguaje natural ("reasons in words") como paso previo o acompañante a la generación de acciones.
- Control bimanual de dos brazos robóticos a 30 Hz.
- Procesamiento de entrada visual mediante el procesador de cámara incluido en el repositorio.
- Tokenización y generación de acciones motoras mediante tokenizador de acciones dedicado.
- Capacidades de visión-lenguaje heredadas de la base Qwen3.5-9B (no detalladas en la información disponible).
- Soporte de tool calling, agentes multi-paso, modo thinking o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Control de manipulación bimanual en laboratorio: el modelo recibe imágenes de cámara y genera comandos para dos brazos a 30 Hz, adecuado para tareas de pick-and-place coordinado donde se requiere razonamiento textual intermedio.
- Investigación en políticas VLA: al publicarse los pesos BF16 de referencia junto con los tokenizadores, sirve como baseline reproducible para comparar variantes cuantizadas (FP8, NVFP4) frente a la referencia.
- Integración en stacks de robótica con runtime sin aceleración FP8/NVFP4: la variante BF16 es la opción indicada por el autor cuando la GPU o el runtime no soportan esos formatos.
- Prototipado de agentes robóticos que combinan razonamiento en lenguaje y acción motora: el modelo puede generar una justificación textual y la secuencia de acciones asociada en la misma política.
- Evaluación de transferencia desde modelos de lenguaje a control motor: al derivar de Qwen3.5-9B, permite estudiar cuánto conocimiento lingüístico y visual se conserva tras el fine-tuning para robótica.
- Benchmarking de frecuencia de control: con 30 Hz declarados, es utilizable como referencia para medir latencia de extremo a extremo en pipelines de inferencia robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9.441.393.904 parámetros × 2 bytes), más overhead de activaciones, procesador de cámara y KV cache; el tamaño del repositorio es de 19,0 GB.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, se requiere una GPU con al menos 24 GB de VRAM para BF16 con margen limitado, o GPUs de datacenter (A100, H100) para mayor holgura.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos BF16 (≈19 GB) queda por encima de GPUs de 16 GB y al límite de GPUs de 24 GB.
- Opciones de despliegue: no disponible; el autor menciona explícitamente runtimes con aceleración FP8 o NVFP4 como alternativa a BF16, pero no enumera frameworks concretos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: el autor declara control a 30 Hz para el modelo; no se proporcionan cifras de latencia por token ni throughput de texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16 | 9,44B | no disponible | VLA bimanual a 30 Hz | Apache 2.0 | Pesos BF16 en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (aprox.) | no disponible | Lenguaje/visión | no disponible en esta ficha | Hugging Face |
| Otras políticas VLA open source | no disponible | no disponible | Robótica | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos VLA alternativos en la información proporcionada, por lo que la comparativa se limita a la relación con su modelo base.

## Limitaciones y advertencias

- No se han publicado datos de entrenamiento, composición del dataset ni evaluación de sesgos; el riesgo de sesgo en percepción visual y en decisiones motoras no está caracterizado.
- Riesgo de alucinación en el razonamiento textual intermedio: al generar texto y acciones con la misma política, no hay garantía de que la justificación verbal refleje el estado real del entorno.
- El control a 30 Hz depende del hardware y del runtime; en BF16 sin aceleración FP8/NVFP4 la latencia puede no cumplir el objetivo declarado.
- La longitud de contexto no está especificada, lo que impide valorar el histórico de observaciones que admite la política.
- Los idiomas soportados no están indicados; no se puede asumir cobertura multilingüe.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el uso en robots reales requiere validación de seguridad independiente; el autor no documenta límites de fuerza, par ni protocolos de parada.
- El paper, el código de entrenamiento y la infraestructura de RL están anunciados como "coming soon"; la reproducibilidad completa no está disponible todavía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Amazon-FAR/Ora-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Web del proyecto: https://ora-omni.github.io
- GitHub (README de uso): https://github.com/amazon-far/Ora#usage
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
