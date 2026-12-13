# alexpospekhov/Cosmos-Embed1-448p-Apple-Silicon-CoreAI

## Resumen

Cosmos-Embed1-448p-Apple-Silicon-CoreAI es una conversión optimizada para Apple Silicon del modelo de embeddings multimodales nvidia/Cosmos-Embed1-448p-anomaly-detection, publicada por el desarrollador independiente alexpospekhov. El modelo original de NVIDIA es un codificador de visión de 1,20B parámetros basado en EvaViTG con un módulo QFormer y una torre de texto, diseñado para recuperación visual de anomalías en entornos industriales. Esta versión portada divide el modelo en dos grafos estáticos de Core AI: la torre de texto se ejecuta íntegramente en la Neural Engine (ANE) de Apple y la torre de visión en la GPU Metal.

La relevancia de esta conversión reside en que demuestra la viabilidad de ejecutar un encoder multimodal de más de mil millones de parámetros en hardware de consumo Apple, con la torre de texto a 3,01 ms de latencia mediana y la torre de visión 448p a 376 ms en un M3 Max. El modelo no genera texto: produce embeddings de 768 dimensiones para texto e imágenes, lo que lo hace adecuado para tareas de búsqueda, detección de anomalías y clasificación por similitud.

El repositorio incluye únicamente paquetes compilados `.h15c.aimodelc`, tokenizer JSON y `vocab.txt`, sin ficheros pickle. La licencia subyacente es la NVIDIA Open Model License, que impone condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EvaViTG (vision transformer) + QFormer + torre de texto; dos grafos Core AI estáticos |
| Parametros totales | 1,20B (1,0B en la rama de visión) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (inputs_embeds [1, 64, 768]) |
| Tipos de cuantizacion | FP16 (ANE y GPU); sin cuantización de menor precisión documentada |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | `.h15c.aimodelc` (Core AI compilado), tokenizer JSON, `vocab.txt`; sin safetensors ni GGUF |
| Dimensión de embedding | 768 |
| Resolución de entrada | 448x448 estática |
| Tamaño del repositorio | 2,4 GB |
| Librería | coreai |

## Arquitectura y entrenamiento

El modelo original de NVIDIA combina un codificador de visión EvaViTG de 1,0B parámetros con un módulo QFormer que proyecta las características visuales a un espacio compartido de 768 dimensiones, junto con una torre de texto que produce embeddings alineados. La conversión de alexpospekhov separa ambas ramas en grafos estáticos independientes: el grafo de texto (171,8 MB, FP16) acepta `inputs_embeds` de forma [1, 64, 768] y `attention_mask` [1, 64], mientras que el grafo de visión (2.186,1 MB, FP16) acepta `frame_rgb` [1, 3, 448, 448]. Ambos emiten proyecciones de 768 dimensiones.

Durante el portado se corrigió un fallo silencioso de NaN provocado por la meta-inicialización de transformers 5.27.0 sobre buffers `persistent=False`, que ponía a cero `normalization_mean` y `normalization_std`; restaurar las constantes de normalización ImageNet recuperó una paridad coseno de 0,999975 frente a un oráculo FP64. También se sustituyeron llamadas a einops y se eliminaron importaciones obsoletas de pruning de transformers antes de la exportación con coreai-torch 0.4.4. No se documentan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Extracción de características multimodales: genera embeddings de 768 dimensiones para texto e imágenes en un espacio compartido.
- Recuperación visual de anomalías: diseñado específicamente para búsqueda y detección de anomalías en contextos industriales.
- Similitud texto-imagen: permite consultas en lenguaje natural sobre imágenes mediante comparación de embeddings.
- Ejecución híbrida en Apple Silicon: torre de texto en Neural Engine (0% de uso de GPU) y torre de visión en Metal GPU.
- Inferencia on-device: no requiere conexión a servicios en la nube.
- No genera texto: es un modelo de embeddings, no un modelo generativo.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Detección de anomalías en líneas de producción: el modelo compara embeddings de imágenes de productos con un banco de referencia para identificar defectos visuales, aprovechando su entrenamiento específico en anomalías industriales.
- Búsqueda visual por texto en catálogos: un operario describe un componente en lenguaje natural y el sistema recupera las imágenes más similares mediante similitud coseno en el espacio de 768 dimensiones.
- Control de calidad on-device en Mac: al ejecutarse íntegramente en Apple Silicon, permite inspección visual en estaciones de trabajo sin enviar imágenes a la nube, reduciendo latencia y cumpliendo requisitos de privacidad.
- Indexación y clasificación de imágenes industriales: generación de embeddings por lotes para organizar grandes archivos de imágenes de mantenimiento o inspección.
- Sistemas de alerta temprana en fabricación: integración de la torre de visión (376 ms por imagen en M3 Max) en pipelines que comparan cada frame 448p contra patrones normales.
- Prototipado de investigación en recuperación multimodal: uso de los embeddings compartidos para experimentar con técnicas de retrieval sin necesidad de GPUs dedicadas.
- Aplicaciones de realidad aumentada industrial: consultas de texto rápidas (3,01 ms en ANE) para etiquetar objetos vistos por la cámara en tiempo real.

