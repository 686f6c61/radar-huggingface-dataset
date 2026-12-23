# goodmai/Qwen3.8-27B-MTPLX-Optimized-Speed

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Speed es un empaquetado cuantizado en 4 bits dinámicos del modelo Qwen3.8-27B de Qwen, publicado por el usuario goodmai en Hugging Face. Su rasgo diferencial es que conserva la cabeza nativa de predicción multi-token (MTP) del modelo base, lo que permite aplicar decodificación especulativa en Apple Silicon mediante la librería MTPLX. El resultado es el mismo modelo con la misma distribución de salida, pero con una velocidad de generación entre dos y tres veces superior a la decodificación convencional, sin pérdida de exactitud a cualquier temperatura.

El paquete está pensado para desarrolladores que ejecutan modelos de código en Macs con Apple Silicon. Según el autor, se recomienda para Macs modernos con 32 GB o más de memoria unificada, y ocupa 20,4 GB en disco con un pico de memoria unificada medido de 23,6 GB. La ventana de contexto es de 262.144 tokens y la profundidad MTP es de 3.

La relevancia actual radica en que ofrece una alternativa práctica de inferencia local de alta velocidad para tareas de programación en hardware de consumo, sin depender de GPUs dedicadas ni de servicios en la nube, manteniendo una fidelidad alta respecto al checkpoint original en bf16 (96,0 % de acuerdo top-1 y KL de 0,012 sobre 2.389 posiciones de código, prosa, JSON y un aviso multilingüe).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8) con cabeza nativa de predicción multi-token (MTP); cuantización dinámica 4-bit para MLX |
| Parametros totales | 27B (según el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 4-bit dinámico (grupos de 32 pesos), con capas selectivas en 8-bit y 16-bit |
| Idiomas soportados | no disponible (la model card menciona un aviso multilingüe en la batería de evaluación, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen3.8-27B en bf16, no un entrenamiento nuevo. La cuantización es dinámica en 4 bits con grupos de 32 pesos, pero con un diseño selectivo: se mantienen en 8 bits las partes más sensibles a la cuantización (embeddings, cabeza de salida, las 48 proyecciones de salida GDN y los últimos 8 bloques MLP) y en 16 bits los kernels de convolución GDN, los parámetros de estado recurrente, todas las normalizaciones y la cabeza MTP completa. La divergencia KL respecto al modelo original en bf16 es de 0,0220 sobre la batería de código del autor, 1,7 veces más cercana al original que la variante "Bare Speed" en 4 bits plano.

La innovación técnica principal es la conservación de la cabeza MTP, que permite a MTPLX generar varios tokens candidatos por adelantado y verificarlos en una sola pasada. Según las mediciones del autor, la aceptación de borradores por profundidad es de 0,95, 0,88 y 0,80, con un coste de verificación de 50 a 53 ms por ronda. La exactitud se mantiene: mil extracciones de cuatro tokens por la ruta rápida coinciden con mil de la ruta convencional dentro del ruido de esta última, a temperatura 1, top-p 0,95 y top-k 20. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens.
- Programación y tareas de código, con velocidades medidas de 58,7 tok/s en una tarea de código con razonamiento medio mediante `mtplx serve`.
- Razonamiento extenso: 35,1 y 37,3 tok/s en respuestas de razonamiento largo de 28k y 20k tokens en modo xhigh.
- Decodificación especulativa con predicción multi-token nativa (profundidad MTP 3).
- Compatibilidad con herramientas de desarrollo como opencode y claude-code (mencionadas en las etiquetas).
- Capacidades multilingües: no disponible (sin listado explícito de idiomas).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede ejecutarse con `basalt serve --model goodmai/Qwen3.8-27B-MTPLX-Optimized-Speed --rest` y ofrecer respuestas de código a 58,7 tok/s, adecuado para integrarse en flujos de trabajo con opencode o claude-code sin enviar código a la nube.
- Reescritura y edición de archivos de código: el autor mide 87,6 tok/s reescribiendo un archivo recién generado con ajustes estándar, lo que lo hace apto para tareas iterativas de refactorización sobre archivos grandes.
- Razonamiento largo sobre repositorios: con 262.144 tokens de contexto y 35,1 tok/s en respuestas de 28k tokens, puede analizar documentación extensa, registros de cambios o varios archivos simultáneamente en una sola sesión.
- Generación de JSON y datos estructurados: la evaluación de fidelidad incluye JSON en la batería de 2.389 posiciones, con 96,0 % de acuerdo top-1, lo que respalda su uso en extracción de datos y pipelines de validación.
- Chat conversacional de propósito general: la etiqueta `conversational` y la ventana de contexto amplia permiten mantener conversaciones largas con historial extenso, a 64,3 tok/s en respuestas de 3k tokens.
- Despliegue local sin conexión en entornos con requisitos de privacidad: al ejecutarse íntegramente en Apple Silicon con 23,6 GB de memoria unificada pico, es viable en equipos portátiles para prototipado y desarrollo en local.
- Evaluación comparativa de cuantizaciones: la variante "Optimized Quality" en 8 bits dinámicos (99,3 % de acuerdo top-1, KL 0,0005) permite comparar calidad frente a velocidad en el mismo hardware, aunque requiere 36 GB de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Los únicos datos de rendimiento son mediciones de velocidad y fidelidad de cuantización proporcionadas por el autor:

| Metrica | Valor |
|---|---|
| Velocidad, reescritura de archivo, ajustes estándar (MTPLX 2.10.0) | 87,6 tok/s |
| Velocidad, tarea de código nueva con muestreo oficial de Qwen 3.8 (MTPLX 2.7.0) | 65,2 tok/s |
| Velocidad, respuesta de chat de 3k tokens (MTPLX 2.10.0) | 64,3 tok/s |
| Velocidad, tarea de código con razonamiento medio, `mtplx serve` | 58,7 tok/s |
| Velocidad, misma tarea en la app de Mac de MTPLX | 55,5 tok/s |
| Velocidad, razonamiento largo xhigh, 28k y 20k tokens | 35,1 y 37,3 tok/s |
| Acuerdo top-1 frente a bf16 (4-bit dinámico) | 96,0 % |
| KL frente a bf16 (4-bit dinámico) | 0,012 |
| Acuerdo top-1 frente a bf16 (8-bit dinámico, Optimized Quality) | 99,3 % |
| KL frente a bf16 (8-bit dinámico) | 0,0005 |
| Aceptación de borradores MTP por profundidad | 0,95 / 0,88 / 0,80 |
| Coste de verificación por ronda | 50-53 ms |

Todas las mediciones se realizaron en un MacBook Pro M5 Max con ventiladores verificados al máximo, un solo flujo y muestreo oficial de Qwen 3.8 (temperatura 1,0, top-p 0,95, top-k 20).

## Requisitos de hardware

- Memoria unificada: 32 GB o más para la variante Optimized Speed (4-bit dinámico); 36 GB para Optimized Quality (8-bit dinámico). Pico medido de este artefacto: 23,6 GB.
- Almacenamiento: 20,4 GB de descarga.
- Hardware compatible: Macs con Apple Silicon de M1 a M5 (MacBook Pro, MacBook Air, Mac mini y Mac Studio), con macOS 27 o superior y Swift 6.4 según la documentación de Basalt.
- No requiere GPU dedicada; se ejecuta en memoria unificada de Apple Silicon mediante MLX.
- Opciones de despliegue: MTPLX (CLI `mtplx serve` y app de Mac), Basalt v0.11.0 (`basalt serve --model ... --rest`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 58,7 tok/s en tarea de código con razonamiento medio, 87,6 tok/s en reescritura de archivo, 35,1-37,3 tok/s en razonamiento largo; coste de verificación de 50-53 ms por ronda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Speed (este) | 27B (no verificado) | 262.144 tokens | 58,7 tok/s en código; 96,0 % acuerdo top-1 con bf16 | Apache 2.0 | Hugging Face, MTPLX, Basalt |
| Qwen 3.6 27B Optimized Speed V2 | 27B (no verificado) | no disponible | 59,9-60,1 tok/s en la misma tarea; 81,74 tok/s en banco de 192 tokens | no disponible | MTPLX |
| oMLX 0.5.7 con cuantización MTP 4-bit de Qwen 3.8 | 27B (no verificado) | no disponible | 63,3 tok/s en la misma tarea | no disponible | oMLX |
| MTPLX Bare Speed (Qwen 3.8 4-bit plano) | 27B (no verificado) | no disponible | 65,2 tok/s; KL 0,0220 frente a bf16 | no disponible | MTPLX |

La comparativa se limita a variantes del mismo modelo base o de la generación anterior, ya que la información proporcionada no incluye datos de modelos de otros proveedores.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS; no hay soporte documentado para GPUs NVIDIA, AMD ni Linux.
- Requiere 32 GB de memoria unificada como mínimo, lo que excluye muchos equipos portátiles de gama base.
- El recuento de parámetros de 27B procede del nombre del modelo y no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización en 4 bits introduce una divergencia KL de 0,012 frente al modelo en bf16; aunque el acuerdo top-1 es del 96,0 %, puede haber degradación en tareas sensibles no cubiertas por la batería de evaluación del autor.
- Las mediciones de velocidad proceden de un único hardware (MacBook Pro M5 Max) y de un solo flujo; el rendimiento en equipos M1-M4 será inferior.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de uso comercial más allá de la licencia Apache 2.0.
- La model card no documenta soporte de tool calling, function calling, agentes ni modo de pensamiento; su uso en pipelines agénticos requeriría verificación empírica.
- El modelo base es Qwen3.8-27B; las limitaciones de ese modelo (contexto efectivo, calidad multilingüe, alucinación) se heredan y no están documentadas en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Qwen3.8-27B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Upstream source: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- MTPLX: https://mtplx.com
- Benchmarks de MTPLX: https://mtplx.com/benchmarks/
- Notas de versión MTPLX 2.11.3: https://mtplx.com/releases/2.11.3/
- Guía para ejecutar Qwen 3.8 27B en Mac: https://mtplx.com/models/qwen3.8-27b/
- Comparativa MTPLX vs mlx-serve: https://mtplx.com/compare/mtplx-vs-mlx-serve/
- Comparativa MTPLX vs oMLX: https://mtplx.com/compare/mtplx-vs-omlx/
- Comparativa MTPLX vs LM Studio: https://mtplx.com/compare/mtplx-vs-lm-studio/
- Comparativa MTPLX vs Ollama: https://mtplx.com/compare/mtplx-vs-ollama/
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Botón de ejecución con Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FQwen3.8-27B-MTPLX-Optimized-Speed&role=chat
