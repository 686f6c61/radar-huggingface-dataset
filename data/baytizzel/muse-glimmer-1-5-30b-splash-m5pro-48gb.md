# baytizzel/Muse-Glimmer-1.5-30B-Splash-M5Pro-48gb

## Resumen

Muse Glimmer 1.5 × Splash M5 Pro 48 GB es una receta reproducible de inferencia local para el modelo Muse Glimmer 1.5 de 30B en macOS sobre Apple Silicon, mantenida por el usuario `baytizzel` en Hugging Face. No es un modelo nuevo ni una cuantizacion propia: empaqueta los pesos INT4 QAT publicados por la cuenta `meta-models`, el asistente DFlash2 de upstream y el motor Splash (un fork comunitario de `betizzel/splash`) con configuracion de verificacion adaptativa, sin redistribuir ni volver a cuantizar los pesos.

La relevancia de esta ficha radica en que documenta una configuracion validada de 256K tokens de contexto (262.144 de ventana valida y una prueba real con router de 255.503 tokens) ejecutada en un Apple M5 Pro con 48 GB de memoria unificada, un escenario poco cubierto por las guias de despliegue habituales. El modelo es multimodal en su version 1.5 de origen, pero esta receta solo valida el modo texto.

El repositorio no publica parametros exactos de arquitectura ni benchmarks academicos, pero si mediciones de throughput, prefill y recuperacion en contexto largo que permiten evaluar el coste y el rendimiento real en el hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo upstream Muse Glimmer 1.5; receta basada en GGUF y decodificacion especulativa DFlash2) |
| Parametros totales | 30B segun el identificador del repositorio (no desglosado por el autor) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | 262.144 tokens validados; prueba real de 255.503 tokens mediante router |
| Tipos de cuantizacion | INT4 Q4_K en los pesos objetivo (`meta-models/Muse-Glimmer-1.5-30B-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | MIT para la receta; pesos de Muse Glimmer y asistente DFlash2 bajo licencia de Meta; motor Splash Apache-2.0 |
| Formato de pesos | GGUF |
| Hardware objetivo | Apple M5 Pro, 48 GB de memoria unificada, alimentacion por corriente alterna |
| Motor de inferencia | `betizzel/splash`, commit fijado `a4341e631fc59ba0593f2e8eed30be614864ae12` |
| Asistente de borrador | `meta-models/Muse-Glimmer-1.5-30B-assistant` (convertido por Splash al cargar) |
| Descarga aproximada | ~24 GB |
| Modalidades | solo texto en esta receta; la vision de la version 1.5 no esta validada |
| Requisitos de software | macOS 26.4+, Xcode 26 o superior con Metal 4, Python 3.12–3.14, `git` y Hugging Face CLI |
| Interfaz | servidor local en `localhost:8000` con API compatible con OpenAI |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo upstream Muse Glimmer 1.5 (numero de capas, atencion, cabezas, mecanismos de mezcla de expertos o datos de entrenamiento), por lo que esos datos deben consultarse en la model card de `meta-models`. Lo que si describe la receta es la configuracion de inferencia: pesos objetivo INT4 QAT en GGUF y un asistente de borrador DFlash2 para decodificacion especulativa que Splash convierte al cargar.

La aportacion tecnica del paquete es el parcheado de metadatos del asistente, que en la configuracion upstream omite dos campos requeridos por Splash: `output_multiplier` con valor `0.19611613513818404` y `final_logit_softcapping` con valor `20.0`. El script `fetch-upstream.sh` crea un directorio local de enlaces simbolicos, copia unicamente el `config.json` y añade esos valores, dejando el resto de ficheros del asistente enlazados al descarga fijada. No hay reentrenamiento ni recuantizacion.

La rama del motor analizado (`betizzel/splash`, construida sobre el port de Glu`Tunguska2K`) añade contexto nativo consciente de version para Glimmer 1.0 y 1.5, los valores de muestreo por defecto publicados para la version 1.5, manejo de comentarios ATEM para llamadas a herramientas automaticas y pruebas de regresion de parser con fixtures de doble version. La verificacion adaptativa es el modo por defecto de velocidad; la verificacion de fila completa (`--verify-rows all`) reproduce exactamente las seis salidas greedy del panel corto, segun el autor.

## Capacidades

- Generacion de texto en modo solo texto; la vision de la version 1.5 no esta validada en esta receta.
- Razonamiento con control de esfuerzo: parametro `reasoning_effort` con niveles `low`, `medium`, `high` y `xhigh`.
- Llamadas a herramientas automaticas mediante el manejo de comentarios ATEM incluido en el fork del motor.
- Uso en regimen agéntico y multi-paso: el autor recomienda `medium` para trabajo de codigo y agentes, `low` para recuperacion y llamadas simples.
- Procesamiento de contexto muy largo: ventana validada de 262.144 tokens, con una prueba real de 255.503 tokens mediante router.
- Decodificacion especulativa con asistente DFlash2 y verificacion adaptativa de tokens candidatos.
- Recuperacion de informacion en contexto largo evaluada cualitativamente (3/3 en dos prompts largos de 128.175 y 255.503 tokens).
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`), sin clave de API.
- Idiomas distintos del texto evaluado no especificados.

