# experimentalmachines/LFM3-VL-2B-MobileAgent-v3

## Resumen

LFM3-VL-2B-MobileAgent-v3 es un ajuste fino (LoRA SFT fusionado en los pesos) del modelo multimodal LiquidAI/LFM3-VL-2B, desarrollado por el usuario experimentalmachines. Está especializado en actuar como agente de interfaz gráfica para Android: recibe una captura de pantalla y un objetivo en lenguaje natural, y emite una única acción siguiente en formato JSON compacto. Con 1.918.181.888 parámetros (~1,92 mil millones) y una torre de visión congelada durante el entrenamiento, el modelo está pensado para investigación sobre agentes móviles basados en capturas de pantalla.

El modelo se entrenó mediante LoRA de rango 64 y alpha 128 aplicada únicamente al modelo de lenguaje, con 1.250 pasos de 32 filas y tasa de aprendizaje 2e-4 sobre GPUs H100 en Modal. Los datos provienen del dataset MobileAgent-SFT-FilledIntents, una variante de MultiSource en la que se rellenaron las intenciones en blanco con 6.106 textos generados por Qwen3-VL-8B-Instruct y 2.603 plantillas de acción, resultando en 78.952 filas. El objetivo era comprobar si las intenciones vacías causaban el colapso observado en la receta MultiSource.

El autor marca explícitamente este checkpoint como modelo de desarrollo, conservado solo para reproducibilidad y no recomendado para uso general; la versión recomendada es LFM3-VL-2B-MobileAgent. La relevancia actual radica en su valor como experimento controlado sobre calidad de datos en agentes GUI de pequeño tamaño, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3-VL) con torre de visión y modelo de lenguaje; ajuste LoRA fusionado |
| Parametros totales | 1.918.181.888 (~1,92 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial textual de 8 pasos; una captura por paso, hasta ~720 tokens de imagen) |
| Tipos de cuantizacion | GGUF de 4 bits disponible en el repositorio hermano; pesos originales en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License v1.0 (heredada de LiquidAI/LFM3-VL-2B) |
| Formato de pesos | safetensors (transformers, custom_code) y GGUF de 4 bits en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-VL-2B, un modelo image-text-to-text que combina una torre de visión con un modelo de lenguaje. En este ajuste se aplicó LoRA de rango 64 y alpha 128 sobre el modelo de lenguaje, manteniendo la torre de visión congelada, y posteriormente el adaptador se fusionó en los pesos (el adaptador queda también en `lora_adapter/`). El entrenamiento consistió en 1.250 pasos de 32 filas con tasa de aprendizaje 2e-4 sobre H100 en Modal.

Los datos de entrenamiento son el dataset MobileAgent-SFT-FilledIntents en la revisión `565ba76c`: una mezcla MultiSource con todas las intenciones en blanco rellenadas, con 6.106 intenciones escritas por Qwen3-VL-8B-Instruct, 2.603 procedentes de plantillas de acción y 30 filas descartadas, totalizando 78.952 filas. La entrada combina una captura de pantalla redimensionada a un máximo de 880 × 880 píxeles de área (unos 720 tokens de imagen), el objetivo en texto y los últimos 8 pasos en formato `n. <intent> -> <action JSON>`. La salida es una etiqueta think con la intención breve seguida de una única acción JSON con coordenadas enteras en una rejilla de 0 a 1000. La decodificación se realiza con thinking activado y temperatura 0. No se documenta RLHF ni DPO.

## Capacidades

- Generación de acciones de agente móvil sobre Android a partir de capturas de pantalla: clic, pulsación larga, entrada de texto, desplazamiento, apertura de aplicación, navegación atrás/inicio, tecla enter, espera, respuesta y estado de finalización.
- Razonamiento breve previo a la acción mediante etiquetas think que contienen la intención en una frase corta.
- Comprensión de capturas de pantalla de interfaz (GUI) y localización de elementos mediante coordenadas normalizadas en rejilla 0-1000.
- Seguimiento de objetivos en inglés y de un historial textual de hasta 8 pasos anteriores.
- Capacidades de visión general heredadas del modelo base, con resultados medidos en MMStar (55,3 %) y MMLU (50,0 %).
- Respuesta a preguntas sobre la pantalla mediante la acción `answer`, aunque el autor señala que en AndroidWorld nunca emite esta acción.
- No se documenta soporte de tool calling genérico, function calling, agentes multi-paso fuera del bucle de captura-acción, audio ni otros modos especiales.

## Casos de uso

