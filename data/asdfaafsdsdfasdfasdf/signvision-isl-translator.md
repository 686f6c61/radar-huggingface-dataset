# asdfaafsdsdfasdfasdf/SignVision-ISL-Translator

## Resumen

SignVision-ISL-Translator es la ficha de un repositorio alojado en Hugging Face que documenta SignVision, un proyecto de traduccion de lengua de signos india (ISL) con animacion 3D de un avatar, reconocimiento de signos por camara y soporte multilingue para ingles, hindi y marathi. No se publican pesos de modelo en la informacion disponible: el contenido asociado describe una aplicacion completa (frontend Vite + React + TypeScript empaquetado con Capacitor 9 como APK de Android, y backend FastAPI/Uvicorn con spaCy, Redis y Groq como fallback condicional), no un modelo neuronal de Hugging Face con parametros, arquitectura de transformer ni pesos descargables.

El problema que aborda es la traduccion de texto y voz a ISL respetando la gramatica propia de esta lengua (orden Sujeto-Objeto-Verbo, omision de verbos auxiliares como `is`/`am` y posicion distinta de marcadores de pregunta y condicion), algo que una traduccion palabra por palabra no resuelve. Incorpora un corpus de 1.219 archivos `.sigml` de animacion de signos, busqueda TF-IDF en memoria sobre alias y n-gramas de caracteres para encontrar signos aproximados, y deletreo dactilologico A-Z para nombres o siglas sin signo. Es relevante porque demuestra un despliegue de accesibilidad completo en una instancia EC2 micro con 704 MB de limite de memoria total, evitando costes de API mediante NLP local primero y llamadas condicionales al LLM.

La parte de vision artificial (MediaPipe Hand Landmarker mas un clasificador entrenado) se ejecuta en un Web Worker del navegador, de modo que el video no sale del dispositivo. La informacion disponible no detalla la arquitectura ni los hiperparametros de ese clasificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: es una aplicacion de traduccion (spaCy `en_core_web_sm` + reglas deterministas de gramatica ISL, fallback a Groq en hindi/marathi o baja confianza) con componente de vision MediaPipe Hand Landmarker y clasificador entrenado no especificado |
| Parametros totales | No disponible (no se publican pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, hindi y marathi (reconocimiento de voz con Web Speech `en-IN`, `hi-IN`, `mr-IN` y `whisper-large-v3`); salida en ISL |
| Licencia | No disponible |
| Formato de pesos | No disponible; assets `.sigml` (XML) y modelo de clasificacion no especificado |

## Arquitectura y entrenamiento

El sistema sigue un diseno local-first: las frases en ingles pasan por `spaCy` (`en_core_web_sm`) y por reglas deterministas de gramatica ISL que reordenan a Sujeto-Objeto-Verbo y eliminan auxiliares. Solo se recurre a Groq cuando la entrada esta en hindi o marathi, cuando la confianza del parseo local es baja o cuando se usa el endpoint `/transcribe` (con `whisper-large-v3` combinado con Web Speech en el navegador). No se documentan tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO para ningun componente.

El subsistema de vision ejecuta MediaPipe Hand Landmarker y un clasificador entrenado dentro de un Web Worker del navegador para `/video-to-english`. El subsistema de signos usa 1.219 archivos `.sigml` locales, busqueda TF-IDF coseno en memoria sobre signos canonicos, alias y n-gramas de caracteres (menos de 5 MB de RAM, menos de 5 ms por consulta, tras descartar ChromaDB + SentenceTransformers + PyTorch por exceder el limite de memoria) y terminologia de deletreo A-Z como ultimo recurso. El avatar CWASA 3D compila el XML `.sigml` mediante `XSLTProcessor` y, en Chromium recientes que lo eliminaron, carga un polyfill WASM de XSLT. El despliegue usa Caddy (`web`, 96 MB), Python 3.12-slim con un unico worker de Uvicorn (`api`, 512 MB) y Redis 7-alpine (`redis`, 96 MB, cache LRU de 64 MB y rate limit por IP), orquestado por GitHub Actions hacia GHCR con systemd timer cada dos minutos y rollback automatico.

## Capacidades

- Traduccion de texto en ingles, hindi y marathi a secuencias de signos en ISL con reordenacion gramatical (S-O-V) y gestion de marcadores de pregunta y condicion.
- Animacion de un avatar 3D que ejecuta los signos `.sigml`.
- Reconocimiento de signos en tiempo real desde camara en el dispositivo, sin enviar video al servidor.
- Busqueda por similitud de signos (TF-IDF coseno) con mapeo de palabras aproximadas a signos existentes (por ejemplo, `ASSIST` a `HELP - ME`, `HOSPITAL` a `CLINIC`).
- Deletreo dactilologico A-Z para nombres propios, siglas y palabras sin signo disponible (por ejemplo, `VIT`).
- Reconocimiento de voz mediante Web Speech (`en-IN`, `hi-IN`, `mr-IN`) y transcripcion con `whisper-large-v3` en el endpoint `/transcribe`.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje propio).
- Aplicacion web y APK de Android desde el mismo codigo base con Capacitor 9.

## Casos de uso

