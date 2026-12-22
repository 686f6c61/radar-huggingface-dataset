# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificacion de idioma hablado (spoken language identification) desarrollado por Desert Ant Labs. Su funcion es determinar en que idioma se esta hablando en un audio de hasta 30 segundos, cubriendo 102 idiomas, antes de pasar la grabacion a un sistema de transcripcion (ASR). De este modo, el pipeline puede enrutar el audio al reconocedor correcto en lugar de transcribir en el idioma equivocado.

El modelo esta disenado para ejecucion en dispositivo (on-device), con especial enfasis en plataformas Apple mediante Core ML y Apple Neural Engine, aunque tambien ofrece builds para Android, Linux, Windows, navegador y Node. El SDK descarga aproximadamente 14 MB de pesos y el repositorio completo ocupa 0,1 GB. Segun el autor, identifica el idioma de un minuto de audio en 74 ms en un iPhone 18 Pro, completamente en local.

Ademas de la etiqueta de idioma, Ear devuelve una puntuacion de confianza por idioma y marca la respuesta como no fiable cuando los dos candidatos principales estan demasiado cerca, lo que permite pedir confirmacion al usuario o recurrir a un modelo general en lugar de arriesgar una transcripcion incorrecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa clips de audio de 5 a 30 segundos; el autor menciona audio de hasta un minuto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 102 (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, zh, zu) |
| Licencia | desert-ant-labs-source-available (licencia "other" con enlace a license.desertant.com) |
| Formato de pesos | no disponible (el SDK descarga 14 MB de pesos y construye un detector Core ML en plataformas Apple) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atencion ni representacion de las senales de audio). Lo que si se indica es que el modelo se distribuye como un detector compilado para Core ML en plataformas Apple, que se ejecuta sobre Ant Kernels en WebAssembly en el navegador y que dispone de builds nativos para linux-x64, linux-arm64 y darwin-arm64 en Node.

Tampoco se publican datos sobre el corpus de entrenamiento, el numero de horas de audio utilizadas, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo se evalua sobre conjuntos de test publicos (Common Voice, VoxPopuli, Multilingual LibriSpeech, NST y un conjunto de condiciones de ingles), pero no se especifica si esos mismos datos formaron parte del entrenamiento.

La innovacion tecnica destacable es el diseno para ejecucion en dispositivo: el SDK descarga 14 MB de pesos bajo demanda en la primera llamada a `identify` o `download`, y el modelo se carga fuera del hilo de llamada. El modelo devuelve, ademas de la etiqueta, una lista de candidatos con probabilidades y un indicador `isReliable` que senala cuando los dos idiomas mas probables estan demasiado proximos para decidir con seguridad.

## Capacidades

- Identificacion de idioma hablado en audio de 5 a 30 segundos, con cobertura de 102 idiomas.
- Salida con etiqueta de idioma, puntuacion de confianza, lista de candidatos con probabilidades e indicador de fiabilidad (`isReliable`).
- Enrutamiento a reconocedores de voz: el autor reporta una metrica especifica de "recognizer routing accuracy" ademas de la precision de identificacion.
- Entrada de audio en cualquier frecuencia de muestreo: la API acepta muestras decodificadas con su `sampleRate` (por ejemplo 44.100 Hz) y tambien rutas o URLs de audio.
- Ejecucion completamente offline y en dispositivo, sin llamadas a servidores.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- SDKs en Swift, Kotlin y JavaScript/TypeScript (con subruta `/native` para inferencia en Node).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni modo de razonamiento extendido: es un clasificador de audio.

## Casos de uso

