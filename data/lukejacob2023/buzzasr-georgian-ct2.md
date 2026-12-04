# LukeJacob2023/buzzasr-georgian-ct2

## Resumen

BuzzASR Georgian CT2 es la conversión a formato CTranslate2 (float16) del modelo de reconocimiento automático del habla BuzzASR/georgian, un ajuste fino de openai/whisper-large-v3 especializado en georgiano (código de idioma `ka`). Lo publica el usuario LukeJacob2023 y forma parte del ecosistema BuzzASR, un conjunto de más de 100 modelos monolingües de ASR descrito en el artículo arXiv 2609.09554 (Findings of EMNLP 2026) por Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt.

El valor de esta variante no está en los pesos —que son idénticos a los del modelo original— sino en el empaquetado: la conversión a CTranslate2 permite ejecutar el modelo con faster-whisper, un runtime optimizado que reduce el consumo de memoria y acelera la inferencia frente a la implementación original de Whisper. La cuantización a float16 mantiene la precisión numérica del modelo base mientras reduce el espacio en disco y la VRAM necesaria.

Se trata de un modelo de nicho, orientado a pipelines de transcripción en georgiano donde el rendimiento y la eficiencia de despliegue importan. El repositorio ocupa 3,1 GB y acumula 20 descargas en el momento de redactar esta ficha, lo que refleja un uso incipiente. La licencia MIT facilita su integración comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a CTranslate2 |
| Parámetros totales | no disponible (heredados de whisper-large-v3; el autor no los detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantización | float16 (CTranslate2); otras cuantizaciones CT2 no documentadas en la model card |
| Idiomas soportados | georgiano (`ka`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido con `ct2-transformers-converter`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con atención estándar, diseñado para transcripción de audio en ventanas de 30 segundos. El modelo BuzzASR/georgian se obtiene por ajuste fino de openai/whisper-large-v3 sobre datos en georgiano, dentro del proyecto BuzzASR, que entrena modelos monolingües para más de 100 idiomas. Esta variante CT2 no modifica los pesos: solo aplica conversión de formato y cuantización a float16 mediante `ct2-transformers-converter`.

La model card no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO; esa información correspondería al modelo original BuzzASR/georgian y al artículo asociado, no a esta conversión. La innovación práctica de esta variante es el empaquetado para faster-whisper, que habilita inferencia eficiente con CTranslate2 sobre GPU (float16) o CPU.

## Capacidades

- Reconocimiento automático del habla (ASR) en georgiano, con marcas de tiempo por segmento (`start`/`end`).
- Transcripción de audio en formato de ventana de 30 segundos, propio de Whisper.
- Inferencia acelerada mediante faster-whisper y CTranslate2, con soporte de `compute_type="float16"` en GPU.
- Ejecución en CPU o GPU según el `device` configurado en faster-whisper.
- No se documentan capacidades de traducción, diarización, tool calling, agentes ni razonamiento multi-paso; es un modelo puramente ASR.
- Capacidad multilingüe limitada al georgiano según la etiqueta de idioma del repositorio.

## Casos de uso

- Transcripción de reuniones y entrevistas en georgiano: el modelo genera segmentos con marcas de tiempo que pueden volcarse a un sistema de subtitulado o a un gestor documental, usando faster-whisper para procesar lotes de audio de forma eficiente.
- Subtitulado automático de vídeo: la salida con `start`/`end` permite construir ficheros SRT directamente, integrándose en pipelines de postproducción para contenido en lengua georgiana.
- Archivado y búsqueda de audio histórico: transcripción masiva de grabaciones en georgiano para indexación textual y búsqueda posterior, aprovechando la cuantización float16 para reducir coste de cómputo.
- Atención al cliente en centros de llamadas georgianos: transcripción de conversaciones telefónicas para análisis de calidad y extracción de métricas, desplegando el modelo en GPU con faster-whisper.
- Investigación lingüística y corpus: generación de transcripciones para estudios de fonética o sociolingüística del georgiano, con la ventaja de una licencia MIT que no restringe la publicación de derivados.
- Integración en aplicaciones de accesibilidad: dictado y subtitulado en tiempo casi real para usuarios georgianos, ejecutando el modelo en local (CPU o GPU de consumo) gracias al runtime CTranslate2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER, comparativas con whisper-large-v3 ni datos de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,1 GB en float16; la inferencia con faster-whisper en `float16` requiere aproximadamente esa cifra de VRAM más overhead del runtime (orientativamente 4-6 GB en GPU).
- GPU recomendadas: no especificadas por el autor; por tamaño, cabría en GPUs de consumo como RTX 3060/4060 (12 GB o más) y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM en float16; en CPU puede ejecutarse con menor rendimiento.
- Opciones de despliegue: faster-whisper (soporte nativo del formato CTranslate2); otras integraciones no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuzzASR Georgian CT2 (este) | no disponible (base whisper-large-v3) | ventana de 30 s | georgiano | MIT | CTranslate2 float16 |
| BuzzASR/georgian | no disponible (base whisper-large-v3) | ventana de 30 s | georgiano | MIT | safetensors (transformers) |
| openai/whisper-large-v3 | no disponible en la información | ventana de 30 s | multilingüe | MIT | safetensors / CT2 |

La comparación con alternativas de la misma categoría (otros modelos ASR para georgiano) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo georgiano; no debe esperarse buen rendimiento en otros idiomas.
- Riesgo de alucinación en pasajes de audio con ruido, silencios o habla solapada, comportamiento habitual en la familia Whisper.
- Sesgos derivados de los datos de entrenamiento del modelo original BuzzASR/georgian, no documentados en esta conversión.
- La model card no aporta métricas de calidad (WER) ni detalles del corpus; conviene validar el rendimiento en el dominio concreto antes de producción.
- Es una conversión de terceros: los pesos no han sido reentrenados, pero el empaquetado CT2 no está validado por los autores originales.
- Licencia MIT: permite uso comercial, pero se recomienda revisar también las condiciones del modelo base BuzzASR/georgian y de whisper-large-v3.
- No se documentan limitaciones específicas de contexto o latencia más allá de las propias de Whisper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LukeJacob2023/buzzasr-georgian-ct2
- Modelo base: https://huggingface.co/BuzzASR/georgian
- Modelo original de Whisper: https://huggingface.co/openai/whisper-large-v3
- Artículo BuzzASR: https://arxiv.org/abs/2609.09554
