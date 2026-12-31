# Backas03/vocalrc-transcribe-v1

## Resumen

VocaLRC Transcribe v1 es un modelo de reconocimiento automático del habla (ASR) especializado en transcribir las letras de canciones Vocaloid en japonés a partir únicamente del audio. Lo desarrolla Backas03 como componente experimental del proyecto VocaLRC, una herramienta para generar ficheros LRC sincronizados, y se distribuye en Hugging Face con licencia Apache 2.0.

Técnicamente es un fine-tuning de OpenAI Whisper large-v3 convertido a formato CTranslate2 en cuantización int8 para su uso con faster-whisper. El ajuste se realizó con LoRA (rango 32, 6.000 pasos) sobre 48.000 ventanas de hasta 30 segundos extraídas de 11.325 canciones Vocaloid japonesas, con las letras obtenidas de VocaDB y LRCLIB.

Su relevancia radica en que ataca un nicho concreto mal cubierto por los modelos ASR generalistas: voces sintéticas y cantadas con acompañamiento musical, donde Whisper large-v3 comete errores frecuentes. El modelo ocupa 1.6 GB en el repositorio, aunque el autor indica un consumo de 3.5 GB de VRAM en GPU, y todavía requiere corrección manual del texto resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (fine-tune de openai/whisper-large-v3) convertido a CTranslate2 |
| Parametros totales | No disponible de forma explícita; el modelo base Whisper large-v3 tiene 1.550 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos, igual que Whisper large-v3 |
| Tipos de cuantizacion | int8 (int8_float16 en GPU, int8 en CPU) |
| Idiomas soportados | Japonés (entrenado), coreano e inglés (declarados en la tarjeta pero no entrenados) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (repo de 1.6 GB), compatible con faster-whisper |

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3, un transformer encoder-decoder con atención completa para tareas de transcripción y traducción de audio. El ajuste se aplicó mediante LoRA de rango 32 durante 6.000 pasos, y los pesos LoRA se fusionaron en el modelo base antes de la conversión a CTranslate2 en int8.

El conjunto de entrenamiento consta de 48.000 ventanas de audio de hasta 30 segundos procedentes de 11.325 canciones Vocaloid japonesas. El audio se descargó de YouTube y las letras de VocaDB y LRCLIB. El autor advierte explícitamente de que no se comprobaron las licencias de las canciones individuales ni se distribuyen audio ni letras en el repositorio, y que ninguna de las canciones de test está en el conjunto de entrenamiento. No se mencionan etapas de RLHF o DPO; el proceso es un fine-tuning supervisado estándar.

## Capacidades

- Transcripción de audio a texto centrada en letras de canciones Vocaloid en japonés, incluidas voces sintéticas y audio con música de fondo.
- Generación de texto con marcas de tiempo por segmento, tal como devuelve la API de faster-whisper.
- Funciona como componente de un pipeline de dos etapas junto a un modelo de alineación del proyecto VocaLRC para producir ficheros LRC sincronizados.
- Soporte declarado de los idiomas japonés, coreano e inglés, aunque el ajuste solo afecta al japonés y el autor indica que las diferencias frente a Whisper large-v3 en coreano e inglés no son estadísticamente significativas.
- Inferencia en GPU (compute_type int8_float16) y en CPU (device="cpu", compute_type="int8").
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe adicional ni modo de razonamiento.

## Casos de uso

- Generación automática de letras para vídeos de karaoke o ficheros LRC: transcribir la canción con el modelo y alinear después el texto con VocaLRC para obtener un LRC sincronizado que el usuario corrige a mano.
- Archivado y catalogación de música Vocaloid: transcribir grandes colecciones de canciones para construir índices de búsqueda por letra, partiendo de la transcripción y aplicando una revisión posterior.
- Subtitulado y traducción para el mercado internacional: obtener el texto japonés como paso previo a su traducción, útil en vídeos con letras de Vocaloid embebidas en el audio.
- Investigación en reconocimiento de voz cantada: como referencia de fine-tuning con LoRA sobre Whisper large-v3 para estudiar el efecto del ajuste en dominios musicales.
- Procesamiento por lotes en equipos modestos: con 3.5 GB de VRAM y unos 12 segundos por canción de 4 minutos en una RTX 5080, permite transcribir lotes completos en una sola GPU de consumo.
- Herramientas comunitarias de letras: integrar el modelo vía faster-whisper en scripts o aplicaciones de escritorio para fans de la música Vocaloid que quieran una primera transcripción.
- Pipeline de anotación con revisión humana: usar la salida como borrador y combinar el texto con la corrección manual que ya contempla VocaLRC.

