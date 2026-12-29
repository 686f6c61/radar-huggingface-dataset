# D3rpyy/lonapse-voices

## Resumen

Lonapse voices es un conjunto de tres voces sinteticas en formato ONNX para el motor de texto a voz Piper, desarrolladas por D3rpyy como parte del mod KSP-Lonapse para Kerbal Space Program. Las voces (Noiro, Seratna y Lortnoc) interpretan personajes del juego y hablan "loñapsE", un idioma construido que consiste en espanol con las letras de cada palabra invertidas pero manteniendo el orden normal de las palabras.

El modelo resuelve un problema muy concreto: dotar de voz a la tripulacion y al control de mision de un mod de KSP sin depender de servicios en la nube. Cada voz dispone de varios estados de animo seleccionables mediante el numero de hablante (calm, tense, scared, joke, sad), lo que permite variar la interpretacion segun la situacion del juego. El repositorio ocupa 0,3 GB e incluye versiones cuantizadas a 8 bits (unos 25 MB por voz) y versiones completas en float32 (unos 77 MB por voz).

Es relevante ahora porque muestra un flujo de trabajo completo de sintesis de voz sintetica y clonacion de timbre con herramientas abiertas (Piper, Qwen3-TTS, Seed-VC) para un caso de uso de nicho, con licencia permisiva CC BY 4.0 y despliegue local sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (checkpoint Piper medium, es_ES-davefx-medium como base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a voz) |
| Tipos de cuantizacion | 8 bits en los archivos principales (ultima parte en float32); float32 en la carpeta `full` |
| Idiomas soportados | es (solo entrenado para loñapsE, espanol con palabras invertidas) |
| Licencia | CC BY 4.0 (atribucion: "Lonapse by D3rpyy") |
| Formato de pesos | ONNX (`.onnx` + `.onnx.json` por voz) |

## Arquitectura y entrenamiento

Las voces se construyen sobre un checkpoint Piper `es_ES-davefx-medium` (dataset CC0, repositorio de checkpoints MIT) y se entrenan con el programa `piper1-gpl` (GPL-3.0-or-later). El pipeline de generacion de datos es completamente sintetico: las lineas de entrenamiento fueron interpretadas por Qwen3-TTS (Apache-2.0) y posteriormente procesadas con Seed-VC (GPL-3.0) para transferir el timbre de tres voces Piper de referencia: `es_ES-davefx-medium` para Noiro, `es_MX-claude-high` para Seratna y `es_MX-ald-medium` para Lortnoc.

No se dispone de datos sobre numero de tokens de audio, horas de entrenamiento ni hiperparametros. Las voces se organizan en tres personajes con estados de animo mapeados a numeros de hablante: Noiro y Seratna tienen cinco estados (calm, tense, scared, joke, sad) y Lortnoc solo dos (calm, sad). El mod eleva el tono en el juego para simular voces de Kerbal y anade el efecto de radio, por lo que las voces suenan mas graves fuera del juego.

## Capacidades

- Sintesis de voz offline en espanol con palabras invertidas (loñapsE), por ejemplo "Listos cuando digais." se pronuncia como "sotsiL odnauc siágid.".
- Tres timbres diferenciados: Noiro (tripulacion masculina), Seratna (tripulacion femenina) y Lortnoc (control de mision).
- Control de emocion mediante numero de hablante: calm, tense, scared, joke y sad en Noiro y Seratna; calm y sad en Lortnoc.
- Ejecucion local con Piper, sin dependencia de red ni de GPU.
- Dos niveles de calidad: versiones cuantizadas a 8 bits (25 MB) y versiones completas float32 (77 MB), sin diferencias auditivas apreciables segun el autor.
- Integracion directa con el mod KSP-Lonapse, que ya incluye las voces.

## Casos de uso

