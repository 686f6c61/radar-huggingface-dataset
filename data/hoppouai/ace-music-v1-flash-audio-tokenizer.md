# HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer

## Resumen

ACE Music v1 Flash Audio Tokenizer es un tokenizador de audio desarrollado por HoppouAI, un proyecto comunitario independiente no afiliado a ACE Music. Su funcion es convertir audio musical en la secuencia de tokens que utiliza el modelo ACE Music v1 Flash, cuyo tokenizador oficial no es publico. De este modo, permite introducir audio real en Flash (por ejemplo, como referencia para covers o para generar tokens de entrenamiento de LoRA).

El modelo es un fine-tune de WannabeTokenizer V3 (ManyOtherFunctions), un tokenizador no oficial creado para YuE2, y se distribuye en un unico fichero `flash-audiotok-v1.safetensors` de 1,7 GB con el mismo formato que su modelo base, de modo que su codigo de inferencia lo carga sin cambios. Produce 25 tokens por segundo con IDs de 0 a 32767, igual que Flash.

Su relevancia actual es acotada pero concreta: cubre un hueco de interoperabilidad al permitir que audio externo se exprese en el espacio de tokens de Flash. No obstante, el propio autor advierte de que existe una version posterior (ACE Music v1 Flash LM Audio Tokenizer) construida sobre el modelo de lenguaje de Flash, con mejor correspondencia, y recomienda usarla salvo que se necesite operar sin Flash.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tokenizador de audio; sin detalle de arquitectura en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (produce 25 tokens por segundo de audio) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de 1,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | ACE Music v1 Flash Community License (solo investigacion, aprendizaje y proyectos personales; sin uso comercial) |
| Formato de pesos | safetensors (`flash-audiotok-v1.safetensors`, 1,7 GB) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del tokenizador; se indica unicamente que sigue el formato de WannabeTokenizer, por lo que su codigo de inferencia (`wannabe_tokenizer`) lo carga directamente. El checkpoint incluye metadatos que indican `head.offset` 0, es decir, sin desplazamiento de frame.

El entrenamiento consistio en un fine-tune completo desde WannabeTokenizer V3 sobre 437 canciones (13,8 horas de audio), todas generadas por Flash, usando como objetivo los tokens que Flash escribio para cada una. De esas canciones, 148 eran temas propios del autor y 289 se generaron a partir de descripciones variadas, de 90 segundos cada una. Se entrenaron 700 pasos en aproximadamente 5 minutos sobre una H100. Se reservaron 20 canciones de Flash para evaluacion, nunca vistas en entrenamiento.

El rendimiento se mide como la proporcion de tokens coincidentes con los que escribio Flash en esas 20 canciones retenidas: 16,0 % en el paso 0 (WannabeTokenizer V3), 21,2 % en el paso 100, 21,8 % en el 200, 22,6 % en el 400 y 22,8 % en el paso 700 (version publicada).

## Capacidades

- Tokenizacion de audio musical a 25 tokens por segundo con IDs de 0 a 32767, el mismo espacio que ACE Music v1 Flash.
- Generacion de la cadena de texto de tokens en el formato de Flash (`<|01332|><|08665|>...`) para rellenar el slot de Reference del prompt.
- Script `flash_reference.py` que convierte una cancion en `reference.npy` (IDs) y `reference.txt` (tokens como texto), con seleccion de fragmento (`--part loudest`, `start` o `whole`; por defecto los 40 segundos mas fuertes).
- Normalizacion de sonoridad coherente con WannabeTokenizer: un audio fuera del rango del checkpoint (-19 a -13 dBFS) se desplaza al borde mas cercano antes de tokenizar.
- Uso como referencia en el slot Reference del prompt de Flash para covers, con mejora notable segun el autor, especialmente al mantener las voces y usar 40 segundos del fragmento mas fuerte.
- Generacion de tokens para entrenar LoRA sobre Flash.
- No es un modelo generativo de texto ni de audio: no realiza tool calling, razonamiento ni agentes.

## Casos de uso

