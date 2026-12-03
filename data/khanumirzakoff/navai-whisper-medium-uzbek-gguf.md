# KhanUmirzakoff/navai-whisper-medium-uzbek-gguf

## Resumen

navai-whisper-medium-uzbek-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla navai-uz/whisper-medium-uzbek, un ajuste fino de OpenAI Whisper Medium especializado en uzbeko. Lo publica el usuario KhanUmirzakoff con el objetivo declarado de alimentar la aplicación de dictado Shivir, y está pensado para su uso con el motor de inferencia transcribe.cpp. No introduce entrenamiento nuevo: solo cambia el formato y la cuantización de los pesos originales.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper Medium, con 763.874.400 parámetros, y se distribuye cuantizado en Q8_0 dentro de un único fichero GGUF de unos 831 MB (el repositorio completo ocupa 0,8 GB). La licencia es Apache-2.0, heredada del modelo base, lo que permite uso comercial con atribución.

Su relevancia es de nicho pero clara: el uzbeko es un idioma con poca cobertura en los modelos ASR multilingües, y esta variante ofrece una ruta práctica para integrar transcripción en uzbeko en aplicaciones de escritorio o locales mediante un runtime ligero en C++ (transcribe.cpp), sin depender de PyTorch ni de infraestructura GPU pesada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Medium) |
| Parametros totales | 763.874.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | Q8_0 (unica publicada en el repo) |
| Idiomas soportados | uzbeko (uz) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (origen en safetensors) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Medium: un transformer encoder-decoder con atención estándar, entrenado originalmente por OpenAI para transcripción y traducción de voz. Este repositorio no entrena nada; toma el ajuste fino navai-uz/whisper-medium-uzbek (del que no se detallan en la información disponible ni el volumen de datos, ni la composición del dataset, ni si hubo RLHF) y lo convierte a GGUF mediante el script `convert-whisper.py` de transcribe.cpp, para después cuantizarlo a Q8_0 con `transcribe-quantize`.

Los ficheros auxiliares que el ajuste fino no incluía (`tokenizer.json`, `preprocessor_config.json`, `generation_config.json`) se tomaron de openai/whisper-medium, del que deriva el modelo. La innovación técnica aquí es puramente de empaquetado y despliegue: formato GGUF de un solo fichero con checksum sha256 publicado, optimizado para un runtime C++ ligero. La model card advierte además de una decisión de decodificación relevante: forzar el idioma a uzbeko (la autodetección es poco fiable) y desactivar los tokens de timestamp, porque en el conjunto de desarrollo FLEURS uz la decodificación con timestamps llegó a costar hasta 16 puntos de WER en estos ajustes finos.

## Capacidades

- Reconocimiento automático del habla (ASR) en uzbeko, con salida de texto transcrito.
- Transcripción de audio de hasta 30 segundos por ventana, según la arquitectura Whisper.
- Decodificación forzada al idioma uzbeko; no se recomienda el modo de autodetección de idioma.
- Modo de decodificación sin tokens de timestamp, que la model card identifica como el de mejor WER.
- No soporta tool calling ni function calling.
- No está orientado a razonamiento multi-paso ni a uso como agente.
- No tiene capacidades de visión, audio generativo ni texto general: es exclusivamente ASR.
- Multilingüismo: únicamente uzbeko según los metadatos del repositorio.

## Casos de uso

- Dictado por voz en uzbeko: integrado en la aplicación Shivir mediante transcribe.cpp, el modelo convierte voz a texto en local sin depender de servicios en la nube, lo que encaja con su empaquetado GGUF y su runtime C++.
- Transcripción de reuniones y notas de voz: para audio en uzbeko de hasta 30 segundos por segmento, que se pueden concatenar con solapamiento para cubrir grabaciones más largas.
- Subtitulado de contenido en uzbeko: aunque la model card recomienda desactivar los timestamps por precisión, para subtitulado de grano grueso se puede segmentar el audio manualmente y transcribir cada bloque.
- Archivado y búsqueda de grabaciones: convertir entrevistas o llamadas en uzbeko a texto indexable para búsqueda posterior, aprovechando que el modelo corre en hardware modesto.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios uzbekoparlantes en herramientas de escritorio, con despliegue local que evita enviar audio a terceros.
- Investigación lingüística y creación de corpus: generación de transcripciones preliminares en uzbeko para revisión humana, dado que el modelo está ajustado específicamente a ese idioma frente a Whisper Medium genérico.
- Prototipado de pipelines ASR en producción: al ser un único fichero GGUF con checksum, se integra fácilmente en contenedores y flujos de CI para pruebas de regresión de calidad de transcripción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona cualitativamente que, en FLEURS uz dev, la decodificación con timestamps llegó a costar hasta 16 puntos de WER en estos ajustes finos, sin aportar cifras absolutas de WER.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa unos 831 MB; la inferencia requiere aproximadamente 1-1,5 GB de memoria, aunque la cifra exacta no está publicada.
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs con 4 GB o menos.
- Puede ejecutarse en CPU: transcribe.cpp es un runtime C++ ligero, y el tamaño del modelo lo hace viable sin acelerador.
- Opciones de despliegue: transcribe.cpp es el runtime de referencia; al ser GGUF, también puede cargarse con implementaciones compatibles de whisper.cpp, aunque la model card solo valida transcribe.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| navai-whisper-medium-uzbek-gguf | 763,9 M | uzbeko | GGUF Q8_0 | Apache-2.0 | Este modelo; ajuste fino para uzbeko, runtime C++ |
| navai-uz/whisper-medium-uzbek | 763,9 M | uzbeko | safetensors | Apache-2.0 | Modelo base del que deriva; requiere stack PyTorch |
| openai/whisper-medium | 769 M | multilingüe (incluye uz) | safetensors / GGUF | Apache-2.0 | Modelo original; cobertura de uzbeko mucho menor |
| openai/whisper-large-v3 | 1.550 M | multilingüe | safetensors / GGUF | Apache-2.0 | Mayor tamaño y calidad general, pero sin ajuste específico a uzbeko |

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del ajuste fino original, del que no se detalla el dataset de entrenamiento.
- La autodetección de idioma es poco fiable; hay que forzar `uz` en la decodificación o la calidad cae.
- La decodificación con tokens de timestamp degrada el WER (hasta 16 puntos en FLEURS uz dev según la model card); conviene desactivarla.
- Riesgo de alucinación típico de Whisper: en audio con ruido, silencios largos o habla no uzbeka puede generar texto inventado.
- Ventana de audio de 30 segundos por segmento; audios más largos requieren segmentación externa.
- Solo cubre uzbeko; no es un modelo multilingüe útil fuera de ese idioma.
- Licencia Apache-2.0: permite uso comercial, pero exige mantener la atribución a los autores originales y el aviso de cambios (§4b), tal como indica la model card.
- Solo se publica la cuantización Q8_0; no hay variantes Q4/Q5 para reducir aún más el consumo de memoria.
- El ecosistema de validación es limitado: la model card solo garantiza el funcionamiento con transcribe.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KhanUmirzakoff/navai-whisper-medium-uzbek-gguf
- Modelo base: https://huggingface.co/navai-uz/whisper-medium-uzbek
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-medium
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
