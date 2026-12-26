# fengye404/FlashCUA-Qwen3.5-2B

## Resumen

FlashCUA-Qwen3.5-2B es un modelo vision-language compacto especializado en operación de interfaces gráficas (computer use / GUI agent), desarrollado por el usuario fengye404 como fine-tuning del modelo base Qwen/Qwen3.5-2B. Con 2.274.069.824 parámetros en pesos bfloat16 y un tamaño de repositorio de 4,6 GB, el modelo resuelve el problema de automatizar interacciones con pantallas (clic, escritura, navegación) en local, sin depender de APIs en la nube, emitiendo comandos en el Reduced Instruction Language (RIL) propio de FlashCUA (`«click!X,Y»`, `«type!"..."»`, `«noop!»`, `«done!"..."»`) con coordenadas normalizadas en el rango 0..999.

El modelo se entrenó en dos fases sobre el dataset fengye404/FlashCUA-GUI-RIL-Dataset (10.360 transiciones SFT auditadas visualmente a 1280×736 y 5.160 prompts de RL online verificable, repartidos sobre 9.479 capturas únicas) y aplica un enfoque zero-CoT: la generación del asistente se prefija con etiquetas think vacías para evitar razonamiento intermedio y reducir la latencia a nivel de milisegundos. Es relevante porque demuestra que un modelo de solo 2B parámetros puede alcanzar un 95,8 % de precisión en localización de elementos de interfaz y un 79,6 % de progreso en flujos multi-paso, compitiendo con modelos mucho mayores en tareas de grounding visual.

La relevancia práctica reside en su despliegue local cross-platform (macOS, Windows y Linux) y en su licencia Apache 2.0, que permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (familia Qwen3.5, `Qwen3_5ForConditionalGeneration`), preserva pesos nativos `mtp.*` |
| Parámetros totales | 2.274.069.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 nativo (safetensors); versiones MLX 4-bit y GGUF (Q4_K_M, Q5_K_M, Q8_0, F16 + mmproj) en repositorios hermanos |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 con pipeline image-text-to-text. El post-entrenamiento se realizó en dos etapas: una fase SFT con 10.360 transiciones auditadas visualmente a resolución 1280×736 y una segunda fase de RL online denominada DR-GRPO con 5.160 prompts verificables. Todo el entrenamiento unifica el 100 % de las coordenadas de pantalla en enteros normalizados 0..999 (X de izquierda a derecha, Y de arriba abajo), una decisión de ingeniería para evitar interferencias de escala entre coordenadas normalizadas y píxeles brutos en modelos sub-1B.

La innovación técnica principal es la combinación de un lenguaje de instrucciones reducido (RIL) con decodificación zero-CoT: en inferencia, la generación se prefija forzadamente con etiquetas think vacías y se detiene al emitir el cierre `»`, lo que elimina el razonamiento intermedio y reduce la latencia. El dataset evita solapamiento léxico y de layout con el benchmark live 12306.cn y no tiene conjunto holdout.

## Capacidades

- Localización de elementos de interfaz (UI grounding) mediante visión pura, con coordenadas normalizadas 0..999.
- Emisión de comandos discretos RIL: clic, escritura, no-op y finalización.
- Ejecución de flujos GUI multi-paso en bucle cerrado con autocorrección visual.
- Rellenado de formularios y escritura de texto en campos.
- Operación de interfaces en macOS, Windows y Linux.
- Razonamiento visual en inglés y chino.
- No dispone de modo thinking activo (se prefija vacío por diseño).
- No se documentan tool calling, function calling ni capacidades de audio en la información disponible.

## Casos de uso

- Automatización de escritorio cross-platform: el modelo emite comandos `«click!X,Y»` sobre capturas 1280×736 para operar aplicaciones nativas en macOS, Windows y Linux, adecuado para RPA local sin conexión.
- Agentes de navegación web: gestionar flujos de reserva o consulta en sitios como 12306.cn con autocorrección visual tras cada paso, gracias a su capacidad multi-paso.
- Testing de interfaces: generar interacciones automáticas sobre builds de aplicación para detectar regresiones en la ubicación de botones y elementos.
- Atención al usuario interna: pilotar herramientas corporativas de escritorio que no expone API, mediante un agente local que interpreta la pantalla y actúa.
- Asistencia a personas con movilidad reducida: controlar la UI por comandos en lenguaje natural o mediante dictado, con latencia de 219 ms por paso en Apple M5 Max.
- Automatización de rellenos de formularios en procesos administrativos: el modelo escribe campos mediante `«type!"..."»` y verifica el estado de la pantalla entre pasos.
- Prototipado de agentes CUA: usar el modelo como cerebro de bajo coste en demos y pipelines de investigación, dado su tamaño de 2,4 GB en 4-bit.

