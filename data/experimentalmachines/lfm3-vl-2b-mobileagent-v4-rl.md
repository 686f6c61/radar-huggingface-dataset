# experimentalmachines/LFM3-VL-2B-MobileAgent-v4-RL

## Resumen

LFM3-VL-2B-MobileAgent-v4-RL (denominado oficialmente LFM3-VL-2B-MobileAgent-Dev-GRPO) es un modelo de visión-lenguaje de 1.918 millones de parámetros desarrollado por ExperimentalMachines, especializado en actuar como agente que opera un teléfono Android a partir de capturas de pantalla. Se construye sobre el modelo base LFM3-VL-2B-MobileAgent (a su vez derivado de LiquidAI/LFM3-VL-2B) y añade 200 pasos de aprendizaje por refuerzo con GRPO sobre capturas estáticas.

El modelo resuelve el problema de la automatización de interfaces móviles: recibe el objetivo del usuario, la lista de aplicaciones instaladas, las últimas 8 acciones y una captura de pantalla, y emite una única acción siguiente en formato JSON compacto (click, scroll, input_text, open_app, answer, etc.) con coordenadas normalizadas en una rejilla de 0 a 1000. Es relevante ahora porque demuestra un pipeline completo de RL sobre datos de agente GUI, aunque el propio autor lo marca explícitamente como modelo de desarrollo no promocionado.

