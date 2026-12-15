# klokedm/Cvetka-R1-27B

## Resumen

Cvetka-R1-27B es una adaptación esloveno-inglés del modelo multimodal Qwen3.8-27B, desarrollada por Marko Kokol en colaboración con el CJVT (Centro de Recursos Lingüísticos de la Universidad de Liubliana). Sustituye el tokenizador original de Qwen por Micka-65k, un tokenizador BPE de nivel de bytes con 65.536 IDs optimizado para esloveno, lo que reduce el número de tokens necesarios para este idioma alrededor de un 30% en las comparaciones reportadas.

El modelo acepta texto, imágenes y fotogramas de vídeo, y genera texto. Su foco principal son tareas en esloveno: traducción, transcripción de documentos (OCR) y respuesta a preguntas multimodal. Mantiene la torre de visión de Qwen y un decodificador de texto denso de 64 capas, con 25.485.020.400 parámetros almacenados en 12 shards BF16 (50,97 GB). La ventana de contexto configurada es de 262.144 posiciones.

Es relevante porque cubre un hueco poco atendido: modelos multimodales de gran tamaño con un tokenizador realmente eficiente para una lengua eslava de menor difusión, lo que reduce coste de inferencia y mejora el rendimiento en tareas lingüísticas específicas del esloveno. Se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de visión de Qwen + decodificador de texto denso de 64 capas |
| Parámetros totales | 25.485.020.400 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 posiciones (techo configurado) |
| Tipos de cuantización | No disponible (pesos publicados en BF16) |
| Idiomas soportados | Esloveno (sl) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards BF16, 50,97 GB por checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y conserva su torre de visión junto con un decodificador de texto denso de 64 capas. La modificación principal es el cambio de tokenizador a Micka-65k, un BPE de nivel de bytes con 65.536 IDs (128 reservados para controles). Según la model card, en 1.012 frases paralelas de FLORES-200 devtest, el tokenizador usa un 33,8% menos de tokens en esloveno y un 20,0% menos en croata que el de Qwen, aunque un 10,0% más en inglés. En una muestra separada de 7.617 objetivos de entrenamiento en esloveno, el ahorro fue del 27,9%.

Se publican tres checkpoints: P14 LongSFT (entrenamiento de contexto largo, recuperación/OCR multipágina y ajuste final de instrucciones), P20 (continuación densa de P19 con los expertos residuales añadidos eliminados, checkpoint por defecto) y P21 (continuación de 62 actualizaciones de P20 sobre la selección v181). La model card menciona que P21A es un experimento separado. No se detallan en la información disponible el número total de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en esloveno e inglés.
- Comprensión multimodal: entrada de imágenes y fotogramas de vídeo (pipeline image-text-to-text y video-text-to-text).
- OCR y transcripción de documentos, con soporte de recuperación multipágina en el checkpoint LongSFT.
- Traducción entre esloveno e inglés.
- Modo de razonamiento (thinking mode) activable mediante la opción `--thinking` del ejemplo de inferencia.
- Conversación multi-turno con plantilla de chat incluida en cada checkpoint.
- Razonamiento matemático (evaluado en GSM8K y MATH500) y conocimiento factual (TriviaQA).
- No soporta entrada de audio.

## Casos de uso

- Traducción esloveno-inglés en producción: el tokenizador Micka-65k reduce un 33,8% los tokens en esloveno, lo que abarata el coste por documento y permite procesar más texto dentro de la misma ventana de contexto.
- Digitalización de documentos eslovenos: el ejemplo de OCR incluido transcribe páginas con hasta 2.560 tokens de imagen, adecuado para archivos, formularios y publicaciones administrativas.
- Atención al cliente en esloveno: con 262.144 posiciones de contexto puede mantener conversaciones multi-turno largas con historial extenso e instrucciones de sistema detalladas.
- Análisis de vídeo con preguntas en esloveno: acepta fotogramas de vídeo y responde preguntas sobre su contenido, útil para indexación y búsqueda semántica de material audiovisual.
- Asistente de razonamiento matemático en educación: los resultados en GSM8K (137/150 en P20) y MATH500 (78/100 en P21) lo sitúan por delante de los GaMS evaluados en esas tareas.
- Procesamiento de corpus lingüísticos: la mejora en flexión (95/100 en P21 frente a 47 del mejor GaMS medido) lo hace apto para tareas de normalización morfológica y generación con concordancia.
- Evaluación de documentos con imágenes: respuesta a preguntas sobre capturas, gráficos o páginas escaneadas combinando visión y texto.

