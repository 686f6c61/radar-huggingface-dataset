# eliehabib/visionpsy2-850m-localscribe-q4

## Resumen

VisionPsy2-850M-LocalScribe-Q4 es una cuantización GGUF de VisionPsy2-850M, un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen3.5-0.8B y afinado por el autor qvac. El paquete ha sido preparado por eliehabib para su uso dentro de Local Scribe, una aplicación de notas visuales (Visual Notes) pensada para ejecutarse en local en Macs con Apple Silicon (macOS 14 o superior) mediante el runtime QwenMetal.

El modelo resuelve la necesidad de analizar imágenes, diapositivas, tablas, gráficos y diagramas en inglés directamente en el dispositivo, sin depender de servicios en la nube. Para ello se ha recortado el vocabulario BPE a 24.576 entradas centradas en inglés y se ha cuantizado el modelo de lenguaje en Q4_K_S (307.197.536 bytes) junto con un proyector visual mmproj en Q5_K (82.165.344 bytes), sumando un total de unos 389,4 MB.

Su relevancia radica en la combinación de tamaño muy reducido, licencia Apache 2.0 y una latencia medida en Metal de 214 ms para diapositivas completas y 64 ms para recortes de panel, con un pico de memoria de 339 MiB. No obstante, es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, y su alcance está deliberadamente restringido a inglés y a tareas de grounding visual concretas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5; decodificador de lenguaje con proyector visual (mmproj) |
| Parámetros totales | 523.279.168 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_S para el modelo de lenguaje; Q5_K para el proyector visual (mmproj); matriz de importancia (imatrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: modelo de lenguaje y mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-0.8B fue transformado por qvac en VisionPsy2-850M mediante un ajuste fino LoRA v2 sobre el codificador visual y el modelo de lenguaje, entrenado con datos en inglés de diapositivas, gráficos y diagramas, con énfasis en la direccionalidad de flechas y en la abstención explícita (etiqueta `UNKNOWN`) cuando un elemento está ausente o es ambiguo. Los scripts de entrenamiento y de datos citados en la model card son `tools/train_visionpsy2_lora.py` y `tools/visionpsy2_data.py`.

Posteriormente se aplicó una poda del vocabulario BPE, reduciéndolo de 248.320 a 24.576 entradas, eliminando filas multilingües no usadas pero conservando la clausura exacta en longitud de bytes UTF-8 y todos los tokens especiales multimodales (`tools/prune_visionpsy2_vocab.py`). Tras la poda se realizó un pulido de una época solo del modelo de lenguaje, fusionado con un factor de interpolación de 0,50, manteniendo el codificador visual idéntico en bytes. Finalmente se exportó a GGUF con cuantización Q4_K_S del LM y Q5_K del proyector visual.

## Capacidades

- Generación de texto condicionada a imagen en inglés (image-text-to-text).
- Análisis y descripción de diapositivas, gráficos, tablas y diagramas.
- Detección de la direccionalidad de flechas en diagramas.
- Abstención explícita (`UNKNOWN`) ante elementos ausentes o ambiguos, orientada a reducir afirmaciones erróneas.
- Soporte de máquina de estados conversacional (tag Conversational).
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible).
- Capacidades de agente, tool calling, razonamiento avanzado o multilingüismo: no disponibles o no documentadas.

## Casos de uso

- Notas visuales en escritorio local (Visual Notes de Local Scribe): el modelo procesa diapositivas y diagramas importados por el usuario y devuelve descripciones textuales en inglés que acompañan a la nota, usando el runtime QwenMetal en Apple Silicon.
- Análisis de diagramas técnicos de una sola vista: con 54/54 aciertos estrictos en recortes de panel y 64 ms de latencia mediana, es adecuado para analizar recortes individuales de diagramas de arquitectura o flujo.
- Extracción de estructura de tablas y gráficos en documentos de trabajo: al estar afinado en diapositivas, gráficos y tablas en inglés, puede generar descripciones de soporte para búsquedas internas en repositorios de presentaciones.
- Asistencia a la accesibilidad sobre documentos sin conexión: al ejecutarse completamente en dispositivo con 339 MiB de RSS pico, permite describir imágenes en inglés sin enviar datos fuera de la máquina.
- Preprocesado de contenido para indexación documental: las descripciones generadas pueden usarse como texto enriquecido en pipelines de búsqueda interna, siempre acompañadas de la imagen original para verificación manual.
- Prototipado y evaluación de modelos visuales pequeños: por su tamaño (~389,4 MB) y licencia Apache 2.0, sirve como referencia base para experimentos sobre cuantización Q4_K_S y poda de vocabulario en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares).

