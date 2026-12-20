# Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2

## Resumen

El modelo `Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2` es un ajuste fino de `openai/whisper-large-v3-turbo` especializado en reconocimiento automatico del habla (ASR) para breton, con soporte secundario de frances. Lo publica el usuario de Hugging Face "Bretagne" y esta pensado para transcribir audio en breton estandar, incluyendo grabaciones con ruido de fondo y audio sintetico generado a partir de textos de Wikipedia en breton.

Se trata de una version intermedia: el autor indica explicitamente que no pudo aplicar la receta completa prevista y que este checkpoint debe considerarse un paso previo a una version final. El entrenamiento cubre aproximadamente 1500 horas vistas, con unas 300 horas de audio en breton (122 horas anotadas mas 120 horas sinteticas y datos de precalentamiento en gales y cornualles), mas 12 horas de frances (FLEURS) y 6 horas de musica instrumental (MUSAN). El modelo tiene 784.432.640 parametros, se distribuye bajo licencia Apache 2.0 en formato safetensors y ONNX, y ocupa 3,0 GB en el repositorio.

Su relevancia radica en que el breton es una lengua de bajos recursos con muy pocos modelos ASR publicos de calidad; este checkpoint ofrece una alternativa abierta, con soporte de timestamps y versiones cuantizadas en 8 bits para faster-whisper/CTranslate2 y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, base `openai/whisper-large-v3-turbo`) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (estandar de Whisper); audio largo mediante segmentacion |
| Tipos de cuantizacion | 8 bits para faster-whisper/CTranslate2 y ONNX (ademas de pesos completos en safetensors) |
| Idiomas soportados | Breton (`br`) y frances (`fr`); vocabulario reducido por trimming a estos dos idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3-turbo de OpenAI: un transformer encoder-decoder para ASR con ventana de 30 segundos por segmento, adaptado mediante ajuste fino. El vocabulario se redujo mediante la tecnica de trimming para conservar unicamente los tokens de breton y frances, lo que reduce el tamano del modelo respecto al original.

