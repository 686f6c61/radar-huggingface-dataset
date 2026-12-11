# ekgP115/campusvoice-rt-s3-0.6b-v4

## Resumen

CampusVoice-RT S5 (etiquetado como v4 en el repositorio) es un modelo de reconocimiento automatico del habla (ASR) en coreano, obtenido mediante ajuste fino del modelo Qwen/Qwen3-ASR-0.6B. Lo desarrolla el usuario ekgP115 en el contexto del reto CampusVoice-RT, y forma parte de la familia de sistemas S5, S5b y S6 que comparten este mismo reconocedor. Su proposito es transcribir audio en coreano con ruido ambiental y vocabulario academico, un escenario tipico de grabaciones de clase o campus universitario.

El modelo parte de la arquitectura Qwen3-ASR de 0,6B parametros (782.426.112 parametros reales en safetensors) y se ha reentrenado sobre Zeroth-Korean y FLEURS ko_kr, ambos con licencia CC BY 4.0, mezclados con ruido de FSD50K. Ademas, se han anadido 2.000 frases de terminologia academica con voz sintetica generada por clonacion de timbre de 60 hablantes de Zeroth train, sin solapamiento con el conjunto de evaluacion.

Es relevante porque demuestra un flujo de ajuste fino reproducible sobre un modelo ASR pequeno y abierto, con licencia Apache 2.0 y pesos en safetensors, orientado a un caso de uso muy concreto (transcripcion de audio academico ruidoso en coreano) y con artefactos de evaluacion publicos. No obstante, su alcance idiomatico se limita al coreano y su comunidad es practicamente inexistente (46 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (transformer encoder-decoder para reconocimiento automatico del habla) |
| Parametros totales | 782.426.112 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del ASR Qwen3-ASR-0.6B, que sigue el esquema habitual de encoder acustico mas decoder de lenguaje para transcripcion. No se detalla en la model card la configuracion interna de capas, dimensiones ocultas ni atencion, por lo que esos datos deben consultarse en el modelo base Qwen/Qwen3-ASR-0.6B. El repositorio ocupa 1,6 GB y los pesos se distribuyen en safetensors.

El entrenamiento combina Zeroth-Korean train y FLEURS ko_kr train (ambos CC BY 4.0) con ruido de FSD50K (CC0 / CC BY), excluyendo los 160 clips de ruido usados en evaluacion. Sobre esa base se anaden 2.000 frases de terminologia academica con voz sintetica: se clonaron timbres de 60 hablantes de Zeroth train y se generaron locuciones que no coinciden con las frases ni los timbres del conjunto de evaluacion, incluyendo tambien pares truncados. El conjunto de evaluacion (particiones test de ambos corpus) no se uso ni para entrenar ni para seleccionar checkpoints, lo que reduce el riesgo de fuga de datos. No se mencionan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en coreano, con especial enfasis en vocabulario academico y de campus.
- Robustez frente a ruido ambiental, gracias a la mezcla de FSD50K durante el entrenamiento.
- Transcripcion de audio con posibles truncamientos, ya que se entrenaron pares cortados.
- Procesamiento de audio de entrada y salida de texto (pipeline automatic-speech-recognition).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no, solo coreano.
- Modo thinking, vision o audio mas alla de la transcripcion: no disponible.

## Casos de uso

- Transcripcion de clases y seminarios universitarios: el ajuste con terminologia academica y ruido ambiental lo hace adecuado para grabaciones de aula con reverberacion y murmullo de fondo.
- Generacion de apuntes y actas de reuniones academicas: permite convertir audio de sesiones docentes en texto base para resumenes posteriores.
- Subtitulado de videos docentes en coreano: al estar entrenado con FLEURS ko_kr, cubre registro leido y conversacional, util para material formativo.
- Sistemas de busqueda sobre audio de campus: la transcripcion sirve como capa previa para indexar y recuperar fragmentos de grabaciones.
- Prototipado de asistentes de voz para servicios universitarios: su tamano de 0,6B facilita el despliegue en entornos con recursos limitados.
- Evaluacion comparativa de ASR en coreano: el repositorio publica configuraciones y un conjunto de evaluacion, lo que permite reproducir y contrastar resultados con otros sistemas.
- Investigacion en adaptacion de dominio: el flujo de clonacion de voz sintetica para ampliar vocabulario especializado es replicable en otros dominios (medico, legal).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub y a la pagina del reto para consultar configuraciones y resultados, pero no incluye cifras de WER, CER ni comparaciones numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: con 782 millones de parametros, en precision completa (fp32) rondaria los 3,1 GB; en fp16/bf16 unos 1,6 GB; en int8 unos 0,8 GB. Son estimaciones basadas en el numero de parametros, no datos publicados.
- GPU recomendadas: no disponible. Por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores; tambien en A100 o H100 para lotes grandes.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: no disponible de forma especifica; al ser un modelo safetensors de tipo qwen3_asr, requeriria frameworks compatibles con dicha arquitectura (por ejemplo, transformers con soporte del modelo base). No se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CampusVoice-RT S5 v4 | 782 M | no disponible | coreano | Apache 2.0 | Hugging Face, 46 descargas |
| Qwen/Qwen3-ASR-0.6B (base) | ~0,6 B (segun nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Whisper (variantes pequenas) | no disponible en la informacion | no disponible | multilingue | no disponible en la informacion | no disponible |

La comparacion con alternativas concretas no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base Qwen3-ASR-0.6B, del que este modelo hereda arquitectura y tamano, con ajuste adicional a coreano academico y ruido.

## Limitaciones y advertencias

- Solo soporta coreano; no es util para otros idiomas sin reentrenamiento.
- El ajuste se ha hecho con voz sintetica para el vocabulario academico, lo que puede introducir artefactos o sesgos hacia ese tipo de locucion.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio, comun en modelos ASR pequenos.
- No se han publicado cifras de WER ni evaluaciones independientes; el rendimiento real es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento (Zeroth y FLEURS son CC BY 4.0, lo que exige atribucion).
- Comunidad y mantenimiento minimos (0 likes, 46 descargas); no hay garantia de soporte ni actualizaciones.
- No se documentan requisitos de hardware ni frameworks de despliegue compatibles, lo que anade incertidumbre para produccion.
- El nombre del repositorio (v4) y el titulo de la model card (S5) no coinciden, lo que puede generar confusion sobre la version exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekgP115/campusvoice-rt-s3-0.6b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Pagina del reto y leaderboard: https://ekgp525.github.io/asr-challenge/
- Codigo, configuraciones y resultados: https://github.com/ekgP525/asr-challenge
- Conjunto de evaluacion: https://huggingface.co/datasets/ekgP115/campusvoice-rt-eval
