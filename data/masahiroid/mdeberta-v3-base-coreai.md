# masahiroid/mdeberta-v3-base-coreai

## Resumen

mdeberta-v3-base-coreai es una conversion del modelo encoder multilingue microsoft/mdeberta-v3-base al formato `.aimodel` de Apple Core AI, empaquetada por el usuario masahiroid. No se trata de un modelo nuevo ni afinado: es un checkpoint de inferencia que reproduce el encoder original en precision F32 y devuelve estados ocultos a nivel de token, sin ninguna cabeza de tarea anadida. Su utilidad es permitir ejecutar el encoder DeBERTa-v3 en el stack de Apple Core AI sobre macOS, con aceleracion por GPU, sin depender de PyTorch en tiempo de inferencia.

El modelo hereda la arquitectura DeBERTa-v3 (transformer encoder con atencion disentangled y embeddings de posicion relativos), en su variante base multilingue. Al no incorporar cabeza de clasificacion ni generacion, no sirve por si solo para tareas de NLP: requiere fine-tuning posterior o el uso de los estados ocultos como features para un clasificador o sistema de retrieval externo.

Es relevante ahora por dos motivos: la conversion a Core AI esta validada numericamente contra la implementacion PyTorch original con diferencias minimas (error absoluto maximo de 0,000667 y similitud coseno minima de 0,99999988 en 6 casos deterministas), y el autor publica el mismo modelo en cuatro formatos alternativos (MLX, Core ML, Core AI y GGUF), lo que facilita integrarlo en distintos pipelines de Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (atencion disentangled, posiciones relativas) |
| Parametros totales | no disponible (el modelo base mdeberta-v3-base ronda los 278 M, dato no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens en el export Core AI (forma de entrada fija `[1, 128]`); el modelo original soporta mas, pero el export Core AI no |
| Tipos de cuantizacion | F32 (el autor indica explicitamente que no es una cuantizacion de 4 bits); existen variantes MLX, Core ML y GGUF publicadas por separado |
| Idiomas soportados | multilingue (heredado de mdeberta-v3-base; lista concreta no disponible) |
| Licencia | MIT (pesos y anadidos del conversor) |
| Formato de pesos | `.aimodel` (Apple Core AI); no es `.mlpackage` de Core ML |

## Arquitectura y entrenamiento

La arquitectura subyacente es DeBERTa-v3 en su variante base multilingue, un encoder transformer con atencion disentangled (separa el contenido de las posiciones relativas en el calculo de atencion) y embeddings de posicion relativos. Este checkpoint concreto es una conversion del revision `a0484667b22365f84929a935b5e50a51f71f159d` del modelo original de Microsoft, sin fine-tuning ni reemplazo de pesos. El autor no aporta informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF/DPO, ya que no entrena nada: solo convierte.

La innovacion tecnica de esta publicacion es el pipeline de conversion a Core AI, con scripts incluidos y ficheros de procedencia (`provenance.json`) y validacion (`validation.json`). El export usa forma de entrada fija de batch 1 y longitud 128, lo que implica que la tokenizacion debe hacer padding/truncation a 128. Las pruebas de validacion cubren emociones en ingles, texto neutro de retrieval, japones, entrada vacia y truncation. El entorno probado es PyTorch 2.14.1, Transformers 4.57.3, coreai-torch 0.4.3 y coreai-core 1.0.0b3 sobre macOS 27.2; el autor advierte que la compatibilidad fuera de ese entorno no esta garantizada.

## Capacidades

- Generacion de estados ocultos a nivel de token (no genera texto; es un encoder).
- Representaciones contextuales multilingues, utiles como features para clasificacion, NER, retrieval o reranking.
- No incluye cabeza de tarea: no hace clasificacion, generacion ni QA por si solo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, vision ni audio.
- Ejecucion en GPU via Apple Core AI en macOS (ComputeUnitKind.gpu()).

## Casos de uso

- Clasificacion de texto en produccion sobre macOS: usar los estados ocultos como entrada a un clasificador ligero (p. ej. regresion logistica o una cabeza entrenada aparte) para moderacion, sentiment o routing de tickets, aprovechando la ejecucion nativa en Core AI.
- Retrieval y reranking: generar embeddings de frases o tokens para un sistema de busqueda semantica; el modelo es multilingue y adecuado para corpus en varios idiomas, aunque limitado a 128 tokens por pasada.
- Extraccion de features para pipelines de NLP: sustituir un encoder PyTorch por el `.aimodel` en un servicio macOS para reducir dependencias en runtime.
- Prototipado en Apple Silicon: validar rapidamente un pipeline de NLP en GPU de Mac antes de escalar a un servidor, gracias a los scripts de conversion y validacion incluidos.
- NER y etiquetado de secuencias: los estados ocultos token a token sirven de base para una cabeza de token classification afinada por separado.
- Investigacion de paridad de conversiones: usar `validation.json` y los scripts como referencia para convertir otros encoders DeBERTa a Core AI y verificar la equivalencia numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La unica validacion reportada es de paridad numerica de la conversion, no de calidad:

| Metrica | Valor |
|---|---|
| Casos deterministas comparados | 6 |
| Diferencia absoluta maxima vs PyTorch | 0,00066739321 |
| Similitud coseno minima | 0,99999988 |

El autor indica explicitamente que estas son comprobaciones de paridad de conversion, no benchmarks de calidad de tarea ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es pequeno (repo de 1,1 GB en F32) y deberia caber holgadamente en GPUs de consumo, pero no se aportan cifras.
- GPU recomendadas: no disponible; el autor solo confirma ejecucion en GPU de macOS 27.2 via Core AI.
- Compatibilidad con GPU de consumo: probable en Apple Silicon (Mac con GPU integrada), sin datos de latencia ni throughput.
- Opciones de despliegue: Apple Core AI (`coreai-core==1.0.0b3`, `coreai-torch 0.4.3`); variantes alternativas en MLX, Core ML y GGUF publicadas por el mismo autor.
- Latencia y throughput: no disponibles; el autor no publica benchmark de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mdeberta-v3-base-coreai (este) | no disponible | 128 tokens (export) | `.aimodel` (Core AI) | MIT | Hugging Face, 71 descargas |
| microsoft/mdeberta-v3-base | no disponible | contexto original completo | safetensors/PyTorch | MIT | Hugging Face (modelo original) |
| mdeberta-v3-base-mlx | no disponible | contexto original | MLX | MIT | Hugging Face (mismo autor) |
| mdeberta-v3-base-gguf | no disponible | contexto original | GGUF | MIT | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de generacion: sin cabeza de tarea no produce predicciones utiles por si solo.
- Contexto limitado a 128 tokens en el export Core AI; entradas mas largas deben truncarse.
- Forma de entrada fija `[1, 128]`: no admite batch dinamico ni longitudes variables sin recompilar.
- El autor no certifica seguridad ni calidad de tarea; solo paridad de conversion.
- Compatibilidad de versiones limitada al entorno probado (PyTorch 2.14.1, Transformers 4.57.3, coreai-core 1.0.0b3, macOS 27.2); fuera de el no esta garantizada.
- No es una cuantizacion de 4 bits; es F32, por lo que el tamano es mayor que las variantes cuantizadas.
- Licencia MIT, pero el autor aclara que no se implica licencia comercial nueva ni certificacion de seguridad.
- Riesgo de sesgos y alucinacion no evaluado en la informacion disponible (al ser encoder, el riesgo de alucinacion aplica solo al pipeline downstream).

## Enlaces

- Hugging Face: https://huggingface.co/masahiroid/mdeberta-v3-base-coreai
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
- Variante MLX: https://huggingface.co/masahiroid/mdeberta-v3-base-mlx
- Variante Core ML: https://huggingface.co/masahiroid/mdeberta-v3-base-coreml
- Variante GGUF: https://huggingface.co/masahiroid/mdeberta-v3-base-gguf
- Revision del modelo original convertido: https://huggingface.co/microsoft/mdeberta-v3-base/tree/a0484667b22365f84929a935b5e50a51f71f159d