## Benchmarks y rendimiento

Datos medidos a 1280×736 en visión pura con cuantización 4-bit sobre Apple M5 Max:

| Modelo | Memoria activa | Mediana de paso | UI Grounding (24) | Flujos 5–8 pasos (8) | Aim 10 objetivos | Live 12306.cn zero-shot |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (sin post-entrenar) | 34,71 GB | 690 ms | no disponible | no disponible | 5,43 s (10/10) | 7/7 (13,0 s) |
| Qwen3.5-4B (sin post-entrenar) | 3,03 GB | 388 ms | 14/24 (58,3 %) | 6/8 | 4,17 s (10/10) | 0/7 |
| FlashCUA-0.8B | 0,99 GB | 112 ms | 22/24 (91,7 %) | 0/8 | 1,31 s (10/10) | 0/7 |
| FlashCUA-2B | 2,45 GB | 219 ms | 23/24 (95,8 %) | 4/8 | 2,31 s (10/10) | 3/7 |
| FlashCUA-4B | 3,03 GB | 319 ms | 24/24 (100 %) | 8/8 (100 %) | 3,35 s (10/10) | 3/7 |

Error mediano en grounding para el modelo 2B: 2,2 píxeles. Tasa de clic de reflejo Aim: 10/10 en 2,31 s.

## Requisitos de hardware

- VRAM estimada: ~2,4 GB en cuantización MLX 4-bit; ~4,6 GB en BF16 con activaciones.
- GPU recomendadas: H100, A100, RTX 4090, RTX 3090, Apple Silicon (M5 Max es la plataforma de referencia medida).
- Cabe en GPUs de consumo: sí; adecuado para RTX 4060/4070 y superiores, y para Apple Silicon con 8 GB de memoria unificada.
- Opciones de despliegue: transformers (BF16), MLX 4-bit en Apple Silicon, GGUF (Q4_K_M, Q5_K_M, Q8_0, F16 + mmproj) mediante llama.cpp u Ollama.
- Latencia estimada: 219 ms por paso en 4-bit sobre Apple M5 Max; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Memoria activa (4-bit) | UI Grounding | Flujos 5–8 pasos | Licencia |
|---|---|---:|---:|---:|---|
| FlashCUA-Qwen3.5-2B | 2,27B | 2,45 GB | 23/24 (95,8 %) | 4/8 | Apache 2.0 |
| FlashCUA-Qwen3.5-0.8B | ~0,8B | 0,99 GB | 22/24 (91,7 %) | 0/8 | Apache 2.0 |
| FlashCUA-Qwen3.5-4B | ~4B | 3,03 GB | 24/24 (100 %) | 8/8 | Apache 2.0 |
| Qwen3.5-4B (base) | ~4B | 3,03 GB | 14/24 (58,3 %) | 6/8 | registro no disponible |

La familia FlashCUA (0,8B / 2B / 4B) ofrece tier de tamaño escalable con la misma licencia. El tier 2B es el punto medio: supera la precisión de un Qwen3.5-4B base en UI grounding pero queda por debajo del FlashCUA-4B en flujos cerrados.

## Limitaciones y advertencias

- Resolución de entrenamiento fija a 1280×736; otras resoluciones o aspect ratios pueden degradar la precisión de coordenadas.
- Zero-CoT implica ausencia de razonamiento explícito: los errores no son depurables a partir del output.
- Solo idiomas zh y en documentados; el rendimiento en castellano no está verificado.
- Riesgo de alucinación en la localización de elementos inexistentes o en estados de interfaz inesperados (flujos 4/8, 3/7 en 12306.cn).
- El dataset no incluye holdout, lo que limita la estimación de generalización a dominios no vistos.
- La cuantización 4-bit y GGUF usa artefactos separados; el repo BF16 nativo no incluye estos formatos.
- Licencia Apache 2.0 permite uso comercial sin restricciones conocidas.
- En producción conviene supervisar las acciones del agente por el impacto irreversible de clics y escrituras.

## Enlaces

- Hugging Face: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset: https://huggingface.co/datasets/fengye404/FlashCUA-GUI-RIL-Dataset
- Variante 0.8B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-0.8B
- Variante 2B MLX 4-bit: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-MLX-4bit
- Variante 2B GGUF: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-2B-GGUF
- Variante 4B: https://huggingface.co/fengye404/FlashCUA-Qwen3.5-4B
