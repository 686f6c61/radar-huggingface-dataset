# Hami23/hamnawa-ears-urdu-v4

## Resumen
Hamnawa Ears v4 es un ajuste fino de openai/whisper-large-v3-turbo para reconocimiento automatico del habla (ASR) en urdu de Pakistan, incluyendo conmutacion de codigo urdu-ingles. Lo desarrolla Hami23 como componente de reconocimiento de voz del asistente vocal pakistani Hamnawa (ہمنوا). Resuelve dos problemas concretos de Whisper en este dominio: la alta tasa de error en urdu conversacional y la tendencia del modelo base a transcribir sonidos no verbales (tos, risas, ruido ambiental) como si fueran habla.

La innovacion principal es el entrenamiento explicito para predecir silencio: con la configuracion de decodificacion incluida en el repositorio, el modelo devuelve cadena vacia en el 99,8 % de sonidos humanos no verbales y en el 92,9 % de sonidos ambientales cotidianos, sin degradar la transcripcion de habla real. Sobre FLEURS ur_pk reduce el WER del 21,95 % al 16,18 % respecto al modelo base.

El modelo tiene 808,9 millones de parametros, se distribuye en safetensors con licencia CC-BY-SA-4.0 y esta pensado para integrarse en pipelines de transformers. Es relevante ahora porque demuestra que un ajuste fino pequeno y bien dirigido puede corregir comportamientos patologicos de Whisper (alucinacion sobre no-habla, bucles de repeticion) sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el ejemplo de uso emplea float16 |
| Idiomas soportados | urdu (ur), con conmutacion de codigo urdu-ingles |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
Se trata de un ajuste fino del checkpoint openai/whisper-large-v3-turbo, un transformer encoder-decoder con atencion estandar para ASR. No se introduce ninguna modificacion arquitectonica: los cambios son de entrenamiento y de configuracion de decodificacion. El autor no detalla en la informacion disponible el numero exacto de tokens de audio usados ni la composicion precisa del dataset, aunque cita como fuentes google/fleurs, ASLP-lab/UrduSpeech y abidanoaman/unified-urdu-speech-asr.

La innovacion tecnica clave es doble. Por un lado, el modelo se entrena para emitir el token de fin de texto como primer token cuando no hay habla, algo que Whisper suprime por defecto. Por otro, el repositorio incluye un `generation_config.json` con `begin_suppress_tokens: [220]`, que habilita la opcion "allow silence" por defecto. El autor documenta que ninguna de las dos medidas funciona por separado: permitir silencio no cambia nada en el modelo base, y el entrenamiento aislado apenas reduce las transcripciones espurias porque el decodificador por defecto prohibe una salida vacia. La combinacion de ambas es la que produce el efecto. No se menciona uso de RLHF ni DPO.

## Capacidades
- Transcripcion de voz en urdu de Pakistan, tanto habla leida como conversacional.
- Manejo de conmutacion de codigo urdu-ingles, incluyendo la convencion de escribir palabras inglesas en alfabeto latino.
- Deteccion implicita de no-habla: devuelve cadena vacia ante tos, risas, suspiros, estornudos, ruido ambiental y silencio digital.
- Resistencia a bucles de repeticion: 0 de 300 clips del benchmark conversacional alcanzaron el limite de 440 tokens, frente a 20 del modelo base.
- Decodificacion greedy configurada por defecto (`num_beams=1`, `language="urdu"`, `task="transcribe"`).
- Integracion directa con el pipeline `automatic-speech-recognition` de transformers.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso
- Asistente vocal en produccion: el modelo forma parte de Hamnawa, un asistente de voz pakistani; al devolver cadena vacia ante ruidos, evita que el asistente responda a golpes, toses o television de fondo.
- Transcripcion de reuniones y llamadas en urdu conversacional: el WER del 15,13 % en habla coloquial (frente al 24,87 % del base) lo hace viable para actas automaticas de conversaciones informales.
- Subtitulado de contenido audiovisual pakistani: la resistencia a bucles de repeticion evita los subtitulos degenerados tipicos de Whisper en pasajes con musica o silencios.
- Atencion al cliente por voz: la conmutacion de codigo urdu-ingles cubre a hablantes que mezclan terminologia tecnica en ingles dentro de frases en urdu.
- Preprocesado de datasets de voz: al filtrar no-habla de forma fiable (99,8 % en sonidos humanos), sirve como etapa de limpieza en pipelines de recoleccion de corpus.
- Voice activity detection ligera por software: sustituye o complementa un VAD dedicado en entornos con recursos limitados, ya que un clip sin habla devuelve cadena vacia directamente.
- Investigacion sobre alucinacion en ASR: sirve como caso de estudio reproducible de como entrenamiento y decodificacion deben combinarse para corregir un comportamiento patologico.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Decodificacion greedy identica en todos los sistemas, BF16, sin VAD.

FLEURS ur_pk, test completo (299 enunciados, habla leida):