Arquitectura de visión-lenguaje LFM3 con 1.918 millones de parámetros, ventana de contexto no especificada en la información disponible, licencia LFM Open License v1.0 y soporte exclusivo de inglés. El modelo no superó la regla de promoción fijada antes del entrenamiento y nunca se evaluó en AndroidWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3-VL (vision-lenguaje, transformer multimodal) |
| Parametros totales | 1.918.181.888 (≈1,92 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GGUF disponible en repo separado (LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF) |
| Idiomas soportados | en (inglés) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF 4-bit en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de LFM3-VL-2B-MobileAgent, un modelo de visión-lenguaje que procesa una captura de pantalla por paso redimensionada a un máximo de 880 × 880 píxeles de área (unos 720 tokens de imagen) junto con texto de usuario en un formato fijo: `Goal: …`, `Installed apps: …`, `Previous steps:` (últimas 8 acciones como `n. <intent> -> <action JSON>`) y `What is the next action?`. La salida es una etiqueta think con una intención corta seguida de un único JSON de acción.

Sobre esa base se aplicó GRPO (implementado con TRL) durante 200 pasos sobre capturas estáticas, con 4 muestras por estado, KL β de 0,001, LoRA de rango 16, learning rate 1e-5 y posterior fusión de los adaptadores. El entrenamiento consumió 0,95 horas en una única A100 y usó el dataset MobileAgent-RL (commit `9ba36d90`), con 2.000 estados distribuidos en 700 de respuesta, 500 de finalización, 300 de otros tipos y 500 de click. La recompensa media pasó de 0,714 (primeras 20 iteraciones) a 0,765 (últimas 20). El diagnóstico del autor señala que el 66 % de los grupos muestreados por paso tenían varianza de recompensa nula y el 60 % de los estados eran pantallas terminales, por lo que la señal de aprendizaje sobre acciones ordinarias fue escasa.

## Capacidades

- Generación de acciones de agente GUI móvil: emite JSON compacto con tipos de acción click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Comprensión de capturas de pantalla de Android con coordenadas normalizadas en rejilla 0-1000.
- Razonamiento breve en modo thinking: produce una intención corta antes de la acción.
- Respuesta a preguntas del usuario mediante la acción `answer`, con formato corto y solicitado.
- Finalización de objetivos sin información mediante `status` con goal_status complete o infeasible.
- Seguimiento de historial de hasta 8 pasos previos en texto.
- Selección de aplicaciones entre las instaladas, validada por el prompt de sistema.
- No soporta tool calling genérico, ni agentes multi-paso más allá del bucle de 8 pasos, ni audio, ni otros idiomas distintos del inglés.

## Casos de uso

- Automatización de pruebas de regresión en apps Android: el modelo puede generar secuencias de acciones sobre capturas estáticas para validar flujos de UI en pipelines de CI, aprovechando su salida JSON estructurada y reproducible con temperatura 0.
- Investigación en agentes GUI: sirve como referencia reproducible del efecto de GRPO sobre un agente de móvil, con receta, dataset y resultados publicados en el repositorio del proyecto.
- Generación de datos sintéticos de interacción móvil: dado un objetivo y una captura, produce acciones etiquetadas que pueden usarse para ampliar datasets de entrenamiento de otros agentes.
- Evaluación offline de políticas de agente: su formato de salida compacto y su decodificación determinista permiten medir accuracy de paso alto nivel contra AndroidControl sin necesidad de dispositivo real.
- Prototipado de asistentes de accesibilidad: el modelo puede traducir un objetivo en lenguaje natural a una acción concreta sobre la pantalla, útil para experimentar con interfaces controladas por voz o texto.
- Estudio de fallos de RL en agentes GUI: la documentación del modelo identifica el problema de varianza de recompensa nula en el 66 % de los grupos, lo que lo convierte en un caso de análisis para quienes diseñan funciones de recompensa.
- Base para fine-tuning posterior: al ser un checkpoint intermedio con LoRA fusionado, puede servir como punto de partida para experimentos con más datos o recompensas densas, aunque el autor recomienda partir del modelo Main.

## Benchmarks y rendimiento

Resultados de la regla de promoción offline publicados por el autor (modelo Main frente a GRPO):

| Comprobacion | Regla | Main | GRPO | Resultado |
|---|---|---|---|---|
| Strict answer match, 136 preguntas reservadas | ≥ Main + 0,05 | 0,868 | 0,890 | falla |
| AndroidControl test, accuracy de paso alto nivel | ≥ Main − 0,02 | 0,728 | 0,667 | falla |
| Respuestas falsas en 80 controles acción-objetivo | ≤ 0,03 | 0,00 | 0,00 | pasa |

No se han publicado resultados de benchmarks en AndroidWorld para este modelo. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,8-4 GB solo para pesos, más overhead de activaciones y tokens de imagen (unos 720 tokens por captura), lo que sitúa el consumo práctico en torno a 6-8 GB.
- VRAM estimada en GGUF 4-bit: aproximadamente 1,2-1,5 GB para pesos, con consumo práctico de 2-3 GB incluyendo contexto e imagen.
- GPU recomendadas: A100 (usada en el entrenamiento, 0,95 h para 200 pasos), H100 para entrenamiento a mayor escala; RTX 4090, RTX 3090 y RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4 GB o más usando la versión GGUF 4-bit.
- Opciones de despliegue: transformers con `trust_remote_code=True` (el modelo usa custom_code), llama.cpp u Ollama con el GGUF publicado, y potencialmente vLLM si soporta la arquitectura LFM3-VL.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v4-RL (este) | 1,92 B | no disponible | Agente GUI Android con RL | LFM Open License v1.0 | Hugging Face, GGUF 4-bit |
| LFM3-VL-2B-MobileAgent (Main) | 1,92 B | no disponible | Agente GUI Android sin RL | LFM Open License v1.0 | Hugging Face, recomendado por el autor |
| LiquidAI/LFM3-VL-2B | 1,92 B (aprox.) | no disponible | Visión-lenguaje general | LFM Open License v1.0 | Hugging Face |
| Modelos de agente GUI de mayor tamaño (p. ej. familias Qwen-VL o UI-TARS) | no disponible en esta ficha | no disponible | Agente GUI general | variable | Hugging Face |

La comparación directa más relevante es con el modelo Main, del que este checkpoint es un fine-tuning con GRPO: el Main obtiene 0,868 en strict answer match y 0,728 en AndroidControl, frente a 0,890 y 0,667 respectivamente, por lo que el autor recomienda usar el Main en producción.

## Limitaciones y advertencias

- Modelo de desarrollo no promocionado: el autor indica explícitamente que no se recomienda su uso y que debe emplearse LFM3-VL-2B-MobileAgent en su lugar.
- Riesgo de uso inseguro: no debe dejarse actuar de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- Solo admite objetivos en inglés; no hay soporte multilingüe.
- Una única captura por paso y memoria limitada a los 8 pasos previos en texto; no hay memoria visual ni estado persistente más allá de ese historial.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento, lo que puede provocar un desajuste entre distribución de entrenamiento y entorno real.
- No evaluado en AndroidWorld, por lo que se desconoce su rendimiento en entornos dinámicos.
- Riesgo de alucinación en la selección de aplicaciones o en la respuesta a preguntas del usuario; el control de respuestas falsas dio 0,00 sobre 80 casos, pero la muestra es pequeña.
- Licencia LFM Open License v1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar.
- Sesgos conocidos: no documentados en la información disponible.
- La decodificación recomendada es con thinking activado y temperatura 0; otros ajustes pueden degradar la precisión de las coordenadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v4-RL
- Modelo Main recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Versión GGUF 4-bit: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-GRPO-GGUF
- Dataset de RL: https://huggingface.co/datasets/experimentalmachines/MobileAgent-RL
- Modelo base original: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
