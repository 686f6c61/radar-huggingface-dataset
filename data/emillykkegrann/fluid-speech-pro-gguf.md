# emillykkegrann/fluid-speech-pro-GGUF

## Resumen

Fluid Speech Pro es un modelo de reconocimiento automático del habla (ASR) desarrollado por FluidVoice, construido sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra. El repositorio que nos ocupa, `emillykkegrann/fluid-speech-pro-GGUF`, no es el modelo original sino una cuantización q4_k del mismo, publicada por un tercero para que la herramienta Codictate pueda ejecutar Fluid Speech Pro mediante parakeet.cpp con un fichero más pequeño y sin depender de que el repositorio upstream permanezca inalterado.

El modelo cuenta con 627.090.582 parámetros (aproximadamente 0,63 mil millones) y está orientado a transcripción multilingüe en 25 idiomas europeos, entre ellos español, inglés, francés, alemán, italiano, portugués, neerlandés, polaco y las lenguas nórdicas y bálticas. Su relevancia práctica radica en que ofrece una alternativa ligera, cuantizada a 4 bits y ejecutable en local mediante el runtime parakeet.cpp, lo que facilita su integración en aplicaciones de dictado y transcripción sin depender de servicios en la nube.

La licencia es CC BY 4.0, lo que permite uso comercial con atribución. Es importante subrayar que esta ficha describe una cuantización: no se ha entrenado ni ajustado nada respecto al modelo original, y las capacidades, sesgos y limitaciones heredan directamente las del modelo base de FluidVoice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (FastConformer TDT), según el modelo base de NVIDIA Parakeet TDT 0.6B v3 |
| Parametros totales | 627.090.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_k (este repo); el repo base ofrece f32 |
| Idiomas soportados | bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk (25 idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (675.201.184 bytes para el fichero q4_k) |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, un modelo ASR basado en la familia Parakeet con decodificación TDT (Token-and-Duration Transducer), una variante de los transductores que predice conjuntamente tokens y duraciones para mejorar la eficiencia de decodificación. FluidVoice lo combina con Moondream Parakeet Ultra como base adicional. Esta ficha corresponde a una cuantización q4_k realizada con `parakeet-cli quantize` de parakeet.cpp v0.6.1 sobre el fichero `fluid-speech-pro-f32.gguf` del repositorio `FluidVoice-Labs/fluid-speech-pro-gguf` en la revisión `fee970d9ac83f6d236632d39b67cbec12f5a9020`.

No se ha entrenado ni ajustado ningún parámetro: la model card indica explícitamente que "nothing was trained or fine-tuned". Por tanto, los detalles de composición del dataset, número de tokens de entrenamiento, uso de RLHF o DPO y demás decisiones de entrenamiento corresponden al modelo original de FluidVoice y no se detallan en la información disponible. Cabe señalar que, al igual que las compilaciones GGUF propias de FluidVoice, esta cuantización no incluye el bloque extra de "clean mode" del modelo.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 25 idiomas europeos.
- Soporte multilingüe amplio: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano.
- Ejecución local mediante parakeet.cpp, sin dependencia de servicios en la nube.
- Cuantización a 4 bits que reduce el tamaño del fichero a unos 675 MB.
- Integración con la herramienta Codictate para dictado.
- No se documenta soporte de tool calling, agentes, visión, audio más allá del ASR ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en el escritorio: Codictate emplea este GGUF con parakeet.cpp para transcribir la voz del usuario en local, aprovechando el tamaño reducido del fichero cuantizado.
- Transcripción de reuniones multilingües: el soporte de 25 idiomas permite procesar grabaciones de equipos europeos sin cambiar de modelo por idioma.
- Subtitulado de contenido audiovisual: genera transcripciones de audio para vídeos en cualquiera de los idiomas soportados y sirve como paso previo a la traducción.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real para personas con dificultades de escritura, ejecutable en hardware modesto.
- Procesamiento de notas de voz: transcripción por lotes de mensajes de voz o entrevistas en un pipeline local sin enviar audio a terceros.
- Asistentes de voz en local: integración como módulo ASR en asistentes domésticos o embebidos donde la privacidad y la latencia importan, gracias al formato GGUF y al runtime parakeet.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero q4_k ocupa unos 675 MB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 2-4 GB de VRAM libre, aunque no se detallan requisitos oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU moderna de consumo (por ejemplo, gama RTX xx60 o superior) debería ser suficiente, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs con al menos 2 GB de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: parakeet.cpp (runtime para el que se construyó esta cuantización) y la herramienta Codictate. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Fluid Speech Pro q4_k (este repo) | 627 M | no disponible | 25 | CC BY 4.0 | GGUF q4_k |
| Fluid Speech Pro f32 (base) | 627 M | no disponible | 25 | CC BY 4.0 | GGUF f32 |
| NVIDIA Parakeet TDT 0.6B v3 | ~600 M | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparativa se limita a tamaño, formato y licencia.

## Limitaciones y advertencias

- Es una cuantización q4_k, no el modelo original: puede haber una pérdida de precisión en la transcripción respecto al fichero f32, aunque no se cuantifica en la información disponible.
- No incluye el bloque extra de "clean mode" del modelo, igual que las compilaciones GGUF oficiales de FluidVoice.
- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de errores de transcripción (sustituciones, omisiones) especialmente en audio con ruido, acentos marcados o idiomas con menos datos.
- La licencia CC BY 4.0 exige atribución a FluidVoice, NVIDIA y Moondream; el uso comercial está permitido con esa condición.
- Dependencia de un runtime específico (parakeet.cpp) y de la herramienta Codictate; no se garantiza compatibilidad con otros motores de inferencia.
- Repositorio de terceros con 0 descargas y 0 likes: conviene verificar la integridad del fichero mediante el sha256 indicado (`b903c2e271de38a7275561ec782bf653a846eb6f4b06c5f6aa437958c50d2fae`) antes de usarlo en producción.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/emillykkegrann/fluid-speech-pro-GGUF
- Modelo original de FluidVoice: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Repositorio GGUF base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-gguf
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- parakeet.cpp: https://github.com/mudler/parakeet.cpp
- Codictate: https://github.com/EmilLykke/codictate
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
