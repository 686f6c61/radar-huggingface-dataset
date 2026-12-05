# experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource

## Resumen

Qwen3.5-2B-MobileAgent-Dev-MultiSource es un modelo de visión-lenguaje de 2.213 millones de parámetros desarrollado por ExperimentalMachines, resultado de un ajuste fino por LoRA sobre Qwen/Qwen3.5-2B. Su propósito es actuar como agente de uso de telefonía Android: recibe un objetivo en lenguaje natural, el historial de los últimos pasos y una captura de pantalla, y emite una única acción siguiente en formato JSON con coordenadas normalizadas en una rejilla de 0 a 1000.

El modelo se entrenó sobre el conjunto MobileAgent-SFT-MultiSource (78.982 filas que combinan AndroidControl, GUI-Odyssey, AMEX y ScreenQA) con 1.250 pasos de SFT, rango LoRA 64 y alpha 128, manteniendo congelado el torre de visión y fusionando el adaptador en los pesos finales. La arquitectura subyacente es la del transformer multimodal Qwen3.5, con pipeline image-text-to-text y soporte de etiquetas think para un razonamiento breve antes de cada acción.

Es relevante como pieza de comparación: el propio autor lo marca explícitamente como modelo de desarrollo, conservado solo para reproducir resultados y no recomendado para uso real. La mezcla de datos MultiSource acabó rompiendo el bucle del agente (3 de 116 en AndroidWorld), por lo que este modelo nunca se evaluó en ese entorno y queda restringido a evaluación offline. La línea principal del proyecto es LFM3-VL-2B-MobileAgent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), vision-lenguaje, ajuste LoRA fusionado |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit GGUF disponible en repo separado; safetensors en BF16/FP32 segun pesos |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers); GGUF 4-bit en repo aparte; adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal con torre de visión, y se ajusta mediante LoRA SFT (rango 64, alpha 128) aplicado únicamente al modelo de lenguaje, con la torre de visión congelada. El adaptador se fusiona en los pesos finales y también se conserva en `lora_adapter/`. El entrenamiento consistió en 1.250 pasos con lotes de 32 filas y tasa de aprendizaje 2e-4 sobre el dataset MobileAgent-SFT-MultiSource en el commit `42f7f763`, que integra AndroidControl, GUI-Odyssey, AMEX y ScreenQA.

La entrada se compone de una captura de pantalla por paso, redimensionada a un área máxima de 880 × 880 píxeles (unos 720 tokens de imagen), junto con el objetivo (`Goal: …`), los últimos 8 pasos en formato `n. <intent> -> <action JSON>` y la pregunta `What is the next action?`. La salida es un bloque con etiquetas think que contiene una intención corta seguido de una única acción JSON compacta. La decodificación recomendada es con thinking activado y temperatura 0.

## Capacidades