El entrenamiento parte de `openai/whisper-large-v3-turbo` con batch efectivo 32, tasa de aprendizaje maxima 1e-5 con decaimiento coseno hasta 1e-6, precalentamiento de 66 pasos, optimizador AdamW (beta 0,9 y 0,98; eps 1e-6; weight decay 0,01; clipping de gradiente 1,0), precision bf16 con pesos maestros en fp32, semilla 42 y 5 epocas (4 mezcladas y 1 en curriculum), con un volumen total visto de aproximadamente 1500 horas. El curriculum consta de: precalentamiento en gales y cornualles (token `<|cy|>`, una pasada), 4 epocas con mezcla de datos dialectales, estandar, sinteticos, frances y musica, y una quinta epoca en curriculum dialectal, sintetico y estandar. Los datos incluyen 122 horas anotadas en breton, 120 horas sinteticas de Wikipedia en breton, 12 horas de frances (FLEURS) y 6 horas de musica sin letra (MUSAN). Se aplicaron tecnicas de aumento: concatenacion de clips cortos, timestamps en el 35 % de los ejemplos, texto previo como prompt (`<|startofprev|>`, hasta 200 tokens) en el 40 % de las fuentes continuas y SpecAugment ligero (0,05 x 10) desde la segunda epoca. No se menciona RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en breton estandar y frances.
- Soporte de timestamps a nivel de segmento (`return_timestamps=True`) y a nivel de palabra (`return_timestamps="word"`).
- Manejo de audio largo mediante segmentacion y generacion con `condition_on_prev_tokens=False`.
- Robustez ante ruido de fondo (perros, risas, llanto, ruido de transporte) gracias al aumento con audios ruidosos.
- Deteccion de cambio de idioma breton-frances y capacidad de no transcribir musica instrumental (entrenado con MUSAN).
- Generacion de subtitulos mediante el script `sous_titres.py` incluido en el repositorio.
- No dispone de tool calling, capacidades de agente, vision ni modo de razonamiento: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de archivos de audio en breton para medios de comunicacion o radios locales: el modelo cubre 30 s por segmento con timestamps y puede procesar horas de audio mediante segmentacion, lo que permite generar transcripciones y subtitulos de programas.
- Subtitulado automatico de videos en breton: el script `sous_titres.py` y el soporte de timestamps a nivel de palabra permiten generar archivos de subtitulos sincronizados para plataformas de video.
- Archivado y digitalizacion de fondos orales en breton: grabaciones historicas o entrevistas dialectales pueden transcribirse, aunque el autor advierte que el modelo esta optimizado para breton estandar y puede rendir peor en variantes dialectales.
- Investigacion linguistica y corpus: la salida con timestamps y el soporte de cambio de idioma breton-frances facilitan la construccion de corpus anotados y el analisis de fenomenos de contacto de lenguas.
- Atencion al ciudadano en breton: integrado en un pipeline de ASR con transformers o faster-whisper, puede transcribir consultas orales en breton para su posterior procesamiento por un sistema de gestion.
- Generacion de datos sinteticos y aumento de corpus: el modelo puede transcribir audio sintetico o ruidoso para validar pipelines de entrenamiento de otros modelos ASR en lenguas de bajos recursos.
- Despliegue en entornos con recursos limitados: las versiones cuantizadas en 8 bits para ONNX y faster-whisper/CTranslate2 permiten ejecutar la transcripcion en CPU o GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 784 millones de parametros; en fp16 requiere aproximadamente 1,6 GB de pesos mas overhead de activaciones, por lo que cabe en GPUs consumer con 4-6 GB de VRAM. En cuantizacion de 8 bits (ONNX o CTranslate2) el requisito baja a aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, GTX 1660) para fp16; A100, H100 o RTX 4090 para procesamiento por lotes de alto volumen.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 4 GB o mas; tambien puede ejecutarse en CPU con las versiones cuantizadas.
- Opciones de despliegue: transformers (opcion mas precisa, GPU recomendada), faster-whisper/CTranslate2 (8 bits), ONNX Runtime, y potencialmente llama.cpp/Ollama no aplican porque no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2 | 784 M | 30 s por segmento | br, fr | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v1 | no disponible | 30 s por segmento | br, fr | Apache 2.0 | Hugging Face |

La version v2 amplia la v1 con unas 40 horas adicionales de audio transcrito, 120 horas sinteticas y aumento de ruido, y reduce el vocabulario a breton y frances. Frente al Whisper large-v3-turbo original, este ajuste sacrifica cobertura multilingue a cambio de especializacion en breton.

## Limitaciones y advertencias

- Es una version intermedia: el autor indica que no pudo aplicar la receta completa y que este checkpoint no es la version final prevista.
- Optimizado para breton estandar: puede rendir peor en variantes de ortografia del breton dialectal.
- Riesgo de alucinacion y bucles en audio largo si se mantiene el contexto de la ventana previa; el autor recomienda `condition_on_prev_tokens=False` y `repetition_penalty=1.2`.
- Ventana de 30 segundos por segmento: el audio largo requiere segmentacion y generacion iterativa.
- Vocabulario reducido a breton y frances: no transcribe otros idiomas.
- Sin datos de benchmarks publicados, por lo que el rendimiento cuantitativo frente a alternativas no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de OpenAI y se heredan sus condiciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Version anterior v1: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v1
- Dataset Komzeras: https://huggingface.co/datasets/Bretagne/Komzeras
- Dataset Banque_Sonore_Dialectes_Bretons: https://huggingface.co/datasets/Bretagne/Banque_Sonore_Dialectes_Bretons
- Dataset Komzou: https://huggingface.co/datasets/Bretagne/Komzou
- Dataset Treuzskrivyarduriou_30s: https://huggingface.co/datasets/Bretagne/Treuzskrivyarduriou_30s
- Dataset commonvoice_brythonic: https://huggingface.co/datasets/Bretagne/commonvoice_brythonic
- Documentacion de HF Jobs: https://huggingface.co/docs/hub/jobs
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