## Casos de uso

- Analisis de repositorios y documentos extensos en un portatil: con 262.144 tokens de ventana validada y menos de 0,4 GB de margen de memoria en la prueba de 256K, el modelo puede recibir un repositorio completo o varios papers en una sola solicitud sin chunking destructivo, ejecutandose integramente en un Apple M5 Pro de 48 GB.
- Asistente de codigo local sin conexion: el autor recomienda `reasoning_effort=medium` para trabajo de codigo y agentes; el servidor OpenAI-compatible permite conectarlo a extensiones de editor que solo necesitan una base URL local en `127.0.0.1:8000`.
- Recuperacion sobre corpus largos en una sola pasada: con `reasoning_effort=low`, la combinacion de 255.503 tokens de prompt y 3/3 aciertos en recuperacion lo hace apto para preguntas sobre consolidados documentales, manuales o expedientes sin pipeline RAG externo.
- Automatizacion agéntica con herramientas: el fork incorpora gestion de comentarios ATEM para tool calling automatico, de modo que un agente local puede encadenar llamadas a scripts y comandos manteniendo el historial completo en contexto.
- Pruebas de razonamiento contenido con presupuesto controlado: los niveles `high` y `xhigh` permiten reservar mas tokens de salida para problemas dificiles, util en prototipos de analisis de algoritmos o auditorias de diseno antes de gastar cuota de API en la nube.
- Reproduccion de experimentos de contexto largo: la receta fija commits, SHA-256 de descarga y argumentos de arranque (`render-config.py --json`), lo que permite replicar las mediciones de prefill y decodificacion en otro M5 Pro de 48 GB con alimentacion de red.
- Evaluacion comparativa de motores en Apple Silicon: las mediciones publicadas permiten contrastar `llama.cpp` (15,22 tok/s en decodificacion) con DFlash7 (23,34 tok/s) y Splash adaptativo (30,52–34,03 tok/s) sobre el mismo hardware y los mismos pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Si hay mediciones de inferencia obtenidas por el autor en un Apple M5 Pro de 48 GB, una peticion a la vez, decodificacion greedy, KV en INT8 y modo de alta potencia:

| Motor / configuracion | Decode | Prefill 4K | Prefill 32K | Seguimiento en cache |
| --- | ---: | ---: | ---: | ---: |
| llama.cpp baseline | 15,22 tok/s | 268,3 tok/s | 244,8 tok/s | 0,71 s |
| llama.cpp DFlash7 | 23,34 tok/s | 264,0 tok/s | 240,0 tok/s | 0,60 s |
| Splash adaptativo | 30,52–34,03 tok/s | 449,0–451,2 tok/s | 426,7–433,8 tok/s | 0,32 s |

| Prompt real | Recuperacion | Prefill en frio | Decode en prosa | Seguimientos en cache |
| ---: | ---: | ---: | ---: | ---: |
| 128.175 tokens | 3/3 | 353,4 tok/s | 19,32 tok/s | 2/2, 0,50 / 0,41 s |
| 255.503 tokens via router | 3/3 | 291,5 tok/s | 17,86 tok/s | 2/2, 0,70 / 0,53 s |

En contexto de 256K la presion de memoria se mantuvo normal, con un 46% minimo de memoria libre. Para codigo y chat cortos el autor mide aproximadamente 30–40 tok/s, siempre dependiente de la carga de trabajo.

## Requisitos de hardware