- Enrutamiento previo a la transcripcion: Ear identifica el idioma de una grabacion antes de invocar el modelo ASR, de modo que el pipeline carga el reconocedor correcto. El autor reporta un 99 % de precision de enrutamiento en Common Voice, lo que reduce las transcripciones en idioma equivocado.
- Aplicaciones de dictado y notas de voz en movil: en iOS y Android, el SDK descarga 14 MB de pesos y clasifica el audio en el dispositivo, sin enviar grabaciones a la nube, lo que resulta adecuado para apps con requisitos de privacidad.
- Atencion al cliente multilingue: en un centro de contacto con llamadas en varios idiomas, el modelo etiqueta el idioma de cada segmento de audio y permite dirigir la llamada al agente o al flujo automatico correspondiente.
- Moderacion y analisis de contenido audiovisual: para plataformas que suben videos o podcasts, Ear permite etiquetar el idioma de cada pista de audio de forma automatica antes de indexar o transcribir.
- Subtitulado y accesibilidad: en un pipeline de generacion de subtitulos, el modelo decide que modelo de reconocimiento usar por segmento, y cuando `isReliable` es falso se puede pedir confirmacion al usuario o usar un modelo multilingue general.
- Investigacion linguistica y censos de audio: para clasificar grandes volumenes de grabaciones de campo en 102 idiomas, con la ventaja de que la inferencia es local y no requiere GPU.
- Sistemas de kiosco o dispositivos empotrados: al ejecutarse en Core ML y Apple Neural Engine, o en Linux/Android, puede integrarse en terminales sin conexion que atienden a usuarios en distintos idiomas.
- Filtrado previo en pipelines de datos: para curar datasets de voz, Ear permite separar automaticamente clips por idioma y descartar los que no corresponden al idioma esperado.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Idiomas | Clips | Precision de identificacion | Precision de enrutamiento |
|---|---|---|---|---|
| Common Voice (test) | 15 | 7.500 (5-30 s) | 0,980 | 0,990 |
| VoxPopuli (test) | 16 | 3.221 (5-30 s) | 0,993 | 0,998 |
| Multilingual LibriSpeech (test) | 7 | 2.660 (5-30 s) | 0,992 | 0,997 |
| NST (test) | 2 (noruego y sueco) | 1.000 (5-30 s) | 0,996 | 1,000 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1) | 1 | 1.660 (5-30 s) | 0,977 | 0,980 |

Latencia declarada por el autor: 74 ms para identificar el idioma de un minuto de audio en un iPhone 18 Pro, ejecutandose integramente en el dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo pesa aproximadamente 14 MB en pesos descargados por el SDK y el repositorio completo ocupa 0,1 GB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican. En plataformas Apple se ejecuta sobre Core ML y Apple Neural Engine; en el navegador sobre Ant Kernels en WebAssembly; en Node hay builds nativos para linux-x64, linux-arm64 y darwin-arm64.
- Cabe en GPU de consumo: si, dado el tamano del modelo (14 MB de pesos); no se detallan requisitos concretos de VRAM.
- Opciones de despliegue: SDK oficial de Desert Ant Labs para Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android), JavaScript/TypeScript (navegador y Node), y plataformas Linux y Windows. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tipo.
- Latencia y throughput estimados: 74 ms por minuto de audio en iPhone 18 Pro (dato del autor). No se publican cifras de throughput para otras plataformas.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros modelos de identificacion de idioma hablado (por ejemplo, clasificadores basados en Whisper o en modelos de lenguaje). Los datos disponibles solo permiten comparar el propio modelo consigo mismo en distintos datasets.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ear (desert-ant-labs) | no disponible (14 MB de pesos) | audio de 5 a 30 s (hasta un minuto segun el autor) | 0,977-0,996 de precision de identificacion segun dataset | desert-ant-labs-source-available | Hugging Face, SDK Swift/Kotlin/JS |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados (`verified: false`); no hay evaluacion independiente publicada.
- La licencia es "desert-ant-labs-source-available" (categoria "other"), con enlace a license.desertant.com; no se detallan en la informacion disponible las condiciones exactas para uso comercial, por lo que hay que revisar el texto de la licencia antes de integrarlo en produccion.
- No se especifican sesgos conocidos, ni el comportamiento del modelo con acentos, ruido de fondo, audio musical o hablantes no nativos.
- El modelo esta pensado para clips de 5 a 30 segundos; no se documenta el comportamiento con audios mas cortos o mas largos, ni con audio sin voz.
- La fiabilidad depende de la separacion entre los dos candidatos principales: cuando `isReliable` es falso, la prediccion puede ser incorrecta y el sistema debe gestionar ese caso (preguntar al usuario o usar un modelo general).
- No se detalla la arquitectura ni el proceso de entrenamiento, lo que dificulta evaluar riesgos de sobreajuste a los datasets de evaluacion.
- No se publican datos de latencia o memoria para plataformas distintas de iPhone 18 Pro.
- El modelo solo clasifica idioma; no transcribe, no traduce y no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio del SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentacion del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/ear.md
