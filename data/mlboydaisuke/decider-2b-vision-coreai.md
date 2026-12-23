# mlboydaisuke/decider-2b-vision-CoreAI

## Resumen
decider-2b-vision-CoreAI es la conversión a Apple Core AI (formato `.aimodel`) del modelo Mapika/decider-2b-vision, un modelo de decisión multimodal de 2 mil millones de parámetros derivado de Qwen/Qwen3.5-2B-Base. A diferencia de un VLM generativo convencional, no produce texto: recibe una imagen, un contexto breve y una o varias preguntas con hasta 10 opciones etiquetadas con letras, y devuelve en una única pasada hacia delante la probabilidad de cada opción leyendo los logits de las letras en la posición de respuesta de cada pregunta.

El port separa el modelo en dos grafos Core AI: una torre de visión con rejilla fija (`g256` de 256×256 con 64 tokens de imagen, y `g448` de 448×448 con 196 tokens) y un decodificador híbrido Qwen3.5 de 18 capas Gated DeltaNet más 6 capas de atención completa, cuantizado en int8 por bloques de 32 salvo en las capas 0, 2 y 5. Está pensado para inferencia on-device en Apple Silicon (macOS 27, iOS 27) con latencias de 0,75 a 1,4 segundos en iPhone 18 Pro, lo que lo hace relevante para aplicaciones de decisión visual en tiempo real sin nube.

La licencia Apache-2.0 y el soporte de preguntas de opción múltiple sobre imágenes lo orientan a tareas de evaluación estructurada (videojuegos, diagramas, tareas de percepción visual) más que a generación libre de texto.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 18 capas Gated DeltaNet + 6 capas de atención completa, con torre de visión acoplada |
| Parámetros totales | No disponible (modelo base de 2B; tamaño de repo 7,8 GB con todas las variantes) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto truncado a 1.536 tokens en el contrato de lectura; longitud máxima no disponible |
| Tipos de cuantización | Decodificador int8 por bloques de 32 (capas 0, 2, 5 en fp16) y fp16 de referencia; torre de visión en fp16 con cómputo en fp32 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Apple Core AI `.aimodel` (bundles `gpu-pipelined/`) |

## Arquitectura y entrenamiento
El decodificador es el híbrido de Qwen3.5-2B, con 18 capas Gated DeltaNet (atención lineal) y 6 capas de atención completa, y deriva internamente las posiciones M-RoPE de tres planos dentro del grafo. Los pesos lineales se cuantizan en int8 por bloques de 32, excepto en las capas 0, 2 y 5 que permanecen en fp16, y el embedding y la cabeza de salida comparten pesos en fp16. El bundle expone dos funciones: `main` con S=1 y `prefill` con S=16.

El modelo base fue entrenado por Mapika transplantando los pesos de texto v5 de decider-2b al VLM Qwen3.5-2B y ajustándolo durante una época sobre fotogramas de videojuegos etiquetados por políticas programadas, tareas de opción múltiple con imagen de The Cauldron y una réplica de la mezcla de texto; después se aplicó PPO desde píxeles. Los ítems de texto escritos por profesor provienen de un Qwen3.5-27B ejecutado localmente. El port a Core AI fija la torre de visión a una rejilla concreta y valida la paridad de probabilidades frente al código fp32 del autor sobre un fixture propio y 500 ejecuciones de fotos reservadas.

## Capacidades
- Decisión visual de opción múltiple: devuelve una distribución de probabilidad sobre hasta 10 opciones etiquetadas (A-J) por pregunta, en una sola pasada.
- Múltiples preguntas por imagen resueltas en el mismo forward pass.
- Preguntas solo de texto procesadas con los mismos pesos.
- Entrada de imagen en dos resoluciones: `g256` (256×256, 64 tokens) y `g448` (448×448, 196 tokens).
- No genera texto libre: la salida es exclusivamente probabilidades por opción.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- Ejecución on-device con JIT en dispositivo en iOS 27 y macOS 27.