## Benchmarks y rendimiento

Resultados medidos en Apple M3 Max (48 GB de memoria unificada, macOS 27.3 RC) con coreai-build 3610.5.4 y verificados contra un oráculo FP64 IEEE-754:

| Rama | Destino | Tamano (MB) | Mediana (ms) | Coseno FP64 |
|---|---|---:|---:|---:|
| Encoder de texto | ANE FP16 | 171,8 | 3,01 | 0,999994 |
| Vision 448p + QFormer | GPU FP16 | 2.186,1 | 376,00 | 0,999975 |

Latencia p10 en el mejor caso: 2,62 ms para texto en ANE (1 región ANE fusionada, 49,04 dB SNR) y 345,51 ms para visión 448p en GPU (43,01 dB SNR, 46 MB de IOAccelerator, 0 B de swap). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 2,4 GB para los dos grafos FP16 (171,8 MB texto + 2.186,1 MB visión), más overhead del runtime.
- GPU recomendadas: Apple Silicon con Neural Engine de 16 núcleos y GPU Metal; medido en M3 Max con 48 GB de memoria unificada.
- Cabe en hardware de consumo Apple: sí, en chips de la familia M3 y posteriores con macOS 27.3 o superior y coreai-core 1.0.0.
- No está diseñado para GPUs NVIDIA ni CUDA; el formato `.h15c.aimodelc` es específico de Core AI.
- Opciones de despliegue: runtime coreai con `AIModel.load` y `SpecializationOptions`; variable de entorno `USE_OS_COREAI=1`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: 3,01 ms (texto, ANE) y 376 ms (visión 448p, GPU) en M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Hardware |
|---|---|---|---|---|---|
| Cosmos-Embed1-448p-Apple-Silicon-CoreAI | 1,20B | 64 tokens texto; imagen 448x448 | Texto + imagen (embeddings) | NVIDIA Open Model License | Apple Silicon (ANE + Metal) |
| nvidia/Cosmos-Embed1-448p-anomaly-detection | 1,20B | no disponible | Texto + imagen (embeddings) | NVIDIA Open Model License | GPU NVIDIA (CUDA) |
| CLIP ViT-L/14 | ~0,43B | 77 tokens | Texto + imagen (embeddings) | MIT | GPU/CPU genérica |
| SigLIP So400m | ~0,88B | 64 tokens | Texto + imagen (embeddings) | Apache 2.0 | GPU/CPU genérica |

La comparativa con CLIP y SigLIP es orientativa por categoría (encoders multimodales de recuperación); no se dispone de resultados de benchmarks comparativos directos en la información proporcionada.

## Limitaciones y advertencias

- La resolución de entrada es estática en 448x448; no admite imágenes de otras dimensiones sin preprocesado.
- La torre de texto espera `inputs_embeds` FP16 de forma [1, 64, 768] calculados en el host; para codificar cadenas de texto sin procesar es necesario aportar la tabla de embeddings del modelo base de NVIDIA.
- La compilación de la torre de visión de 1,0B para la Neural Engine falló por límites del compilador ANE; la rama de visión depende de la GPU Metal.
- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Es un modelo de embeddings, no generativo: no produce texto ni respuestas, por lo que no es apto para tareas de generación.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud de embeddings puede producir recuperaciones irrelevantes en dominios alejados del entrenamiento (anomalías industriales).
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar sus términos antes de desplegar en producción.
- El formato `.h15c.aimodelc` es propietario de Core AI y limita la portabilidad a otros ecosistemas.
- Dependencia de versiones concretas: macOS 27.3+, coreai-core 1.0.0 y coreai-torch 0.4.4; versiones distintas pueden romper la carga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexpospekhov/Cosmos-Embed1-448p-Apple-Silicon-CoreAI
- Modelo base: https://huggingface.co/nvidia/Cosmos-Embed1-448p-anomaly-detection
- Repositorio GitHub con código y scripts: https://github.com/alexpospekhov/cosmos-egm-apple-silicon
- Colección de Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-cosmos-and-egm-on-apple-silicon-6b1e414471bfb89b06eb88f0
- Paper (arXiv:2301.12597): https://huggingface.co/papers/2301.12597
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