- Generación de acciones de agente móvil Android en formato JSON estructurado: click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Comprensión de capturas de pantalla de interfaz de usuario con localización de elementos mediante coordenadas normalizadas en rejilla 0-1000.
- Razonamiento breve previo a la acción mediante etiquetas think (intención corta antes del JSON).
- Respuesta a preguntas sobre el contenido de la pantalla mediante la acción `answer`.
- Detección de finalización o imposibilidad de tarea mediante la acción `status` con valores `complete` o `infeasible`.
- Seguimiento de contexto de tarea limitado a los últimos 8 pasos en texto.
- Capacidades multilingües: solo inglés, tanto en objetivos como en intenciones.
- No se documenta soporte de tool calling genérico ni function calling más allá del esquema de acciones propio.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar los resultados de la comparación entre bases Qwen3.5-2B y LFM3-VL-2B sobre el mismo dataset, útil para estudiar el efecto del modelo base en tareas de agente GUI.
- Evaluación offline de agentes móviles: permite medir precisión de pasos de alto y bajo nivel sobre AndroidControl sin necesidad de un dispositivo real, gracias a su salida JSON determinista con temperatura 0.
- Análisis de mezclas de datos: al estar entrenado con MultiSource (AndroidControl + GUI-Odyssey + AMEX + ScreenQA), sirve para estudiar cómo cada fuente afecta al rendimiento en tareas de localización, respuesta a preguntas de pantalla y acciones secuenciales.
- Prototipado de pipelines de automatización de pruebas de UI: el modelo puede generar acciones candidatas sobre capturas estáticas para validar esquemas de anotación o construir datasets sintéticos, siempre en entorno controlado.
- Investigación sobre razonamiento corto en agentes: el uso de etiquetas think con intención breve permite analizar la contribución del razonamiento explícito a la precisión de la acción siguiente.
- Estudio de fallos en bucles de agente: dado que la mezcla MultiSource rompió el bucle del agente, el modelo es un caso de análisis para investigar qué distribuciones de datos degradan la coherencia multi-paso.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-2B MultiSource | LFM3-VL-2B MultiSource |
|---|---|---|
| AndroidControl test, precisión de paso alto/bajo nivel | 0.739 / 0.907 | 0.716 / 0.893 |
| Precisión terminal `complete` | 0.750 | 0.732 |
| Dev splits: GUI-Odyssey / AMEX / ScreenQA | 0.724 / 0.739 / 0.756 | 0.644 / 0.735 / 0.764 |
| MMStar / MMLU | 54,0 % / 56,0 % | 54,6 % / 50,9 % |

No se ejecutó en AndroidWorld: la mezcla MultiSource rompió el bucle del agente (3 de 116 en el modelo LFM3 equivalente), por lo que el autor descartó esa evaluación. Todos los resultados son offline.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 4,5 GB solo para pesos, más overhead de activaciones y tokens de imagen (unos 720 tokens por captura); en torno a 6-8 GB en la práctica. En GGUF 4-bit, alrededor de 1,5-2 GB de pesos.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para inferencia en BF16 con holgura; RTX 4060 Ti 16 GB o superiores para cuantización 4-bit.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16 y en 4-6 GB con GGUF 4-bit.
- Opciones de despliegue: transformers (librería declarada), llama.cpp u Ollama mediante el GGUF 4-bit publicado, y servidores compatibles con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-MobileAgent-Dev-MultiSource | 2,21 B | No disponible | AndroidControl 0,739 / 0,907; terminal 0,750; MMLU 56,0 % | Apache-2.0 | Hugging Face (modelo de desarrollo) |
| LFM3-VL-2B-MobileAgent (MultiSource) | No disponible | No disponible | AndroidControl 0,716 / 0,893; terminal 0,732; MMLU 50,9 % | No disponible en la información | Hugging Face (línea principal del proyecto) |
| Qwen/Qwen3.5-2B (base) | 2,21 B (aprox.) | No disponible | No evaluado en tareas de agente en esta ficha | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo marca explícitamente como no recomendado y conservado solo para reproducibilidad. La línea principal es LFM3-VL-2B-MobileAgent.
- La mezcla MultiSource rompió el bucle del agente (3 de 116 en AndroidWorld en el modelo LFM3 equivalente), por lo que no es apto para ejecución multi-paso en entornos reales.
- Solo admite objetivos en inglés; no se documenta soporte de otros idiomas.
- Memoria limitada a los últimos 8 pasos en texto; sin memoria visual más allá de la captura actual.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento, lo que limita su robustez ante estados no vistos.
- Riesgo de alucinación en la localización de elementos y en la generación de acciones: no hay garantía de que las coordenadas correspondan a elementos interactivos reales.
- Advertencia de seguridad explícita: no dejarlo actuar sin supervisión en un teléfono con cuentas reales, mensajes o pagos.
- Licencia Apache-2.0 heredada de Qwen3.5-2B, permisiva para uso comercial, pero el estado de desarrollo desaconseja su uso en producción.
- Sin evaluación en AndroidWorld ni en entornos dinámicos; los benchmarks son exclusivamente offline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GGUF 4-bit: https://huggingface.co/experimentalmachines/Qwen3.5-2B-MobileAgent-Dev-MultiSource-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MultiSource
- Modelo principal del proyecto: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
