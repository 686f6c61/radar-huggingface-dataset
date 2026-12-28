# ai-journey-india/awaaz-whisper-small-hi

## Resumen

Awaaz-whisper-small-hi es un modelo de reconocimiento automático del habla (ASR) en hindi, desarrollado por el proyecto ai-journey-india (Raj Patil y Bhavesh Patil). Se trata de un ajuste fino del modelo openai/whisper-small mediante LoRA (rango 32, alpha 64) sobre las matrices query y value de todas las capas de atención, con los pesos LoRA ya fusionados en el modelo principal para que se cargue como cualquier Whisper estándar. Transcribe audio en hindi a texto en escritura devanagari con puntuación.

El modelo parte de la arquitectura encoder-decoder de Whisper small (12 capas en cada componente, 242 millones de parámetros, 484 MB en fp16) y ha sido entrenado sobre el subconjunto hindi de FLEURS (google/fleurs), con 2.115 clips (6,7 horas) de lectura de frases de Wikipedia. Su relevancia principal es práctica y educativa: demuestra un ajuste fino completo ejecutado en una única GPU de portátil RTX 3050 Ti de 4 GB en 27 minutos, alcanzando un WER del 26,1 % y un CER del 9,2 % en el conjunto de test de FLEURS hindi, frente al 80,6 % de WER del Whisper small original en el mismo benchmark.

La versión LoRA separada (14 MB) se publica aparte en ai-journey-india/awaaz-whisper-small-hi-lora. El proyecto forma parte del repositorio abierto AI Journey, con código de normalización, cuadernos de evaluación y demo disponibles en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer, 12 capas cada componente) con LoRA fusionado |
| Parametros totales | 242 millones (484 MB en fp16) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 30 segundos de audio; entrada mono a 16 kHz |
| Tipos de cuantizacion | fp16 nativo; fp32 para CPU; no se documentan otras cuantizaciones |
| Idiomas soportados | Hindi (hi); la tarea `translate` a inglés funciona con limitaciones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); repo de 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder de 242 millones de parámetros con 12 capas en el encoder y 12 en el decoder. El ajuste fino se realizó con LoRA de rango 32 y alpha 64 aplicado a las matrices query y value de todas las capas de atención, entrenando 3,5 millones de parámetros (el 1,4 % del total). Los adaptadores LoRA se fusionaron posteriormente en los pesos base, de modo que el modelo se carga exactamente como cualquier Whisper small. También se publica un repositorio separado solo con los adaptadores LoRA (14 MB): ai-journey-india/awaaz-whisper-small-hi-lora.

El entrenamiento utilizó el subconjunto hindi de FLEURS (google/fleurs, arXiv:2205.12446, CC BY 4.0): 2.115 clips (6,7 horas) para entrenamiento (excluyendo 5 clips de más de 30 segundos), 239 para selección de época y 418 para test. Se utilizó el campo `raw_transcription` con puntuación. El proceso se ejecutó en una única RTX 3050 Ti (4 GB de VRAM) en fp16 con gradient checkpointing, con un pico de memoria de 2,2 GB, optimizador AdamW con tasa de aprendizaje 1e-3 (50 pasos de calentamiento, luego decaimiento coseno), lotes de 8 con acumulación cada dos lotes y SpecAugment. Cuatro épocas en 27 minutos; se conservó la tercera por ser la de menor WER en el conjunto de validación. Los idiomas y características de Whisper originales se mantienen, pero las etiquetas de control de idioma y tarea siguen funcionando para hindi y para la traducción al inglés.

## Capacidades

- Transcripción de speech en hindi a escritura devanagari con puntuación automática.
- Manejo de entradas de audio mono a 16 kHz de hasta 30 segundos (mayores requieren segmentación).
- Modo `task="transcribe"` para transcripción en hindi y `task="translate"` para traducción al inglés (funciona con calidad similar a la base, con fallos de bucle en aproximadamente 3 de 100 clips).
- Generación determinista con decodificación greedy; se puede configurar `generate_kwargs` para idioma y tarea.
- Compatible con el pipeline `automatic-speech-recognition` de Transformers y con el formato de modelos Whisper estándar.
- No incluye tool calling, agentes, visión, audio bidireccional ni modo de razonamiento extendido.
- Capacidad de transcripción solo para hindi; no se declara un soporte multilingüe adicional más allá de la tarea de traducción.
- Acepta audio en cualquier formato que Soundfile pueda leer (WAV, FLAC, etc.) tras conversión a mono y 16 kHz.

## Casos de uso

- **Borradores de transcripción de audio en hindi**: transcripción automática de grabaciones cortas (hasta 30 segundos) que una persona revisa antes de publicar; adecuado por su WER del 26,1 % con la advertencia de que aproximadamente una de cada cuatro palabras puede ser incorrecta.
- **Evaluación educativa de técnicas de ajuste fino ASR**: el modelo sirve como caso de estudio reproducible de LoRA en Whisper small con un presupuesto de hardware de 4 GB de VRAM y 27 minutos de entrenamiento.
- **Investigación sobre ASR para hindi con normalización específica**: su normalizador de hindi (que conserva signos vocálicos y equipara dígitos devanagari y arábigos) puede reutilizarse para comparar modelos con métricas coherentes.
- **Transcripción de contenido enciclopédico en hindi**: el entrenamiento sobre frases de Wikipedia lo hace adecuado para narraciones o lecturas formales en hindi, donde el WER puede ser más bajo que en habla espontánea.
- **Prototipado de pipeline de ASR**: integrable en aplicaciones de demostración o pruebas de concepto con el pipeline `automatic-speech-recognition` de Transformers sin necesidad de adaptadores adicionales.
- **Generación de subtítulos revisada por humanos**: úsolo como fuente de borradores de subtítulos en hindi, nunca como subtítulos finales sin revisión humana, dado el aviso explícito del autor.
- **Análisis de datos de audio en investigación**: transcripción batch de conjuntos de clips cortos en hindi para estudios lingüísticos o de accesibilidad con validación posterior.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de FLEURS hindi (418 clips, decodificación greedy, normalizador propio):

