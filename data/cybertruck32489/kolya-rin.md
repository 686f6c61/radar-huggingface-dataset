# cybertruck32489/kolya-rin

## Resumen

`cybertruck32489/kolya-rin` es un checkpoint de conversión de voz (voice conversion) basado en RVC v2 a 40 kHz, entrenado por el usuario cybertruck32489 sobre un dataset limpio de unos 6 minutos en ruso. No es un modelo de lenguaje: es un modelo generativo de audio que transforma una locución de entrada en la voz objetivo "kolya" preservando el contenido prosódico y lingüístico.

La particularidad de esta versión es que emplea un preentrenamiento híbrido cruzado, `MUSTAR/SnowieV3.1-X-RinE3-40K`, que combina los preentrenamientos SnowieV3.1 y RIN_E3 a 40 kHz. Se publica como versión experimental para comparar su comportamiento frente al modelo principal `cybertruck32489/kolya`, con checkpoints guardados cada 20 épocas y renders de control en cada uno de ellos.

El repositorio ocupa 0,7 GB e incluye el checkpoint recomendado (época 240, step 8880), un índice FAISS `IndexFlatL2` de 20.016 vectores de 768 dimensiones derivados de contentvec, todos los checkpoints intermedios y muestras de audio de prueba. El modelo está etiquetado para Applio y RVC v2, con idioma ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (voice conversion), generador HiFi-GAN con discriminador, preentrenamiento híbrido SnowieV3.1 + RIN_E3 a 40 kHz |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible; entrenamiento en bf16 |
| Idiomas soportados | ruso (ru) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (checkpoint PyTorch) + `.index` (índice FAISS `IndexFlatL2`) |
| Frecuencia de muestreo | 40 kHz |
| Extractor de pitch (F0) | rmvpe (también validado con fcpe) |
| Embedder de contenido | contentvec (768 dimensiones) |
| Índice FAISS | 20.016 vectores × 768, 58,64 MB |
| Tamaño del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de RVC v2: un generador con arquitectura HiFi-GAN que recibe representaciones de contenido extraídas con contentvec, la curva de pitch F0 estimada con rmvpe y el índice de recuperación de características. El entrenamiento se realizó en precisión bf16 con `batch_size=4` durante 240 épocas, guardando checkpoint cada 20 épocas (steps 740 a 8880).

El dataset de entrenamiento consistió en 4 archivos limpios que suman 368,53 s, segmentados con el slicer automático en 141 fragmentos (402,98 s) con normalización RMS posterior. El preentrenamiento de partida es `MUSTAR/SnowieV3.1-X-RinE3-40K`, un cruce entre SnowieV3.1 y RIN_E3 a 40 kHz, con generador y discriminador HiFi-GAN. La curva de pérdida muestra descenso sostenido de Mel Loss (de 24,466 en la época 20 a 21,5745 en la 240), KL (de 1,0683 a 0,5967) y pérdida adversarial del discriminador (de 3,6644 a 3,5351). El perfil de F0 de la voz objetivo tiene una mediana de 129,9 Hz.

## Capacidades

- Conversión de voz de un audio de entrada a la voz objetivo "kolya" a 40 kHz.
- Extracción de pitch con rmvpe (con `include_mutes=2`) y alternativa fcpe, lo que permite ajustar el control de entonación.
- Control fino mediante parámetros de inferencia: pitch shift (probado de +0 a +2 semitonos), index rate (probado de 0,00 a 0,55) y selección de checkpoint por época.
- Recuperación de timbre mediante índice FAISS exacto (`IndexFlatL2`) sobre embeddings contentvec.
- Compatible con el ecosistema Applio / RVC v2 para entrenamiento e inferencia.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un modelo de audio.

## Casos de uso