## Casos de uso
- Evaluación de fotogramas de videojuego: el modelo recibe una captura y preguntas como "¿cuántos círculos hay?" con opciones numéricas, devolviendo la probabilidad de cada opción en 0,75-0,79 s con `g256`, adecuado para agentes que deciden acciones a partir de la pantalla.
- Clasificación de diagramas y esquemas: con `g448` (196 tokens de imagen) se pueden formular preguntas sobre relaciones entre elementos de un diagrama técnico y obtener una distribución calibrada (ECE 0,03 reportado en Visual7W) para umbralizar decisiones.
- Control de calidad visual en pipelines: preguntas binarias o de opción múltiple sobre fotos de producto para detectar defectos, aprovechando que la salida es una probabilidad directamente consumible por un umbral.
- Asistentes de accesibilidad en iPhone: integración vía el paquete Swift `DeciderVision` para responder preguntas sobre la escena capturada por la cámara sin enviar datos a la nube.
- Filtrado y enrutado multimodal: usar la probabilidad de opciones como señal de confianza para decidir si una imagen requiere escalado a un modelo mayor o a un servicio en servidor.
- Investigación en modelos de decisión: banco de pruebas reproducible para comparar readouts de opción múltiple frente a VLMs generativos, con contrato de lectura documentado y paridad verificada frente a fp32.

## Benchmarks y rendimiento
Datos reportados por el autor del modelo base (no re-medidos en este port):

| Benchmark | Resultado | Notas |
|---|---|---|
| Visual7W (held out) | 0,89 de precisión | 300 ítems |
| Visual7W (held out) | ECE 0,03 | Calibración |
| The Cauldron (6 tareas de la mezcla) | 0,80-0,95 | Rango entre tareas |

Latencia medida en iPhone 18 Pro (iOS 27.0, JIT en dispositivo, 2026-09-29): 0,75-0,79 s con `g256` y 1,4 s con `g448`.

## Requisitos de hardware
- Decodificador int8 mixto: 2.664 MB; decodificador fp16 de referencia: 3.786 MB.
- Torre de visión: 660 MB (`g256`) o 663 MB (`g448`); una decisión requiere un decodificador y una torre.
- Hardware probado: Apple M4 Max con macOS 27.0 (26A428) e iPhone 18 Pro con iOS 27.0 (24A437).
- Requisitos de sistema: macOS 27; en iOS 27 se necesita el entitlement de límite de memoria ampliado para el decodificador int8.
- Despliegue: exclusivamente mediante el runtime Apple Core AI (`.aimodel`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- No está pensado para GPU de servidor (A100, H100) ni para GPUs de consumo en Linux/Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decider-2b-vision-CoreAI | 2B (base) | 1.536 tokens de contexto útil | Probabilidades por opción | Apache-2.0 | Core AI (Apple) |
| Mapika/decider-2b-vision | 2B (base) | No disponible | Probabilidades por opción | Apache-2.0 | PyTorch/HF |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible | Texto generativo | No disponible en la información | PyTorch/HF |

Frente al modelo base original, este port sacrifica flexibilidad de runtime a cambio de ejecución nativa en Apple Silicon con cuantización int8 y latencias subsegundo. Frente a un VLM generativo como Qwen3.5-2B, decider-2b-vision no genera texto, pero ofrece una distribución calibrada sobre opciones en una sola pasada, lo que simplifica la integración en bucles de decisión.

## Limitaciones y advertencias
- Solo inglés: no hay soporte multilingüe declarado.
- No genera texto libre; cualquier tarea que requiera explicaciones o respuestas abiertas queda fuera de su contrato de lectura.
- Contexto truncado a 1.536 tokens, lo que limita contextos largos o muchas preguntas por imagen.
- Riesgo de alucinación en el sentido de asignar probabilidad alta a opciones incorrectas cuando la imagen queda fuera de la distribución de entrenamiento (fotogramas de juego y The Cauldron).
- Restricción de plataforma: requiere macOS 27 o iOS 27 y, en iPhone, el entitlement de memoria ampliado; no es desplegable en servidores Linux con los runtimes habituales.
- La cuantización int8 por bloques puede introducir desviaciones frente al fp16; el autor reporta paridad de probabilidades en 500 ejecuciones, pero no se detalla el margen numérico.
- Los benchmarks citados (Visual7W 0,89; ECE 0,03) provienen del autor del modelo base y no han sido re-medidos en este port.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de runtimes propietarios de Apple condiciona la portabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/decider-2b-vision-CoreAI
- Modelo base: https://huggingface.co/Mapika/decider-2b-vision/tree/863e290863655f1d6b69324d77d09ac972d21609
- Repositorio del modelo base: https://github.com/Mapika/decider
- Core AI model zoo (tarjeta y scripts de gate): https://github.com/john-rocky/coreai-model-zoo/blob/main/models/decider-2b-vision/README.md
- Paquete Swift DeciderVision: https://github.com/john-rocky/coreai-model-zoo/tree/main/apps/DeciderVision
