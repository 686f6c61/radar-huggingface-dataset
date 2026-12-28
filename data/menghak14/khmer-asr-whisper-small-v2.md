# Menghak14/Khmer-ASR-Whisper-small-V2

## Resumen

Khmer-ASR-Whisper-small-V2 es un modelo de reconocimiento automático del habla (ASR) para jemer (khmer, codigo `km`) obtenido mediante ajuste fino completo de `openai/whisper-small`. Lo publica el usuario Menghak14 en Hugging Face bajo licencia Apache 2.0 y esta pensado para transcripcion de audio en jemer, un idioma con recursos limitados en el ecosistema ASR abierto.

El modelo resuelve el problema de la baja precision del Whisper preentrenado en jemer: segun la model card, el modelo base en modo zero-shot obtiene un CER sin espacios del 226,31 % sobre 50 clips de validacion, frente al 15,46 % del modelo ajustado en el conjunto de test. El ajuste se realizo sobre el dataset `KrorngAI/fleurs_openslr42_mpwt`, que combina Google FLEURS `km_kh`, OpenSLR SLR42 y voz de MPWT.

Con 241,7 millones de parametros, arquitectura encoder-decoder de tipo transformer (Whisper) y pesos en safetensors compatibles con `transformers`, es una opcion ligera para despliegue en produccion o en hardware de consumo, siempre que se acepte su limitacion a un unico idioma y su tamano moderado respecto a versiones mayores de Whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper small: 30 s; longitud maxima de generacion configurada en 440 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/INT8 no documentadas por el autor) |
| Idiomas soportados | jemer (km) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder disenado para tareas de voz (transcripcion y traduccion) que procesa audio de 16 kHz convertido en espectrogramas log-Mel. El ajuste fino es completo (full fine-tuning), no LoRA ni adaptadores, segun la configuracion declarada en la model card.

El entrenamiento se realizo sobre `KrorngAI/fleurs_openslr42_mpwt`, con audio remuestreado de 48 kHz a 16 kHz mono y normalizacion Unicode NFC. La configuracion indicada es: learning rate `1e-05` con schedule coseno, 200 pasos de warmup, batch efectivo de 16, 2000 pasos maximos y longitud maxima de generacion de 440 tokens. La evaluacion principal reportada emplea beam search con 5 haces y `max_new_tokens` de 436. No se documentan fases de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en jemer (khmer) a partir de audio de 16 kHz.
- Generacion de texto con decodificacion por beam search (el autor reporta resultados con `num_beams = 5`).
- Funciona como pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- Soporte de palabras segmentadas en la evaluacion (WER calculado sobre etiquetas segmentadas en jemer), aunque la metrica principal es CER sin espacios.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de audios de reuniones o entrevistas en jemer: el pipeline de `transformers` permite procesar ficheros WAV de 16 kHz y obtener texto en jemer con un CER de referencia del 15,46 % en el conjunto de test del autor.
- Subtitulado y archivado de contenido audiovisual jemer: el modelo convierte pistas de audio en transcripciones que despues pueden segmentarse en frases para subtitulos.
- Atencion al cliente y call centers en jemer: permite transcribir llamadas grabadas para analisis posterior, control de calidad o generacion de actas, aprovechando la ventana de audio de 30 s de Whisper small para dividir grabaciones largas.
- Investigacion en ASR de idiomas con pocos recursos: el modelo sirve como linea base reproducible (misma arquitectura y dataset declarados) para comparar tecnicas de ajuste fino en jemer.
- Accesibilidad y dictado: integracion en aplicaciones de dictado o lectura de notas de voz en jemer, con coste de inferencia reducido gracias a los 241,7 millones de parametros.
- Extraccion de texto para busqueda y recuperacion: transcribir archivos de audio jemer para indexarlos y hacerlos buscables en bases documentales o sistemas de gestion de conocimiento.
- Evaluacion de calidad de conjuntos de datos: usar el modelo para detectar audios mal etiquetados o con transcripciones incoherentes en corpus jemer mediante comparacion de CER.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Etapa del modelo | Metrica | Valor |
|---|---|---|
| Preentrenado zero-shot (50 clips de validacion) | Unspaced CER | 226,31 % |
| Ajustado, conjunto de test (beam search = 5) | Corpus Unspaced CER | 15,46 % |
| Ajustado, conjunto de test (beam search = 5) | Corpus Spaced CER | 15,10 % |
| Ajustado, conjunto de test (beam search = 5) | Median Sentence CER | 9,86 % |
| Ajustado, conjunto de test (beam search = 5) | Word-Segmented WER | 38,67 % |

