# donedynamics/Qwen4-35B-A3B-VL-MLX-6bit

## Resumen

Qwen4-35B-A3B-VL-MLX-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba y adaptado por el usuario donedynamics para su ejecución en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, capaz de procesar texto e imágenes (pipeline image-text-to-text) con una ventana de contexto de 1.048.576 tokens.

La relevancia de esta ficha concreta radica en que no es una cuantización estándar: el autor documenta que una conversión uniforme a 4 bits degrada severamente la perplejidad de esta arquitectura, por lo que la receta de 6 bits se presenta como el punto de equilibrio entre tamaño en disco (46,1 GB) y fidelidad respecto al modelo en bf16 (perplejidad 8,923 frente a 8,913). Emplea atención híbrida lineal/dispersa y conserva la torre de visión.

El modelo está pensado para desarrolladores que trabajan en Mac con chips de la serie M y necesitan inferencia local de un modelo multimodal de gran contexto sin depender de GPUs dedicadas. La licencia Apache 2.0 facilita su uso comercial, aunque requiere una rama no fusionada de mlx-lm para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (qwen4_moe) y torre de visión |
| Parámetros totales | 55.964.571.376 (según safetensors); nominal 35B |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | 6 bits (6,5 bits por peso); existen builds 4bit, 8bit y bf16 del mismo autor |
| Idiomas soportados | no disponible (la model card no los enumera; las pruebas de cordura incluyen turco y ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamaño en disco | 46,1 GB |
| Memoria pico | 48,7 GB a contexto de 16K |
| Velocidad de decodificación | 53,3 tok/s (M3 Ultra); 48,2 tok/s a 16K |
| Prefill | 2537,0 tok/s a 16K |
| Librería | mlx |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, lo que permite sostener un contexto de 1.048.576 tokens con coste computacional contenido. La arquitectura incorpora cuatro flujos residuales ("hyper-connection mixers") que mezclan las representaciones internas; según el autor, estos módulos son especialmente sensibles a la cuantización agresiva y explican la mayor parte de la degradación observada en 4 bits uniforme. La torre de visión se mantiene en bf16 en esta build, ya que una build VL previa en 4 bits la había cuantizado y el modelo "malinterpretaba formas".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card sí menciona que el chat template razona por defecto (modo thinking con etiquetas think) y que puede desactivarse mediante `enable_thinking=False`. La receta de cuantización documenta que 6 y 8 bits son uniformes y ya igualan al bf16 en perplejidad, mientras que el 4 bits requiere mantener los mixers de hyper-connection en bf16, embeddings y `lm_head` en 8 bits y group size 32.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Razonamiento explícito mediante modo thinking (etiquetas think), desactivable para respuestas directas.
- Comprensión de imágenes (image-text-to-text): descripción, identificación de formas y lectura de texto en imágenes.
- Procesamiento de contexto muy largo (hasta 1.048.576 tokens).
- Capacidades multilingües parcialmente verificadas (turco y ruso en las pruebas de cordura).
- Generación de código y salida estructurada JSON (verificado en las pruebas de cordura).
- Aritmética básica y seguimiento de instrucciones (verificado en las pruebas de cordura).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking lo habilita parcialmente.

## Casos de uso

- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir informes completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, algo viable en un Mac Studio con 512 GB de memoria unificada.
- Asistente multimodal local: descripción y extracción de información de capturas, diagramas o fotografías en flujos de trabajo de escritorio, aprovechando que la torre de visión se conserva en bf16 y mantiene precisión en la lectura de formas y texto.
- Generación de código en entornos Apple: integrable en editores o scripts locales mediante mlx-lm para autocompletado y explicación de código, con salida JSON verificada para integraciones estructuradas.
- Procesamiento por lotes en local sin nube: al ser Apache 2.0 y ejecutable en hardware de consumo profesional (M3 Ultra), permite tratar datos sensibles sin enviarlos a APIs externas.
- Investigación en cuantización: la receta documentada (perplejidad por paso, comparativa 4/6/8/bf16) sirve como referencia para estudiar el impacto de la cuantización en arquitecturas MoE con hyper-connections.
- Chat multilingüe de propósito general: útil para turco, ruso y otros idiomas en atención al cliente o asistentes personales, aunque la cobertura idiomática no está formalmente enumerada.
- Evaluación de seguridad y alineamiento: el conjunto de pruebas de rechazo sobre mlabonne/harmful_behaviors permite auditar el comportamiento del modelo ante peticiones dañinas.

## Benchmarks y rendimiento

Rendimiento medido en Mac Studio con Apple M3 Ultra (512 GB, macOS 26.5.2, mlx 0.32.5). Decodificación greedy de 128 tokens; perplejidad sobre 64 muestras fijas de 512 tokens.

| Build | Tamaño | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit | 36,6 GB | 61,4 tok/s | 55,1 tok/s | 2604,9 tok/s | 39,2 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 46,1 GB | 53,3 tok/s | 48,2 tok/s | 2537,0 tok/s | 48,7 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,9 GB | 52,2 tok/s | 47,4 tok/s | 2597,0 tok/s | 62,5 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 112,0 GB | 46,6 tok/s | 42,7 tok/s | 2606,6 tok/s | 114,4 GB | 8,913 (+0,000) | 6/6 |

Prueba de visión sobre imagen sintética 640×480 con círculo rojo, cuadrado azul, triángulo verde y el texto "MLX 2026": 4/4 aciertos en esta build.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada estimada: 48,7 GB pico a contexto de 16K; el modelo ocupa 46,1 GB en disco.
- Hardware recomendado: Apple Silicon de gama alta con memoria unificada amplia; el autor midió en un Mac Studio con M3 Ultra y 512 GB.
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) ni en Macs con menos de ~64 GB de memoria unificada para contextos moderados.
- Despliegue: exclusivamente mediante mlx-lm con una rama no fusionada (PR ml-explore/mlx-lm#2141, commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030) más tiktoken y xgrammar. No compatible con vLLM, llama.cpp ni Ollama en el momento de la publicación.
- Requiere `trust_remote_code` por el tokenizador de código remoto.
- Throughput medido: 53,3 tok/s de decodificación y 2537 tok/s de prefill a 16K en M3 Ultra.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decode (M3 Ultra) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-VL-MLX-6bit | 55,96B totales, ~3B activos | 1.048.576 | 53,3 tok/s | 48,7 GB | Apache 2.0 | MLX (rama no fusionada) |
| Qwen4-35B-A3B-VL-MLX-4bit | 55,96B totales, ~3B activos | 1.048.576 | 61,4 tok/s | 39,2 GB | Apache 2.0 | MLX (rama no fusionada) |
| Qwen4-35B-A3B-VL-MLX-8bit | 55,96B totales, ~3B activos | 1.048.576 | 52,2 tok/s | 62,5 GB | Apache 2.0 | MLX (rama no fusionada) |
| Qwen4-35B-A3B-VL-MLX-bf16 | 55,96B totales, ~3B activos | 1.048.576 | 46,6 tok/s | 114,4 GB | Apache 2.0 | MLX (rama no fusionada) |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere una rama no fusionada de mlx-lm; la versión publicada (0.32.2) no reconoce la arquitectura qwen4_moe, lo que rompe la instalación estándar.
- El modo thinking está activo por defecto: con `max_tokens` bajo puede devolver solo razonamiento sin respuesta final; es necesario pasar `enable_thinking=False` para respuestas directas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan tasas específicas.
- Idiomas soportados no declarados formalmente; la cobertura multilingüe solo está verificada anecdóticamente (turco, ruso).
- Las mediciones de rendimiento proceden de una única máquina y una única ejecución; el propio autor las describe como orientativas, no como suite de benchmarks.
- La build de 6 bits, aunque fiel en perplejidad, no está exenta de diferencias frente al bf16 (delta +0,010, dentro del ruido según el autor).
- El tokenizador es código remoto: implica ejecutar código del repositorio con `trust_remote_code`, con el riesgo de seguridad asociado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si impone restricciones adicionales.
- La model card incluye resultados de pruebas de rechazo sobre prompts dañinos que quedan truncados en la información disponible; no se puede evaluar el comportamiento completo de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-4bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-VL-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2141
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm (commit 9e1accb772d078c8702a5173b0ba4dfc3d50d030)
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Resultados y harness: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
- Dataset de pruebas de rechazo: https://huggingface.co/datasets/mlabonne/harmful_behaviors