| Modelo | WER | CER |
|---|---|---|
| whisper-large-v3-turbo (stock) | 21,95 % | 7,66 % |
| Hamnawa Ears v4 | 16,18 % | 5,46 % |

La diferencia pareada es de -5,77 puntos de WER (IC 95 % [-6,63, -4,94]), una reduccion relativa del 26 % (1.859 a 1.370 errores de palabra sobre 8.468 palabras de referencia). El modelo comete menos errores en 207 enunciados, los mismos en 51 y mas en 41.

UrduSpeech, test conversacional (300 clips: 174 en urdu plano, 126 con conmutacion):

| Subconjunto | WER stock | WER v4 |
|---|---|---|
| Urdu plano, excluyendo clips con bucle (172) | 24,87 % | 15,13 % |
| Conmutacion, excluyendo bucles (108) | 44,04 % | 18,81 % |
| Todos los 300 clips, incluyendo bucles | 82,07 % | 16,81 % |
| Clips con bucle de repeticion | 20 / 300 | 0 / 300 |

El autor advierte que la brecha en conmutacion esta inflada por la convencion de escritura de las referencias y que la comparacion mas justa es la fila de urdu plano.

No-habla, porcentaje de clips con salida de texto (menor es mejor):

| Conjunto de prueba | Stock | Stock + allow silence | v4 | v4 + allow silence |
|---|---|---|---|---|
| VocalSound (1.200 clips) | 99,75 % | 99,75 % | 93,58 % | 0,17 % |
| ESC-50 (2.000 clips) | 99,90 % | 99,90 % | 88,65 % | 7,15 % |
| Ruido sintetico (320 clips) | 100 % | 100 % | 99,38 % | 0,00 % |

Los fallos residuales en ESC-50 se concentran en sonidos animales (19,0 %) y ruido urbano (13,2 %).

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,6 GB en float16 para los pesos (808,9 M de parametros); en la practica, con activaciones y el pipeline de transformers, conviene reservar 2-4 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier tarjeta con 4 GB o mas de VRAM.
- GPU de datacenter (A100, H100) innecesarias para inferencia individual; utiles solo para procesamiento por lotes a gran escala.
- Despliegue: transformers con pipeline `automatic-speech-recognition` (metodo documentado por el autor). No se confirma soporte explicito de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque al ser un checkpoint Whisper estandar deberia ser convertible a GGUF y otros formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requiere conservar el `generation_config.json` del repositorio para que la opcion "allow silence" quede activa por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER FLEURS ur_pk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hamnawa Ears v4 | 808,9 M | 30 s (Whisper) | 16,18 % | CC-BY-SA-4.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 30 s (Whisper) | 21,95 % | MIT (modelo base) | Hugging Face, ampliamente integrado |
| whisper-large-v3 | 1.550 M | 30 s (Whisper) | no disponible en la informacion proporcionada | MIT | Hugging Face |

La comparacion directa con whisper-large-v3 (no turbo) en urdu no esta documentada en la informacion disponible. Frente al modelo base, la ventaja de v4 no es solo el WER: la gestion del no-habla y la ausencia de bucles de repeticion son diferencias cualitativas que el modelo base no ofrece con ninguna configuracion de decodificacion.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- La licencia CC-BY-SA-4.0 impone compartir bajo la misma licencia cualquier obra derivada y exige atribucion; conviene revisar su compatibilidad antes de uso comercial propietario.
- El modelo solo cubre urdu (con mezcla de ingles); no es multilingue y no debe usarse para otros idiomas.
- Persisten fallos ante sonidos animales (19,0 %) y ruido urbano (13,2 %) en ESC-50, con salidas del tipo "اوہ اوہ اوہ".
- En 2 de 1.200 clips de VocalSound el modelo genera frases fluidas ante no-habla, un fallo mas dificil de detectar que una cadena vacia.
- La brecha frente al modelo base en habla con conmutacion de codigo esta parcialmente inflada por la convencion de escritura de las referencias; no debe citarse como mejora pura de precision.
- El autor no documenta sesgos demograficos, de acento o de genero; no hay informacion sobre la composicion de hablantes del dataset de entrenamiento.
- No se detalla el numero de tokens de entrenamiento ni si hubo validacion contra sobreajuste a los conjuntos de evaluacion.
- Requiere conservar la configuracion de decodificacion del repositorio; usar el checkpoint con la configuracion por defecto de Whisper desactiva la deteccion de silencio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Hami23/hamnawa-ears-urdu-v4
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Codigo de entrenamiento, evaluacion y asistente completo: https://github.com/Hamikha/hamnawa
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset UrduSpeech: https://huggingface.co/datasets/ASLP-lab/UrduSpeech
- Dataset unificado de voz urdu: https://huggingface.co/datasets/abidanoaman/unified-urdu-speech-asr
- Paper referenciado arXiv:2505.12969: https://arxiv.org/abs/2505.12969
- Paper referenciado arXiv:2501.11378: https://arxiv.org/abs/2501.11378
