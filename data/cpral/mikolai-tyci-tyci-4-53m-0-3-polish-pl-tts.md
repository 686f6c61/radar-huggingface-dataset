# cpral/MikolAI-Tyci-Tyci-4.53M-0.3-Polish-PL-TTS

## Resumen

MikołAI Tyci Tyci 4.53M 0.3 es un sintetizador de voz (text-to-speech) en polaco de tamano muy reducido, desarrollado por el usuario cpral. Genera audio mono a 24 kHz con una unica voz masculina denominada `poziomka`. Con 4 533 067 parametros, esta disenado explicitamente para ejecutarse en CPU, lo que lo situa en la categoria de modelos TTS ultraligeros orientados a despliegue en entornos con recursos limitados.

La version 0.3 corresponde al paso de entrenamiento 501 000 y conserva la arquitectura de la version 0.2. El modelo emplea la arquitectura tiny-voca y su codigo de entrenamiento y sintesis se basa en el proyecto polaco slyszeglosy. El repositorio ocupa aproximadamente 0,3 GB y las descargas y likes registrados son cero en el momento de la consulta.

Se trata de un modelo de nicho: un TTS monolingue (polaco) con una sola voz, sin capacidades de generacion de texto ni razonamiento. Su relevancia practica reside en la posibilidad de sintetizar voz polaca en hardware modesto, incluida CPU, con un coste computacional minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tiny-voca (sintetizador TTS, segun model card) |
| Parametros totales | 4 533 067 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no text-to-text) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | inference.pt (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura tiny-voca, un diseno de sintesis de voz de muy baja escala. Genera audio mono a 24 kHz. La model card no detalla la estructura interna de capas ni el mecanismo de atencion, por lo que esos datos no estan disponibles.

El entrenamiento se realizo sobre ocho GPU RTX 3090 Ti utilizando voz sintetica polaca generada por VoxCPM2. Los primeros 100 000 pasos se ejecutaron sobre aproximadamente 206 horas de grabaciones; el entrenamiento posterior abarco el conjunto completo de unas 1500 horas. Entre los pasos 287 001 y 401 000 el entrenamiento transcurrio sin GAN; en los ultimos 100 000 pasos se incremento gradualmente el parametro `gan_ratio` (que fija la relacion entre la norma del gradiente de la perdida GAN y la de reconstruccion en la salida de audio), con un learning rate de 0,0006 en esa fase. La progresion de `gan_ratio` fue: 0,1 (pasos 401 001-411 000), 0,5 (411 001-421 000), 1 (421 001-431 000), 2 (431 001-451 000) y 5 (451 001-501 000).

## Capacidades

- Sintesis de voz (text-to-speech) en polaco a partir de texto de entrada.
- Salida de audio mono a 24 kHz.
- Una unica voz masculina predefinida (`poziomka`).
- Ejecucion en CPU (segun la model card).
- Generacion de audio con semilla configurable (`seed`).
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Multilingue: no; solo polaco.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Lectura de textos en polaco en aplicaciones de accesibilidad: el modelo puede convertir articulos o documentos a voz para usuarios con discapacidad visual, ejecutandose en CPU sin GPU dedicada.
- Audiolibros y narracion de relatos: la model card incluye ejemplos de narracion de textos largos (relatos de Wattpad), lo que demuestra su uso para leer ficcion en polaco.
- Asistentes de voz locales en dispositivos embebidos: su tamano de 4,53 M de parametros y su ejecucion en CPU permiten integrarlo en sistemas con recursos muy limitados.
- Avisos y mensajes automatizados en polaco: sintesis de recordatorios o notificaciones (por ejemplo, confirmaciones de citas, como el ejemplo de la model card) en aplicaciones de telefonia o mensajeria.
- Prototipado rapido de interfaces de voz: desarrolladores que necesiten un TTS polaco ligero para pruebas de concepto sin infraestructura GPU.
- Generacion de contenido educativo en polaco: locuciones para cursos, podcasts o materiales de aprendizaje con una voz consistente.
- Pruebas de pipeline de audio: validacion de sistemas de procesamiento de audio (transcripcion, diarizacion) usando audio sintetico controlado por semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para CPU y su tamano (4,53 M de parametros, repositorio de 0,3 GB) sugiere un consumo de memoria minimo.
- GPU recomendadas: no se especifican; la model card indica ejecucion en CPU.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido numero de parametros, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: instalacion via pip del repositorio `mikolai-tts-tyci` y uso de `tiny_voca.infer` (`load_model`, `match_frontend`, `speak_text`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de TTS polaco de tamano similar.

## Limitaciones y advertencias

- Modelo monolingue: solo sintetiza polaco; no admite otros idiomas.
- Una sola voz (`poziomka`); no hay seleccion de voces ni clonacion.
- Entrenado sobre voz sintetica generada por VoxCPM2, lo que puede introducir artefactos o sesgos propios del modelo generador.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o nombres propios no representados en el corpus.
- No se han publicado benchmarks objetivos de calidad (MOS, WER de transcripcion) en la informacion disponible.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; madurez y soporte inciertos.
- Licencia OpenMDW 1.1: deben revisarse sus terminos concretos antes de un uso comercial en produccion.
- Al ser un modelo TTS, no genera texto ni razona; no debe evaluarse con metricas de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.3-Polish-PL-TTS
- Version 0.2: https://huggingface.co/cpral/MikolAI-Tyci-Tyci-4.53M-0.2-Polish-PL-TTS
- Arquitectura tiny-voca: https://github.com/n4ze3m/tiny-voca
- Codigo de entrenamiento y sintesis: https://github.com/adamo1139/mikolai-tts-tyci
- Proyecto slyszeglosy: https://github.com/damaon/slyszeglosy
