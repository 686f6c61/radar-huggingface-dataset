# chatpig/cantonese-tts-gguf

## Resumen

chatpig/cantonese-tts-gguf es un repositorio de pesos cuantizados en formato GGUF para la familia de modelos de sintesis de voz (TTS) en cantonés desarrollada por cantonese-dev, concretamente la serie cantonese-1.2 y sus variantes 0.6b y 1.7b. El autor del repositorio, chatpig, se limita a empaquetar y distribuir los pesos en GGUF junto con adaptadores LoRA y el tokenizador de codec de audio necesario para la inferencia, de modo que puedan ejecutarse en herramientas de inferencia local compatibles con GGUF.

El modelo resuelve un problema muy concreto: la generacion de habla en cantonés con control de estilo por instruccion en lenguaje natural, clonacion de voz a partir de una referencia de audio y diseno de voz (voice design) sin necesidad de adaptador. La familia incluye variantes de aproximadamente 0,6 mil millones de parametros (0.6b) y 1,7 mil millones (1.7b), con distintas versiones (v1, v1.2, v1.3, v1.1 para la 1.7b) que priorizan respectivamente naturalidad, control de voz o ambas cosas mediante adaptadores.

Es relevante porque el cantonés es un idioma con recursos limitados en el ecosistema TTS abierto, y este repositorio ofrece pesos cuantizados listos para usar con adaptadores especificos y ejemplos de linea de comandos reproducibles. El tamano del repositorio es de 33,2 GB, lo que refleja la inclusion de multiples variantes y cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basada en transformer con codec de audio (tokenizador 12 Hz); estructura de modelo "cantonese" (sucesora de "qwen3-tts") |
| Parametros totales | 914.643.008 (dato de safetensors para la variante principal; existen variantes de 0.6b y 1.7b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, f8_e4m3 (mencionada como de mayor calidad que q8_0), f16 para adaptadores, nvfp4 para el tokenizador de codec |
| Idiomas soportados | cantonés (yue); otros idiomas no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (modelos y adaptadores), safetensors (modelo base) |

## Arquitectura y entrenamiento

La familia cantonese-1.2 emplea una arquitectura de sintesis de voz basada en un modelo transformer que genera tokens de audio a traves de un codec de audio de 12 Hz (tokenizador qwen-tokenizer-12hz). La model card menciona una nueva estructura de modelo denominada "cantonese" que sustituye a la anterior "qwen3-tts", y que soporta clonacion de voz y diseno de voz de forma nativa incluso sin adaptador o LoRA, ademas de servir como modelo base ajustable.

El entrenamiento se realizo sobre el dataset cantonese-dev/cantonese-yt-8gb, segun indica la model card para la version v1.2. La version v1.3 se entreno con un dataset distinto que mejora el diseno de voz a costa de cierta naturalidad; por ello se entreno un adaptador LoRA con el dataset de v1.3 sobre el modelo v1.2, buscando combinar la naturalidad de v1.2 con el control de voz de v1.3. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Sintesis de voz en cantonés a partir de texto, con salida en formato de audio (wav, mp3).
- Control de estilo mediante instrucciones en lenguaje natural (por ejemplo, "A warm, low female voice, speaking slowly.").
- Clonacion de voz a partir de una referencia de audio, con o sin texto de referencia (modo ICL).
- Diseno de voz (voice design) sin adaptador en las variantes 1.2 y 1.7b v1.1.
- Uso de adaptadores LoRA para voces concretas (femenina y masculina) sobre el modelo base de 0.6b.
- Soporte de multiples versiones del modelo base (v1, v1.2, v1.3, 1.7b v1.1) con caracteristicas diferenciadas.
- Inferencia local mediante herramienta compatible con GGUF (comando `gguf`/`ggk`), con soporte de codec de audio externo.

## Casos de uso

- Generacion de audiolibros y narraciones en cantonés: el modelo permite controlar el estilo de voz mediante instrucciones y generar habla natural a partir de texto largo, adecuado para contenido editorial en cantonés.
- Doblaje y localizacion de contenido audiovisual: con la clonacion de voz de la variante 1.7b v1.1 se puede replicar la voz de un actor o narrador a partir de una muestra de referencia, manteniendo el timbre en la version doblada.
- Asistentes de voz para aplicaciones en cantonés: integracion del modelo 0.6b cuantizado en q8_0 para sintesis en tiempo real en dispositivos con recursos limitados, con control de estilo por instruccion.
- Accesibilidad y lectura de pantalla: conversion de texto a voz en cantonés para usuarios con discapacidad visual, usando la variante 0.6b por su menor coste computacional.
- Prototipado de voces sinteticas para videojuegos y personajes: el diseno de voz por instruccion permite generar timbres distintos sin necesidad de entrenar modelos nuevos.
- Creacion de contenido para redes sociales y podcasts: generacion rapida de locuciones en cantonés con distintos estilos (voz calida, grave, lenta) mediante el parametro de instruccion.
- Investigacion en TTS de bajos recursos: el modelo sirve como base ajustable (fine-tuning) para experimentos con el dataset cantonese-yt-8gb y adaptadores LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para la variante de 0.6b en q8_0 se estima un uso moderado (por debajo de 2 GB de pesos, mas el codec de audio), y para la de 1.7b en q8_0 en torno a 2 GB de pesos.
- GPU recomendadas: no disponible; por el tamano, cualquier GPU consumer con suficiente VRAM (por ejemplo, RTX 3060 en adelante) deberia poder ejecutar las variantes de 0.6b y 1.7b cuantizadas.
- Cabe en GPU consumer: si, para las variantes de 0.6b y 1.7b en cuantizaciones q8_0 y f8_e4m3.
- Opciones de despliegue: herramienta `gguf`/`ggk` compatible con GGUF segun los ejemplos de la model card; otras herramientas (llama.cpp, Ollama, vLLM) no estan confirmadas en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| chatpig/cantonese-tts-gguf (este) | 0.6b / 1.7b | no disponible | cantonés | apache-2.0 | GGUF |
| cantonese-dev/cantonese-1.7b-v1.1 (base) | 1.7b | no disponible | cantonés | no disponible en la informacion | safetensors |
| Modelos TTS multilingues genericos | variable | no disponible | multiples | variable | variable |

No se dispone de datos de rendimiento comparativo con otros modelos TTS en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en cantonés; no se documenta soporte de otros idiomas.
- La naturalidad y el control de voz varian segun la version: v1.2 es mas natural pero peor en diseno de voz, mientras que v1.3 mejora el diseno de voz a costa de naturalidad.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion de identidad, deepfakes de audio); es responsabilidad del usuario cumplir la normativa aplicable.
- No se documentan sesgos especificos ni tasas de alucinacion o errores de pronunciacion en la informacion disponible.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de cantonese-dev, cuya licencia no se detalla en la informacion proporcionada.
- La inferencia depende de la herramienta `gguf`/`ggk` y del codec de audio externo; la compatibilidad con otros runners no esta confirmada.
- El repositorio es de 33,2 GB, lo que exige espacio en disco considerable si se descargan todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chatpig/cantonese-tts-gguf
- Modelo base 1.7b v1.1: https://huggingface.co/cantonese-dev/cantonese-1.7b-v1.1
- Dataset de entrenamiento: https://huggingface.co/datasets/cantonese-dev/cantonese-yt-8gb
- Ejemplos de audio (adaptador femenino): https://huggingface.co/gguf-org/cantonese-tts-gguf/resolve/main/out_adapter_f_chicken_theory.mp3
- Ejemplos de audio (adaptador masculino): https://huggingface.co/gguf-org/cantonese-tts-gguf/resolve/main/out_adapter_m_chicken_theory.mp3
