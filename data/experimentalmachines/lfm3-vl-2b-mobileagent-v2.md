# experimentalmachines/LFM3-VL-2B-MobileAgent-v2

## Resumen

LFM3-VL-2B-MobileAgent-v2 (renombrado por su autor como LFM3-VL-2B-MobileAgent-Dev-MultiSource) es un ajuste fino del modelo visión-lenguaje LiquidAI/LFM3-VL-2B orientado a la operación autónoma de teléfonos Android a partir de capturas de pantalla. Lo desarrolla experimentalmachines, un proyecto independiente de investigación, mediante LoRA SFT sobre el modelo base de LiquidAI. Resuelve el problema del control de interfaces gráficas móviles: dado un objetivo en lenguaje natural y una captura de pantalla, el modelo emite una única acción JSON ejecutable (clic, scroll, entrada de texto, etc.).

El modelo tiene 1.918.181.888 parámetros (aproximadamente 1,9 mil millones) y se distribuye en formato safetensors con código personalizado, ocupando 4,1 GB en el repositorio. Es relevante como ejemplo de agente GUI de pequeño tamaño desplegable en hardware modesto, pero su propia model card lo marca como modelo de desarrollo superado y no recomendado: colapsa en el benchmark AndroidWorld (3 de 116 tareas) frente a su predecesor AndroidControlOnly (15 de 116).

La receta parte de la base LFM3-VL-2B y añade datos de GUI-Odyssey, AMEX y ScreenQA a la mezcla de AndroidControl. El resultado mejora en los splits offline nuevos pero degrada gravemente el rendimiento online, un caso de estudio sobre el desajuste entre evaluación offline y comportamiento en entorno real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (LFM3-VL, familia LiquidAI); ajuste LoRA sobre el modelo de lenguaje, torre de visión congelada |
| Parametros totales | 1.918.181.888 (aprox. 1,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de texto limitado a los últimos 8 pasos) |
| Tipos de cuantizacion | GGUF de 4 bits disponible en repositorio aparte; otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (other), heredada de LiquidAI/LFM3-VL-2B |
| Formato de pesos | safetensors (modelo fusionado) y adaptador LoRA en `lora_adapter/`; GGUF 4 bits en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de rango 64 y alpha 128 aplicado únicamente al modelo de lenguaje, manteniendo congelada la torre de visión del LFM3-VL-2B base. El adaptador se fusiona en los pesos finales y también se distribuye por separado en `lora_adapter/`. El entrenamiento consistió en 1.250 pasos con 32 filas por paso y una tasa de aprendizaje de 2e-4, ejecutado en una GPU de Colab.

Los datos provienen del dataset experimentalmachines/MobileAgent-SFT-MultiSource (revisión `42f7f763`): 55.936 filas de AndroidControl, 9.979 de GUI-Odyssey, 7.072 de AMEX y 5.995 de ScreenQA. La receta construye sobre el modelo Dev-AndroidControlOnly añadiendo 8.739 filas con intención vacía. El autor identifica ese hueco de intención como causa probable del colapso online: el 30,4 % de los pasos en AndroidWorld generaban intención vacía, y forzar una intención de una línea al inferir recuperó parcialmente el rendimiento (6 de 116). La variante FilledIntents corrigió los datos.

La entrada es una captura de pantalla por paso, redimensionada a un máximo de 880 × 880 píxeles de área (unos 720 tokens de imagen), junto con el objetivo y los últimos 8 pasos en texto. La salida usa etiquetas think con una intención corta seguida de una acción JSON compacta con coordenadas enteras en una rejilla de 0 a 1000. La decodificación recomendada es con pensamiento activado y temperatura 0.

## Capacidades

- Generación de acciones de interfaz móvil en JSON compacto: clic, pulsación larga, entrada de texto, scroll, abrir aplicación, navegar atrás, ir a inicio, enter de teclado, esperar, responder y marcar estado de la tarea.
- Comprensión de capturas de pantalla de Android y localización de elementos por coordenadas normalizadas en rejilla 0-1000.
- Razonamiento de siguiente acción con una intención breve previa (etiquetas think).
- Respuesta a preguntas sobre el contenido de la pantalla mediante la acción `answer`.
- Seguimiento de objetivos multi-paso con historial textual de los últimos 8 pasos.
- Comprensión visual general heredada del modelo base, con resultados en MMStar del 54,6 % y MMLU del 50,9 %.
- No dispone de soporte documentado de tool calling genérico, audio ni otros modos más allá de imagen y texto.

