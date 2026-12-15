# compactintelligence-ai/Terminus-1-MLX-4bit

## Resumen

Terminus 1 MLX 4-bit es una cuantización de 4 bits en formato MLX del modelo Terminus 1, un modelo multilingüe de 1.7B parámetros desarrollado por Compact Intelligence. Está optimizado específicamente para Apple Silicon (chips M1/M2/M3/M4) y se distribuye a través de la librería `mlx-lm`, lo que permite ejecutarlo de forma nativa en Macs con memoria unificada.

El modelo base Terminus 1 emplea una arquitectura transformer con atención híbrida que alterna ventanas deslizantes de 512 tokens con atención completa, organizada en 28 capas (7 bloques de 3 capas de ventana deslizante y 1 de atención completa). Su contexto alcanza los 32.768 tokens y su vocabulario de 65.536 entradas está orientado a un uso multilingüe que cubre inglés y ocho idiomas índicos (hindi, bengalí, tamil, telugu, kannada, malayalam, maratí y guyaratí).

La relevancia de esta build concreta radica en su eficiencia: los pesos ocupan 917 MB y el pico de memoria medido en un M2 de 8 GB es de 1.06 GB, lo que la convierte en una opción viable para Macs de gama básica. Es importante señalar que se trata de una versión cuantizada, no bit-idéntica al modelo BF16 de referencia, por lo que los resultados de benchmarks pueden diferir ligeramente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (ventana deslizante + atención completa) |
| Parametros totales | 1.7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4-bit MLX (affine, group size 64, 4.50 bits por peso) |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu |
| Licencia | Compact Open Model License 1.0 |
| Formato de pesos | MLX safetensors (repo de 1.0 GB; pesos de 917 MB) |

Especificaciones adicionales de arquitectura:

| Parametro | Valor |
|---|---|
| Capas | 28 (7 × [3 sliding-window, 1 full attention]) |
| Hidden size | 2048 |
| Cabezas de atención | 8 query heads, 2 KV heads |
| Dimensión de cabeza | 256 |
| Ventana deslizante | 512 tokens |
| Vocabulario | 65.536 |
| Gate de salida | sigmoid output gate |
| Memoria pico (M2 8 GB) | 1.06 GB |

## Arquitectura y entrenamiento

Terminus 1 es un transformer de 1.7B parámetros con 28 capas y un tamaño oculto de 2048. Su innovación arquitectónica principal es un patrón de atención híbrido que repite siete veces la secuencia de tres capas con atención de ventana deslizante de 512 tokens seguidas de una capa de atención completa. Este diseño reduce el coste computacional y de memoria en secuencias largas sin perder la capacidad de atender globalmente en capas clave. La atención emplea 8 query heads y 2 KV heads (GQA) con dimensión de cabeza 256 y un gate de salida sigmoide.

El modelo está entrenado para cubrir inglés y ocho idiomas índicos, con un vocabulario de 65.536 tokens que presumiblemente equilibra la representación de estos idiomas. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La ficha disponible tampoco documenta innovaciones de entrenamiento específicas más allá de la arquitectura descrita. La build MLX 4-bit se generó mediante cuantización affine con group size 64, resultando en 4.50 bits por peso.

## Capacidades

- Generación de texto en inglés y ocho idiomas índicos (hindi, bengalí, tamil, telugu, kannada, malayalam, maratí y guyaratí).
- Razonamiento y conversación multi-turno dentro de una ventana de contexto de 32.768 tokens.
- Capacidad de identidad propia: el modelo se identifica como "Terminus 1, an AI assistant developed by Compact Intelligence".
- Ejecución nativa en Apple Silicon mediante la librería `mlx-lm`, tanto por CLI como por API de Python.
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- No se documenta explícitamente capacidad de generación de código o matemáticas avanzadas.

## Casos de uso

