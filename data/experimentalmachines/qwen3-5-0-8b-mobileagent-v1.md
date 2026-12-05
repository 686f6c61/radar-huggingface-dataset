# experimentalmachines/Qwen3.5-0.8B-MobileAgent-v1

## Resumen

Qwen3.5-0.8B-MobileAgent-v1 es un modelo de visión-lenguaje de 853 millones de parámetros desarrollado por experimentalmachines, obtenido mediante ajuste fino supervisado (LoRA SFT) del modelo base Qwen/Qwen3.5-0.8B sobre el conjunto de datos AndroidControl. Su propósito es actuar como agente de control de interfaz gráfica en dispositivos Android: recibe una captura de pantalla y un objetivo en lenguaje natural, y emite la siguiente acción concreta (clic, desplazamiento, entrada de texto, apertura de aplicación, etc.) en formato JSON.

El modelo se entrenó con 48.000 filas de AndroidControl más 12.000 filas de repetición imagen-texto de propósito general para preservar conocimiento general, durante una época (1.875 pasos con lotes de 32 filas). El adaptador LoRA (rango 16, alpha 32, learning rate 1e-4) se fusionó en los pesos finales y también se distribuye por separado en el directorio `lora_adapter/`.

Es relevante porque demuestra que un modelo de menos de mil millones de parámetros puede ejecutar tareas de agente móvil con precisión de paso baja del 69,4% y alta del 94,2% en AndroidControl, lo que abre la puerta a despliegue en hardware modesto. No obstante, el propio autor lo etiqueta como modelo de desarrollo, conservado únicamente para reproducibilidad, y recomienda el uso de LFM3-VL-2B-MobileAgent como modelo principal del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (historial de texto limitado a 8 pasos previos) |
| Tipos de cuantizacion | 4-bit GGUF (variante publicada aparte); safetensors en precisión original |
| Idiomas soportados | inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal), GGUF 4-bit (repositorio separado), adaptador LoRA en `lora_adapter/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer multimodal de aproximadamente 853 millones de parámetros que procesa una captura de pantalla por paso, redimensionada a un máximo de 880 × 880 píxeles de área (unos 720 tokens de imagen). Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 y alpha 32, learning rate 1e-4, durante una época (1.875 pasos × 32 filas). El adaptador se fusionó posteriormente en los pesos, aunque también se conserva en el repositorio.

Los datos de entrenamiento combinan 48.000 filas del conjunto AndroidControl (demostraciones grabadas de interacción con pantallas Android) con 12.000 filas de repetición imagen-texto de propósito general, incluidas para mitigar el olvido catastrófico del conocimiento general. La entrada de usuario sigue una plantilla fija con el objetivo (`Goal: …`), los últimos 8 pasos previos y la pregunta `What is the next action?`. La salida esperada es un bloque de intención breve seguido de una única acción JSON con coordenadas enteras normalizadas en una rejilla de 0 a 1000. La decodificación se realiza con modo de razonamiento activado y temperatura 0.

## Capacidades

- Generación de acciones de control de interfaz Android: clic, pulsación larga, entrada de texto, desplazamiento, apertura de aplicación, navegación atrás/inicio, tecla intro, espera, respuesta a preguntas sobre la pantalla y marcado de estado (completado o inviable).
- Comprensión de capturas de pantalla y localización de elementos mediante coordenadas normalizadas en rejilla 0-1000.
- Razonamiento de intención breve mediante etiquetas think antes de emitir cada acción.
- Seguimiento de historial textual de hasta 8 pasos previos como memoria de contexto.
- Respuesta a preguntas sobre el contenido de la pantalla mediante la acción `answer`.
- Detección de tareas inviables mediante la acción `status` con valor `infeasible`.
- Capacidades generales de visión-lenguaje parcialmente preservadas gracias a las filas de repetición (MMLU 45,2%, MMStar 48,9%).
- Soporte limitado al inglés; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling genérico ni de function calling fuera del esquema de acciones predefinido.

## Casos de uso

- Automatización de pruebas de interfaz en Android: el modelo puede generar secuencias de acciones sobre capturas reales para validar flujos de usuario en pipelines de QA, ya que su precisión de paso alto alcanza 0,942 en AndroidControl.
- Asistencia a usuarios con discapacidad visual o motriz: dado un objetivo en inglés y una captura, el modelo propone la siguiente acción concreta, sirviendo como capa de sugerencia supervisada por el usuario.
- Investigación en agentes GUI: al ser un modelo de comparación con receta reproducible, permite estudiar el efecto del tamaño y del modelo base en tareas de control móvil frente a alternativas de 2B parámetros.
- Prototipado en hardware de consumo: con 853 millones de parámetros y una variante GGUF de 4 bits, puede ejecutarse en portátiles o equipos con GPU integrada para experimentar con agentes móviles sin infraestructura dedicada.
- Generación de datos sintéticos de interacción: el modelo puede producir trayectorias de acciones etiquetadas sobre capturas para aumentar conjuntos de entrenamiento de agentes, siempre con revisión humana.
- Evaluación comparativa de modelos base: al compartir datos y receta con LFM3-VL-2B AndroidControlOnly, permite aislar el impacto del modelo base en el rendimiento de agente móvil.
- Docencia y demostraciones: su tamaño reducido y licencia Apache-2.0 facilitan su uso en cursos sobre agentes multimodales y control de interfaces.

## Benchmarks y rendimiento

| Benchmark | Qwen3.5-0.8B AndroidControlOnly |
|---|---|
| AndroidWorld seed 30 (116 tareas, desarrollo) | 12 |
| AndroidControl test, precisión de paso alto nivel | 0,694 |
| AndroidControl test, precisión de paso bajo nivel | 0,942 |
| Precisión de terminal `complete` | 0,745 |
| MMStar | 48,9% |
| MMLU | 45,2% |
| Apple M5 GPU, segundos medianos por paso | 2,00 |

No se han publicado en la información disponible resultados comparativos directos con LFM3-VL-2B-MobileAgent ni con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB en precisión de 16 bits (853 millones de parámetros), y en torno a 0,5-0,7 GB con cuantización GGUF de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; para la variante 4-bit basta con GPU integradas o de gama baja.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y en hardware Apple Silicon; el autor reporta 2,00 segundos medianos por paso en una GPU Apple M5.
- Opciones de despliegue: transformers (librería nativa), llama.cpp u Ollama mediante la variante GGUF de 4 bits, y servidores compatibles con endpoints (el repositorio está marcado como `endpoints_compatible`).
- Latencia y throughput: 2,00 segundos medianos por paso en Apple M5; no se dispone de datos de throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento AndroidControl | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-MobileAgent-v1 | 853 M | no disponible (historial de 8 pasos) | 0,694 / 0,942 (alto/bajo nivel) | Apache-2.0 | Hugging Face |
| LFM3-VL-2B-MobileAgent | no disponible (2B aproximados) | no disponible | no disponible en la información | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 853 M | no disponible | no aplica (sin ajuste de agente) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de LFM3-VL-2B-MobileAgent en la información proporcionada, por lo que la comparación de rendimiento queda pendiente.

## Limitaciones y advertencias

- Modelo de desarrollo: el autor lo conserva solo para reproducibilidad y recomienda explícitamente no usarlo, indicando LFM3-VL-2B-MobileAgent como alternativa principal.
- Riesgo de seguridad: no debe operar de forma desatendida en teléfonos con cuentas reales, mensajes o pagos.
- Solo admite objetivos en inglés; no se documenta soporte de otros idiomas.
- Memoria limitada a los 8 pasos previos en texto; no hay memoria visual más allá de la captura actual.
- Entrenado únicamente con demostraciones grabadas; nunca ha interactuado con un teléfono en vivo, lo que puede provocar comportamiento frágil ante estados de pantalla no vistos.
- Riesgo de alucinación en la localización de coordenadas y en la clasificación de tareas como completadas o inviables.
- Rendimiento modesto en AndroidWorld (12 sobre 116 tareas), lo que limita su uso en entornos reales complejos.
- Licencia Apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen3.5-0.8B; conviene revisar dicha licencia antes de desplegar en producción.
- No se documentan sesgos específicos, pero al derivar de un modelo entrenado principalmente en inglés puede presentar sesgos culturales y lingüísticos propios de esa distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Variante GGUF 4-bit: https://huggingface.co/experimentalmachines/Qwen3.5-0.8B-MobileAgent-Dev-AndroidControlOnly-GGUF
- Modelo recomendado por el autor: https://huggingface.co/experimentalmachines/LFM3-VL-2B-MobileAgent
- Dataset de entrenamiento: https://huggingface.co/datasets/experimentalmachines/MobileAgent-SFT-AndroidControl
- Repositorio del proyecto: https://github.com/ExperimentalMachines/lfm3-mobile-agent
- Guía de nombres: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/naming.md
- Documentación de modelos: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/models.md
- Resultados: https://github.com/ExperimentalMachines/lfm3-mobile-agent/blob/main/docs/results.md
