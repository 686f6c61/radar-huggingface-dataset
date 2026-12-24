# Keiner-dev/Chotu-TTS-ES

## Resumen

Chotu-TTS-ES v0.1 es un modelo de texto a voz (TTS) en espanol latinoamericano neutro desarrollado por Keiner-dev, que adapta al castellano el modelo ingles Chotu-TTS v0.3 de KingNish (unos 0,8 millones de parametros). Su principal singularidad es el tamano extremo: los pesos cuantizados en INT8 ocupan 992.476 bytes (menos de 1 MB), generan audio a 24 kHz y funcionan integramente en CPU sin vocoder separado.

El modelo resuelve el problema de sintetizar voz en espanol en entornos con recursos muy limitados (dispositivos embebidos, navegadores, aplicaciones de escritorio ligeras) y con capacidad de streaming por fragmentos, lo que permite empezar a reproducir audio mientras se sigue generando. La arquitectura subyacente es la del modelo original (un TTS ligero con predictor de duracion y acustica mas vocoder integrado), reentrenada con 20.000 frases en espanol.

Es relevante ahora porque demuestra que es posible obtener inteligibilidad competitiva (1,13 % de error de caracteres con Whisper en INT8, frente a 1,48 % de Kokoro-82M) con dos ordenes de magnitud menos de parametros, a costa de una naturalidad inferior (UTMOS 3,27 frente a 3,56).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS ligero con predictor de duracion, modulo acustico y vocoder integrado (heredada de Chotu-TTS v0.3) |
| Parametros totales | ~0,8 millones (modelo base Chotu-TTS v0.3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por frases, sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (0,99 MB) y FP32 (3,69 MB) |
| Idiomas soportados | Espanol (pronunciacion latinoamericana general con seseo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8 y FP32) y PyTorch (.pt) para reentrenamiento |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Chotu-TTS v0.3: un sistema TTS de ~0,8 M de parametros que combina predictor de duracion, modulo acustico y vocoder, sin vocoder externo. La adaptacion al espanol se realizo mediante fine-tuning sobre el modelo base ingles. El vocoder se mantuvo sin cambios porque, segun el autor, reentrenarlo empeoraba la naturalidad.

El entrenamiento uso 20.000 frases (24,5 horas de audio) generadas de forma sintetica con Kokoro-82M (10.000 por voz, dos voces: `ef_dora` femenina y `em_alex` masculina). Los textos provienen de Tatoeba, de las transcripciones de CML-TTS y de plantillas propias con numeros, horas y dinero. La receta consta de 4.000 pasos de duracion, 4.000 de acustica y 1.000 de ajuste conjunto del predictor; en este ultimo los gradientes del vocoder no se propagaron al tono. El cliente de inferencia lee numeros, horas (`8:30`), porcentajes y simbolos de dinero, interpretando `$` como pesos.

## Capacidades

- Sintesis de voz en espanol latinoamericano neutro con dos voces (`ef_dora` femenina y `em_alex` masculina).
- Generacion de audio a 24 kHz en CPU, con pesos INT8 de menos de 1 MB.
- Streaming por fragmentos: el audio se entrega mientras se genera.
- Normalizacion de texto: lectura de numeros, horas, porcentajes y cantidades de dinero.
- Conversion de texto a fonemas integrada en el cliente (mediante `phonemizer-fork` y espeak-ng).
- Inferencia en 1 hilo de CPU con latencias de arranque de 9-10 ms.
- No soporta clonacion de voz, control de velocidad ni control de tono.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje generativo).

## Casos de uso

- Sistemas de megafonia y avisos en dispositivos embebidos: el modelo cabe en menos de 1 MB y corre en CPU sin GPU, por lo que puede integrarse en Raspberry Pi, routers o paneles industriales para anuncios dinamicos de estado.
- Lectura de notificaciones en aplicaciones de escritorio o moviles: con 9 ms hasta el primer audio y streaming por fragmentos, se puede leer en voz alta un mensaje entrante casi instantaneamente sin bloquear la interfaz.
- Asistentes de voz offline en navegador o WebAssembly: al ser ONNX y de tamano minimo, es viable empaquetarlo en una aplicacion web o extension sin servidor de inferencia.
- Accesibilidad para personas con discapacidad visual: lectura de contenido textual (articulos, correos, resultados) en espanol con normalizacion de numeros y horas, sin depender de servicios en la nube.
- Anuncios de comercio electronico y logistica: lectura de pedidos, importes y horarios de entrega ("Tu pedido llega a las 8:30") gracias al soporte nativo de horas y simbolos de dinero.
- Pruebas automatizadas de sistemas de atencion al cliente: generacion rapida (57x tiempo real en INT8) de locuciones de prueba para validar flujos IVR o call centers sin coste de sintesis humana.
- Kioscos interactivos y terminales de informacion: sintesis local de respuestas en entornos con conectividad limitada o requisitos de privacidad, al no enviar texto a servicios externos.

