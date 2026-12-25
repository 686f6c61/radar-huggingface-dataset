# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificacion de idioma hablado (spoken language identification) desarrollado por Desert-Ant Labs. Clasifica grabaciones de audio de entre 5 y 30 segundos en 102 idiomas, devolviendo para cada uno una puntuacion de confianza y una marca de fiabilidad cuando las dos hipotesis principales estan demasiado proximas. Su proposito practico es enrutar el reconocedor de voz adecuado antes de transcribir, evitando transcripciones en el idioma equivocado.

El modelo esta disenado para inferencia totalmente local en dispositivos, con un tamano de repositorio de 0,1 GB y un paquete de pesos de 14 MB que el SDK descarga y convierte a un detector Core ML en plataformas Apple. Segun el autor, identifica el idioma de un minuto de audio en 74 ms en un iPhone 18 Pro sin conexion a red. Se distribuye via SDK en Swift, Kotlin y JavaScript (WebAssembly en navegador y build nativo para Node).

Su relevancia actual radica en el despliegue edge: una tarea de clasificacion de audio que tradicionalmente requeria infraestructura servidor se resuelve aqui en movil, navegador y escritorio sin red, con 102 idiomas cubiertos, lo que lo hace util para pipelines de ASR multilingue en produccion y aplicaciones offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de audio; en Apple se compila como Core ML) |
| Parametros totales | No disponible (pesos de 14 MB descargados por el SDK) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de audio de 5 a 30 segundos |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 102 (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, zh, zu) |
| Licencia | desert-ant-labs-source-available (source available; enlace en la model card) |
| Formato de pesos | No disponible (descarga via SDK; Core ML en Apple, WebAssembly nativo en navegador) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del clasificador (tipo de red, numero de capas o parametros exactos). El modelo se consume a traves del SDK de Desert-Ant Labs, que compila los pesos a Core ML en las plataformas de Apple y los ejecuta sobre Ant Kernels en WebAssembly para navegador, con builds nativos para linux-x64, linux-arm64 y darwin-arm64 en Node.

No se documentan en la informacion proporcionada los datos de entrenamiento (volumen de horas, mezcla de idiomas, procedencia de las muestras), ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones tecnicas especificas mas alla de la ejecucion local y del mecanismo de fiabilidad: cuando las dos probabilidades mas altas estan demasiado cerca, el modelo marca el resultado como no fiable (`isReliable = false`), permitiendo al sistema preguntar al usuario o recurrir a un modelo generico.

## Capacidades

- Clasificacion de idioma hablado en 102 idiomas a partir de clips de 5 a 30 segundos.
- Devolucion de confianza por idioma y lista de candidatos ordenados (`candidates`).
- Indicador de fiabilidad cuando las dos hipotesis principales son ambiguas.
- Enrutado a reconocedores: precision de routing reportada del 98,0 % al 100 % segun el conjunto de evaluacion.
- Ejecucion 100 % on-device y offline en iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador y Node.
- Aceptacion de muestras decodificadas en cualquier frecuencia de muestreo (por ejemplo, 44.100 Hz o 16.000 Hz).
- Inferencia en WebAssembly en navegador y builds nativos precompilados en Node.
- No es un modelo generativo: no produce texto, no admite tool calling ni razonamiento multi-paso.

## Casos de uso

