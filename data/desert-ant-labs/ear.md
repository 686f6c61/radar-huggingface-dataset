# desert-ant-labs/ear

## Resumen

Ear es un modelo de identificación de idioma hablado (spoken language identification) desarrollado por Desert Ant Labs. Su función es determinar en qué idioma se está hablando a partir de un clip de audio de entre 5 y 30 segundos, cubriendo 102 idiomas, antes de enviar el audio a un sistema de transcripción (ASR). De este modo se evita transcribir con el modelo equivocado y se enruta cada grabación al reconocedor correcto.

El modelo está diseñado para ejecutarse íntegramente en el dispositivo (on-device): el SDK descarga 14 MB de pesos y construye el detector con Core ML en plataformas Apple, con soporte adicional para Android, Linux, Windows, navegador y Node. La inferencia tarda 7,6 ms en un MacBook Pro, lo que lo hace apto para aplicaciones móviles y edge con requisitos de latencia muy bajos y funcionamiento offline.

Su relevancia actual radica en que resuelve un paso previo crítico en pipelines multilingües de voz (enrutamiento de ASR) con un modelo minúsculo y sin conexión, y además devuelve una puntuación de confianza y una marca de fiabilidad cuando los dos idiomas más probables están demasiado próximos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio para deteccion de idioma hablado; runtime LiteRT / Core ML) |
| Parametros totales | no disponible (pesos del SDK: 14 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 5 a 30 segundos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 102 idiomas (af, am, ar, as, ast, az, be, bg, bn, bs, ca, ceb, ckb, cs, cy, da, de, el, en, es, et, eu, fa, ff, fi, fil, fr, ga, gl, gu, ha, he, hi, hr, hu, hy, id, ig, is, it, ja, jv, ka, kam, kea, kk, km, kn, ko, ky, lb, lg, ln, lo, lt, luo, lv, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, no, nso, ny, oc, om, or, pa, pl, ps, pt, ro, ru, sd, sk, sl, sn, so, sr, sv, sw, ta, te, tg, th, tr, uk, umb, ur, uz, vi, wo, xh, yo, zh, zu) |
| Licencia | desert-ant-labs-source-available (source-available, no open source) |
| Formato de pesos | no disponible (distribucion via SDK; runtime LiteRT y Core ML) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni representación de audio). Lo que sí se indica es que se trata de un clasificador de audio que opera sobre clips de 5 a 30 segundos, que devuelve una distribución de probabilidad sobre 102 idiomas y que se ejecuta mediante LiteRT en el repositorio de Hugging Face y mediante Core ML en plataformas Apple (con mención explícita a Apple Neural Engine).

Tampoco se especifican el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente documenta la evaluación en varios conjuntos de test públicos (ver sección de benchmarks). Como innovación funcional destacable, el modelo incorpora una señal de fiabilidad (`isReliable`) que se activa cuando las dos predicciones principales están demasiado próximas, permitiendo al sistema preguntar al usuario o recurrir a un modelo general en lugar de transcribir en el idioma equivocado.

## Capacidades

- Identificación del idioma hablado entre 102 idiomas a partir de 5 a 30 segundos de audio.
- Devuelve una puntuación de confianza por idioma y una lista de candidatos ordenados.
- Marca de fiabilidad (`isReliable`) cuando los dos idiomas más probables son ambiguos.
- Enrutamiento de reconocedores: la salida permite seleccionar el modelo de transcripción adecuado antes de transcribir.
- Ejecución on-device y offline, sin conexión a red.
- Soporte multiplataforma: iOS, macOS, tvOS, visionOS, Android, Linux, Windows, navegador (WebAssembly) y Node (linux-x64, linux-arm64, darwin-arm64).
- Entrada flexible: acepta ficheros de audio o muestras decodificadas a cualquier frecuencia de muestreo (por ejemplo, 44,1 kHz o 16 kHz).
- Baja latencia: 7,6 ms por inferencia en un MacBook Pro.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es exclusivamente un clasificador de audio.

## Casos de uso