## Casos de uso

- Investigación en agentes GUI móviles: reproducción de experimentos sobre AndroidWorld y AndroidControl con un modelo de 1,9 B parámetros, útil para estudiar el desajuste entre evaluación offline y online.
- Automatización de pruebas de aplicaciones Android: el modelo puede generar secuencias de acciones sobre capturas para validar flujos de interfaz en entornos de test controlados.
- Asistencia a accesibilidad: interpretación de pantallas y propuesta de acciones para usuarios con dificultades motoras, siempre con supervisión humana y en entornos aislados.
- Extracción de información de pantallas: la acción `answer` permite responder preguntas sobre el contenido visible de una captura, útil en tareas de scraping supervisado.
- Generación de datos sintéticos de interacción: las acciones JSON producidas pueden servir para ampliar datasets de entrenamiento de agentes móviles.
- Prototipado de asistentes de navegación en aplicaciones: dado un objetivo y el historial de pasos, el modelo sugiere la siguiente acción, adecuado para maquetas y demos en emulador.
- Estudio de ajuste fino con LoRA en modelos visión-lenguaje pequeños: la receta y los datos publicados permiten replicar el entrenamiento en una GPU de Colab.

## Benchmarks y rendimiento

| Benchmark | MultiSource (este modelo) | AndroidControlOnly |
|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 3 | 15 |
| AndroidControl test, precisión de paso alto/bajo nivel | 0,716 / 0,893 | 0,715 / 0,948 |
| Terminal `complete` accuracy | 0,732 | 0,792 |
| Dev splits: GUI-Odyssey / AMEX / ScreenQA | 0,644 / 0,735 / 0,764 | 0,269 / 0,306 / 0,000 |
| MMStar | 54,6 % | 57,1 % |
| MMLU | 50,9 % | 49,5 % |

El autor reporta además que el modelo solo con AndroidControl resolvió 11 tareas en AndroidWorld, el modelo solo con MultiSource 0 tareas, y la diferencia es significativa (p = 0,001). Forzar una intención de una línea al inferir elevó el resultado a 6 de 116 (+3 / −0, p = 0,25).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en fp16 para los 1,9 B parámetros, más el coste de los tokens de imagen (unos 720 por captura); en GGUF de 4 bits, en torno a 1,5-2 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB de VRAM en cuantización de 4 bits; el entrenamiento se realizó en una GPU de Colab.
- Opciones de despliegue: transformers con código personalizado (`trust_remote_code`), llama.cpp u Ollama mediante el GGUF de 4 bits publicado; vLLM y TGI no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v2 (este) | 1,9 B | no disponible | AndroidWorld 3/116; MMStar 54,6 % | LFM Open License v1.0 | Hugging Face, safetensors y GGUF |
| LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly | 1,9 B | no disponible | AndroidWorld 15/116; MMStar 57,1 % | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | 1,9 B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

No se dispone de datos de benchmarks de otros agentes GUI móviles en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Modelo de desarrollo superado: el autor recomienda explícitamente no usarlo y remite a LFM3-VL-2B-MobileAgent.
- Colapso online: cae de 15 a 3 tareas resueltas en AndroidWorld respecto a su predecesor, pese a mejorar en splits offline.
- Riesgo de intención vacía en la salida, causa probable del fallo en entorno real.
- Solo admite objetivos en inglés y una captura por paso, sin memoria más allá de los 8 pasos de historial textual.
- Entrenado únicamente con demostraciones grabadas; nunca interactuó con un teléfono real durante el entrenamiento.
- No debe operar de forma desatendida en teléfonos con cuentas, mensajes o pagos reales.
- Licencia LFM Open License v1.0: revisar las condiciones de uso comercial heredadas del modelo base antes de cualquier despliegue productivo.
- Riesgo de alucinación en la localización de coordenadas y en la interpretación de pantallas no vistas durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v2
- Modelo recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Predecesor AndroidControlOnly: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-AndroidControlOnly
- GGUF de 4 bits: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource-GGUF
- Dataset: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-MultiSource
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
