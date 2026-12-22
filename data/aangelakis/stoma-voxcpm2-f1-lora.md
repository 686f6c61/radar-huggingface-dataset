# aangelakis/STOMA-VoxCPM2-F1-LoRA

## Resumen

STOMA-VoxCPM2-F1-LoRA es un adaptador LoRA para el modelo de síntesis de voz VoxCPM2 (openbmb/VoxCPM2) que especializa el modelo base en la voz de la hablante F1, una voz femenina secundaria del corpus de voz griega STOMA. Lo publica el usuario aangelakis en Hugging Face y su propósito es generar voz sintética en griego moderno con las características tímbricas de esa hablante concreta.

El adaptador no es un modelo autónomo: requiere cargar el modelo base VoxCPM2 junto con los pesos LoRA. Se entrenó sobre 1.169 clips de voz leída en griego (aproximadamente 1,72 horas, con duraciones de 3 a 30 segundos por clip) y modifica únicamente el modelo de lenguaje y el transformer de difusión del pipeline de VoxCPM2, dejando intacto el decodificador de audio preentrenado.

Su relevancia radica en que demuestra un flujo de personalización de TTS con recursos muy limitados: el entrenamiento completo se realizó en una única GPU RTX 4070 Ti de 12 GB, y el adaptador resultante mejora la inteligibilidad del modelo base en griego según la evaluación publicada por el autor (WER de 7,80 % frente a 11,95 % del modelo base, medido con Whisper large-v3-turbo sobre 40 frases de validación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre VoxCPM2 (modelo de lenguaje + transformer de difusión + AudioVAE) |
| Parametros totales | No disponible (el adaptador LoRA con rank 8 es de tamaño reducido; el repo ocupa 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (código `el`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No especificado en la información disponible (compatible con la librería `voxcpm`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre VoxCPM2, un sistema TTS que combina un modelo de lenguaje, un transformer de difusión y un codificador/decodificador de audio (AudioVAE). La configuración LoRA usada activa `enable_lm: true`, `enable_dit: true` y `enable_proj: false`, es decir, se adaptan el modelo de lenguaje y el transformer de difusión, pero no la proyección. Los hiperparámetros del adaptador son rank 8, alpha 16 y dropout 0,0.

El entrenamiento utilizó 1.169 clips de la hablante F1 del corpus STOMA (voz leída en griego, clips de 3 a 30 segundos, unas 1,72 horas en total), remuestreados a 16 kHz para el codificador AudioVAE; el modelo genera audio de salida a 48 kHz. Se empleó una tasa de aprendizaje de 1e-4, weight decay de 0,01, warm-up de 100 pasos y `max_batch_tokens` de 4096, todo en una RTX 4070 Ti de 12 GB. El checkpoint publicado corresponde al paso 1500 de un plan de 2000 pasos.

Como preprocesado del texto se normalizaron los espacios y se mapearon letras latinas visualmente similares a letras griegas (por ejemplo, "H" u "O" latinas) a sus equivalentes griegos, dejando intactos los extranjerismos y siglas reales. La validación se hizo con sesiones de grabación completas reservadas (aproximadamente el 5 % de los grupos de sesión), de modo que ninguna frase de validación comparte sesión con el entrenamiento.

## Capacidades

- Síntesis de voz (text-to-speech) en griego moderno con la voz de la hablante F1.
- Generación de audio a 48 kHz a partir de texto griego.
- Personalización de voz mediante adaptador LoRA sobre el modelo base VoxCPM2.
- Carga y descarga dinámica del adaptador en tiempo de ejecución mediante `load_lora`, `unload_lora` y `set_lora_enabled`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del griego.

## Casos de uso

- Audiolibros y narración en griego: el adaptador genera voz femenina consistente para textos largos en griego moderno, adecuado para narración de ficción o contenido educativo donde se requiere una voz estable a lo largo de muchas frases.
- Accesibilidad y lectura de contenido: conversión de artículos, documentos o noticias en griego a audio para usuarios con discapacidad visual, aprovechando que el modelo base ya produce audio a 48 kHz.
- Prototipado de asistentes de voz en griego: integración en un pipeline de TTS para asistentes conversacionales en griego, usando el adaptador para fijar una voz concreta y coherente entre sesiones.
- Investigación en síntesis de voz de bajo recurso: reproducción del flujo de fine-tuning LoRA con una sola GPU de 12 GB, útil como referencia metodológica para adaptar TTS a otros idiomas o hablantes con pocas horas de datos.
- Generación de material de e-learning: locuciones en griego para cursos, tutoriales o materiales formativos, con la ventaja de poder regenerar el audio cuando cambie el texto sin regrabar.
- Evaluación comparativa de adaptadores: el modelo sirve como caso de estudio para medir el efecto de LoRA sobre la inteligibilidad (CER/WER) frente al modelo base en un idioma concreto.
- Doblaje y preproducción de audio: generación de pistas de voz temporales en griego para maquetas de vídeo o animáticas antes de la grabación con actores.

## Benchmarks y rendimiento

Evaluación de inteligibilidad publicada por el autor: 40 frases de validación de la hablante, sintetizadas y transcritas con `openai/whisper-large-v3-turbo` (sin fine-tuning), con CER y WER calculados tras pasar a minúsculas y eliminar acentos y puntuación.

| Sistema | CER | WER |
|---|---|---|
| Grabaciones reales (suelo del evaluador) | 2,09 % | 8,05 % |
| Modelo base VoxCPM2 | 2,99 % | 11,95 % |
| Este adaptador (paso 1500) | 2,13 % | 7,80 % |

El autor advierte de que la muestra es pequeña (40 frases) y que diferencias de unas décimas de punto están dentro del ruido. La evaluación mide solo inteligibilidad; no se realizó ninguna prueba formal de escucha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA en sí es pequeño, pero requiere cargar el modelo base VoxCPM2 completo.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una RTX 4070 Ti de 12 GB, lo que indica que el fine-tuning LoRA cabe en una GPU de consumo de 12 GB.
- Cabe en GPU de consumo: sí, al menos para el entrenamiento con la configuración indicada (RTX 4070 Ti, 12 GB).
- Opciones de despliegue: librería `voxcpm` (con `VoxCPM.from_pretrained` y `lora_weights_path`), más `huggingface_hub` y `soundfile` para la descarga y escritura del audio. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.
- Nota de compatibilidad: en Windows puede fallar la carga con errores de `torch.compile` o Triton; el autor recomienda pasar `optimize=False`.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| STOMA-VoxCPM2-F1-LoRA | Adaptador LoRA sobre VoxCPM2 | Griego (el) | Apache-2.0 | Hugging Face |
| openbmb/VoxCPM2 | Modelo TTS base | No especificado en la información disponible | Apache-2.0 (según el adaptador) | Hugging Face |
| Otros adaptadores STOMA-VoxCPM2 | Adaptadores LoRA para otras hablantes del corpus | Griego (el) | Apache-2.0 | No confirmado en la información disponible |

No se dispone de datos de benchmarks de otros modelos TTS en griego en la información proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas como XTTS, MMS-TTS o modelos comerciales.

## Limitaciones y advertencias

- Entrenado solo con voz leída de una única hablante y en una única configuración de grabación; no se ha probado con otros estilos, emociones ni condiciones ruidosas.
- La pronunciación de números, abreviaturas y nombres extranjeros puede ser poco fiable.
- La calidad del audio, incluido el ancho de banda, depende en gran medida del decodificador preentrenado de VoxCPM2; el adaptador solo modifica el modelo de lenguaje y el transformer de difusión.
- Los clips de entrenamiento duraban entre 3 y 30 segundos, por lo que entradas muy cortas (una sola palabra) no se vieron en entrenamiento y pueden ser menos estables.
- Recomendaciones de preprocesado: escribir los números como palabras (por ejemplo, "δέκα επτά τοις εκατό" en lugar de "17%") y usar letras griegas, no homoglifos latinos.
- La evaluación se basa en 40 frases y un único transcriptor automático; no hubo prueba de escucha formal y las diferencias pequeñas están dentro del ruido.
- El modelo reproduce la voz de una persona real grabada para el corpus STOMA; el autor pide un uso respetuoso y prohíbe su uso para suplantación, fraude o desinformación. El audio generado debe etiquetarse como generado por IA.
- La licencia del adaptador es Apache-2.0 (la del modelo base); el corpus STOMA está bajo CC-BY-4.0 y requiere atribución.
- El checkpoint publicado es el paso 1500 de un plan de 2000 pasos, por lo que no es el entrenamiento final previsto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/STOMA-VoxCPM2-F1-LoRA
- Modelo base VoxCPM2: https://huggingface.co/openbmb/VoxCPM2
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Artículo del corpus STOMA (referencia bibliográfica citada en la model card): Raptakis et al., "STOMA: a multi-speaker Greek speech corpus", Language Resources and Evaluation, 2026, doi:10.1007/s10579-026 (el DOI aparece truncado en la información disponible)
- Muestras de audio: carpeta `samples/` dentro del repositorio del modelo (001.wav a 005.wav)
