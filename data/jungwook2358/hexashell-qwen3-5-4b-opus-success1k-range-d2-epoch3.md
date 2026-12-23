# jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Epoch3

## Resumen

HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Epoch3 es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario jungwook2358 bajo licencia Apache 2.0. El modelo está orientado a robótica y sigue el formato de observación de HexaShell, trabajando sobre la tarea image-text-to-text: recibe observaciones visuales junto con texto y genera respuestas conversacionales, presumiblemente acciones o decisiones de control en entornos simulados.

El checkpoint parte del ajuste previo Opus Success1K Range D2 y se continuó durante dos épocas adicionales, con 482 actualizaciones extra del optimizador (723 actualizaciones en total) sobre un conjunto de entrenamiento de 7.688 ejemplos, con batch global de 32 y learning rate máximo de 1e-5. Durante el ajuste se congelaron el codificador visual y el merger, entrenándose únicamente el modelo de lenguaje.

Su relevancia es acotada: se trata de un experimento de nicho con 0 descargas y 0 likes en el momento de la consulta, sin idiomas declarados ni benchmarks publicados. Resulta útil como referencia de metodología de SFT multimodal para robótica, pero no como modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-4B; el codificador visual y el merger permanecen congelados durante el ajuste |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; tamaño del repo 9,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen3.5-4B, con un codificador visual, un módulo merger y un modelo de lenguaje de aproximadamente 4,54 mil millones de parámetros totales. Durante el ajuste fino supervisado se congelaron el codificador visual y el merger, de modo que solo se actualizaron los pesos del modelo de lenguaje. No se dispone de información sobre la arquitectura interna concreta (atención, capas, mecanismos de atención lineal o decodificación especulativa) más allá de la procedencia del modelo base.

El entrenamiento se realizó sobre el split de entrenamiento del dataset jungwook2358/hexashell-opus-success1k-range-d2, con 7.688 ejemplos. El checkpoint parte de Opus Success1K Range D2 y se continuó dos épocas con los pesos candidatos originales; el optimizador y el schedule se reiniciaron desde la época uno para 482 actualizaciones adicionales, alcanzando 723 actualizaciones totales con batch global de 32 y learning rate máximo de 1e-5. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto y respuestas conversacionales en el formato de observación de HexaShell.
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Orientación a robótica: generación de acciones o decisiones a partir de observaciones, según el formato HexaShell.
- Ajuste supervisado específico sobre el dataset hexashell-opus-success1k-range-d2.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card indica explícitamente desactivar el modo de pensamiento ("disable thinking").
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades de visión, audio u otras: visión sí (pipeline image-text-to-text); audio no disponible.

## Casos de uso

- Investigación en robótica simulada: usar el modelo como política o asistente de decisión que recibe observaciones visuales y texto en formato HexaShell y genera acciones, validando siempre en simulación antes de pasar a hardware.
- Experimentación con SFT multimodal: servir como referencia reproducible de un ajuste fino con codificador visual congelado y learning rate 1e-5 para comparar metodologías de entrenamiento.
- Generación de trayectorias de control en entornos de laboratorio: el modelo puede producir secuencias de acción condicionadas por la observación visual, útiles para generar datos sintéticos o evaluar políticas base.
- Prototipado de asistentes visuales conversacionales: al ser image-text-to-text, puede emplearse en demos de descripción de escenas o diálogo guiado por imagen, aunque sin garantías de calidad por la falta de benchmarks.
- Estudio de continuidad de entrenamiento: comparar este checkpoint (epoch 3, 482 actualizaciones extra) con la época uno permite analizar el efecto de continuar el SFT sobre los mismos datos.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors con transformers, puede partirse de él para nuevos fine-tunes en dominios robóticos concretos.
- Evaluación de riesgos de despliegue: útil como caso de estudio de por qué los modelos de robótica requieren validación en simulación antes de uso en hardware, tal como advierte la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54 mil millones de parámetros en BF16, aproximadamente 9-10 GB de VRAM para los pesos, más overhead de activaciones y del codificador visual (el repo ocupa 9,1 GB). En cuantización de 8 bits, en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para inferencia cómoda en BF16; RTX 4090 (24 GB) permite BF16 con margen.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 16 GB o más en BF16; en GPUs de 8-12 GB sería necesario cuantizar, aunque el autor no publica pesos cuantizados.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según los tags del Hub; vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura multimodal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Epoch3 | 4,54 B | no disponible | sin benchmarks | Apache 2.0 | Hub, 0 descargas |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hub oficial |
| HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2 (epoch 1) | ~4,54 B | no disponible | sin benchmarks | Apache 2.0 | Hub, checkpoint previo |

La comparativa se limita al modelo base y al checkpoint previo de la misma familia, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en ninguna tarea.
- Sesgos conocidos: no disponibles; al derivar de Qwen3.5-4B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado; en robótica, acciones generadas incorrectamente pueden ser peligrosas.
- La model card exige explícitamente desactivar el modo de pensamiento y validar las acciones generadas en simulación antes de usar el modelo en hardware.
- Idiomas no declarados: no se garantiza soporte multilingüe.
- Longitud de contexto no documentada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben verificarse.
- Adopción nula (0 descargas, 0 likes) y fecha de creación reciente: no hay validación comunitaria.
- Entrenado con solo 7.688 ejemplos y 723 actualizaciones: riesgo de sobreajuste al dataset específico.
- No se publican pesos cuantizados; el despliegue en hardware limitado requiere cuantización manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2-Epoch3
- Checkpoint previo (epoch 1): https://huggingface.co/jungwook2358/HexaShell-Qwen3.5-4B-Opus-Success1K-Range-D2/tree/a735a188700170af27a48ec517c881ad619ea904
- Dataset de entrenamiento: https://huggingface.co/datasets/jungwook2358/hexashell-opus-success1k-range-d2/tree/e8c9b2cf14a40805c04d9095d092e672d015d221
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