- Enrutamiento de ASR en aplicaciones multilingües: antes de transcribir una grabación, Ear identifica el idioma y el sistema carga el modelo de reconocimiento correspondiente, evitando transcripciones erróneas cuando el usuario habla en un idioma distinto al configurado por defecto.
- Asistentes de voz en móvil: integrado en el SDK de iOS o Android, detecta el idioma en 7,6 ms y sin conexión, lo que permite cambiar de modelo de reconocimiento en tiempo real en dispositivos con recursos limitados.
- Atención al cliente multilingüe: en un centro de contacto, Ear clasifica las llamadas entrantes por idioma para dirigirlas al agente o al sistema de transcripción adecuado, con una ventana de audio de 5 a 30 segundos suficiente para decidir.
- Aplicaciones de accesibilidad: transcripción de notas de voz o dictado en dispositivos donde el usuario alterna idiomas; la marca `isReliable` permite pedir confirmación al usuario cuando la detección es ambigua.
- Procesamiento por lotes de archivos de audio: clasificación de un corpus de grabaciones por idioma antes de aplicar pipelines de transcripción o análisis, usando el build de Node o Linux para ejecutarlo en servidor.
- Filtrado y moderación de contenido en plataformas de audio: detección del idioma de clips subidos por usuarios para aplicar políticas o modelos específicos por idioma.
- Aplicaciones de investigación lingüística: etiquetado automático de grabaciones de campo en 102 idiomas, aprovechando el funcionamiento offline en dispositivos de campo.
- Integración en navegador: el build WebAssembly permite detectar el idioma de una grabación directamente en el cliente sin enviar audio a un servidor, útil por privacidad y latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Dataset | Tarea | Metrica | Valor |
|---|---|---|---|
| Common Voice, 15 idiomas, 7.500 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,980 |
| Common Voice, 15 idiomas, 7.500 clips de 5 a 30 s | Identificacion de idioma hablado | Recognizer routing accuracy | 0,990 |
| VoxPopuli, 16 idiomas, 3.221 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,993 |
| VoxPopuli, 16 idiomas, 3.221 clips de 5 a 30 s | Identificacion de idioma hablado | Recognizer routing accuracy | 0,998 |
| Multilingual LibriSpeech, 7 idiomas, 2.660 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,992 |
| Multilingual LibriSpeech, 7 idiomas, 2.660 clips de 5 a 30 s | Identificacion de idioma hablado | Recognizer routing accuracy | 0,997 |
| NST, noruego y sueco, 1.000 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,996 |
| NST, noruego y sueco, 1.000 clips de 5 a 30 s | Identificacion de idioma hablado | Recognizer routing accuracy | 1,000 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1), 1.660 clips de 5 a 30 s | Identificacion de idioma hablado | Language identification accuracy | 0,977 |
| Ingles en cuatro condiciones (LibriSpeech, AMI, CHiME-6, NOTSOFAR-1), 1.660 clips de 5 a 30 s | Identificacion de idioma hablado | Recognizer routing accuracy | 0,980 |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de identificación de idioma hablado.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; los pesos ocupan 14 MB, por lo que el modelo cabe en cualquier dispositivo con unos pocos megabytes de memoria libre.
- GPU recomendadas: no requiere GPU dedicada; en Apple se ejecuta con Core ML y Apple Neural Engine; en el resto de plataformas usa LiteRT.
- Cabe en cualquier dispositivo consumer: móviles iOS y Android, ordenadores de sobremesa, portátiles, navegadores (WebAssembly) y Node.
- Opciones de despliegue: SDK oficial de Desert Ant Labs para Swift (iOS/macOS/tvOS/visionOS), Kotlin (Android), JavaScript (navegador y Node con subruta `/native` para linux-x64, linux-arm64 y darwin-arm64).
- Latencia: 7,6 ms por inferencia en un MacBook Pro, completamente on-device.
- Throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de identificación de idioma hablado (por ejemplo, clasificadores de idioma de Whisper o de otros proveedores) que permitan una comparación cuantitativa fiable. Los datos disponibles se limitan a los benchmarks propios de Ear recogidos en la sección anterior.

| Modelo | Parametros | Idiomas | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ear (Desert Ant Labs) | no disponible (14 MB de pesos) | 102 | 5-30 s de audio | source-available | SDK multiplataforma, Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia source-available (`desert-ant-labs-source-available`), no open source: es necesario revisar los términos en https://license.desertant.com/ antes de cualquier uso comercial o redistribución.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados.
- El modelo solo funciona con clips de 5 a 30 segundos; no está pensado para audio más corto ni más largo.
- Es un clasificador de idioma, no un sistema de transcripción: no genera texto ni resuelve tareas de razonamiento.
- En casos de ambigüedad entre los dos idiomas principales, la salida se marca como no fiable; el sistema debe gestionar ese caso (preguntar al usuario o usar un modelo general).
- No se documentan sesgos por idioma, acento, ruido o calidad de grabación, ni el rendimiento en los 102 idiomas declarados más allá de los conjuntos de test publicados.
- La arquitectura interna, los datos de entrenamiento y el proceso de ajuste no están documentados, lo que dificulta evaluar riesgos de generalización.
- El rendimiento en condiciones acústicas adversas solo se documenta parcialmente (conjunto de inglés en cuatro condiciones: LibriSpeech, AMI, CHiME-6 y NOTSOFAR-1).
- La integración requiere el SDK de Desert Ant Labs; no se indica disponibilidad de pesos en formatos estándar como safetensors o GGUF para ejecución con vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/desert-ant-labs/ear
- Pesos v0.2.1: https://huggingface.co/desert-ant-labs/ear/tree/v0.2.1
- Licencia: https://license.desertant.com/
- Repositorio del SDK: https://github.com/Desert-Ant-Labs/desert-ant-core
- Documentación del modelo en el repositorio: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/docs/models/ear.md
- Requisitos Swift: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#swift
- Requisitos Android: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#android
- Requisitos JavaScript/TypeScript: https://github.com/Desert-Ant-Labs/desert-ant-core/blob/main/README.md#javascript-and-typescript
