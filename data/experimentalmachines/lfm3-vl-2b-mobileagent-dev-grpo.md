# experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO

## Resumen

LFM3-VL-2B-MobileAgent-Dev-GRPO es un modelo de visión-lenguaje de 1.918 millones de parámetros desarrollado por ExperimentalMachines, derivado de su modelo LFM3-VL-2B-MobileAgent, que a su vez parte del LFM3-VL-2B de LiquidAI. Está especializado en actuar como agente que opera un teléfono Android: recibe una captura de pantalla y un objetivo en lenguaje natural, y emite una única acción en formato JSON (clic, scroll, entrada de texto, apertura de app, etc.). El modelo resuelve el problema de la automatización de tareas en interfaces móviles mediante razonamiento visual de un solo paso.

Técnicamente es un fine-tuning con aprendizaje por refuerzo GRPO (vía TRL) sobre el modelo base, con 200 pasos de entrenamiento sobre capturas de pantalla estáticas. El resultado es un modelo de desarrollo que el propio autor marca explícitamente como no recomendado para uso general: se conserva únicamente para reproducir resultados. La evaluación offline mostró una mejora marginal en coincidencia estricta de respuestas (0,868 → 0,890) pero un retroceso en precisión de pasos en AndroidControl (0,728 → 0,667), por lo que no superó la regla de promoción fijada antes del entrenamiento.

Su relevancia es acotada: sirve como referencia metodológica para quien investigue RL aplicado a agentes GUI móviles, y como ejemplo de un experimento que no alcanzó los umbrales de calidad. Para cualquier uso práctico, el autor remite al modelo base LFM3-VL-2B-MobileAgent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (familia LFM3-VL, `lfm3_vl`; requiere `custom_code`) |
| Parametros totales | 1.918.181.888 (≈1,92 mil millones) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible explícitamente; historial de 8 pasos previos en texto y ~720 tokens de imagen por captura |
| Tipos de cuantizacion | 4-bit GGUF (variante publicada como `...-Dev-GRPO-GGUF`); safetensors en precisión completa en este repo |
| Idiomas soportados | inglés (`en`) |
| Licencia | LFM Open License v1.0 (`lfm1.0`), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | safetensors (repo principal); GGUF 4-bit (repo aparte) |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B-MobileAgent, un transformer visión-lenguaje de la familia LFM3-VL de LiquidAI, adaptado previamente por ExperimentalMachines para la tarea de agente móvil. Sobre esa base se aplicó un fine-tuning con GRPO (Group Relative Policy Optimization) implementado con TRL: 200 pasos, 4 muestras por estado, coeficiente KL β de 0,001, LoRA de rango 16, learning rate 1e-5, y posterior fusión de los adaptadores en los pesos finales. El entrenamiento completo consumió 0,95 horas en una única GPU A100.

Los datos provienen del dataset MobileAgent-RL (commit `9ba36d90`), con 2.000 estados clasificados en 700 de respuesta, 500 de completado, 300 de otro tipo y 500 de clic. La recompensa media pasó de 0,714 (primeras 20 pasos) a 0,765 (últimas 20). La innovación técnica es la aplicación de RL con verificación de recompensa sobre capturas estáticas, pero el diagnóstico del autor señala que el 66 % de los grupos muestreados por paso tuvieron varianza de recompensa cero y el 60 % de los estados eran pantallas terminales, lo que explica la escasez de señal de aprendizaje sobre acciones ordinarias. Los ficheros de tokenizer son los del modelo Main (el entrenador GRPO guardó una configuración de left-padding), documentado en `v4rl_local_export_manifest.json`.

## Capacidades

- Razonamiento visual de un solo paso sobre capturas de pantalla de Android.
- Emisión de acciones estructuradas en JSON: clic, pulsación larga, entrada de texto, scroll, abrir app, navegar atrás, ir a inicio, enter de teclado, esperar, responder y marcar estado (completo o infactible).
- Modo de razonamiento con etiquetas think: genera una intención breve antes de la acción.
- Coordenadas normalizadas en una rejilla de 0 a 1000 sobre la captura.
- Comprensión de objetivos en inglés con listado de apps instaladas y hasta 8 pasos previos como historial.
- Respuesta a preguntas del usuario mediante la acción `answer`, con formato solicitado y cierre de tarea.
- No soporta tool calling genérico, ni audio, ni visión más allá de la captura única por paso.

