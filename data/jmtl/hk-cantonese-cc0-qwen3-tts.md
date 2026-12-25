# jmtl/hk-cantonese-cc0-qwen3-tts

## Resumen

hk-cantonese-cc0-qwen3-tts es un adaptador LoRA (PEFT) para el modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, desarrollado por el usuario jmtl. Su proposito es dotar al modelo base de una voz femenina de cantonés de Hong Kong, manteniendo la capacidad multilingue del modelo original. La version actual es la v0.0.6 (25 de diciembre de 2026) y el repositorio ocupa 0,3 GB en formato safetensors.

La relevancia de este adaptador radica en que el cantonés (yue) es una lengua con relativamente pocos recursos en sistemas de sintesis de voz (TTS) de codigo abierto. El adaptador se entrena sobre el dataset JackyHoCL/common_voice_22_yue y se distribuye con licencia Apache 2.0, lo que facilita su integracion en aplicaciones comerciales y de investigacion.

El modelo base Qwen3-TTS-12Hz-1.7B-Base tiene 1.700 millones de parametros y una frecuencia de muestreo de 12 Hz en la representacion de tokens de audio. El adaptador anade una fila de idioma nueva, `cmn` (mandarin), y conserva el resto de pesos de la v0.0.5 sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-TTS-12Hz-1.7B-Base (text-to-speech) |
| Parametros totales | 1.700 millones (modelo base); parametros del adaptador LoRA: no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (TTS; se recomienda mantener cada fragmento por debajo de ~10 s de audio) |
| Tipos de cuantizacion | GGUF 8-bit y GGUF 4-bit (disponibles en repositorio GGUF separado) |
| Idiomas soportados | yue (cantonés), zh/cmn (mandarin), en, ko, de, fr, ru, es, ja, pt, it |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF 8-bit y 4-bit en repositorio separado |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre el modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, que pertenece a la familia Qwen3-TTS. El modelo base utiliza una representacion de audio a 12 Hz (12 tokens por segundo de audio) y esta disenado para generar voz a partir de texto. El adaptador se entrena con el dataset Common Voice 22 en su variante yue (JackyHoCL/common_voice_22_yue).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card indica que los tests, sus limites y el entrenamiento se documentan en `docs/MODEL_CARD.md` dentro del paquete, pero ese documento no forma parte de la informacion proporcionada. La v0.0.6 anade unicamente una fila de idioma `cmn` (mandarin) respecto a la v0.0.5; el resto de pesos son identicos a los de la v0.0.5, y las pruebas con cuatro lineas de cantonés producen audio identico muestra a muestra.

## Capacidades

- Sintesis de voz (text-to-speech) en cantonés de Hong Kong con voz femenina.
- Soporte de mandarin (`cmn`) anadido en la v0.0.6; la model card advierte que ningun hablante nativo ha confirmado que el mandarin suene como la misma persona.
- Soporte multilingue adicional (ingles, coreano, aleman, frances, ruso, espanol, japones, portugues e italiano) heredado del modelo base, verificado mediante reconocimiento automatico del habla con dos reconocedores (Qwen3-ASR y SenseVoice) en las diez lenguas distintas del cantonés.
- No se menciona soporte de tool calling, function calling ni agentes en la informacion disponible.
- No se menciona soporte de vision ni audio de entrada en la informacion disponible.
- La seleccion de idioma se realiza mediante el parametro `language=` en Python o `-l` en qwen3-tts.cpp; para cantonés hay que usar `chinese` o `zh`, y para mandarin `cmn` o `mandarin`.

## Casos de uso