- Atencion al publico presencial en ventanillas y mostradores de servicios publicos: el empleado escribe o dicta una frase en ingles, hindi o marathi y el avatar la signa en ISL en tiempo real, respetando el orden S-O-V.
- Traduccion inversa por camara para personas sordas: el usuario signa ante la webcam, MediaPipe Hand Landmarker y el clasificador ejecutado en el Web Worker devuelven la frase en ingles en `/video-to-english` sin exponer imagenes a un servidor.
- Educacion y aprendizaje de ISL: los 1.219 archivos `.sigml` permiten reproducir signos concretos y el deletreo A-Z sirve para practicar nombres y terminos tecnicos.
- Comunicacion en entornos sanitaritos o administrativos: la busqueda por similitud resuelve terminos ausentes del corpus (`HOSPITAL` a `CLINIC`, `ASSIST` a `HELP - ME`) y evita fallos silenciosos en conversaciones reales.
- Asistencia en movilidad mediante el APK de Android generado con Capacitor 9, con reconocimiento y animacion ejecutandose en el dispositivo.
- Despliegue de bajo coste como servicio publico: el pipeline de GitHub Actions (142 tests de pytest, imagenes Docker etiquetadas con el SHA del commit hacia GHCR y systemd timer con rollback) permite operar en una sola instancia EC2 micro con 704 MB de memoria asignada.
- Integracion en puntos de informacion a traves de HTTP: el contenedor `api` expone `/api/*` a traves de Caddy y usa Redis para cache LRU de 64 MB y rate limit por IP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicos datos de rendimiento explicitos del texto de referencia: busqueda TF-IDF en memoria por debajo de 5 ms y con menos de 5 MB de RAM, y parseo local en milisegundos sin coste de API.

## Requisitos de hardware

- Servidor: instancia EC2 micro con limite de contenedores de 704 MB (Caddy 96 MB, API 512 MB con un unico worker de Uvicorn, Redis 96 MB).
- Inferencia de los componentes del backend: CPU, sin GPU; el unico LLM llama a Groq de forma remota y condicional.
- GPU dedicada recomendada: no disponible; no se requiere para el despliegue documentado.
- Vision artificial (MediaPipe y clasificador): se ejecuta en el navegador del cliente, por lo que la carga de CPU recae en el dispositivo del usuario.
- Opciones de despliegue: Docker Compose con imagenes GHCR (`caddy:2-alpine`, `python:3.12-slim`, `redis:7-alpine`), despliegue web y APK de Android con Capacitor 9. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo el dato de menos de 5 ms por consulta de similitud en el indice TF-IDF.

## Comparativa con modelos similares

| Sistema | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| SignVision-ISL-Translator | Aplicacion de traduccion texto/voz a ISL con avatar 3D y vision on-device | Ingles, hindi, marathi | No disponible | Repo de Hugging Face, demo en signvision.work.gd y codigo en GitHub |
| Modelos LLM multilingues generalistas (por ejemplo, familia Llama o Gemma) | LLM de proposito general | Multiples | Segun modelo | Pesos publicados en Hugging Face |
| Sistemas de traduccion de lengua de signos con pose estimada | Investigacion | Variable | Variable | Publicaciones y repositorios academicos |

Los datos de los modelos alternativos no se detallan en la informacion proporcionada; la comparacion cuantitativa de parametros y contexto con alternativas concretas no esta disponible.

## Limitaciones y advertencias

- No se publican pesos, arquitectura de red ni metadatos de entrenamiento: el repositorio de Hugging Face no es descargable como modelo convencional y la licencia no esta indicada, lo que impide asumir uso comercial.
- El reconocimiento por camara depende de un clasificador preentrenado en un Web Worker cuyo dataset, tamano y precision no se documentan, por lo que el rendimiento en vocabulario fuera de distribucion no puede evaluarse.
- El indice de signos se aproxima por similitud TF-IDF; los mapeos como `HOSPITAL` a `CLINIC` o `ASSIST` a `HELP - ME` pueden producir significados imprecisos en contextos sensibles.
- En hindi y marathi la dependencia de Groq implica una API externa con coste, latencia de red y posible exposicion de las frases enviadas; la informacion no detalla politica de tratamiento de datos.
- La compilacion del avatar usa `XSLTProcessor`, eliminado en Chromium recientes; sin el polyfill WASM los signos fallan de forma silenciosa, por lo que hay que verificar la compatibilidad del navegador.
- El despliegue esta dimensionado para 704 MB de memoria: cualquier anadido de modelos o bibliotecas pesadas (torch, sentence-transformers, ChromaDB) provoco ya un fallo de memoria en produccion.
- No hay metricas BLEU, precision de reconocimiento ni evaluacion con usuarios sordos publicadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/asdfaafsdsdfasdfasdf/SignVision-ISL-Translator
- Demo: https://signvision.work.gd
- Codigo: https://github.com/Pruthviraj141/Signvision
- Portada del proyecto: https://raw.githubusercontent.com/Pruthviraj141/signvision-blog-assets/main/cover-signvision.png
- Interfaz de texto a signo: https://raw.githubusercontent.com/Pruthviraj141/signvision-blog-assets/main/ui-text-to-sign.png
- Diagrama de arquitectura: https://raw.githubusercontent.com/Pruthviraj141/signvision-blog-assets/main/architecture-flow.gif
- Pipeline CI/CD a EC2 micro: https://raw.githubusercontent.com/Pruthviraj141/signvision-blog-assets/main/cicd-micro-ec2.gif
- Autor: https://pruthvi.tech
- GitHub del autor: https://github.com/Pruthviraj141
- LinkedIn del autor: https://linkedin.com/in/pruthviraj-gavhane