- Investigación sobre calidad de datos en agentes GUI: el checkpoint sirve para reproducir el experimento que compara intenciones rellenadas frente a intenciones en blanco, midiendo el efecto sobre la tasa de éxito en AndroidWorld.
- Evaluación de agentes móviles en entornos simulados: se puede integrar en arneses de benchmark como AndroidWorld o AndroidControl para obtener métricas de precisión de pasos de alto y bajo nivel.
- Análisis de fallos en agentes de un solo paso: al emitir una única acción JSON por captura, facilita el diagnóstico de errores de localización de elementos o de selección de acción.
- Prototipado de asistentes de navegación en Android sin ejecución real: útil para generar trayectorias sintéticas o comparar políticas en laboratorio antes de pasar a un modelo recomendado.
- Estudio de decodificación determinista: con temperatura 0 y thinking activado, permite reproducir exactamente las salidas para experimentos controlados.
- Docencia y formación sobre modelos multimodales pequeños: con menos de 2 mil millones de parámetros y pesos GGUF de 4 bits, se puede ejecutar en hardware modesto para demostraciones de agentes de visión-lenguaje.

## Benchmarks y rendimiento

| Benchmark | FilledIntents (este modelo) | MultiSource | AndroidControlOnly |
|---|---|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 13 | 3 | 15 |
| AndroidControl test, precisión de pasos alto/bajo nivel | 0,723 / 0,902 | 0,716 / 0,893 | 0,715 / 0,948 |
| Precisión de terminal `complete` | 0,725 | 0,732 | 0,792 |
| Dev splits: GUI-Odyssey / AMEX / ScreenQA | 0,662 / 0,741 / 0,724 | 0,644 / 0,735 / 0,764 | 0,269 / 0,306 / 0,000 |
| MMStar / MMLU | 55,3 % / 50,0 % | 54,6 % / 50,9 % | 57,1 % / 49,5 % |

El autor indica que el modelo se recupera respecto a MultiSource (10 tareas solo resueltas por FilledIntents frente a 0 de MultiSource, p = 0,002), pero no supera a AndroidControlOnly (p = 0,75). Sigue sin emitir la acción `answer` en AndroidWorld pese a que ScreenQA forma parte de sus datos.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (safetensors, ~4,1 GB de repositorio) se requiere aproximadamente 4-6 GB de VRAM; con GGUF de 4 bits, alrededor de 1,5-2,5 GB.
- GPU recomendadas: el entrenamiento se realizó en H100; para inferencia basta con GPUs consumer como RTX 3060 de 12 GB, RTX 4070, RTX 4090 o superiores. También cabe en GPUs de 8 GB con cuantización de 4 bits.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6-8 GB o más usando cuantización; en precisión completa conviene 8 GB o más.
- Opciones de despliegue: transformers con `trust_remote_code` (el modelo requiere `custom_code`), llama.cpp u Ollama para la variante GGUF, y servidores compatibles con endpoints de Hugging Face (el tag indica endpoints_compatible).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-VL-2B-MobileAgent-v3 (este) | ~1,92 mil millones | no disponible (historial de 8 pasos) | Agente GUI Android | LFM Open License v1.0 | Hugging Face, modelo de desarrollo |
| LFM3-VL-2B-MobileAgent (recomendado por el autor) | ~1,92 mil millones | no disponible | Agente GUI Android | LFM Open License v1.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent-Dev-MultiSource | ~1,92 mil millones | no disponible | Agente GUI Android | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-VL-2B (base) | ~1,92 mil millones | no disponible | Visión-lenguaje general | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte explícitamente de no dejarlo actuar sin supervisión en un teléfono con cuentas reales, mensajes o pagos.
- Solo admite objetivos en inglés y una captura por paso, sin memoria más allá del historial textual de 8 pasos.
- Entrenado únicamente con demostraciones grabadas; nunca ha interactuado con un teléfono real durante el entrenamiento.
- Nunca emite la acción `answer` en AndroidWorld, lo que limita tareas que requieren responder preguntas sobre la pantalla.
- Marcado como modelo de desarrollo y superado por la versión principal; no recomendado para uso general.
- Riesgo de alucinación en la localización de elementos y en la elección de acción, con precisión de terminal `complete` de 0,725 en AndroidControl.
- Licencia LFM Open License v1.0 heredada: conviene revisar sus términos antes de cualquier uso comercial.
- Sin datos publicados sobre sesgos específicos; al heredar el modelo base, puede arrastrar los sesgos de este.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-v3
- Modelo recomendado: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Receta previa MultiSource: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-MultiSource
- GGUF de 4 bits: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent-Dev-FilledIntents-GGUF
- Dataset: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-FilledIntents
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Repositorio del proyecto: https://github.com/experimentalmachines/lfm3-mobile-agent
- Documentación de modelos: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/experimentalmachines/lfm3-mobile-agent/blob/main/docs/results.md
- Guía de nomenclatura: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
