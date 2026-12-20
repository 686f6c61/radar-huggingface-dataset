# compactintelligence-ai/Terminus-1-Base

## Resumen
Terminus-1-Base es un checkpoint de preentrenamiento continuo (continual pretraining) de 1.573.439.488 parámetros desarrollado por Compact Intelligence. Se construye sobre el modelo base Spark-X2.5-1.7B de XHToken mediante ajuste fino continuado y sustituye el tokenizador original por uno nuevo de 65.536 tokens orientado a inglés y siete idiomas indios (hindi, bengalí, tamil, telugu, marathi, guyaratí y canarés). No es un modelo de chat: está pensado para experimentos de continuación de texto, adaptación multilingüe y fine-tuning posterior.

La arquitectura es un transformer de 28 capas con anchura oculta de 2.048 y embeddings de entrada y salida compartidos, que combina atención global con atención de ventana deslizante de 512 tokens. El snapshot publicado corresponde al update 720 de la ejecución de CPT (`final_b3`), con 58.198.737.564 tokens registrados por el entrenador (58.107.004.058 tokens de contenido). Los pesos se exportan en BF16 safetensors y el repositorio ocupa 3,1 GB.

Su relevancia radica en ser un modelo compacto con cobertura de idiomas indios poco frecuentes en modelos de este tamaño, aunque su estado es claramente experimental: el propio autor advierte de repeticiones en continuaciones greedy y de que los benchmarks de capacidades están pendientes.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 28 capas, atención híbrida (ventana deslizante de 512 tokens + atención global) |
| Parámetros totales | 1.573.439.488 |
| Parámetros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la ventana deslizante es de 512 tokens y la atención global no especifica longitud máxima |
| Tipos de cuantización | No disponible (pesos publicados en BF16 safetensors; no hay GGUF para esta versión base) |
| Idiomas soportados | Inglés, hindi, bengalí, tamil, telugu, marathi, guyaratí y canarés |
| Licencia | Compact Open Model License v1.0 (condiciones de uso comercial a revisar) |
| Formato de pesos | BF16 safetensors |
| Vocabulario | 65.536 tokens |
| Embeddings entrada/salida | Compartidos |
| Etapa de entrenamiento | Continual pretraining (base, sin SFT) |

## Arquitectura y entrenamiento
El modelo parte de Spark-X2.5-1.7B y aplica un proceso de preentrenamiento continuo con un tokenizador reconstruido de 65.536 entradas para cubrir inglés e idiomas indios. La arquitectura mantiene 28 capas con anchura oculta de 2.048 y embeddings compartidos entre entrada y salida, una decisión que reduce el número de parámetros efectivos y que se preserva en la exportación. La atención combina ventana deslizante de 512 tokens con atención global, lo que permite capturar dependencias locales de forma eficiente sin renunciar a contexto más amplio.

El entrenamiento registró 58.198.737.564 tokens totales, de los cuales 58.107.004.058 son tokens de contenido, según los contadores del entrenador. No se documenta la composición del dataset ni si hubo fases de RLHF o DPO; al tratarse de un checkpoint base, no se aplicó postentrenamiento de instrucciones en esta versión. El snapshot publicado es el update 720 de la ejecución `final_b3`, anterior al checkpoint (`model-0001608.pt`) referenciado por el registro de SFT posterior. La exportación incluye un `EXPORT_RECEIPT.json` con la identidad del checkpoint origen, contadores de entrenamiento, comprobaciones de integridad por tensor, hash del tokenizador y hash de los pesos exportados. El runtime requiere Transformers 5.19.0 y ajustes de compatibilidad para metadatos de compartición de pesos y argumentos de máscara de atención.

## Capacidades
- Generación de texto por continuación (completion): el modelo está entrenado para completar texto, no para seguir instrucciones.
- Cobertura multilingüe de inglés y siete idiomas indios: hindi, bengalí, tamil, telugu, marathi, guyaratí y canarés, con tokenizador verificado en ida y vuelta para los ocho idiomas.
- Base para adaptación: adecuado como punto de partida para fine-tuning supervisado (SFT) con protocolos de conversación propios.
- Razonamiento, código, matemáticas y visión: no disponible; no se documentan capacidades específicas de estas áreas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modo de pensamiento, visión ni audio. Existe una versión asistente separada (Terminus-1) para chat con seguimiento de instrucciones.