- Doblaje y localización de contenido en ruso: el modelo transforma la voz de un actor original a la voz "kolya" manteniendo la prosodia y el contenido, con 40 kHz de muestreo suficiente para producción de vídeo.
- Creación de personajes de voz para videojuegos o narrativa interactiva: a partir de grabaciones de referencia se puede generar una voz consistente con el perfil F0 de 129,9 Hz y ajustar el pitch por personaje.
- Prototipado de voces para TTS: el modelo sirve como capa de conversión sobre una voz sintética base para aproximar el timbre objetivo sin entrenar un TTS completo.
- Comparación experimental de preentrenamientos: el repositorio incluye renders de control en cada época (20e a 240e) para evaluar el efecto del cruce SnowieV3.1 + RIN_E3 frente al modelo principal `cybertruck32489/kolya`.
- Investigación en conversión de voz con pocos datos: el dataset de 368,53 s y 141 fragmentos documenta un caso de ajuste fino sobre un preentrenamiento de 40 kHz con métricas por época.
- Evaluación de parámetros de inferencia: los renders con index rate 0,00, 0,40, 0,45 y 0,55 y con rmvpe frente a fcpe permiten calibrar el compromiso entre fidelidad de timbre y naturalidad.
- Generación de audiolibros o locuciones en ruso: conversión de una locución base a la voz objetivo con control de pitch para adaptar el registro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio únicamente documenta métricas de entrenamiento por época y niveles RMS de los renders de control:

| Epoca | Step | Mel Loss (avg50) | Gen Total (avg50) | KL (avg50) | Disc Adv (avg50) |
|---:|---:|---:|---:|---:|---:|
| 20 | 740 | 24,466 | 40,3422 | 1,0683 | 3,6644 |
| 60 | 2220 | 23,3755 | 38,9928 | 0,7929 | 3,6642 |
| 120 | 4440 | 22,3923 | 38,24 | 0,6187 | 3,5472 |
| 180 | 6660 | 21,7988 | 38,2853 | 0,6552 | 3,5142 |
| 240 | 8880 | 21,5745 | 38,0893 | 0,5967 | 3,5351 |

Los renders de control sobre `test_clean.wav` (23,26 s) se sitúan entre -17,86 dBFS y -19,56 dBFS de RMS según checkpoint y configuración.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Por el tamaño del repositorio (0,7 GB) y el formato `.pth` en bf16, la inferencia de un modelo RVC v2 de este tipo suele caber en GPU consumer, pero no hay cifra confirmada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en bf16 con `batch_size=4`, lo que sugiere una GPU con soporte bf16 (Ampere o posterior), sin modelo concreto especificado.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: Applio y el ecosistema RVC v2, según las etiquetas del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de audio.
- Latencia y throughput: no disponibles. Los renders de control tienen 23,26 s de audio de entrada, sin tiempos de inferencia reportados.

## Comparativa con modelos similares

| Modelo | Tipo | Muestreo | Preentrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cybertruck32489/kolya-rin` | RVC v2, voice conversion | 40 kHz | MUSTAR/SnowieV3.1-X-RinE3-40K | no disponible | Hugging Face, 0 descargas, 0 likes |
| `cybertruck32489/kolya` | RVC v2, voice conversion (modelo principal) | no disponible | no disponible | no disponible | Hugging Face |
| `MUSTAR/SnowieV3.1-X-RinE3-40K` | Preentrenamiento RVC híbrido | 40 kHz | SnowieV3.1 + RIN_E3 | no disponible | Hugging Face |

La comparación se limita a los modelos referenciados en la propia model card; no hay datos de benchmarks ni de licencias para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño (368,53 s, 4 archivos, 141 fragmentos): alta probabilidad de sobreajuste y de artefactos fuera de las condiciones de las muestras de control.
- Modelo experimental: el propio autor lo describe como versión para comparar con el modelo principal `cybertruck32489/kolya`, no como versión de producción.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idioma limitado al ruso (ru); el rendimiento en otros idiomas no está documentado.
- Sin resultados de benchmarks objetivos (MOS, similitud de hablante, WER tras reconversión): la evaluación se basa en renders subjetivos y métricas de entrenamiento.
- Riesgo de alucinación auditiva y artefactos propios de RVC v2 cuando el audio de entrada difiere del dominio de entrenamiento (ruido, música, voces muy agudas o graves).
- El índice FAISS está vinculado a los embeddings contentvec del dataset; un index rate alto (0,55) puede introducir inestabilidad de timbre, como sugiere la variación de RMS entre renders.
- Dependencia de rmvpe o fcpe para el pitch: errores de estimación de F0 degradan directamente la calidad de la conversión.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria ni informes de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/cybertruck32489/kolya-rin
- Preentrenamiento referenciado: https://huggingface.co/MUSTAR/SnowieV3.1-X-RinE3-40K
- Modelo principal del autor: https://huggingface.co/cybertruck32489/kolya
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
