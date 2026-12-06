# experimentalmachines/LFM2.5-VL-450M-MobileAgent-v1

## Resumen

LFM2.5-VL-450M-MobileAgent-v1 es un ajuste fino supervisado (SFT con LoRA) del modelo multimodal LiquidAI/LFM2.5-VL-450M, desarrollado por experimentalmachines para actuar como agente de interfaz gráfica en Android. El modelo recibe una captura de pantalla y un objetivo en lenguaje natural, y emite una única acción estructurada en JSON (click, scroll, input_text, open_app, etc.) con coordenadas normalizadas en una rejilla de 0 a 1000. Resuelve el problema de automatización de tareas en teléfonos mediante control visual, sin necesidad de APIs internas de las aplicaciones.

Con 448.718.848 parámetros (aproximadamente 450M), es un modelo deliberadamente pequeño, diseñado para ejecutarse en hardware modesto, incluso en el propio dispositivo. Se entrenó sobre el dataset AndroidControl con 48.000 filas de demostraciones más 12.000 filas de replay imagen-texto para preservar conocimiento general. La longitud de contexto no está publicada en la información disponible.

Es relevante ahora porque los agentes móviles basados en visión son una línea activa de investigación, y este modelo sirve como referencia reproducible de un modelo base pequeño frente a la línea principal del proyecto, el LFM3-VL-2B-MobileAgent. El propio autor lo marca como modelo de desarrollo, no recomendado para uso en producción, y lo conserva únicamente para reproducibilidad de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lfm2_vl) con adaptador LoRA fusionado |
| Parametros totales | 448.718.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF 4 bits disponible (repo separado); cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (heredada del modelo base) |
| Formato de pesos | safetensors (transformers); GGUF 4 bits en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-VL-450M, un transformer multimodal de 450M parámetros que procesa una captura de pantalla por paso junto con texto. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32, tasa de aprendizaje 1e-4 y una sola época: 1.875 pasos con 32 filas por paso. El adaptador se fusionó en los pesos finales y también se conserva en `lora_adapter/`.

Los datos de entrenamiento combinan 48.000 filas del dataset AndroidControl (demostraciones grabadas de interacción en Android) con 12.000 filas de replay imagen-texto de carácter general, incluidas para mitigar el olvido catastrófico del conocimiento visual y lingüístico previo. No se menciona RLHF ni DPO en la información disponible. La entrada textual sigue una plantilla fija con el objetivo, los últimos 8 pasos en formato `n. <intent> -> <action JSON>` y la pregunta "What is the next action?". La salida incluye una intención breve entre etiquetas think seguida de una única acción JSON compacta. La decodificación recomendada es con thinking activado y temperatura 0.

## Capacidades

- Control de interfaz Android a partir de capturas de pantalla: genera acciones click, long_press, input_text, scroll, open_app, navigate_back, navigate_home, keyboard_enter, wait, answer y status.
- Comprensión de imagen-texto: interpreta la pantalla actual y la relaciona con el objetivo del usuario.
- Razonamiento de un solo paso: produce una intención breve seguida de la acción concreta.
- Memoria limitada de contexto: incorpora los últimos 8 pasos como historial textual.
- Respuesta a preguntas sobre la pantalla mediante la acción `answer`.
- Señalización de finalización o imposibilidad mediante `status` con valores `complete` o `infeasible`.
- Coordenadas normalizadas en rejilla 0-1000, independientes de la resolución de la captura.
- Capacidades multilingües: solo inglés.
- No se documenta soporte de tool calling genérico ni de function calling fuera del esquema de acciones propio.

## Casos de uso