- Generacion de audiolibros o narracion en cantonés: el adaptador permite sintetizar texto en cantonés con una voz femenina concreta, manteniendo cada fragmento por debajo de ~10 segundos (unos 35 caracteres con el archivo de 8 bits, contando puntuacion) para evitar truncamientos.
- Asistentes de voz para aplicaciones dirigidas a Hong Kong: integracion en pipelines de TTS que necesiten una voz en cantonés con licencia Apache 2.0, sin restricciones comerciales.
- Accesibilidad y lectura de contenido en voz alta: conversion de articulos, noticias o documentacion a audio en cantonés o mandarin para usuarios con discapacidad visual.
- Prototipado de interfaces conversacionales multilingues: el modelo base soporta once idiomas, lo que permite construir demos que cambien de idioma segun la peticion del usuario.
- Investigacion en TTS de bajos recursos: el adaptador y su documentacion de pruebas (comparaciones entre v0.0.1 y v0.0.5, evaluaciones con reconocedores ASR) sirven como referencia metodologica para adaptar modelos base a lenguas con pocos datos.
- Generacion de contenido para medios en cantonés: doblaje o locucion de piezas cortas en redes sociales o videos, donde los fragmentos de menos de 10 segundos son habituales.
- Despliegue en entornos con recursos limitados: los archivos GGUF de 8 bits y 4 bits permiten ejecutar el adaptador con qwen3-tts.cpp en hardware modesto, aunque el 4-bit no pasa la verificacion para japones, portugues e italiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card describe verificaciones cualitativas y con reconocedores ASR, pero no tablas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los datos disponibles son:

- En una comparacion a ciegas entre v0.0.5 y v0.0.1 realizada por un oyente nativo de cantonés: v0.0.5 gano en 15 parrafos, v0.0.1 en 8, y 16 fueron iguales.
- En 528 clips de prueba en las diez lenguas distintas del cantonés, ambos reconocedores perdieron al menos la ultima palabra o caracter en 13 clips del archivo de 8 bits, 27 del de 4 bits y ninguno del modelo base. De estos, 4 y 19 perdieron dos palabras o mas.
- En cantonés, con el archivo de 8 bits y fragmentos de hasta 45 caracteres, 2 de 345 piezas perdieron sus ultimos cuatro caracteres o mas; con el archivo de 4 bits, 27 de 530 clips perdieron finales de dos caracteres o mas, frente a 7 del archivo de 8 bits.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 1.700 millones de parametros; el adaptador LoRA ocupa 0,3 GB en disco. Con cuantizacion de 8 bits, el modelo base rondaria los 1,7-2 GB de peso, y con 4 bits alrededor de 0,9-1 GB, aunque estas cifras son estimaciones basadas en los parametros y no estan confirmadas en la informacion proporcionada.
- GPU recomendadas: no disponible. No se especifican modelos de GPU en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; operable al menos en CPU mediante qwen3-tts.cpp con archivos GGUF.
- Opciones de despliegue: Python con la libreria PEFT y Qwen3-TTS; qwen3-tts.cpp con archivos GGUF de 8 bits o 4 bits.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento, licencia y disponibilidad que permitan construir una comparativa fiable.

## Limitaciones y advertencias

- En cantonés, el idioma debe solicitarse como `chinese` o `zh`; no existe la opcion `cantonese` ni `yue`.
- La voz en mandarin (`cmn`) anadida en la v0.0.6 no ha sido evaluada por ningun hablante nativo de mandarin; un hablante de cantonés la acepto en frases cortas con el archivo de 8 bits, pero puede sonar como una persona ligeramente distinta.
- Ocho de los diez idiomas distintos del cantonés no han sido escuchados por ningun oyente humano; solo se verificaron con reconocedores ASR, lo que demuestra que las palabras se distinguen, no que suenen naturales o nativas.
- Los fragmentos largos pueden truncarse antes de la ultima palabra: se recomienda mantener cada pieza por debajo de ~10 segundos (unos 100 letras en lenguas europeas, unos 40 caracteres en mandarin, unos 35 caracteres en cantonés con el archivo de 8 bits).
- Con el archivo de 4 bits se pierden mas finales de frase que con el de 8 bits (27 frente a 7 en 530 clips de cantonés con piezas de mas de 35 caracteres) y los reconocedores leyeron mal unos 2 caracteres mas por cada 100.
- Los archivos de 4 bits no pasaron la verificacion para japones, portugues e italiano; para estos idiomas debe usarse el archivo de 8 bits.
- Las verificaciones de mandarin y de las nueve lenguas adicionales se realizaron sobre los archivos GGUF con qwen3-tts.cpp; la ruta Python no paso por estas comprobaciones.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, aunque conviene revisar las condiciones del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base.
- La model card senala que la v0.0.5 tambien pierde finales y que la causa probable no se detalla en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts
- Repositorio GGUF: https://huggingface.co/jmtl/hk-cantonese-cc0-qwen3-tts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Dataset: https://huggingface.co/datasets/JackyHoCL/common_voice_22_yue
- Paper (arxiv:2601.15621): https://arxiv.org/abs/2601.15621