- Mods de Kerbal Space Program: el caso principal; las voces ya se distribuyen dentro del mod KSP-Lonapse para que la tripulacion y el control de mision hablen durante las misiones.
- Personajes con voz en videojuegos indie: al ser ONNX y funcionar con Piper, se pueden integrar en motores como Unity o Godot mediante enlaces nativos o subprocesos, sin coste por peticion.
- Prototipado de dialogos con estados de animo: los cinco estados de hablante permiten generar variaciones de una misma linea para sistemas de dialogo reactivo sin entrenar un modelo nuevo.
- Sintesis de voz para narrativa o doblaje de nicho en espanol: util si se necesita un timbre concreto y control emocional en un entorno sin conexion.
- Educacion y demos de TTS: ejemplo reproducible de pipeline sintetico (Qwen3-TTS + Seed-VC + Piper) para ensenar clonacion de timbre y cuantizacion de modelos de voz.
- Sistemas embebidos o de bajo consumo: las versiones de 25 MB caben en dispositivos con poca RAM y CPU, utiles para avisos hablados en espanol.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas objetivas (MOS, WER, latencia) ni comparaciones cuantitativas con otras voces Piper.

## Requisitos de hardware

- Inferencia en CPU: Piper esta disenado para ejecutarse en CPU; las versiones de 25 MB son adecuadas para portatiles y equipos de gama baja.
- VRAM: no requiere GPU; el consumo de memoria es bajo (del orden de cientos de MB con el modelo cargado, segun el formato ONNX).
- GPU recomendadas: no aplica; cualquier GPU puede acelerar la inferencia, pero no es necesaria.
- Cabe en GPU consumer: si, aunque no es el escenario previsto.
- Despliegue: Piper (`pip install piper-tts`), con el comando `piper -m lonapse-noiro-medium.onnx --speaker 0 -f noiro.wav`. Cada voz necesita su `.onnx` y su `.onnx.json` en el mismo directorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Estados de animo | Licencia | Formato |
|---|---|---|---|---|---|
| Lonapse voices (este) | Piper medium, 3 voces | es (loñapsE) | 5 en Noiro y Seratna, 2 en Lortnoc | CC BY 4.0 | ONNX |
| es_ES-davefx-medium | Piper medium, 1 voz | es | no | CC0 | ONNX |
| es_MX-claude-high | Piper high, 1 voz | es | no | Apache-2.0 | ONNX |
| es_MX-ald-medium | Piper medium, 1 voz | es | no | Unlicense | ONNX |

Las tres alternativas son las voces de referencia usadas para construir los timbres de Lonapse voices. Frente a ellas, Lonapse voices anade multiples estados de animo por voz y un idioma construido especifico, pero pierde la capacidad de hablar espanol estandar y no dispone de benchmarks publicados.

## Limitaciones y advertencias

- Solo entrenado para loñapsE: el espanol normal no es el idioma previsto y el autor no ha probado otros idiomas.
- La voz de Seratna puede quebrarse ocasionalmente, sobre todo en exclamaciones y en los estados tense y scared.
- Las voces suenan mas graves que en el juego; el efecto Kerbal y de radio lo aplica el mod, no el modelo.
- Todos los clips de entrenamiento son generados por computadora, lo que puede introducir artefactos propios de la sintesis.
- No hay benchmarks ni evaluaciones objetivas de calidad.
- La licencia CC BY 4.0 exige atribucion ("Lonapse by D3rpyy"); los componentes usados para crearlas conservan sus propias licencias (MIT, Apache-2.0, GPL-3.0, CC0, Unlicense), lo que conviene revisar si se redistribuyen.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- Riesgo de alucinacion no aplica (es un modelo de texto a voz), pero la pronunciacion de palabras fuera del dominio de entrenamiento puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/D3rpyy/lonapse-voices
- Repositorio del mod: https://github.com/D3rpyy/KSP-Lonapse
- Piper: https://github.com/OHF-Voice/piper1-gpl
- Checkpoints Piper: https://huggingface.co/datasets/rhasspy/piper-checkpoints
- Voces Piper: https://huggingface.co/rhasspy/piper-voices
- Qwen3-TTS: https://huggingface.co/Qwen
- Seed-VC: https://github.com/Plachtaa/seed-vc
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