Desglose de errores de caracteres en el split de test (jemer sin espacios): 107.472 aciertos, 10.081 sustituciones (53,2 % de los errores), 5.118 deleciones (27,0 %) e 3.760 inserciones (19,8 %). Dataset de evaluacion: `KrorngAI/fleurs_openslr42_mpwt`, split `test`. No hay comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en fp32 (241,7 M de parametros) y menos de 0,6 GB en fp16/bf16, sin contar el overhead del runtime y del pipeline de audio.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4090, A100 o H100 lo ejecutan con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 2060, RTX 3050 o superiores).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (el modelo esta marcado como `endpoints_compatible`), y potencialmente servidores compatibles con Whisper como TGI o llama.cpp/faster-whisper si se convierten los pesos, aunque el autor no documenta conversiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Tamano del repositorio en el Hub: 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khmer-ASR-Whisper-small-V2 | 241,7 M | Audio Whisper small (ventana de 30 s) | jemer | Apache 2.0 | Hugging Face (`Menghak14/Khmer-ASR-Whisper-small-V2`) |
| openai/whisper-small (base) | 244 M aprox. | Audio Whisper small (ventana de 30 s) | multilingue (99 idiomas) | MIT / Apache 2.0 segun version | Hugging Face (`openai/whisper-small`) |
| openai/whisper-medium | 769 M aprox. | Audio Whisper medium (ventana de 30 s) | multilingue | MIT / Apache 2.0 segun version | Hugging Face (`openai/whisper-medium`) |
| openai/whisper-large-v3 | 1.550 M aprox. | Audio Whisper large (ventana de 30 s) | multilingue | MIT / Apache 2.0 segun version | Hugging Face (`openai/whisper-large-v3`) |

La comparativa se limita a variantes de Whisper porque no se dispone de datos sobre otros modelos ASR especificos para jemer en la informacion proporcionada. El modelo ajustado reduce drasticamente el CER frente al zero-shot de `openai/whisper-small`, pero no se aportan comparativas frente a Whisper medium o large en jemer.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgos por acento, genero o variante dialectal del jemer; el dataset combina FLEURS, OpenSLR y MPWT, por lo que el rendimiento puede degradarse fuera de esa distribucion.
- Riesgo de alucinacion: como todo modelo de la familia Whisper, puede generar texto inventado en segmentos con ruido, silencios o audio no jemer; no se documentan mecanismos de mitigacion.
- Limitacion de idioma: el modelo esta ajustado exclusivamente para jemer (`km`); no se garantiza un comportamiento correcto en otros idiomas.
- Contexto: la ventana de audio de Whisper small es de 30 s por segmento, lo que obliga a trocear audios largos; la longitud maxima de generacion configurada es de 440 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento (`KrorngAI/fleurs_openslr42_mpwt`, FLEURS, OpenSLR SLR42 y MPWT) por si imponen restricciones adicionales no reflejadas en la licencia del modelo.
- Produccion: solo hay 0 descargas y 0 likes en el Hub en el momento de la consulta, y las metricas no estan verificadas de forma independiente; se recomienda validar con datos propios antes de desplegar.
- WER de referencia del 38,67 % sobre palabras segmentadas, notablemente peor que el CER; la precision a nivel de palabra es limitada.
- No hay informacion sobre cuantizaciones ni sobre el comportamiento con audio diferente de 16 kHz mono.

## Enlaces

- Hugging Face: https://huggingface.co/Menghak14/Khmer-ASR-Whisper-small-V2
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de entrenamiento: https://huggingface.co/datasets/KrorngAI/fleurs_openslr42_mpwt
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