- Covers con audio de referencia en ACE Music v1 Flash: tokenizar 40 segundos del fragmento mas fuerte de una cancion (voces incluidas) y colocar los tokens en el slot Reference del prompt, que el codigo oficial deja siempre en `none` (`acemusic/lm/stages.py`). El autor reporta una mejora grande en la calidad del cover.
- Entrenamiento de LoRA sobre Flash: convertir un corpus de canciones a tokens de Flash para construir el conjunto de datos de ajuste fino, algo imposible con el tokenizador oficial al no ser publico.
- Preparacion de referencias musicales por lotes: usar `flash_reference.py` para generar de forma automatizada `reference.npy` y `reference.txt` de un catalogo de temas, con seleccion de fragmento configurable.
- Investigacion sobre espacios de tokens de audio: comparar la distribucion de tokens de este modelo con la de Flash para estudiar cobertura y repeticion (53,7 % de tokens distintos frente al 66 % de Flash en las canciones retenidas).
- Prototipado de pipelines de musica generativa en entorno de investigacion o aprendizaje: integrar el tokenizador en cuadernos y scripts de experimentacion con la API de `wannabe_tokenizer`.
- Analisis de audio en proyectos personales sin uso comercial: extraer una representacion discreta de 25 tokens por segundo a partir de grabaciones para tareas de indexacion o comparacion.
- Evaluacion de interoperabilidad entre tokenizadores: medir la tasa de coincidencia de tokens frente a Flash en canciones propias, replicando la metodologia de los 20 temas retenidos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Coincidencia de tokens con Flash (20 canciones retenidas, paso 700) | 22,8 % |
| Coincidencia de tokens con Flash (paso 0, WannabeTokenizer V3) | 16,0 % |
| Coincidencia de tokens con Flash (paso 100) | 21,2 % |
| Coincidencia de tokens con Flash (paso 200) | 21,8 % |
| Coincidencia de tokens con Flash (paso 400) | 22,6 % |
| Diversidad de tokens (proporcion de tokens distintos, retenidas) | 53,7 % (Flash: 66 %) |
| Coincidencia si el codigo del usuario desplaza los tokens un frame | ~1 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint pesa 1,7 GB en safetensors, por lo que cabe con holgura en GPUs de consumo de 8 GB o menos.
- GPU recomendadas: el entrenamiento se realizo en una H100 en unos 5 minutos; para inferencia no se especifica hardware minimo.
- Cabe en GPU de consumo: si, dado el tamano del fichero de pesos.
- Opciones de despliegue: no hay integracion con vLLM, llama.cpp, Ollama ni TGI; se usa mediante la libreria `wannabe_tokenizer` instalada desde el repositorio `ManyOtherFunctions/Yue2-WannabeTokenizer` (con `GIT_LFS_SKIP_SMUDGE=1` para evitar descargar sus checkpoints) y el script `flash_reference.py`.
- Latencia y throughput: no disponibles; solo se conoce el coste de entrenamiento (700 pasos en aproximadamente 5 minutos en una H100).

## Comparativa con modelos similares

| Modelo | Tipo | Tokens/segundo | Coincidencia con Flash | Licencia | Notas |
|---|---|---|---|---|---|
| ACE Music v1 Flash Audio Tokenizer (este) | Tokenizador de audio, fine-tune de WannabeTokenizer V3 | 25 | 22,8 % en 20 canciones retenidas | ACE Music v1 Flash Community License (solo investigacion y uso personal) | Funciona sin Flash; sin offset de frame (`head.offset` 0) |
| ACE Music v1 Flash LM Audio Tokenizer (HoppouAI) | Tokenizador basado en el LM de Flash | no disponible | no disponible (el autor indica que coincide y suena mucho mas cerca) | no disponible | Version recomendada por el autor salvo que se necesite operar sin Flash |
| WannabeTokenizer V3 (ManyOtherFunctions) | Tokenizador no oficial para YuE2 | no disponible | 16,0 % (paso 0 del fine-tune) | YuE2: CC BY-NC 4.0; resto segun sus propias licencias | Modelo base; no probado con Flash |
| Tokenizador oficial de ACE Music v1 Flash | Tokenizador propietario de Flash | 25 | 100 % (referencia) | no disponible (no publico) | No distribuido publicamente |

## Limitaciones y advertencias

- No es el tokenizador real de Flash: es una aproximacion aprendida a partir de canciones generadas por Flash, con solo un 22,8 % de coincidencia de tokens en las canciones retenidas.
- Sesgo de dominio: todas las canciones de entrenamiento fueron generadas por Flash, por lo que las grabaciones reales quedan mas lejos de la distribucion vista.
- Menor diversidad de tokens que Flash (53,7 % de tokens distintos frente a 66 %) y repeticiones consecutivas del mismo token mas frecuentes, un habito heredado de WannabeTokenizer V3.
- Disenado para Flash y no probado con YuE2.
- Sin offset de frame (`head.offset` 0): si el codigo del usuario desplaza los tokens un frame, la coincidencia cae a cerca del 1 %.
- Restriccion de licencia: ACE Music v1 Flash Community License, solo para investigacion, aprendizaje y proyectos personales; no se permite uso comercial. El modelo base WannabeTokenizer y los modelos bajo el tienen sus propias licencias, y el lado YuE2 es CC BY-NC 4.0.
- Normalizacion de sonoridad: los audios fuera del rango -19 a -13 dBFS se desplazan al borde mas cercano, lo que altera el audio de entrada antes de tokenizar.
- Proyecto comunitario independiente, no afiliado ni respaldado por ACE Music; la licencia se comparte con el visto bueno de ACE Music.
- Existe una version posterior recomendada por el autor (ACE Music v1 Flash LM Audio Tokenizer) con mejor correspondencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-Audio-Tokenizer
- Version posterior recomendada: https://huggingface.co/HoppouAI/ACE-Music-v1-Flash-LM-Audio-Tokenizer
- Modelo base (WannabeTokenizer V3): https://huggingface.co/ManyOtherFunctions/Yue2-WannabeTokenizer
- Encoder de audio recomendado: https://huggingface.co/romananderson/ACE-Music-V1-Flash-utils
- ACE Music v1 Flash: https://huggingface.co/ACE-Music/ACE-Music-V1-Flash
- Sitio de ACE Music: https://acemusic.ai
- Licencia: LICENSE (en el repositorio del modelo)
- Aviso legal: NOTICE (en el repositorio del modelo)