## Casos de uso
- Adaptación multilingüe para idiomas indios: el checkpoint sirve como base para fine-tuning en tareas de hindi, bengalí, tamil, telugu, marathi, guyaratí o canarés, aprovechando el vocabulario de 65.536 tokens reconstruido específicamente para estos idiomas.
- Experimentos de continuación de texto: adecuado para estudiar el comportamiento de modelos compactos en generación libre, con la advertencia de que las continuaciones greedy pueden repetir texto.
- Fine-tuning supervisado para asistentes conversacionales: el autor indica explícitamente que un dataset de SFT debe definir su propio protocolo de conversación y máscaras de completion, por lo que este checkpoint es el punto de partida natural antes de construir un asistente.
- Investigación sobre compartición de embeddings: al preservar la compartición de embeddings entrada/salida, es útil para estudiar el impacto de esta técnica en modelos de ~1,5B parámetros.
- Evaluación de tokenizadores multilingües: el tokenizador de 65.536 tokens permite analizar la eficiencia de codificación en los ocho idiomas soportados en tareas de tokenización y perplejidad.
- Prototipado en entornos con recursos limitados: con 1,57B parámetros en BF16 (unos 3,1 GB de pesos), el modelo cabe en GPUs de consumo para inferencia y experimentación, aunque la ausencia de cuantizaciones GGUF publicadas para esta versión base limita las opciones de despliegue ligero.
- Base para destilación o investigación de atención híbrida: la combinación de ventana deslizante de 512 tokens y atención global es un objeto de estudio para comparar eficiencia y calidad frente a atención completa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica que los benchmarks de capacidades para este snapshot están pendientes y que las puntuaciones publicadas de la versión asistente corresponden a un artefacto posterior tras postentrenamiento. Las comprobaciones de release verificaron el checksum completo de los pesos, las formas de todos los tensores, la compartición de embeddings, los round trips del tokenizador en ocho idiomas y la generación finita en CPU con caché usando Transformers 5.19.0; son comprobaciones funcionales, no de calidad.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 3,1 GB en BF16 para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB en BF16 según longitud de secuencia y tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; una RTX 4090 (24 GB) o A100/H100 permiten lotes mayores y mayor throughput.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en BF16; con cuantización a 8 bits o 4 bits (no publicada para esta versión) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: Transformers 5.19.0 con `trust_remote_code=True` (requerido por el código personalizado), más torch, accelerate y safetensors. No hay GGUF publicado para esta versión base; el repositorio GGUF disponible corresponde a la versión asistente Terminus-1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus-1-Base | 1,57B | No disponible (ventana deslizante 512) | 8 (inglés + 7 indios) | Compact Open Model License v1.0 | Hugging Face, safetensors BF16 |
| Spark-X2.5-1.7B (modelo base) | ~1,7B | No disponible | No disponible | No disponible | Hugging Face |
| Terminus-1 (asistente) | No disponible en la información | No disponible | 8 (según tokenizador heredado) | Compact Open Model License v1.0 | Hugging Face (safetensors y GGUF) |

No se dispone de datos de benchmarks ni de contexto máximo para establecer una comparativa cuantitativa con alternativas de la misma categoría. La comparación más directa es con su propio modelo base Spark-X2.5-1.7B, del que hereda la arquitectura y sobre el que aplica preentrenamiento continuo con tokenizador multilingüe, y con la versión asistente Terminus-1, que añade postentrenamiento para seguimiento de instrucciones y cuantizaciones GGUF.

## Limitaciones y advertencias
- No es un modelo de instrucciones: está entrenado para continuación de texto; usarlo como asistente sin fine-tuning previo produce resultados deficientes.
- Repetición en continuaciones greedy: el autor documenta que las continuaciones greedy cortas repiten texto tanto en inglés como en hindi; el prefijo hindi `भारत की राजधानी` continuó con `की राजधानी` repetido. Es una limitación conocida a tener en cuenta al elegir este snapshot para adaptación.
- Riesgo de alucinación y hechos incorrectos: el checkpoint puede producir hechos incorrectos, continuaciones no soportadas, repeticiones o salidas incompletas; hay que evaluar cobertura de idiomas, corrección de tareas y terminación tras la adaptación.
- Presupuesto de salida por defecto: 128 tokens.
- Benchmarks pendientes: no hay puntuaciones de capacidades publicadas para este snapshot; las de la versión asistente no son aplicables.
- Restricciones de licencia: la Compact Open Model License v1.0 condiciona el uso comercial; hay que revisar sus términos antes de desplegar.
- Código personalizado: requiere `trust_remote_code=True` y Transformers 5.19.0; el autor recomienda revisar la configuración y la implementación personalizadas antes de ejecutarlas y usar un entorno Python dedicado.
- Revisión exacta: el snapshot es el update 720, anterior al checkpoint usado para SFT; hay que conservar la revisión exacta al reportar experimentos y comparaciones.
- Contexto: no se documenta la longitud máxima de contexto más allá de la ventana deslizante de 512 tokens; no asumir ventanas largas sin verificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-Base
- Versión asistente: https://huggingface.co/compactintelligence-ai/Terminus-1
- Descargas GGUF del asistente: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Código e instalación: https://github.com/varun29-git/terminus-1
- Demo en vivo del asistente: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-1.7B
