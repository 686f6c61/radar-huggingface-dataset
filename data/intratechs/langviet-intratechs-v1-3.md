# intratechs/langviet-intratechs-v1.3

## Resumen

LangViet Intratechs v1.3 es un sistema de sintesis de voz (text-to-speech, TTS) en vietnamita desarrollado por intratechs, disenado para ejecutarse localmente en dispositivos moviles (iPhone y Android) mediante ONNX Runtime, sin enviar texto ni audio a servidores externos. El modelo se distribuye como un paquete de archivos ONNX cuantizados a 8 bits, con un tamano de repositorio de 0,3 GB.

Se trata de un modelo derivado: el componente de generacion de codigos de audio procede de VieNeu-TTS v3 Turbo (de Pham Nguyen Ngoc Bao) y el decodificador de audio de MOSS-Audio-Tokenizer-Nano de OpenMOSS-Team. El diccionario de conversion de texto a fonemas proviene de sea-g2p.

Su relevancia radica en que cubre el nicho de TTS vietnamita on-device con clonacion de voz a partir de muestras cortas (5 a 15 segundos), control emocional mediante 14 etiquetas y salida a 48 kHz mono, todo con un consumo de memoria inferior a 800 MB en telefonos de gama alta y media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline TTS basado en tokenizador de audio MOSS y modelo generativo de codigos de audio; empaquetado en ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos comprimidos a 8 bits; tabla de embeddings en float16 (`heads.bin`) |
| Idiomas soportados | Vietnamita (vi); el diccionario de conversion incluye tambien ingles |
| Licencia | `langviet` (licencia personalizada, ver `LICENSE.md`) |
| Formato de pesos | ONNX (`prefill.onnx`, `step.onnx`, `frame.onnx`, `decoder.onnx`, `speaker.onnx`) mas datos binarios (`backbone.data`, `decoder.data`, `heads.bin`, `words.bin`) |

## Arquitectura y entrenamiento

El paquete se compone de varios modulos ONNX encadenados: un modulo de generacion de codigos de audio a partir de fonemas (`prefill.onnx`, `step.onnx`, `frame.onnx` con `backbone.data`), un decodificador que convierte codigos de audio en forma de onda (`decoder.onnx` con `decoder.data`), un extractor de caracteristicas de voz a partir de una muestra de referencia (`speaker.onnx`) y un diccionario de conversion de texto a fonemas para vietnamita e ingles (`words.bin`, procedente de sea-g2p).

El modelo se presenta como un ajuste fino sobre VieNeu-TTS v3 Turbo, con el decodificador de audio tomado de MOSS-Audio-Tokenizer-Nano. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es el empaquetado para inferencia on-device con ONNX Runtime y pesos cuantizados a 8 bits, lo que permite ejecutar el pipeline completo en telefonos moviles con un pico de memoria de 599 a 768 MB.

## Capacidades

- Sintesis de voz en vietnamita con salida a 48 kHz y un solo canal (mono).
- Control emocional mediante 14 etiquetas colocadas al inicio de la frase (por ejemplo, una etiqueta de emocion seguida del texto).
- Clonacion de voz a partir de una muestra de grabacion de 5 a 15 segundos, usando `speaker.onnx`.
- Conversion de texto a fonemas para vietnamita e ingles mediante el diccionario `words.bin`.
- Ejecucion completamente local en iPhone y Android mediante ONNX Runtime, sin conexion a red.
- No se indica soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de noticias y articulos en aplicaciones moviles: el modelo sintetiza frases de 2 a 3,5 segundos en 0,35 a 0,6 segundos en un iPhone 15 Pro Max, lo que permite lectura en tiempo real sin latencia perceptible.
- Asistentes de accesibilidad para personas con discapacidad visual: al ejecutarse on-device con menos de 800 MB de memoria, puede integrarse en lectores de pantalla sin depender de conectividad.
- Audiolibros y contenido narrado: la clonacion de voz con muestras de 5 a 15 segundos permite generar narraciones con la voz del propio usuario o de un locutor con consentimiento.
- Aplicaciones de aprendizaje de idiomas: el diccionario de texto a fonemas para vietnamita e ingles y las etiquetas emocionales permiten practicar pronunciacion y entonacion.
- Sistemas de navegacion y avisos por voz en vehiculos o dispositivos sin conexion: la inferencia local evita enviar texto o audio a servidores externos, lo que reduce la exposicion de datos.
- Integracion en aplicaciones de mensajeria o chatbots para respuesta por voz: la salida a 48 kHz mono es adecuada para reproduccion en altavoces de movil y auriculares.
- Prototipado de interfaces conversacionales en vietnamita: el empaquetado ONNX facilita el despliegue en entornos de desarrollo sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye mediciones de latencia y memoria en dos dispositivos:

| Dispositivo | Frase de 2 a 3,5 segundos | Memoria pico |
|---|---|---|
| iPhone 15 Pro Max | 0,35 a 0,6 segundos | 599 MB |
| Galaxy S20 Ultra | 1,1 a 2,0 segundos | 768 MB |

## Requisitos de hardware

- Memoria pico en inferencia: 599 MB en iPhone 15 Pro Max y 768 MB en Galaxy S20 Ultra, segun las mediciones del autor.
- Tamano del repositorio: 0,3 GB, con pesos cuantizados a 8 bits.
- Dispositivos objetivo: telefonos moviles iPhone y Android con soporte de ONNX Runtime.
- No se indican requisitos de GPU de escritorio ni recomendaciones de A100, H100 o RTX 4090; el enfoque es on-device.
- Opciones de despliegue: ONNX Runtime en iOS y Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este pipeline TTS.
- Latencia: 0,35 a 0,6 segundos por frase de 2 a 3,5 segundos en iPhone 15 Pro Max; 1,1 a 2,0 segundos en Galaxy S20 Ultra.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| LangViet Intratechs v1.3 | TTS con clonacion de voz | Vietnamita (y diccionario ingles) | `langviet` (personalizada) | ONNX on-device | 48 kHz mono, 14 etiquetas emocionales, 599-768 MB pico |
| VieNeu-TTS v3 Turbo | TTS | Vietnamita | No disponible | No disponible | Modelo base del que deriva este ajuste |
| MOSS-Audio-Tokenizer-Nano | Tokenizador/decodificador de audio | No disponible | No disponible | ONNX | Componente decodificador usado en este paquete |

No se dispone de datos de parametros, contexto ni benchmarks para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La clonacion de voz solo debe usarse con la propia voz del usuario o con consentimiento explicito de la persona grabada, segun indica el autor.
- La licencia `langviet` es personalizada; es necesario revisar `LICENSE.md` y `NOTICE` antes de cualquier uso comercial.
- El modelo esta orientado exclusivamente al vietnamita; el diccionario incluye ingles para conversion de texto a fonemas, pero no se indica soporte de sintesis en otros idiomas.
- No se dispone de informacion sobre sesgos, tasas de alucinacion o fidelidad fonetica en condiciones de ruido.
- El rendimiento depende del dispositivo: la latencia en Galaxy S20 Ultra (1,1 a 2,0 segundos) es entre 3 y 4 veces mayor que en iPhone 15 Pro Max.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publica.
- No se especifican limitaciones de longitud de texto de entrada ni de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/intratechs/langviet-intratechs-v1.3
- Modelo base (TTS): https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Modelo base (tokenizador de audio): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Licencia y avisos: archivos `LICENSE.md` y `NOTICE` en el repositorio de Hugging Face
