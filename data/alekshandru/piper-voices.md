# alekshandru/piper-voices

## Resumen

`alekshandru/piper-voices` es un repositorio de voces preentrenadas para Piper, el sistema de síntesis de voz (text-to-speech) open source desarrollado originalmente por Rhasspy. No es un modelo de lenguaje generativo, sino una colección de modelos TTS de tipo VITS exportados en formato ONNX, empaquetados en un único repositorio de 13,6 GB que cubre 35 idiomas, incluyendo espanol, ingles, aleman, frances, chino, arabe o ruso.

El repositorio lo mantiene el usuario `alekshandru` bajo licencia MIT y agrupa las voces publicadas por la comunidad de Piper en un solo lugar, lo que simplifica el despliegue de síntesis de voz en local sin depender de servicios en la nube. Cada voz es un modelo independiente (con su fichero ONNX y su fichero de configuración JSON), de decenas de megabytes, por lo que el repositorio completo pesa 13,6 GB aunque una instalación concreta solo cargue las voces necesarias.

Es relevante ahora para desarrolladores que quieren incorporar TTS de calidad en aplicaciones sin GPU dedicada, ya que Piper está optimizado para ejecutarse en CPU y en dispositivos de baja potencia (Raspberry Pi, móvil, servidores modestos), con temporización y fonemización deterministas. No se dispone de información sobre parámetros totales, arquitectura exacta de cada checkpoint ni benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal tipo VITS (texto a mel y vocoder integrados), exportado a ONNX; detalles internos por voz no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints ONNX; el cuantizado a int8 no consta en la informacion) |
| Idiomas soportados | 35: ar, ca, cs, cy, da, de, el, en, es, fa, fi, fr, hu, is, it, ka, kk, lb, lv, ne, nl, no, pl, pt, ro, ru, sk, sl, sr, sv, sw, tr, uk, vi, zh |
| Licencia | MIT |
| Formato de pesos | ONNX (con ficheros de configuracion JSON de Piper) |

## Arquitectura y entrenamiento

Piper es un sistema de síntesis de voz basado en VITS (Variational Inference with adversarial learning for end-to-end Text-To-Speech), una arquitectura end-to-end que combina codificador de texto, decodificador de audio y vocoder en un mismo grafo neuronal. En el repositorio cada voz se distribuye como un modelo ONNX independiente acompanado de su `config.json`, que define parámetros de fonemización, prosodia y tokenización por idioma. No se proporciona información sobre el número de parámetros de cada voz, ni sobre el dataset, número de tokens o proceso de entrenamiento de los checkpoints incluidos.

El autor apunta a `piper-checkpoints` (dataset de Rhasspy en Hugging Face) para quien desee reentrenar voces; esos checkpoints son anteriores a la exportación a ONNX y usados por la comunidad para fine-tuning. La innovación principal de Piper no está en la arquitectura del modelo sino en la ingeniería de despliegue: inferencia rápida en CPU con soporte para 35 idiomas, normalización de texto y fonemización por ligia, y una API simple (librería Python, binario CLI y servidor HTTP).

## Capacidades

- Síntesis de voz a partir de texto (TTS) de forma local, sin conexión a internet.
- Cobertura multilingüe de 35 idiomas con múltiples voces por idioma (cada idioma puede tener varias voces y acentos).
- Ejecución en CPU (no requiere GPU ni CUDA).
- Salida de audio en formato WAV (y por conversión a otros formatos con herramientas estándar).
- Control de velocidad de habla y parámetros de prosodia básicos mediante argumentos de Piper y ajustes de configuración.
- Integración mediante la librería Python `piper-tts`, el binario `piper`, y servidores HTTP de Piper.
- No soporta tool calling, generación de texto, visión, ni razonamiento de agentes (no es un LLM).

## Casos de uso

- Lectura de articulos y boletines en aplicaciones de accesibilidad: se integra `piper-tts` en un pipeline que convierte texto a WAV en CPU, con latencia baja y sin coste por petición.
- Asistentes de voz offline: el modelo funciona sin red, apto para dispositivos Raspberry Pi o sistemas embebidos con audiobook local y comandos por voz.
- Locución automatizada de contenido multimedia: generación batch de narraciones para videos, presentaciones o audiolibros, seleccionando voz por idioma (es, en, fr, de…).
- Sistemas IVR y notificaciones de voz: llmadas telefónicas con Piper como TTS en el backend (asterisk / FreeSWITCH) al ejecutarse en CPU y no agregar carga de cómputo.
- Generación de audio para pruebas y CI: en pipelines de validación continua de aplicaciones conversacionales, permite generarles salidas de voz controladas y reproducibles.
- Doblaje y prototipado multilingüe: para proyectos que necesitan la misma frase en 35 idiomas, el repositorio ofrece voces listas por idioma, útil en localizacion temprana y demos.
- Formación y recuperación de accesibilidad web: servir texto como audio en navegadores y aplicaciones para usuarios con discapacidad visual, previa conversión con `piper`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 (inferencia en CPU). Por voz, el reparto típico de Piper ronda decenas de MB de RAM; en la informacion no consta tamaños por checkpoint.
- GPU recomendadas: no aplica; no necesita GPU. Cualquier GPU disponible puede acelerar si Piper la usa (según backend), pero no es requisito.
- Cabe en consumer GPU: sí, y aún más relevante, cabe en CPU y en dispositivos embebidos como Raspberry Pi.
- Opciones de despliegue: librería Python `piper-tts`, binario CLI `piper`, servidor HTTP de Piper, contenedores con `piper` instalado; también se puede usar ONNX Runtime para integrarlo en otros lenguajes.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Piper (este repo) | TTS VITS, ONNX, CPU | 35 | MIT | Hugging Face | Foco en velocidad CPU y local |
| Coqui TTS / XTTS | TTS neuronal | multilingüe | MPL 2.0 / Coqui Public | GitHub | Requiere GPU en muchos casos |
| F5-TTS | TTS/clonación | inglés principalmente | MIT | GitHub | Clonación y calidad altas, más hardware |
| Bark (Suno) | TTS generativo | multilingüe | MIT | Hugging Face | Más lento y no pensado para CPU |

Comparación detallada de parámetros, contexto y rendimiento: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo TTS, no un LLM: no genera texto, no razona ni sigue instrucciones.
- Calidad y naturalidad de la voz dependen del checkpoint y del idioma elegido; hay variabilidad entre voces.
- La licencia MIT se aplica al repositorio y la configuración, pero cada voz puede tener características distintas en calidad y uso; verificar siempre el origen de cada voz antes de producción.
- No hay garantía de prosodia perfecta en textos largos con matemáticas, siglas, código o nombres propios; conviene normalizar el texto antes de la síntesis.
- El repositorio completo ocupa 13,6 GB; para despliegue, bajar solo las voces necesarias.
- Riesgo de alucinación: no aplica en el sentido usual, pero la fonemización incorrecta puede crear pronunciaciones erróneas.
- No hay dataset ni detalle de entrenamiento en la ficha, por lo que no se puede verificar cobertura ni sesgos de las voces.
- Pese a la licencia MIT, el uso comercial de cada voz concreta depende de su origen y de sus autores originales; comprobar los avisos de cada checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alekshandru/piper-voices
- Proyecto Piper (GitHub): https://github.com/rhasspy/piper
- Guía de entrenamiento de voces: https://github.com/rhasspy/piper/blob/master/TRAINING.md
- Checkpoints de Piper (dataset): https://huggingface.co/datasets/rhasspy/piper-checkpoints/tree/main
- Modelo base original de Piper: https://github.com/rhasspy/piper (documentación)