## Benchmarks y rendimiento

Resultados reportados en la model card (comparación con el mejor resultado medido entre los modelos GaMS evaluados; cada celda GaMS es el mejor observado para esa tarea, no una línea base fija):

| Tarea | P20 | P21 | Mejor GaMS medido |
|---|---:|---:|---|
| GSM8K, directo, correctas / 150 | 137 | 128 | 122 · GaMS-27B-Instruct-Nemotron |
| MATH500 subconjunto, directo, correctas / 100 | 75 | 78 | 55 · GaMS3-12B-Instruct-Lex |
| TriviaQA, directo, exactas / 100 | 25 | 29 | 47 · GaMS-27B-Instruct-Nemotron |
| Inflection cloze, directo, exactas / 100 | 93 | 95 | 47 · GaMS-27B-Instruct (nombre truncado en la fuente) |

La model card indica además que P20 rinde mejor en pruebas de seguimiento de instrucciones y conocimiento en inglés y produce menos bucles de repetición en el diagnóstico de escritura, mientras que P21 mejora la flexión en esloveno, el subconjunto de TriviaQA y el multiple choice solo con visión con presupuesto corto de respuesta. No se han publicado en la información disponible resultados de HumanEval ni de otros benchmarks de código.

## Requisitos de hardware

- VRAM estimada: alrededor de 51 GB solo para los pesos en BF16, más caché KV y runtime; se recomienda GPU con al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200; en consumer GPU no cabe en BF16.
- El ejemplo oficial incluye opción `--device cpu`, aunque la latencia sería muy alta.
- Despliegue: el repositorio proporciona scripts propios (`usage/chat.py`, `usage/ocr.py`) con `transformers` 4.15.0 y `torch` 2.15.0; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Cvetka-R1-27B | 25,5 mil millones | 262.144 | Apache 2.0 | Multimodal esloveno-inglés |
| GaMS-27B-Instruct-Nemotron | 27 mil millones (clase) | No disponible | No disponible | Esloveno, texto |
| GaMS3-12B-Instruct-Lex | 12 mil millones (clase) | No disponible | No disponible | Esloveno, texto |
| Qwen3.8-27B (modelo base) | 27 mil millones (clase) | No disponible | No disponible | Multimodal multilingüe general |

Cvetka-R1-27B supera a los GaMS evaluados en GSM8K, MATH500 e Inflection cloze, pero queda por detrás en TriviaQA (29 frente a 47). Frente a su modelo base, la ventaja diferencial es la eficiencia del tokenizador en esloveno y croata, con un coste de un 10% más de tokens en inglés.

## Limitaciones y advertencias

- La model card advierte de que la seguridad no se ha evaluado en profundidad: solo se realizaron pruebas básicas de seguridad y memorización.
- Riesgo de invención de hechos, repetición de pasajes, lectura errónea de documentos y omisión de matices en traducción.
- Puede producir respuestas sesgadas o dañinas.
- El uso recomendado es de investigación; el despliegue en producción exige una evaluación dedicada de la aplicación y sus riesgos, y verificar las salidas donde un error tenga consecuencias.
- El soporte multilingüe se limita a esloveno e inglés; no hay audio.
- El rendimiento en inglés puede verse penalizado por el tokenizador (un 10% más de tokens que Qwen en FLORES-200).
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la evaluación de riesgos recae en el desplegador.
- El nombre "27B" designa la clase del modelo donante, no el número real de parámetros (25,5 mil millones).

## Enlaces

- Hugging Face: https://huggingface.co/klokedm/Cvetka-R1-27B
- Checkpoint P14 LongSFT: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p14-longsft
- Checkpoint P20: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p20
- Checkpoint P21: https://huggingface.co/klokedm/Cvetka-R1-27B/tree/v1-p21
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Página del autor: https://kokol.dev
- Página del proyecto Micka: https://micka-ai.si
- CJVT: https://www.cjvt.si/