- Automatización de pruebas de aplicaciones Android: el modelo puede recorrerse flujos de UI emitiendo acciones paso a paso sobre capturas, útil para generar scripts de prueba o validar regresiones en pipelines de CI.
- Investigación en agentes GUI: sirve como baseline pequeño y reproducible para comparar recetas de SFT y modelos base en tareas de control móvil.
- Prototipado de asistentes de accesibilidad: puede traducir instrucciones en lenguaje natural a acciones concretas sobre la pantalla para usuarios con dificultades motoras, siempre con supervisión humana.
- Extracción de información de pantallas: mediante la acción `answer`, puede responder preguntas sobre el contenido visible de una captura sin necesidad de OCR externo.
- Reproducción de experimentos: al conservarse el adaptador LoRA y la receta exacta, permite replicar los resultados publicados en AndroidControl y AndroidWorld.
- Evaluación comparativa de modelos base multimodales: al compartir datos con LFM3-VL-2B AndroidControlOnly, permite aislar el efecto del tamaño y la arquitectura del modelo base.
- Formación y docencia: ejemplo compacto de cómo se estructura un agente visual con esquema de acciones JSON y coordenadas normalizadas.

## Benchmarks y rendimiento

| Benchmark | LFM2.5-VL-450M AndroidControlOnly | Modelo base |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 2 | 0 |
| AndroidControl test, precisión de paso high-level | 0,536 | no disponible |
| AndroidControl test, precisión de paso low-level | 0,862 | no disponible |
| Precisión terminal `complete` | 0,561 | no disponible |
| MMStar | 39,3 % | no disponible |
| MMLU | 39,2 % | no disponible |
| Apple M5 GPU, segundos medianos por paso | 1,14 | 2,21 |

El autor señala explícitamente que el modelo es demasiado pequeño para tareas móviles de varios pasos con esta receta, como refleja el resultado de 2 tareas resueltas sobre 116 en AndroidWorld.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los 450M parámetros, más el overhead del procesador de imagen; alrededor de 0,5 GB en la versión GGUF de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en Apple Silicon (se reportan 1,14 s por paso en un M5).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería indicada en la model card), llama.cpp u Ollama mediante el GGUF de 4 bits publicado en repo separado; vLLM y TGI no están confirmados en la información disponible.
- Latencia: 1,14 segundos medianos por paso en Apple M5 GPU con decodificación a temperatura 0; el modelo base tarda 2,21 segundos por paso en el mismo hardware.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld (seed 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-VL-450M-MobileAgent-v1 | 448,7M | no disponible | 2/116 | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM2.5-VL-450M (base) | 450M aprox. | no disponible | 0/116 | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent | 2B aprox. | no disponible | no disponible en la información | no disponible | Hugging Face |

El modelo principal del proyecto, LFM3-VL-2B-MobileAgent, es la alternativa recomendada por el propio autor para uso real; no se dispone de sus cifras de benchmark en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y desarrollo: el autor desaconseja explícitamente su uso y recomienda LFM3-VL-2B-MobileAgent en su lugar.
- No debe operar de forma desatendida en un teléfono con cuentas reales, mensajes o pagos.
- Solo admite objetivos en inglés.
- Procesa una única captura por paso y no tiene memoria más allá de los 8 pasos de historial textual.
- Entrenado únicamente con demostraciones grabadas; nunca ha interactuado con un teléfono real durante el entrenamiento.
- Riesgo de alucinación en la interpretación de pantallas y en la elección de coordenadas, especialmente en interfaces no representadas en AndroidControl.
- Rendimiento muy bajo en tareas de varios pasos: 2 de 116 en AndroidWorld.
- Licencia LFM Open License v1.0: conviene revisar sus condiciones antes de cualquier uso comercial, ya que no es una licencia permisiva estándar.
- Sesgos conocidos: no documentados en la información disponible.
- El nombre del modelo ha cambiado (antes v1, ahora Dev-AndroidControlOnly), lo que puede causar confusión en referencias antiguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-v1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-450M
- Modelo principal recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Versión GGUF 4 bits: https://huggingface.co/experimentalmachines/LFM2.5-VL-450M-MobileAgent-Dev-AndroidControlOnly-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
