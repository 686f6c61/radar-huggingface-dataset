# maxffarrell/clef-2-student-4b-coreai

## Resumen

Clef 2 student · Qwen3.5-4B · Core AI Q6 es un modelo experimental de decisión por elección múltiple desarrollado por el usuario maxffarrell. No se trata de un modelo generativo al uso: parte del backbone congelado Qwen3.5-4B y le añade una cabeza lineal entrenada que proyecta el estado oculto final a probabilidades sobre un conjunto de opciones, sin generar texto. El modelo se distribuye en dos formatos, un paquete PyTorch y un paquete Core AI con cuantización asimétrica de 6 bits orientado a Apple Silicon.

El modelo se entrena mediante destilación de conocimiento desde un profesor local denominado Clef 2 LUT4, conversión cuantizada de Cloudflare Clef 2. La relevancia es acotada: se presenta como una prueba de ingeniería para evaluar si una cabeza de decisión ligera sobre un backbone de 4B puede aproximar el comportamiento de un profesor mayor en tareas de elección múltiple estructurada, con un conjunto de validación sintético y muy reducido.

El paquete Core AI ocupa 3,72 GB y está pensado para ejecutarse en hardware Apple Silicon mediante un runner en C++ que descomprime pesos capa a capa, complementado con Python y PyTorch para el preprocesado, embeddings, proyección de imagen y orquestación. No incluye runner en Swift ni soporte de vídeo o herramientas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B congelado) con cabeza lineal de clasificación de opciones; bloques de decoder y bloques de vision transformer |
| Parámetros totales | 4B en el backbone (aproximado, según Qwen3.5-4B) más cabeza lineal de 16 vías; total exacto no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens codificados por pregunta, incluyendo estado, imagen y plantilla; hasta 256 parches de visión |
| Tipos de cuantización | Cuantización asimétrica de 6 bits con cinco actualizaciones de mínimos cuadrados por grupo de 64 pesos, offset y escala en FP16 (6,5 bits nominales por valor); tensores pequeños en precisión de origen y cabeza en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete PyTorch y paquete Core AI (custom code, C++ con quant.dylib); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo combina un backbone Qwen3.5-4B congelado que procesa cada pregunta de forma independiente con una cabeza lineal aprendida de 16 vías que mapea el estado oculto final a probabilidades sobre las opciones. La cabeza se inicializa a partir de embeddings de tokens de letra e incorpora un sesgo y una temperatura. El entrenamiento ajusta únicamente esta proyección, el sesgo y la temperatura, combinando entropía cruzada sobre objetivos suaves (equivalentes a KL) a temperatura 2 con entropía cruzada sobre etiquetas gold. El profesor es la conversión cuantizada Clef 2 LUT4 de Cloudflare Clef 2, con enrutamiento de expertos MLX en los registros de validación.

El conjunto de entrenamiento consta de 24 registros generados localmente con 288 preguntas, que cubren búsquedas JSON, categorías de mensajes, comparaciones y formas de colores. Cuatro registros seleccionan el punto de parada y después la cabeza se reajusta sobre los 24 durante 150 pasos de optimizador. Los ocho registros de validación quedan excluidos del ajuste. El paquete Core AI aplica cuantización asimétrica de 6 bits con cinco actualizaciones de mínimos cuadrados por grupo de 64 pesos, mantiene los tensores pequeños en precisión de origen y la cabeza en float32, y omite el módulo MTP de solo generación. El runner C++ descomprime pesos capa a capa; Python y PyTorch gestionan preprocesado, embeddings, proyección y fusión de imagen, información posicional y orquestación.

## Capacidades

- Clasificación de decisiones de elección múltiple: responde preguntas con 2 a 16 opciones devolviendo probabilidades e identificadores de opción, sin generar texto libre.
- Preguntas de sí/no mediante el tipo `noul`.
- Preguntas de elección con diccionario de descripciones de opciones mediante el tipo `choice`.
- Preguntas de puntuación con lista ordenada de descripciones mediante el tipo `score`.
- Procesamiento de una imagen por pregunta (una lista con una imagen PIL), con hasta 256 parches de visión; las preguntas de imagen del benchmark solo probaron formas de colores simples.
- Soporte de hasta 16 preguntas por ejecución, con 2 a 16 opciones cada una y 192 tokens codificados por pregunta.
- Cada pregunta recibe su propio contexto de forward, a diferencia de la inferencia de esquema conjunta de Clef 2.
- No soporta vídeo ni herramientas (tools). El módulo MTP de solo generación está omitido.

## Casos de uso

- Clasificación de mensajes en pipelines de datos: el modelo puede asignar una categoría a un mensaje entre un conjunto cerrado de opciones usando el tipo `choice`, con la ventaja de que la cabeza lineal evita la generación de texto y reduce la latencia frente a un modelo generativo.
- Validación de respuestas estructuradas: dado un estado y un conjunto de opciones con descripciones autocontenidas, el modelo devuelve el identificador de la opción elegida, lo que permite integrarlo en flujos de verificación de salidas JSON.
- Preguntas de sí/no en sistemas de filtrado: con el tipo `noul` se pueden construir clasificadores binarios ligeros sobre el backbone congelado para descartar o aceptar registros en una etapa temprana de un pipeline.
- Puntuación ordenada de alternativas: con el tipo `score` y una lista ordenada de descripciones, el modelo produce puntuaciones por opción útiles para ranking o priorización de candidatos.
- Evaluación de imágenes simples en local: para tareas de reconocimiento de formas o colores en imágenes pequeñas (por ejemplo, 256×256), el modelo procesa una imagen por pregunta y devuelve la opción correspondiente, adecuado para prototipos en Apple Silicon.
- Pruebas de destilación y cuantización: el paquete Core AI sirve como banco de pruebas para medir el impacto de la cuantización de 6 bits y de distintos backends de ejecución sobre las decisiones de un modelo, comparando con la versión PyTorch.
- Experimentos de decisión con contexto corto: para preguntas que quepan en 192 tokens codificados, el modelo ofrece una alternativa de bajo coste computacional frente a la generación autoregresiva en tareas de clasificación cerrada.