## Casos de uso

- Investigación en agentes GUI móviles: sirve como punto de comparación reproducible frente al modelo base para estudiar el efecto de GRPO sobre políticas de un solo paso.
- Reproducción de experimentos de RL: el autor lo publica precisamente para replicar los resultados y el diagnóstico de varianza de recompensa.
- Generación de datos sintéticos de acciones: dado un estado (captura + objetivo + historial), produce una acción JSON etiquetable para ampliar datasets de entrenamiento.
- Evaluación de robustez de agentes: permite medir la tasa de respuestas falsas en controles de acción-objetivo (0,00 en las 80 pruebas del autor).
- Estudio de formatos de salida estructurada: útil para analizar la adherencia a esquemas JSON estrictos en modelos pequeños de visión-lenguaje.
- Docencia y divulgación: ejemplo didáctico de un fine-tuning que no supera su regla de promoción y de cómo documentar un resultado negativo.
- No se recomienda para automatización real de teléfonos, atención al cliente ni producción.

## Benchmarks y rendimiento

| Prueba | Regla | Main | GRPO | Resultado |
|---|---|---|---|---|
| Coincidencia estricta de respuesta, 136 preguntas reservadas | ≥ Main + 0,05 | 0,868 | 0,890 | falla |
| AndroidControl test, precisión de paso de alto nivel | ≥ Main − 0,02 | 0,728 | 0,667 | falla |
| Respuestas falsas en 80 controles acción-objetivo | ≤ 0,03 | 0,00 | 0,00 | pasa |

No se ejecutó en AndroidWorld. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa: en torno a 4 GB solo para pesos, más overhead de activaciones y del codificador visual; en la práctica se recomienda al menos 8 GB.
- Cuantización 4-bit GGUF: aproximadamente 1,2-1,5 GB de pesos, apta para GPUs de consumo con 6-8 GB.
- GPU recomendadas: A100 (usada para el entrenamiento), H100 para mayor throughput; RTX 4090, RTX 3090 y RTX 4060 Ti 16 GB para inferencia local.
- Cabe en GPUs de consumo: sí, especialmente en la variante GGUF 4-bit.
- Opciones de despliegue: transformers con `custom_code` (requerido por la arquitectura `lfm3_vl`), llama.cpp u Ollama para la variante GGUF, vLLM si se añade soporte para la arquitectura. El repo incluye `endpoints_compatible`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-Dev-GRPO | 1,92 B | no disponible | Agente móvil Android (experimento RL) | LFM Open License v1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 B | no disponible | Agente móvil Android (recomendado) | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B (LiquidAI) | 2 B aprox. | no disponible | Visión-lenguaje general | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con otros agentes móviles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor indica explícitamente que no se recomienda su uso y remite al modelo Main.
- No superó la regla de promoción fijada antes del entrenamiento: empeora en AndroidControl (0,728 → 0,667) y no alcanza la mejora mínima de 0,05 en coincidencia estricta.
- No se ha evaluado en AndroidWorld.
- Solo admite objetivos en inglés; no hay soporte multilingüe.
- Una única captura por paso y sin memoria más allá de los 8 pasos de historial en texto.
- Entrenado exclusivamente con demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento.
- Riesgo de alucinación en la acción emitida; el propio autor advierte de no dejarlo actuar sin supervisión en teléfonos con cuentas, mensajes o pagos reales.
- Sesgos: no documentados en la información disponible.
- Licencia LFM Open License v1.0: revisar las condiciones comerciales del texto completo antes de cualquier uso en producción.
- El tokenizer proviene del modelo Main, no del entrenamiento GRPO; puede afectar a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO
- Modelo base (Main): https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Variante GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF
- Dataset MobileAgent-RL: https://huggingface.co/datasets/experimentalmachines/MobileAgent-RL
- Modelo original LiquidAI: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