## Benchmarks y rendimiento

Evaluacion sobre 100 frases no usadas en entrenamiento, con las dos voces:

| Modelo | UTMOS (mas es mejor) | Error de caracteres, Whisper (menos es mejor) |
|---|---|---|
| Kokoro-82M (referencia) | 3,56 | 1,48 % |
| Chotu-TTS-ES INT8 | 3,27 | 1,13 % |
| Chotu-TTS-ES FP32 | 3,36 | 1,11 % |

Por voz (INT8): `em_alex` 3,40 y `ef_dora` 3,14. Las metricas son automaticas; no se ha realizado una prueba de escucha formal.

Velocidad medida en un AMD Ryzen 5 5600H con 24 GB de RAM DDR4 y Windows 11, solo CPU y 1 hilo:

| Version | Empieza a hablar en | Velocidad | Generar 6 s de audio |
|---|---|---|---|
| INT8 (0,99 MB) | 9 ms | 57x tiempo real | ~0,11 s |
| FP32 (3,69 MB) | 10 ms | 52x tiempo real | ~0,12 s |

Medianas de 80 sintesis por version (5 frases, 2 voces, 8 repeticiones) con el modelo ya cargado, incluyendo la conversion de texto a fonemas.

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU). Los pesos ocupan 0,99 MB en INT8 y 3,69 MB en FP32.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU x86 o ARM moderna.
- Cabe en cualquier GPU consumer, aunque no es necesario usarla.
- Opciones de despliegue: `onnxruntime` (recomendado por el autor), con cliente Python `chotu_tts_es.py`; las dependencias son `onnxruntime`, `numpy`, `huggingface-hub`, `misaki`, `phonemizer-fork`, `espeakng-loader` y `num2words`.
- Latencia y throughput: 9-10 ms hasta el primer audio y 52-57x tiempo real en un Ryzen 5 5600H con 1 hilo; en hardware mas modesto el rendimiento sera menor pero sigue siendo viable en tiempo real.
- Memoria RAM: el modelo es despreciable; el consumo dominado por el runtime de ONNX y las dependencias de fonemizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento (UTMOS / CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chotu-TTS-ES v0.1 | ~0,8 M | TTS por frases; ONNX | 3,27-3,36 / 1,11-1,13 % | Apache 2.0 | Hugging Face |
| Kokoro-82M | 82 M | TTS; PyTorch/ONNX | 3,56 / 1,48 % | Apache 2.0 | Hugging Face |
| Chotu-TTS v0.3 (base) | ~0,8 M | TTS; ONNX/PyTorch | No disponible (ingles) | Apache 2.0 | Hugging Face |

Chotu-TTS-ES sacrifica naturalidad frente a Kokoro-82M (UTMOS 3,27 frente a 3,56) pero mejora la inteligibilidad medida por Whisper (1,13 % frente a 1,48 %) con un modelo unas 100 veces menor. Frente a su modelo base, la ventaja es el soporte de espanol y la normalizacion de numeros, horas y dinero.

## Limitaciones y advertencias

- Solo espanol y solo dos voces; no clona voces ni permite controlar velocidad o tono.
- No imita acentos regionales: usa pronunciacion latinoamericana general con seseo.
- Puede fallar con nombres extranjeros, siglas y ortografia antigua.
- Primera version: el autor advierte de que en algunos momentos suena algo robotica.
- Riesgo de alucinacion acustica o pronunciaciones erroneas en texto no visto; no hay validacion formal de escucha, solo metricas automaticas.
- La conversion de texto a fonemas usa `phonemizer-fork` y espeak-ng con licencia GPL-3.0; no afecta a los pesos (Apache 2.0), pero debe tenerse en cuenta si se distribuye una aplicacion que los incluya.
- Es voz sintetica: no debe usarse para suplantar a personas y conviene avisar al oyente cuando corresponda.
- El repo figura con 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin adopcion publica verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Keiner-dev/Chotu-TTS-ES
- Modelo base Chotu-TTS v0.3: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Codigo de entrenamiento del modelo original: https://github.com/KingNish24/chotu-tts
- Redistribucion y cliente Python base: https://huggingface.co/Zhu-FaceOnLive/Chotu-TTS-v0.3
- Kokoro-82M (voces de referencia): https://huggingface.co/hexgrad/Kokoro-82M
- Dataset CML-TTS: https://huggingface.co/datasets/freds0/cml_tts_dataset_spanish
- Tatoeba: https://tatoeba.org
