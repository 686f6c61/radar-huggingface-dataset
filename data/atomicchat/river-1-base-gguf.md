# AtomicChat/River-1-Base-GGUF

## Resumen
AtomicChat/River-1-Base-GGUF es un repositorio de vista previa (preview) publicado por AtomicChat para preparar una conversión a GGUF de baja precisión del modelo base River-1-Base, desarrollado por River AI Inc. En la fecha de publicación no contiene pesos GGUF: es un espacio de trabajo donde se documentan estimaciones de memoria, almacenamiento y el plan de portabilidad a llama.cpp.

River-1-Base es un modelo de lenguaje de arquitectura MoE (mixture of experts) con 62 capas y 1.536 expertos enrutados por capa, de los cuales se seleccionan 16 por token. Incorpora tablas Engram de gran tamaño (469 GB en BF16) que el modelo consulta en cada token, lo que convierte el despliegue en un problema de gestión de memoria y almacenamiento más que de cómputo puro.

Su relevancia actual es fundamentalmente técnica: sirve como referencia para quienes evalúan la viabilidad de ejecutar modelos MoE de escala muy grande con expertos cuantizados a bits muy bajos (IQ1_S, IQ2_XXS) y tablas Engram almacenadas en NVMe en máquinas de 512 GiB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tablas Engram; 62 capas, 1.536 expertos enrutados, 16 activos por token |
| Parametros totales | no disponible |
| Parametros activos | 16 de 1.536 expertos enrutados por token y capa (no se indica el numero de parametros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Planificadas: IQ1_S (expertos), IQ2_XXS (down projections), IQ4_NL (tablas Engram), Q8_0 (resto de pesos); GSQ rounding en output head (experimental) |
| Idiomas soportados | no disponible |
| Licencia | River Open Model License Agreement (licencia "other" en Hugging Face) |
| Formato de pesos | GGUF (planificado; no hay pesos GGUF disponibles todavia) |

## Arquitectura y entrenamiento
River-1-Base es un modelo MoE con 62 capas en las que cada token activa 16 de 1.536 expertos enrutados. Adicionalmente utiliza tablas Engram, un mecanismo de consulta de memoria externa que ocupa 469 GB en BF16 y del que cada token lee 24 filas por tabla. El runtime debe implementar el enrutamiento, la atención, el estado de convolución y las búsquedas Engram del modelo; AtomicChat indica que comparará la salida contra la implementación de referencia antes de recomendar hardware.

El modelo es de tipo base (pretrained): recibe texto o código sin procesar y lo continúa, sin plantilla de chat. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron fases de RLHF o DPO. AtomicChat documenta experimentos pendientes de cuantización (RCO para asignar bits entre matrices de expertos bajo un presupuesto de memoria fijo, GSQ rounding en el output head) y de carga bajo demanda de pesos de expertos mediante Project Maya sobre una máquina de 512 GiB.

## Capacidades
- Generación de texto y continuación de código en modo base (sin chat template).
- Enrutamiento MoE con selección de 16 expertos por token en 62 capas.
- Consulta de tablas Engram con lectura de 24 filas por tabla y token.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multimodales (visión, audio) ni multilingües.
- No hay modo "thinking" ni etiquetas think documentadas.

## Casos de uso
- Evaluación de cuantización extrema en MoE: usar el repositorio como referencia para comparar la selección de expertos y la salida de los pesos cuantizados (IQ1_S, IQ2_XXS) frente a los pesos originales antes de desplegar en producción.
- Investigación sobre carga bajo demanda de expertos: probar Project Maya y Atomic Engine para cargar pesos de expertos desde NVMe y medir el impacto en latencia y memoria en máquinas de 512 GiB.
- Planificación de infraestructura para modelos de escala muy grande: las estimaciones de tamaño en disco (982 GB con tablas BF16, 645 GB con IQ4_NL) sirven para dimensionar almacenamiento y RAM antes de adquirir hardware.
- Benchmarking de runtimes llama.cpp: validar el fork de llama.cpp de AtomicBot con el enrutamiento, atención, convolución y búsquedas Engram específicos de River-1.
- Experimentos de asignación de bits por matriz (RCO): investigar cómo distribuir un presupuesto de memoria fijo entre las matrices de expertos de 16 capas y medir la degradación de calidad.
- Pruebas de calidad de tablas Engram cuantizadas a IQ4_NL: comparar la fidelidad del modelo con tablas reducidas frente a las tablas BF16 de referencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. AtomicChat indica explícitamente que no tiene mediciones de memoria pico, velocidad ni calidad de generación.

## Requisitos de hardware
- VRAM/RAM estimada: el primer objetivo es una máquina de 512 GiB de RAM, con 64 GiB reservados para el resto de pesos, KV cache, buffers de runtime y sistema operativo. Los expertos enrutados en 16 capas con IQ1_S e IQ2_XXS ocuparían unos 448 GiB.
- Almacenamiento: 982 GB en disco con tablas Engram BF16; 645 GB con tablas IQ4_NL experimentales. Ambas cifras asumen Q8_0 de media para el resto de pesos y excluyen la sobrecarga de ficheros.
- GPU recomendadas: no disponible (el modelo no es ejecutable todavía y no se han comparado salidas contra la implementación de referencia).
- Cabe en GPU de consumo: no disponible; por las estimaciones de memoria (512 GiB de sistema), no es viable en GPUs de consumo actuales.
- Opciones de despliegue: fork de llama.cpp de AtomicBot (en portabilidad), Atomic Engine con Project Maya para carga bajo demanda de expertos, y tablas Engram en NVMe.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/River-1-Base-GGUF | MoE, 62 capas, 1.536 expertos (16 activos), Engram | no disponible | no disponible | River Open Model License | Preview, sin pesos GGUF |
| riverai-org/River-1-Base | MoE, 62 capas, 1.536 expertos (16 activos), Engram | no disponible | no disponible | River Open Model License | Implementación de referencia disponible |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no contiene pesos GGUF: es una vista previa sin modelo descargable.
- River-1-Base es un modelo base sin plantilla de chat; no está pensado para uso conversacional directo.
- No hay mediciones de calidad, memoria pico ni velocidad de generación.
- El modelo no es ejecutable en Atomic Chat todavía.
- La ejecución requiere un runtime que implemente enrutamiento, atención, estado de convolución y búsquedas Engram; llama.cpp estándar no es suficiente sin el fork de AtomicBot.
- Las estimaciones de tamaño en disco asumen Q8_0 de media para los pesos restantes y excluyen la sobrecarga de ficheros.
- La licencia River Open Model License Agreement impone condiciones específicas (se enlaza en la model card); conviene revisar los términos antes de cualquier uso comercial.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.

## Enlaces
- Hugging Face: https://huggingface.co/AtomicChat/River-1-Base-GGUF
- Modelo base: https://huggingface.co/riverai-org/River-1-Base
- Implementación de referencia: https://huggingface.co/riverai-org/River-1-Base/tree/89ec1a28776df17cd27a4289a83b4ff00e93e298
- Licencia: https://huggingface.co/riverai-org/River-1-Base/blob/89ec1a28776df17cd27a4289a83b4ff00e93e298/LICENSE
- Fork de llama.cpp de AtomicBot: https://github.com/AtomicBot-ai/llama.cpp
- Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine
- Project Maya: https://github.com/mw00/project-maya
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