Los únicos datos de evaluación disponibles son los de la propia model card, medidos en Apple Silicon con QwenMetal (Metal 4 y Metal 3.1) y centrados en una evaluación propia, no en benchmarks estándar:

| Métrica | Valor |
|---|---|
| Diapositivas completas estrictas | 123/132 (93,2 %), 4 afirmaciones erróneas |
| Recortes de panel individuales | 54/54 (100 %), 0 afirmaciones erróneas |
| Latencia mediana, diapositiva completa en caliente | 214 ms |
| Latencia mediana, recorte de panel | 64 ms |
| Pico de memoria (RSS) | 339 MiB |

## Requisitos de hardware

- Espacio en disco: ~389,4 MB para el paquete completo (307,2 MB el LM Q4_K_S + 82,2 MB el mmproj Q5_K); tamaño del repositorio en el Hub: 0,4 GB.
- Memoria en tiempo de ejecución: 339 MiB pico de RSS medidos en Metal con las pruebas del autor.
- GPU recomendadas: equipos Apple Silicon (M1, M2, M3, M4 y superiores) con macOS 14 o posterior, usando el runtime QwenMetal con el codificador Qwen35VisionEncoder y el motor Qwen35Engine.
- GPU de consumo no documentadas: no hay datos sobre CUDA, AMD u otras plataformas; la cuantización GGUF Q4_K_S es potencialmente portable a otros motores GGUF, pero no se han aportado resultados en ellos.
- Opciones de despliegue: runtime QwenMetal nativo (Metal 4 y Metal 3.1) con los ficheros GGUF del LM y del mmproj; otros motores GGUF no están verificados en la información disponible.
- Latencia y throughput: 214 ms mediano por diapositiva completa en caliente y 64 ms mediano por recorte en Apple Silicon; el throughput para generación de texto no se especifica.

## Comparativa con modelos similares

No se han aportado datos de modelos comparables en la información disponible. Los únicos modelos relacionados explícitos son los antecesores de los que deriva:

| Modelo | Relación | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| eliehabib/visionpsy2-850m-localscribe-q4 | Este modelo (GGUF Q4_K_S + mmproj Q5_K, vocabulario inglés de 24.576 tokens) | 523.279.168 (metadatos Hub) | No disponible | Apache 2.0 | 0 descargas, 0 likes |
| qvac/VisionPsy2-850M | Modelo base directo, afinado con LoRA v2 sobre Qwen3.5-0.8B | No disponible | No disponible | No disponible en la información | Repositorio fuente citado |
| Qwen/Qwen3.5-0.8B | Modelo base original de Qwen3.5 | No disponible en la información | No disponible | No disponible en la información | Repositorio fuente citado |

## Limitaciones y advertencias

- Solo inglés: la poda del vocabulario está orientada a diapositivas, gráficos, tablas y diagramas en inglés, por lo que los textos en otros idiomas pueden degradarse.
- Riesgo de alucinación medido: en la evaluación propia del autor, el modelo incurrió en 4 afirmaciones erróneas de 132 diapositivas completas; las descripciones deben tratarse siempre como interpretaciones no verificadas junto a la imagen original y al OCR de Apple Vision.
- Alcance de dominio limitado: está entrenado para grounding visual de diapositivas, gráficos y diagramas; no se documenta soporte para otro tipo de imágenes.
- Dependencia de plataforma y runtime: verificado únicamente en Apple Silicon con macOS 14 o superior y QwenMetal; no hay datos de compatibilidad con CUDA, ROCm ni de despliegue en vLLM, llama.cpp u Ollama.
- Longitud de contexto no documentada: se desconoce la ventana máxima de contexto del modelo.
- Licencia: Apache 2.0 permite uso comercial, pero se deben revisar los ficheros LICENSE y ATTRIBUTIONS.md del repositorio para atribuciones y condiciones derivadas de los modelos base (Qwen3.5-0.8B y VisionPsy2-850M).
- Fiabilidad de los ficheros: la model card ofrece hashes SHA-256 de ambos GGUF para verificación de integridad antes de usar.
- Madurez y adopción: 0 descargas y 0 likes, fecha de creación 2026-12-31, modelo sin historial de uso público.

## Enlaces

- Hugging Face: https://huggingface.co/eliehabib/visionpsy2-850m-localscribe-q4
- Modelo base directo: https://huggingface.co/qvac/VisionPsy2-850M
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