- Enrutado previo a transcripcion multilingue: detectar el idioma de una grabacion antes de invocar el modelo de ASR correspondiente, reduciendo transcripciones en el idioma equivocado en apps de dictado o call centers.
- Atencion al cliente internacional: clasificar llamadas entrantes y dirigirlas al agente o al sistema de transcripcion adecuado, con la marca de fiabilidad para escalar manualmente los casos ambiguos.
- Subtitulado y traduccion en movil: detectar el idioma de una nota de voz o video grabado localmente antes de enviarlo al servicio de transcripcion, ahorrando peticiones de red y respetando la privacidad.
- Aplicaciones offline en zonas sin conectividad: clasificacion de audio en dispositivos sin red para gestionar archivos de campo, entrevistas o notas de voz en idiomas minoritarios (yorb, xhosa, zulu, luo, umbundu, etc.).
- Moderacion y analisis de contenido: etiquetar automaticamente audios subidos a una plataforma con su idioma para enrutar revision, busqueda o recomendacion.
- Investigacion linguistica a escala: procesar corpus de audio locales y pre-etiquetarlos por idioma antes de un etiquetado fino posterior, con 102 clases disponibles.
- Preprocesado de pipelines de datos de voz: filtrar y particionar datasets por idioma en movil o escritorio antes de entrenar modelos propios.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false` en el model-index):

| Conjunto de evaluacion | Tarea | Metrica | Valor |
|---|---|---|---|
| Common Voice, 15 idiomas, 7.500 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,980 |
| Common Voice, 15 idiomas, 7.500 clips de 5 a 30 s | Enrutado de reconocedor | Recognizer routing accuracy | 0,990 |
| VoxPopuli, 16 idiomas, 3.221 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,993 |
| VoxPopuli, 16 idiomas, 3.221 clips de 5 a 30 s | Enrutado de reconocedor | Recognizer routing accuracy | 0,998 |
| Multilingual LibriSpeech, 7 idiomas, 2.660 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,992 |
| Multilingual LibriSpeech, 7 idiomas, 2.660 clips de 5 a 30 s | Enrutado de reconocedor | Recognizer routing accuracy | 0,997 |
| NST, noruego y sueco, 1.000 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,996 |
| NST, noruego y sueco, 1.000 clips de 5 a 30 s | Enrutado de reconocedor | Recognizer routing accuracy | 1,000 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1), 1.660 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,977 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1), 1.660 clips de 5 a 30 s | Enrutado de reconocedor | Recognizer routing accuracy | 0,985 |

No se han publicado resultados de otros benchmarks en la informacion disponible. El autor declara una latencia de 74 ms para el idioma de un minuto de audio en un iPhone 18 Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo pesa 14 MB y se ejecuta en CPU/GPU integrada o Apple Neural Engine segun la plataforma.
- GPU recomendadas: no se especifican; en Apple se usa Core ML, con soporte de Apple Neural Engine; en el resto de plataformas, ejecucion local sin requisitos GPU documentados.
- Cabe en GPU de consumo: si, con un footprint de pesos de 14 MB, aunque el modelo esta pensado para inferencia en movil y navegador mas que para servidores GPU.
- Opciones de despliegue: SDK de Desert-Ant Labs en Swift (iOS, macOS, tvOS, visionOS), Kotlin (Android) y JavaScript (navegador via WebAssembly; Node con builds nativos linux-x64, linux-arm64 y darwin-arm64). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, por tratarse de un clasificador de audio.
- Latencia y throughput estimados: 74 ms por minuto de audio en iPhone 18 Pro (dato del autor); no se publican otras cifras.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada, por lo que la comparativa no esta disponible. Los modelos tipicos de identificacion de idioma hablado suelen ser clasificadores acusticos entrenados sobre corpora como Common Voice, VoxPopuli o MLS; Ear reporta resultados sobre esos mismos conjuntos (0,977 a 0,996 de exactitud) y se diferencia por el despliegue on-device en movil y navegador, pero no se ofrecen cifras de terceros para comparar directamente.

## Limitaciones y advertencias

- Ventana de audio restringida: los clips evaluados van de 5 a 30 segundos; no hay datos sobre el comportamiento con audios muy cortos o con mezcla de varios idiomas.
- Ambiguidad en idiomas proximos: el propio autor incorpora `isReliable` porque las dos probabilidades mas altas pueden estar demasiado cerca; el llamante debe gestionar esos casos.
- Riesgo de clasificacion erronea con acentos no representados o audio ruidoso; los resultados publicados provienen de conjuntos de test relativamente controlados (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1 para ingles).
- Sesgos por idioma: aunque se cubren 102 idiomas, no se documenta la distribucion de horas de entrenamiento ni el rendimiento por idioma, por lo que la calidad puede variar mucho entre clases.
- Licencia source available (`desert-ant-labs-source-available`): no es una licencia open source estandar; deben revisarse los terminos del enlace de licencia antes de un uso comercial o de redistribucion.
- Resultados de benchmarks no verificados de forma independiente (`verified: false` en el model-index).
- Dependencia del SDK y del runtime de Desert-Ant Labs (Core ML, Ant Kernels): no se documenta exportacion a otros formatos.
- No aplica a tareas generativas, ASR, traduccion ni comprension semantica; su salida es la etiqueta de idioma y sus probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos version v0.2.1: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio SDK (desert-ant-core): https://github.com/Desert-Ant-Labs/desert-ant-core
- Requisitos Swift del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
