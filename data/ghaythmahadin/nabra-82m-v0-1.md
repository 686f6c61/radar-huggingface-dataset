# GhaythMahadin/Nabra-82M-v0.1

## Resumen

Nabra-82M-v0.1 es un modelo de sintesis de voz (text-to-speech) neuronal de aproximadamente 82 millones de parametros especializado en arabe estandar moderno (MSA). Lo desarrolla GhaythMahadin como un fine-tune de Kokoro-82M de hexgrad, un modelo basado en la arquitectura StyleTTS2 con decodificador ISTFTNet. Nabra adapta el modelo base a la fonetica arabe mediante un vocabulario dedicado para consonantes faringeas y un front-end de grafema a fonema especifico para arabe.

El modelo resuelve un problema concreto: los fonemizadores genericos tienden a colapsar contrastes fonemicos del arabe como ع/ء y ح/ه, degradando la naturalidad de la sintesis. Nabra asigna a las fricativas faringeas ع (ʕ) y ح (ħ) slots de embedding dedicados (ids 7 y 8 del vocabulario Kokoro), preservando esas distinciones. Genera audio a 24 kHz en mono con una unica voz femenina fija identificada como `af_msa`.

Es relevante por su tamano compacto y su orientacion a ejecucion en dispositivo: existe una conversion a MLX que funciona sin conexion en Apple Silicon e iOS, y el autor declara un factor de tiempo real inferior a 1 sobre CPU para frases tipicas. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (encoder de texto PL-BERT + predictor de prosodia + decodificador ISTFTNet) |
| Parametros totales | ~82M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe estandar moderno (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (pesos del modelo) y .pt (voicepack); no se documentan safetensors ni GGUF |
| Frecuencia de muestreo | 24 kHz, mono |
| Voces | `af_msa` (femenina, fija) |
| Vocabulario | tabla Kokoro de 178 tokens mas ʕ→7 y ħ→8 |
| Modelo base | hexgrad/Kokoro-82M |
| Tamano del repositorio | 0.3 GB |

## Arquitectura y entrenamiento

Nabra hereda la arquitectura StyleTTS2 de Kokoro-82M: un encoder de texto PL-BERT, un predictor de prosodia y un decodificador ISTFTNet que sintetiza la forma de onda. El fine-tune se realizo con una version parcheada de StyleTTS2 y anade al vocabulario Kokoro dos slots para las fricativas faringeas arabe (ع como ʕ con id 7, ح como ħ con id 8), de modo que el conjunto de simbolos usado en entrenamiento e inferencia sea identico.

El pipeline de grafema a fonema tiene cuatro etapas disenadas para mantener consistente ese conjunto de simbolos: normalizacion del texto (eliminacion de marcadores de cita y prestamos en alfabeto latino, limpieza de espacios), diacritizacion con camel-tools MLE (modelo `calima-msa-r13`) para restaurar las vocales cortas del MSA, fonemizacion con espeak-ng en arabe (ar) a IPA, y limpieza final que elimina los puntos silabicos intra-palabra de espeak (que inyectarian pausas fantasma) y los marcadores de faringealizacion y corchetes, conservando ʕ y ħ. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en arabe estandar moderno (MSA) a 24 kHz con una voz femenina natural fija (`af_msa`).
- Preservacion de contrastes fonemicos arabe gracias a los embeddings dedicados para ع (ʕ) y ح (ħ).
- Diacritizacion automatica integrada en el pipeline mediante camel-tools MLE, o aceptacion directa de texto ya vocalizado (tashkeel).
- Ejecucion en dispositivo: conversion MLX disponible para Apple Silicon e iOS mediante kokoro-ios, con diacritizacion neuronal incluida y sin dependencia de camel-tools.
- Factor de tiempo real inferior a 1 sobre CPU para frases tipicas, segun el autor.
- No soporta clonacion de voz (voz unica fija), ni canto, ni texto no arabe, ni dialectos arabes (entrenado solo en MSA).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo TTS.

## Casos de uso

- Asistentes de voz en arabe: el modelo puede generar respuestas habladas en MSA dentro de un pipeline STT → LLM → diacritizar → Nabra, adecuado por su baja latencia y su ejecucion en CPU o en dispositivo.
- Lectores de pantalla y herramientas de accesibilidad: sintesis de texto arabe a voz con prosodia natural y contraste fonemico correcto, pensada para integracion en aplicaciones de escritorio y moviles.
- Narracion de audiolibros y material de e-learning en MSA: la voz femenina fija y la salida a 24 kHz ofrecen calidad suficiente para contenido educativo narrado de forma consistente.
- Salida de voz en aplicaciones moviles sin conexion: la conversion MLX y kokoro-ios permiten sintesis totalmente offline en iPhone y Mac, util para apps que deben funcionar sin red.
- Integracion en pipelines de LLM locales en arabe: el modelo encaja como etapa final de un asistente conversacional que corre en hardware de consumo, gracias a sus 82M de parametros y al factor de tiempo real inferior a 1 en CPU.
- Generacion de avisos y locuciones automatizadas: frases cortas en MSA para sistemas de anuncios, notificaciones o interfaces de voz, donde el tamano compacto y la licencia Apache 2.0 simplifican el despliegue comercial.
- Prototipado de interfaces de voz arabe: el demo en navegador y el pipeline documentado permiten evaluar la calidad de la voz antes de integrarla en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado por el autor es un factor de tiempo real inferior a 1 sobre CPU para frases tipicas; no se ofrecen cifras de MOS, WER ni comparaciones cuantitativas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 82M de parametros el modelo es muy ligero y cabe holgadamente en cualquier GPU de consumo, aunque no se documentan cifras concretas.
- GPU recomendadas: no se especifican modelos concretos; el autor indica ejecucion en CPU con factor de tiempo real inferior a 1 y una ruta MLX para Apple Silicon.
- Cabe en GPU de consumo: si, por el tamano del modelo (82M de parametros), aunque no se detallan modelos concretos.
- Opciones de despliegue: pipeline Kokoro (fork de Oddadmix con configuracion y vocabulario arabe), conversion MLX con kokoro-ios para iOS y Apple Silicon, y demo en Hugging Face Spaces. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS de este tipo.
- Latencia y throughput: factor de tiempo real inferior a 1 en CPU para frases tipicas, segun el autor; no se aportan mas cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Voces | Licencia | Notas |
|---|---|---|---|---|---|
| Nabra-82M-v0.1 | ~82M | Arabe (MSA) | 1 fija (`af_msa`) | Apache 2.0 | Fine-tune de Kokoro-82M con vocabulario faringeo; ejecucion en dispositivo via MLX |
| hexgrad/Kokoro-82M | ~82M | Ingles y otros idiomas soportados por Kokoro | Multiples voicepacks | Apache 2.0 | Modelo base; sin adaptacion especifica al arabe ni embeddings faringeos |
| oddadmix/Nabra-82M-MLX | ~82M | Arabe (MSA) | 1 fija | no disponible en la informacion | Conversion MLX del propio Nabra para Apple Silicon e iOS; no es un modelo alternativo independiente |

No se dispone en la informacion proporcionada de datos de benchmarks que permitan comparar el rendimiento de Nabra con otras alternativas TTS en arabe.

## Limitaciones y advertencias

- Requiere entrada diacritizada (tashkeel): sin vocales cortas el fonemizador adivina mal; es necesario pasar el texto por un diacritizador (camel-tools o CATT) antes de sintetizar.
- Solo cubre arabe estandar moderno; no soporta dialectos arabes, canto ni texto no arabe.
- Voz unica fija (`af_msa`); no permite clonacion ni seleccion de hablante.
- Riesgo de errores de pronunciacion en palabras fuera del dominio MSA o en prestamos, que el normalizador elimina o simplifica.
- No se documentan sesgos especificos del dataset de entrenamiento ni evaluaciones de sesgo; al ser un fine-tune de Kokoro, puede heredar sesgos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el pipeline depende de componentes con sus propias condiciones: espeak-ng (GPL), camel-tools y el fork de Kokoro; conviene revisar la compatibilidad de licencias en produccion.
- El modelo se publica en formato .pth/.pt y requiere el fork de Kokoro con la configuracion y el vocabulario arabe; no hay pesos en safetensors ni GGUF.
- No se han publicado resultados de benchmarks ni evaluaciones subjetivas (MOS) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GhaythMahadin/Nabra-82M-v0.1
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Conversion MLX: https://huggingface.co/oddadmix/Nabra-82M-MLX
- Demo en navegador: https://huggingface.co/spaces/oddadmix/Nabra-82M-Demo
- Repositorio kokoro-ios: https://github.com/Oddadmix/kokoro-ios
- Fork de Kokoro con soporte arabe: https://github.com/Oddadmix/kokoro.git
- Kokoro original: https://github.com/hexgrad/kokoro
- Front-end G2P arabe (gist): https://gist.githubusercontent.com/Oddadmix/dc699f7942a9516ce29d4842c7aed756/raw/827b541c892a862f9ef3b44006a6e27b100d1bdd/arabic_g2p.py
- Diacritizador neuronal CATT: https://github.com/abjadai/catt
