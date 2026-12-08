# AdaptiveChunking/tok26s1_flex_prem_s0

## Resumen

tok26s1_flex_prem_s0 es un checkpoint de investigación publicado por el usuario AdaptiveChunking, centrado en el estudio de la tokenización dinámica y el chunking adaptativo de bytes. No se trata de un modelo de lenguaje conversacional al uso, sino de una ejecución de entrenamiento de una arquitectura H-Net (red neuronal jerárquica) que opera a nivel de byte, construida sobre el framework beetle-hnet. El objetivo declarado es explorar objetivos de entrenamiento flexibles aplicados a la segmentación dinámica de secuencias.

El modelo cuenta con 22.516.992 parámetros totales, un tamaño modesto que lo sitúa en la categoría de modelos pequeños de investigación. Se entrenó durante 4985 pasos con un batch de 32 secuencias de 1024 bytes cada una, sobre un corpus multilingüe que incluye inglés, turco, ruso, hindi, tailandés y chino. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con estructura de ramas por paso de entrenamiento.

Su relevancia es fundamentalmente metodológica: sirve como artefacto reproducible para estudiar cómo afectan las estrategias de chunking dinámico y los objetivos flexibles al comportamiento de un modelo byte-level, incluyendo sondas de frontera sobre el benchmark FLORES+. No está pensado para despliegue en producción ni para tareas generativas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (beetle-hnet), byte-level con chunking dinamico |
| Parametros totales | 22.516.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 bytes por secuencia de entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, tr, ru, hi, th, zh (segun configuracion de entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con pesos atados almacenados una sola vez), checkpoint.pt para estado del entrenador |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura H-Net implementada en el framework beetle-hnet, con tokenización a nivel de byte y un mecanismo de chunking dinámico. El objetivo de entrenamiento es de tipo "flex" (objetivo flexible), con un esquema de decodificación de chunking basado en EMA (media móvil exponencial) y una semilla fija (seed 0). No se especifica en la información disponible el número exacto de capas, dimensiones ocultas ni mecanismo de atención concreto.

El entrenamiento consistió en 4985 pasos con un batch efectivo de 32 secuencias de 1024 bytes, lo que equivale aproximadamente a 163 millones de bytes procesados. El corpus combina seis idiomas (inglés, turco, ruso, hindi, tailandés y chino), lo que introduce diversidad tipológica y de sistemas de escritura. No se menciona el uso de RLHF, DPO ni datos de preferencias. Los checkpoints se organizan en ramas `step-N` siguiendo un esquema logarítmico consciente de fases (0, 1, 2, 4, 6, 8, 16, ... hasta 2^k), lo que facilita el análisis de la evolución del entrenamiento.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre secuencias de hasta 1024 bytes.
- Segmentación dinámica de secuencias mediante chunking adaptativo con decodificación EMA.
- Procesamiento multilingüe limitado a los seis idiomas del corpus de entrenamiento (en, tr, ru, hi, th, zh).
- Soporte de reanudación de entrenamiento mediante el estado completo del entrenador en `training_state/checkpoint.pt`.
- Sondas de frontera sobre FLORES+ (disponibles en `probe/` una vez finalizada la ejecución).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en tokenización: permite analizar cómo el chunking dinámico a nivel de byte afecta a la representación interna en comparación con tokenizadores BPE o SentencePiece, gracias a los checkpoints intermedios por paso.
- Estudio de objetivos de entrenamiento flexibles: sirve para comparar el objetivo "flex" frente a alternativas en experimentos controlados, con la semilla y la configuración fijadas para reproducibilidad.
- Análisis de fronteras multilingües: las sondas FLORES+ permiten evaluar cómo un modelo byte-level segmenta texto en seis idiomas con sistemas de escritura distintos.
- Reproducción de experimentos: el estado resumible del entrenador facilita reanudar la ejecución desde cualquier rama `step-N` y validar resultados.
- Enseñanza y divulgación: como ejemplo didáctico de arquitectura H-Net y de gestión de checkpoints por fases logarítmicas.
- Base para experimentos de compresión o destilación sobre modelos byte-level pequeños: sus 22,5 millones de parámetros lo hacen manejable en entornos de laboratorio con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (22,5 M de parámetros en fp32 ocupan aproximadamente 90 MB); el repositorio completo pesa 6,7 GB debido a los múltiples checkpoints y estados del entrenador.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer de gama baja e incluso en entornos integrados.
- Opciones de despliegue: al ser un modelo de investigación con arquitectura no estándar, no se garantiza compatibilidad con vLLM, llama.cpp, Ollama o TGI; el uso previsto es mediante PyTorch y el framework beetle-hnet.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tok26s1_flex_prem_s0 | 22,5 M | 1024 bytes | H-Net byte-level con chunking dinamico | Apache 2.0 | Hugging Face |
| Modelos byte-level tipo ByT5-small | ~300 M | variable | Transformer byte-level | Apache 2.0 | Hugging Face |
| Tokenizadores BPE/Unigram (p. ej. SentencePiece) | N/A (no neuronal) | N/A | Segmentacion subword | Apache 2.0 | Amplia |

La comparación directa con modelos generativos convencionales no es significativa, ya que este checkpoint está orientado a investigación sobre tokenización y no a tareas de generación de texto de propósito general.

## Limitaciones y advertencias

- Modelo de investigación sin pipeline declarado ni idiomas oficialmente soportados en la tarjeta; no apto para producción.
- Contexto muy limitado (1024 bytes), insuficiente para la mayoría de aplicaciones reales.
- Entrenamiento corto (4985 pasos) y corpus reducido, lo que implica un conocimiento del mundo muy limitado y alta probabilidad de salidas incoherentes.
- No se documentan evaluaciones de sesgo, alucinación ni robustez.
- La arquitectura H-Net y el formato de checkpoints por ramas requieren el framework beetle-hnet; no hay garantía de compatibilidad con herramientas estándar de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, las características técnicas del modelo lo hacen inadecuado para ello.
- El repositorio incluye estados completos del entrenador (`checkpoint.pt`), lo que incrementa el tamaño de descarga y requiere `weights_only=False` al cargar, con el consiguiente riesgo de seguridad si el origen no es de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdaptiveChunking/tok26s1_flex_prem_s0
- Repositorio beetle-hnet: https://github.com/suchirsalhan/beetle-hnet