## Benchmarks y rendimiento

Resultados sobre ocho registros sintéticos de validación con 96 preguntas (registros agrupados, por lo que no equivalen a 96 ejemplos independientes; benchmark de ingeniería estrecho):

| Modelo | Aciertos gold | Acuerdo con profesor | KL media respecto al profesor | Log loss gold | Segundos medianos por registro de 12 preguntas |
|---|---:|---:|---:|---:|---:|
| Profesor (Clef 2 LUT4) | 95/96 | 96/96 | 0,0000 | 0,0507 | 18,7 |
| Backbone (Qwen sin cabeza) | 86/96 | 87/96 | 0,1341 | 0,1724 | no disponible |
| Student (PyTorch) | 91/96 | 92/96 | 0,0803 | 0,1080 | 4,0 |
| Core AI (6 bits) | 93/96 | 92/96 | 0,0856 | 0,1028 | 35,8 |

En las 24 preguntas de comparación y aritmética, el backbone sin entrenar acertó 15, el student PyTorch 20 y el student Core AI 22. Ambos formatos acertaron las 24 preguntas de imagen, que solo probaban formas de colores simples. Los dos aciertos extra de Core AI no establecen una ventaja general de la cuantización. Los estudiantes original y Core AI coincidieron en 94/96 respuestas top, con un cambio absoluto máximo de probabilidad de 0,2364 por opción, incluyendo efectos combinados de cuantización y backends. La versión PyTorch fue más rápida en este benchmark; el paquete Core AI prioriza el tamaño de descarga. KL y log loss usan logaritmos naturales. Los tiempos incluyen preprocesado y pueden incluir sobrecarga de primera llamada; cada backend se cronometró por separado con su propia estrategia de batching, por lo que no es una estimación de throughput independiente del hardware.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el paquete Core AI ocupa 3,72 GB en disco con cuantización de 6 bits, y el paquete PyTorch se distribuye por separado.
- Hardware probado: Apple M4 Max con 64 GB de RAM, macOS 27.3, Python 3.12 y Xcode 27 command line tools.
- El paquete Core AI está orientado a Apple Silicon; requiere compilar `quant.cpp` con clang++ (`-std=c++17 -O3 -ffast-math -dynamiclib`) para generar `quant.dylib`.
- No se indica soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para CUDA en la información disponible.
- Opciones de despliegue: runner propio del paquete Core AI (`core.py` con `example.json`) y paquete PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 4,0 segundos medianos por registro de 12 preguntas en PyTorch y 35,8 segundos en Core AI sobre el hardware de prueba; no es una estimación de throughput independiente del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef 2 student 4B Core AI | 4B (backbone) + cabeza lineal | 192 tokens por pregunta | Clasificación de opciones por destilación | Apache 2.0 | Hugging Face (maxffarrell) |
| Clef 2 (Cloudflare) | no disponible | no disponible | Modelo de decisión con inferencia de esquema conjunta | no disponible | Hugging Face (Cloudflare/clef-2) |
| Clef 2 LUT4 (profesor) | no disponible | no disponible | Conversión cuantizada de Clef 2 con enrutamiento de expertos MLX | no disponible | Hugging Face (maxffarrell/clef-2-coreai-lut4) |
| Qwen3.5-4B | 4B | no disponible | Modelo generativo base | no disponible | Hugging Face (Qwen/Qwen3.5-4B) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los resultados del profesor y del backbone incluidos en la tabla de benchmarks.

## Limitaciones y advertencias

- El modelo no genera texto: solo devuelve probabilidades e identificadores de opción sobre un conjunto cerrado de opciones.
- El benchmark de validación es estrecho y sintético (96 preguntas en ocho registros agrupados); no permite inferir fiabilidad en dominio abierto, calibración ni preparación para producción.
- El entrenamiento cubrió 2 a 5 opciones; más opciones no están validadas.
- El modelo no hereda el comportamiento completo del profesor y puede cometer errores con alta confianza.
- Las preguntas de imagen del benchmark solo probaron formas de colores simples; no hay evidencia sobre imágenes complejas.
- No soporta vídeo ni herramientas (tools).
- El paquete Core AI es más lento que el PyTorch en el benchmark (35,8 s frente a 4,0 s por registro de 12 preguntas) y prioriza el tamaño de descarga.
- El runner Core AI acepta como máximo 16 preguntas, 2 a 16 opciones, 192 tokens por pregunta y 256 parches de visión; se recomienda usar imágenes pequeñas como 256×256.
- No se incluye runner en Swift.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte explícitamente de que no se infiera preparación para producción.
- No se han documentado sesgos específicos ni idiomas soportados en la información disponible.
- El modelo base Qwen3.5-4B y el profesor Clef 2 tienen sus propias condiciones de uso que deben revisarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxffarrell/clef-2-student-4b-coreai
- Paquete PyTorch: https://huggingface.co/maxffarrell/clef-2-student-4b
- Profesor Clef 2 LUT4: https://huggingface.co/maxffarrell/clef-2-coreai-lut4
- Cloudflare Clef 2: https://huggingface.co/Cloudflare/clef-2
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper de referencia de destilación (arXiv:1503.02531): https://arxiv.org/abs/1503.02531