- Asistente conversacional local en Macs de 8 GB: con 917 MB de pesos y 1.06 GB de pico de memoria, el modelo cabe holgadamente en un M2 de 8 GB y permite mantener un asistente personal offline con contexto de hasta 32.768 tokens.
- Procesamiento de documentos largos en idiomas índicos: la ventana de 32.768 tokens y el soporte de ocho idiomas índicos lo hacen adecuado para resumir o extraer información de textos en hindi, tamil o bengalí sin fragmentar en exceso.
- Traducción y asistencia multilingüe entre inglés e idiomas índicos: el vocabulario de 65.536 tokens y el entrenamiento multilingüe permiten tareas de traducción y reescritura en entornos con recursos limitados.
- Prototipado rápido de aplicaciones de IA en desarrollo: la integración con `mlx-lm` (CLI y Python) permite iterar sobre prompts y pipelines en minutos sin necesidad de GPU dedicada.
- Atención al cliente en contextos multilingües: el modelo puede gestionar conversaciones multi-turno con contexto largo, útil para soporte en inglés e idiomas índicos en mercados como India.
- Educación y tutores locales: al ejecutarse offline en hardware de consumo, es adecuado para aplicaciones educativas en regiones con conectividad limitada o requisitos de privacidad.
- Evaluación y experimentación con cuantización: la disponibilidad de builds 4-bit, 8-bit y BF16 permite comparar el impacto de la cuantización en calidad y memoria dentro de un mismo flujo de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia medidas en un M2 de 8 GB:

| Metrica | Valor |
|---|---|
| Pesos | 917 MB |
| Memoria pico | 1.06 GB |
| Bits por peso | 4.50 |
| Group size | 64 |
| Modo de cuantización | affine |

La model card advierte explícitamente de que, al ser una build cuantizada, los resultados de benchmarks diferirán ligeramente respecto a los pesos BF16 de referencia.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 1.06 GB de pico en un M2 de 8 GB para la build 4-bit; 1.92 GB para la build 8-bit; 3.5 GB para BF16.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4) con al menos 8 GB de memoria unificada para la build 4-bit. No está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con 8 GB o más de memoria unificada.
- Opciones de despliegue: `mlx-lm` (CLI y Python). El modelo base dispone además de builds GGUF (Ollama, LM Studio) y ONNX para otros entornos.
- Latencia y throughput: no se han publicado datos concretos de latencia o tokens por segundo en la información disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría. A continuación se presenta una comparativa estructural con builds del mismo modelo base, que sí están documentadas:

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| Terminus-1-MLX-4bit | 1.7B | 32.768 | MLX 4-bit | 917 MB | Compact Open Model License 1.0 |
| Terminus-1-MLX-8bit | 1.7B | 32.768 | MLX 8-bit | 1.7 GB | Compact Open Model License 1.0 |
| Terminus-1-MLX (BF16) | 1.7B | 32.768 | MLX BF16 | 3.4 GB | Compact Open Model License 1.0 |
| Terminus-1-GGUF | 1.7B | 32.768 | GGUF | no disponible | Compact Open Model License 1.0 |
| Terminus-1-ONNX | 1.7B | 32.768 | ONNX | no disponible | Compact Open Model License 1.0 |

## Limitaciones y advertencias

- Es una build cuantizada a 4 bits: no es bit-idéntica al modelo BF16 de referencia y los resultados de benchmarks pueden diferir ligeramente. Para reproducir resultados exactos debe usarse el repositorio BF16.
- El modelo está restringido al ecosistema MLX y, por tanto, a Apple Silicon; no puede ejecutarse directamente en GPUs NVIDIA o AMD sin conversión a otro formato.
- La licencia es "Compact Open Model License 1.0", una licencia personalizada distinta de licencias estándar como Apache 2.0 o MIT. Es necesario revisar sus términos en el enlace del repositorio antes de uso comercial.
- No se documentan datos sobre sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Aunque soporta ocho idiomas índicos además del inglés, no se dispone de evaluaciones por idioma que permitan conocer la calidad relativa en cada uno.
- El modelo tiene 1.7B parámetros, por lo que su capacidad de razonamiento complejo y conocimiento factual será limitada en comparación con modelos de mayor tamaño.
- No se documenta soporte de tool calling, agentes, visión ni otras capacidades avanzadas, lo que restringe su uso en pipelines que requieran estas funciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que existe poca evidencia comunitaria sobre su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Modelo base Terminus 1: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build MLX 8-bit: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-8bit
- Build MLX BF16: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Build ONNX: https://huggingface.co/compactintelligence-ai/Terminus-1-ONNX
- Repositorio GitHub: https://github.com/varun29-git/terminus-1
- Licencia: https://github.com/varun29-git/terminus-1/blob/main/LICENSE
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/varundaiyame/terminus-1
- LM Studio: https://lmstudio.ai/hobermallow/terminus-1
