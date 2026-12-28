# Malte-Code/phonon-tts-de-recipe

## Resumen
`Malte-Code/phonon-tts-de-recipe` es una receta de despliegue (tag `aistack-recipe`) que empaqueta el modelo de texto a voz Phonon 40M en aleman de Gradium, junto con su catalogo de voces, para ejecutarlo sobre `ai-stack` con una API compatible con OpenAI. El repositorio no contiene pesos: solo define instrucciones de instalacion, dependencias, mediciones y sumas de verificacion, y delega la descarga de los pesos en `gradium/phonon-40m-de` (licencia CC-BY-NC-4.0) y `gradium/phonon-voices` (Apache-2.0).

El interes practico esta en su perfil de recursos: sintetiza voz en CPU sobre arquitecturas aarch64 con al menos 16 GiB de RAM, con mediciones de 0,83 s por peticion y 8,1 segundos de audio generados por segundo de computo para una frase alemana de 6,7 s. Ese rendimiento permite anadir TTS a un nodo que ya tiene cargado un modelo generativo de mayor tamano sin recurrir a GPU dedicada.

La receta es relevante ahora porque demuestra un patron de distribucion reproducible (version 1.0.0, `recipe.toml` y `config.toml` con SHA-256 publicados, imagen fijada por digest) y porque expone de forma explicita la restriccion no comercial de los pesos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (receta de despliegue; modelo base de TTS de 40M de parametros) |
| Parametros totales | 40M (según el identificador `phonon-40m-de`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (13 voces en aleman) |
| Licencia | no especificada en la receta; aplicada la de los pesos: CC-BY-NC-4.0 para `gradium/phonon-40m-de`, Apache-2.0 para `gradium/phonon-voices` |
| Formato de pesos | no disponible (los pesos residen en el repositorio base, no en la receta) |

Otros datos operativos de la receta:

| Item | Valor |
|---|---|
| Version de receta | `phonon-tts-de` 1.0.0 (recomendada) |
| Requiere | `ai-stack` 0.2.0 o superior |
| Maquina | aarch64, GB10, 1 nodo |
| Memoria minima (MemTotal) | 16 GiB |
| Disco | 2 GiB |
| Imagen | `ghcr.io/gradium-ai/ptts-openai-server@sha256:8231c35fb78e633c7a65a067fcbc041ff27a634c08463784f81255ad6d3b967d` (plan de build `cpu`) |
| Revision de pesos | `gradium/phonon-40m-de` en `f373084f66f8921049f28700559cf54039e6ef31`; `gradium/phonon-voices` en `48cc4f312168a83651a71485b58640f09ad4bc36` |
| Login | requerido para los pesos de `phonon-40m-de`; no requerido para `phonon-voices` |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna de Phonon 40M: solo consta que el modelo base es `gradium/phonon-40m-de`, de aproximadamente 40 millones de parametros, y que el repositorio publico es una receta de instalacion, no un checkpoint. La receta fija una revision concreta de los pesos y una imagen de contenedor por digest, lo que garantiza reproducibilidad del despliegue aunque no documenta el entrenamiento.

Tampoco hay datos sobre tokens de entrenamiento, composicion del corpus, ni uso de RLHF, DPO o tecnicas de alineacion. Lo unico verificable es que el sistema resultante funciona sobre CPU (plan de build `cpu`) y que declara 13 voces alemanas, una de las cuales (Jette) se uso como voz de referencia en las mediciones.

## Capacidades
- Sintesis de voz (texto a voz) en aleman con 13 voces .
- Servidor HTTP con API de estilo OpenAI para integrar la sintesis como servicio.
- Ejecucion en CPU, sin necesidad de GPU dedicada.
- Convivencia con un modelo generativo cargado en la misma maquina, segun las condiciones de la medicion publicada.
- Instalacion y arranque mediante `ai-stack` (`recipe.sh show`, `recipe.sh install`, `apps/sprache/install.sh phonon`).
- Capacidades de razonamiento, codigo, matematicas, vision, tool calling o agentes: no disponibles; se trata de un modelo de TTS, no de un modelo de lenguaje general.

## Casos de uso
- Locucion automatica de articulos o boletines en aleman: el modelo permite generar audio a partir de texto con una de las 13 voces y, con 8,1 s de audio por segundo de computo en CPU, un texto de 10 minutos se sintetiza en aproximadamente 74 s de proceso.
- Asistentes de voz en local para entornos aarch64: al ejecutarse en CPU con 16 GiB de RAM, se puede desplegar en el mismo nodo que un LLM generativo, de forma que el LLM produce la respuesta y Phonon la verbaliza sin competir por VRAM.
- Sistemas de lectura accesible para documentacion tecnica: integrado en un servicio compatible con OpenAI, cualquier cliente que ya hable con la API de audio de OpenAI puede sustituir el backend por este servidor mediante cambio de endpoint.
- Prototipado de interfaces conversacionales: la instalacion en dos comandos sobre `ai-stack` y las sumas SHA-256 publicadas facilitan reproducir un entorno de pruebas identico entre desarrolladores.
- Generacion por lotes de avisos o mensajes personalizados en alemán: una latencia mediana de 0,83 s por peticion de 6,7 s de audio permite atender peticiones secuenciales en tiempo casi real.
- Evaluacion comparativa de voces para productos: disponer de 13 voces y del catalogo `phonon-voices` permite probar timbres distintos sin reentrenar antes de fijar una voz para produccion (con la advertencia de licencia no comercial).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Si se publican mediciones de inferencia:

| Metrica | Valor |
|---|---|
| Segundos por peticion | 0,83 |
| Segundos de audio por segundo de computo | 8,1 |

Condiciones: una frase alemana de 6,7 segundos, voz Jette, una peticion a la vez, mediana de 10 repeticiones, ejecutado en CPU mientras habia un modelo generativo cargado. Hardware de la medicion: DGX Spark (GB10, 128 GB), fecha 2026-12-27.

## Requisitos de hardware
- VRAM: no se requiere GPU; la ejecucion documentada es en CPU bajo el plan de build `cpu`.
- Memoria RAM: minimo 16 GiB (MemTotal).
- Disco: 2 GiB.
- Arquitectura: aarch64 (medido en GB10 / DGX Spark), 1 nodo.
- GPU recomendadas: no aplica; no se documentan requisitos de GPU.
- Cabe en GPU de consumo: no disponible como dato de requisito; el despliegue de referencia es CPU.
- Opciones de despliegue: `ai-stack` 0.2.0 o superior con la imagen `ghcr.io/gradium-ai/ptts-openai-server` (digest fijado) y los scripts `./scripts/recipe.sh` y `./apps/sprache/install.sh`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible para este modelo.
- Latencia y throughput: 0,83 s por peticion de 6,7 s de audio, 8,1 s de audio por segundo de computo, en las condiciones de la tabla anterior.

## Comparativa con modelos similares
No se han documentado modelos comparables en la informacion disponible. La tabla recoge unicamente los componentes de la propia receta.

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| `Malte-Code/phonon-tts-de-recipe` | no disponible (receta) | no disponible | no especificada en la receta | aleman (receta) | Hugging Face, 0 descargas, 0 likes |
| `gradium/phonon-40m-de` | 40M (según identificador) | no disponible | CC-BY-NC-4.0 | aleman | Hugging Face, requiere login |
| `gradium/phonon-voices` | no disponible | no disponible | Apache-2.0 | no disponible | Hugging Face, sin login |

## Limitaciones y advertencias
- Licencia no comercial: los pesos de `gradium/phonon-40m-de` se distribuyen bajo CC-BY-NC-4.0; la receta indica expresamente que los pesos son solo para uso no comercial. Cualquier despliegue comercial requiere licencia adicional del titular.
- El repositorio no contiene pesos ni ejecuta nada por si mismo; la receta depende de la descarga de revisiones fijadas desde los repositorios de Gradium y del login para `phonon-40m-de`.
- El modelo base es de 40M de parametros y las estadisticas de calidad subjetiva o naturalidad de las voces no se han publicado en la informacion disponible.
- La medicion de rendimiento se hizo con una sola peticion concurrente; no hay datos de latencia bajo carga concurrente ni de escalado multi-peticion.
- Cobertura linguistica limitada al aleman segun la receta; no consta soporte de otros idiomas.
- Requiere arquitectura aarch64 segun los requisitos declarados; el comportamiento en x86-64 no esta documentado.
- Riesgo de alucinacion no aplica en el sentido habitual de un LLM, pero si existe riesgo de pronunciaciones erroneas o prosodia deficiente no documentado; no se han publicado evaluaciones al respecto.
- Sesgos conocidos en las voces (acento, genero, edad, registro): no se han documentado.
- Detalle tecnico: la model card menciona etiquetas think en modelos generativos genericos, pero esto no aplica a este modelo de TTS ni se ha documentado nada al respecto.

## Enlaces
- Hugging Face del repositorio: https://huggingface.co/Malte-Code/phonon-tts-de-recipe
- Modelo base: https://huggingface.co/gradium/phonon-40m-de
- Catalogo de voces: https://huggingface.co/gradium/phonon-voices
- Imagen de contenedor: `ghcr.io/gradium-ai/ptts-openai-server@sha256:8231c35fb78e633c7a65a067fcbc041ff27a634c08463784f81255ad6d3b967d`
- Papers, blogs y demos: no disponible en la informacion proporcionada.
