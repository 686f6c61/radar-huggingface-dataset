# loom-ai-org/titanet-large-loom

## Resumen

TitaNet-Large es un modelo de extracción de embeddings de hablante desarrollado originalmente por NVIDIA dentro de su framework NeMo. Concretamente, esta ficha cubre la exportación `loom-ai-org/titanet-large-loom`, publicada por loom-ai-org, que empaqueta los pesos sin modificar del modelo `nvidia/speakerverification_en_titanet_large` en el formato GGUF propio del runtime loom.cpp. El modelo resuelve el problema de la verificación de hablante: dada una grabación de audio, produce un vector de 192 dimensiones que representa la identidad vocal del locutor, de forma que dos vectores pueden compararse mediante similitud coseno para decidir si pertenecen a la misma persona.

La relevancia de esta exportación es de infraestructura más que de modelado: permite ejecutar un modelo de embeddings de audio originalmente pensado para NeMo/PyTorch dentro de loom.cpp, un motor que empaqueta la topología de grafo, el tokenizador (si procede) y el script de control dentro de un único fichero GGUF autodescriptivo. El modelo es compacto (22.126.986 parámetros, repositorio de 0,3 GB) y está especializado en inglés, orientado a audio telefónico y de entrevista.

No es un modelo generativo ni un LLM: es un extractor de características de audio (pipeline `feature-extraction`) que devuelve un embedding por llamada sobre el clip completo. La diarización, el umbral de decisión y el agrupamiento (clustering) corren a cargo del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TitaNet (red neuronal de verificación de hablante de NVIDIA NeMo), exportada a grafo GGUF para loom.cpp |
| Parametros totales | 22.126.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre el clip completo de audio; sin ventana de tokens) |
| Tipos de cuantizacion | no disponible (el repo distribuye un GGUF; no se detallan variantes de cuantización) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 (heredada del modelo base) |
| Formato de pesos | GGUF (`titanet-large.gguf`), exportado con loom-exporter |
| Dimension del embedding | 192 |
| Entrada de audio | mono, 16 kHz, lista de floats |
| Libreria de ejecucion | loom-py-rt (PyPI), motor loom.cpp |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 74 / 0 |

## Arquitectura y entrenamiento

El modelo base es TitaNet-Large de NVIDIA NeMo, una arquitectura de red neuronal diseñada específicamente para verificación de hablante (speaker verification) y extracción de embeddings de identidad vocal. La exportación a loom.cpp conserva los pesos sin modificar y los reempaqueta en un GGUF autodescriptivo que incluye las topologías de grafo, el tokenizador (si aplica) y el script de control (driver) necesario para la inferencia.

Según la model card, el modelo fue entrenado sobre VoxCeleb, Fisher, Switchboard, LibriSpeech y SRE, es decir, corpus con predominio de inglés y principalmente audio telefónico y de entrevista. No se detallan en la información disponible el número de tokens de audio, la composición exacta del dataset ni si se aplicaron fases de RLHF/DPO (poco habituales en modelos de embeddings). La innovación técnica destacable de esta publicación no está en el modelado sino en el formato: un único fichero GGUF autodescriptivo con driver embebido, ejecutable mediante `loom.Model.from_pretrained` y la API `model.speech2embeddings.infer(audio)`.

## Capacidades

- Extracción de embeddings de hablante: una llamada produce un vector de 192 dimensiones por clip de audio.
- Verificación de hablante: comparación de dos embeddings mediante similitud coseno para decidir si pertenecen al mismo locutor.
- Procesamiento de audio mono a 16 kHz como formato de entrada obligatorio.
- Salida de vector no normalizado, tal como lo produce la capa de embedding del modelo original.
- Acceso de bajo nivel mediante `model.infer(...)`, que pasa los argumentos directamente al driver embebido en el GGUF.
- Inspección del driver mediante `model.driver_source`, que documenta todos los argumentos aceptados.
- No soporta generación de texto, tool calling, agentes, visión ni razonamiento multi-paso: es un extractor de características, no un modelo generativo.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso

- Verificación biométrica de locutor en autenticación por voz: se embebe la grabación de enrolamiento y la de acceso, y se comparan por similitud coseno con un umbral ajustado al coste de falsos positivos de la aplicación.
- Diarización de reuniones y llamadas: el host segmenta la grabación y embebe cada segmento por separado, para después agrupar los vectores con clustering y asignar hablantes. El modelo es adecuado porque produce un embedding estable por segmento y el bucle de segmentación queda bajo control del host.
- Indexación y búsqueda por voz en archivos de audio: se generan embeddings de todos los clips de un archivo histórico y se buscan coincidencias de locutor mediante similitud vectorial.
- Control de calidad de centros de llamadas: verificar que el agente identificado en cada llamada coincide con el locutor esperado, comparando embeddings de referencia con los de la grabación.
- Detección de suplantación o reutilización de audio en pipelines de moderación: comparar el embedding de un audio sospechoso contra los de locutores conocidos para detectar reutilización de material.
- Preprocesado para pipelines de transcripción con etiquetado de hablante: generar embeddings por segmento antes de pasar el audio a un ASR, de modo que la transcripción pueda atribuirse a locutores concretos.
- Investigación en biometría de voz: banco de pruebas reproducible en formato GGUF para experimentar con umbrales y métricas de verificación sin depender del stack NeMo/PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de EER (equal error rate), precisión de verificación ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,1 millones de parámetros y un repositorio de 0,3 GB, la huella es muy reducida y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con suficiente memoria para el GGUF (del orden de cientos de MB); no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, por el tamaño del modelo (0,3 GB de repositorio); no se detalla compatibilidad específica con modelos concretos.
- Opciones de despliegue: loom.cpp mediante la librería `loom-py-rt` (instalable con `pip install -U "loom-py-rt[hub]>=1.0.0"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Salida | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| titanet-large-loom (esta ficha) | 22.126.986 | audio mono 16 kHz, clip completo | embedding 192 dim | cc-by-4.0 | GGUF (loom.cpp) | Hugging Face, loom-py-rt |
| nvidia/speakerverification_en_titanet_large | no disponible en la información | audio, pipeline NeMo | embedding de hablante | no disponible en la información | pesos NeMo/PyTorch | Hugging Face (modelo base) |
| Otros extractores de embeddings de hablante | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base de NVIDIA: esta exportación conserva los mismos pesos y añade un formato GGUF autodescriptivo ejecutable con loom.cpp. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El vector de salida es no normalizado; la normalización y la elección del umbral de similitud coseno son responsabilidad de la aplicación.
- Una sola llamada produce un embedding por clip completo; la diarización requiere segmentar y agrupar en el host.
- Entrenado principalmente con audio en inglés (VoxCeleb, Fisher, Switchboard, LibriSpeech, SRE), con predominio de habla telefónica y de entrevista; el rendimiento en otros idiomas o dominios acústicos no está documentado.
- La entrada debe ser audio mono a 16 kHz; no se documenta el comportamiento con otras frecuencias de muestreo o canales.
- Riesgo de sesgo: al estar entrenado sobre corpus concretos, puede degradarse con acentos, edades o condiciones de grabación poco representadas en esos datasets.
- Licencia cc-by-4.0: permite uso comercial con atribución; conviene verificar los términos exactos antes de desplegar en producción.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.
- El ecosistema loom.cpp es específico y requiere la librería `loom-py-rt`; no hay soporte documentado para otros runtimes en esta información.
- El modelo tiene pocas descargas (74) y ningún like, lo que sugiere una adopción todavía muy limitada y escasa validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-ai-org/titanet-large-loom
- Modelo base: https://huggingface.co/nvidia/speakerverification_en_titanet_large
- Repositorio loom.cpp: https://github.com/loom-ai-org/loom.cpp
- Repositorio loom-py: https://github.com/loom-ai-org/loom-py
- Exportador loom-exporter: https://github.com/loom-ai-org/loom-exporter