- Memoria unificada: la receta necesita 48 GB en un Apple M5 Pro; la descarga ocupa unos 24 GB y la prueba de 256K deja un 46% minimo de memoria libre.
- Acelerador: GPU integrada de Apple Silicon con Metal 4; no se contemplan GPU NVIDIA en esta receta.
- Alimentacion: corriente alterna y modo de alta potencia; las cifras publicadas no aplican a bateria ni a Mac de mayor gama.
- Entorno: macOS 26.4 o posterior y Xcode 26 o superior (Metal 4); Python 3.12–3.14.
- Despliegue: motor Splash con scripts `fetch-upstream.sh`, `build-engine.sh` y `run.sh`; servidor local con API OpenAI-compatible en `localhost:8000`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta receta, aunque el baseline comparado usa llama.cpp.
- Latencia y rendimiento: 30,52–34,03 tok/s en decodificacion de panel corto y 17,86–19,32 tok/s en decodificacion de prosa con contexto largo; prefill en frio de 291,5 tok/s a 255.503 tokens; 0,32–0,70 s por peticion de seguimiento en cache.
- Opciones de verificacion: adaptativa por defecto; `--verify-rows all` para verificacion de fila completa.
- No hay estimaciones de VRAM para cuantizaciones distintas de la Q4_K fijada.

## Comparativa con modelos similares

No se dispone de datos para comparar con otros modelos de 30B; la informacion disponible solo incluye comparaciones internas entre motores y configuraciones de decodificacion sobre los mismos pesos.

| Alternativa | Parametros | Contexto | Decode medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llama.cpp baseline sobre Muse Glimmer 1.5 30B Q4_K | 30B | no disponible | 15,22 tok/s | MIT (receta) / licencia de modelo de Meta | no disponible |
| llama.cpp con DFlash7 sobre los mismos pesos | 30B | no disponible | 23,34 tok/s | igual que la anterior | no disponible |
| Splash adaptativo (esta receta) | 30B | 262.144 tokens | 30,52–34,03 tok/s | igual que la anterior | repositorio Hugging Face del autor |

## Limitaciones y advertencias

- No es un modelo original: es una receta comunitaria no oficial, sin afiliacion con Meta Models, y depende de pesos y asistente publicados en `meta-models`.
- Solo valida modo texto; la vision de la version 1.5 no esta validada y no deberia asumirse.
- El parche de configuracion del asistente es de metadatos (enlaces simbolicos y dos campos); no se han reentrenado ni recuantizado los pesos.
- Las cifras de rendimiento pertenecen a un unico M5 Pro de 48 GB, con una peticion a la vez, decodificacion greedy, KV en INT8 y corriente alterna; no extrapolables a Mac de mayor gama ni a bateria.
- La comparacion cualitativa del modelo se limita a un conjunto local de tres modelos y no constituye paridad con modelos frontera, segun el propio autor.
- Licencias solapadas: la receta es MIT, Splash es Apache-2.0 con piezas MIT de llama.cpp, pero los pesos de Muse Glimmer y el asistente DFlash2 permanecen bajo la licencia de modelo de Meta; el uso comercial depende de esa licencia, aqui no detallada.
- No se redistribuyen los pesos: la descarga se realiza desde el upstream fijado, con verificacion SHA-256; sin ese paso las reproducciones pueden divergir.
- No hay datos de sesgos, idiomas soportados, riesgos de alucinacion ni resultados de benchmarks academicos; cualquier uso en produccion exige evaluacion propia.
- El repositorio registra cero descargas y cero valoraciones en el momento de consulta, por lo que se carece de validacion independiente de la comunidad.
- El README menciona reglas internas de razonamiento del modelo, pero no se detallan protocolos de integracion mas alla de `reasoning_effort`.

## Enlaces

- Repositorio del modelo: https://huggingface.co/baytizzel/Muse-Glimmer-1.5-30B-Splash-M5Pro-48gb
- Upstream de pesos objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Upstream del asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Splash (rama del autor): https://github.com/betizzel/splash/tree/muse-glimmer-1.5
- PR upstream: https://github.com/Tunguska2K/splash/pull/1
- Port de Tunguska2K: https://github.com/Tunguska2K/splash
- Guia de la CLI de Hugging Face como requisito: https://huggingface.co/docs/huggingface_hub/guides/cli
- Notas de validacion: fichero `results/RESULTS.md` dentro del repositorio
- Avisos de licencia y procedencia: ficheros `LICENSE` y `NOTICE` dentro del repositorio