## Benchmarks y rendimiento

El autor publica gráficas de precisión definidas como 100 menos la tasa de error de caracteres (CER) para japonés, comparando VocaLRC, Whisper large-v3 y Cohere Transcribe 2. Los valores numéricos concretos están en el README del repositorio de VocaLRC y en docs/evaluation.md, pero no se incluyen en la información proporcionada.

| Modelo | Precisión (100 - CER) en japonés | Notas |
|---|---|---|
| VocaLRC Transcribe v1 | No disponible en la información proporcionada | Valores en el README de VocaLRC |
| Whisper large-v3 | No disponible en la información proporcionada | Modelo base |
| Cohere Transcribe 2 | No disponible en la información proporcionada | Decodificado con herramientas distintas |

El autor indica que en coreano e inglés las diferencias frente a Whisper large-v3 no son estadísticamente significativas, ya que el modelo no se entrenó en esos idiomas.

## Requisitos de hardware

- VRAM estimada: 3.5 GB según el autor con compute_type int8_float16 en GPU; el repo ocupa 1.6 GB en disco.
- GPU recomendadas: el autor reporta unos 12 segundos por canción de 4 minutos en una RTX 5080.
- GPU de consumo: cabe en GPUs de gama media con al menos 4 GB de VRAM libres, aunque el autor no da una lista concreta de modelos verificados.
- CPU: soportado con device="cpu" y compute_type="int8", sin cifras de latencia.
- Opciones de despliegue: faster-whisper (librería oficial del formato CTranslate2), y a través de él en herramientas y servicios que integran faster-whisper. No hay soporte nativo documentado para vLLM, Ollama ni TGI.
- Requisitos de software: libros de CUDA 12 de NVIDIA para ejecución en GPU, según la documentación de faster-whisper.
- Latencia y throughput: aproximadamente 12 segundos por pista de 4 minutos en RTX 5080; sin datos para CPU ni para GPU más antiguas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| VocaLRC Transcribe v1 | Base Whisper large-v3 (1.550 M) | Ventanas de 30 s | ja (entrenado), ko, en (declarados) | Apache 2.0 | Letras de canciones Vocaloid en japonés |
| Whisper large-v3 | 1.550 M | Ventanas de 30 s | Amplio multilingüe | MIT (repositorio de OpenAI) | ASR generalista |
| Cohere Transcribe 2 | No disponible | No disponible | No disponible | No disponible | ASR generalista usado como referencia en la evaluación del autor |

La ventaja de VocaLRC Transcribe v1 es la especialización en audio cantado japonés y su empaquetado int8 para faster-whisper; sus desventajas son el escaso soporte en idiomas distintos del japonés y la necesidad de corrección manual del texto.

## Limitaciones y advertencias

- Los resultados son transcripciones experimentales que necesitan corrección manual antes de usarse en producción, según el propio autor.
- El modelo solo se entrenó en japonés; su comportamiento en coreano e inglés no mejora respecto a Whisper large-v3.
- Riesgo de alucinación propio de Whisper en pasajes con música fuerte, instrumentación densa o silencios; no hay mitigaciones documentadas específicas aparte de recomendar condition_on_previous_text=False.
- Sesgos de dominio: entrenado únicamente con Vocaloid, puede degradarse en otros géneros musicales o en voz cantada humana.
- Problema legal relevante: las canciones de entrenamiento se obtuvieron de YouTube y las licencias individuales de las obras no fueron verificadas, lo que puede afectar a un uso comercial a gran escala aunque la licencia del modelo sea Apache 2.0.
- No se distribuyen datos de audio ni letras en el repositorio, por lo que no es posible auditar el conjunto de entrenamiento.
- El rendimiento en GPU depende de librerías CUDA 12 de NVIDIA; sin ellas solo hay ruta CPU.
- El modelo se publicó el 30 de diciembre de 2026 y tiene cero descargas y cero likes en el momento de redactar esta ficha, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Backas03/vocalrc-transcribe-v1
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Proyecto VocaLRC: https://github.com/Backas03/VocaLRC
- README en coreano: https://github.com/Backas03/VocaLRC/blob/master/README.ko.md
- README en japonés: https://github.com/Backas03/VocaLRC/blob/master/README.ja.md
- Documentación de evaluación: https://github.com/Backas03/VocaLRC/blob/master/docs/evaluation.md
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Librerías CUDA 12 para faster-whisper: https://github.com/SYSTRAN/faster-whisper#gpu
- Fuente de letras VocaDB: https://vocadb.net
- Fuente de letras LRCLIB: https://lrclib.net
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