| Modelo | WER | CER |
|---|---|---|
| Whisper tiny | 1,885 (IC 95 %: 1,610–2,195) | 1,672 |
| Whisper base | 1,572 (IC 95 %: 1,376–1,755) | 1,409 |
| Whisper small, antes del ajuste | 0,806 (IC 95 %: 0,718–0,898) | 0,471 |
| **Este modelo** | **0,261** (IC 95 %: 0,249–0,274) | **0,092** |

Desglose de acierto por tipo de palabra en el test:

| Categoría | Palabras | Antes | Este modelo |
|---|---|---|---|
| Nombres propios | 198 | 19 % | 37 % |
| Palabras inglesas en hindi | 250 | 16 % | 40 % |
| Números | 99 | 12 % | 53 % |
| Resto de palabras | 9.768 | 48 % | 78 % |

Robustez ante ruido artificial (70 clips): WER 0,23 sin ruido, 0,31 a 10 dB y 0,55 a 0 dB. Latencia: 0,14 segundos por segundo de audio en una GPU de portátil. Los datos están marcados como no verificados en la model card; la comparación con otros papers no es válida según el autor por el uso de un normalizador propio de hindi.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 2 GB en fp16 (modelo de 484 MB), algo más con el espacio de trabajo de decodificación.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM; el autor reporta 0,14 s de procesamiento por segundo de audio en una RTX 3050 Ti de portátil.
- Cabe en GPU de consumo: sí, en RTX 3050 Ti, RTX 3050, RTX 4060, etc., y también en CPU con fp32.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de Transformers; compatible con endpoints; no se documentan recetas específicas de vLLM, llama.cpp ni Ollama para este modelo, aunque al ser un Whisper estándar es desplegable con cualquier motor que soporte Whisper.
- Latencia y throughput: ~0,14 s de inferencia por segundo de audio en la RTX 3050 Ti (equivalente a tiempo real ampliamente).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (FLEURS hi, normalizador del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| awaaz-whisper-small-hi | 242 M | 30 s de audio | 0,261 | Apache 2.0 | Hugging Face |
| openai/whisper-small | 242 M | 30 s de audio | 0,806 | Apache 2.0 / MIT | Hugging Face |
| openai/whisper-base | 74 M | 30 s de audio | 1,572 | MIT | Hugging Face |
| openai/whisper-tiny | 39 M | 30 s de audio | 1,885 | MIT | Hugging Face |

Los valores de WER de los modelos base son los reportados por el autor con su normalizador propio y no son comparables con cifras de otros papers. El modelo base openai/whisper-small es la referencia natural; awaaz-whisper-small-hi reduce el WER de 0,806 a 0,261 y el CER de 0,471 a 0,092 manteniendo el mismo tamaño y arquitectura, lo que permite sustituirlo directamente en cualquier pipeline existente de Whisper small.

## Limitaciones y advertencias

- **Precisión limitada**: aproximadamente una de cada cuatro palabras es incorrecta en el test; se recomienda revisión humana en cualquier aplicación sensible.
- **Solo probado en lectura en voz alta en entornos silenciosos**: no hay evaluación en habla cotidiana, grabaciones telefónicas, dialectos ni voces mayores; el rendimiento esperado cae en esos casos.
- **Alucinaciones**: el modelo puede generar frases plausibles cuando no entiende el audio.
- **Datos de entrenamiento reducidos**: 6,7 horas de contenido enciclopédico; vocabulario de granja, hogar y temas cotidianos está poco representado.
- **Hinglish**: se transcribe en devanagari, frecuentemente con errores ortográficos.
- **Traducción al inglés**: funciona con calidad similar a la base y se queda en bucles en 3 de cada 100 clips.
- **Nombres y números**: son las categorías con peor acierto (37 % y 53 % respectivamente), por debajo del 78 % del resto de palabras.
- **Normalización no estándar**: los resultados de benchmarks usan un normalizador propio y no deben compararse con números de otros papers.
- **Usos prohibidos por el autor**: uso médico, legal o de emergencias, subtítulos sin revisión, grabación de personas sin consentimiento y diarización de hablantes.
- **Licencia Apache 2.0**: permite uso comercial, pero los avisos sobre precisión y errores siguen aplicando.
- **Un solo idioma de transcripción**: solo hindi; el resto de idiomas de Whisper no se ha ajustado ni evaluado.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi
- Hugging Face (adaptadores LoRA, 14 MB): https://huggingface.co/ai-journey-india/awaaz-whisper-small-hi-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Paper FLEURS: https://arxiv.org/abs/2205.12446
- Repositorio del proyecto Awaaz: https://github.com/bhaveshvinodpatil20/ai-journey/tree/main/07-awaaz
- Cuaderno de evaluación: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/notebooks/03_evaluation.ipynb
- Normalizador hindi: https://github.com/bhaveshvinodpatil20/ai-journey/blob/main/07-awaaz/src/normalize_hi.py
- Perfil de Raj Patil: https://github.com/rajpatil1390
- Perfil de Bhavesh Patil: https://github.com/bhaveshvinodpatil20
