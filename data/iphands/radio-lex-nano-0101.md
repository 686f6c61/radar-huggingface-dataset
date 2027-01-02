# iphands/radio-lex-nano-0101

## Resumen

radio-lex-nano-0101 es un modelo de reconocimiento automatico del habla (ASR) especializado en transcripcion de comunicaciones de radio bidireccional en ingles, orientado a repetidores GMRS. Lo desarrolla el usuario iphands como un ajuste fino completo (no LoRA) del modelo Cohere Transcribe 2 Nano de Cohere Labs, con aproximadamente 456 millones de parametros de pesos completos, segun los metadatos del Hub.

El problema que resuelve es la transcripcion fiable de llamadas de radio con ruido, desvanecimiento y cortes, un dominio donde los modelos ASR generalistas rinden peor. Sobre el modelo base, reduce la tasa de error de palabras de un 18,2% a un 12,3% en el conjunto de prueba del autor y aumenta el numero de indicativos detectados de 28 a 44 sobre 49 posibles.

Es relevante ahora por su enfoque de despliegue: el autor proporciona cling-eng, un motor ASR en Rust puro sin Python ni PyTorch, que en un Xeon de 10 nucleos de 2013 proceso audio a 36 veces tiempo real. El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y el repo ocupa 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq de reconocimiento de voz (clase AutoModelForSpeechSeq2Seq), arquitectura interna del base no disponible |
| Parametros totales | 455.985.527 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica como ventana de texto; el audio se divide automaticamente en fragmentos de 35 segundos |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision no especificada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Cohere Transcribe 2 Nano (456 millones de pesos), sin LoRA ni adaptadores: todos los pesos fueron reentrenados. La arquitectura interna del modelo base (tipo de encoder/decoder, atencion, etc.) no se detalla en la informacion disponible; a efectos de uso se expone como AutoModelForSpeechSeq2Seq en transformers con el processor del modelo base (`cohere_asr_v2` segun los tags).

El entrenamiento utilizo 652 horas de llamadas de radio con transcripciones generadas por un modelo mayor, radio-lex-lora-1230, por lo que aprendio de las transcripciones de otro modelo, con sus errores, y no de texto corregido por personas. Solo se usaron llamadas claras. Todos los pesos se entrenaron durante tres rondas con tasa de aprendizaje 5e-6; en cada ronda, la mitad de los clips se degradaron deliberadamente con ruido (hiss), desvanecimiento (fading) y cortes breves (dropouts). Las grabaciones y transcripciones no se publican.

## Capacidades

- Transcripcion de voz a texto en ingles para llamadas de radio bidireccional, especialmente GMRS.
- Salida de texto plano o JSON con marcas de tiempo por palabra y puntuacion de confianza (en cling-eng).
- Manejo automatico de audio de mas de 35 segundos mediante fragmentacion en trozos.
- Procesamiento por lotes de multiples grabaciones (segun la model card, mucho mas rapido que de una en una).
- Inferencia en CPU sin Python ni PyTorch mediante cling-eng (Rust) o en GPU mediante transformers.
- Deteccion mejorada de indicativos (callsigns) frente al modelo base: 44 de 49 encontrados frente a 28.
- No soporta vision, audio generativo, tool calling ni agentes multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Monitorizacion de repetidores GMRS: transcribir de forma continua las llamadas de un repetidor para generar registros de trafico busca y localizacion de incidentes, aprovechando su rendimiento en CPU (36 veces tiempo real en un Xeon de 2013) para procesar horas de audio en minutos.
- Archivado y busqueda de trafico de radio: transcribir grabaciones historicas y almacenar texto indexable, con marcas de tiempo por palabra para localizar fragmentos concretos dentro de horas de grabacion.
- Deteccion de indicativos en redes de radioaficionados: la mejora de 28 a 44 indicativos encontrados sobre 49 permite extraer quien habla en cada transmision, aunque los indicativos deben verificarse manualmente antes de usarlos.
- Transcripcion de llamadas en entornos de baja cobertura: el ajuste especifico con reentrenamiento sobre ruido (hiss, fading, dropouts) reduce el error en canales silenciosos del 18,3% del base Nano al 8,2%, util para canales poco transitados.
- Sistemas embebidos o servidores sin GPU: despliegue con cling-eng en hardware modesto (Rust 1.99+, ~1 GB de disco y ~2 GB de memoria) para equipos cerca del repetidor.
- Analisis forense o auditoria de comunicaciones: transcripcion por lotes de conjuntos de grabaciones con salida JSON de confianza por palabra para revisar manualmente las zonas de baja certeza.
- Canalizacion hacia pipelines posteriores: usar la salida de texto como entrada para clasificadores de eventos o alertas, siempre con verificacion humana en cualquier uso sensible.

## Benchmarks y rendimiento

Evaluacion del autor sobre 102 llamadas corregidas a mano y no usadas en entrenamiento (45 ordinarias, 35 dificiles, 15 de canales silenciosos y 7 adicionales en "todas"). Metrica: tasa de error de palabras (WER); mayusculas y puntuacion no cuentan.

| Modelo | Todas | Ordinarias | Dificiles | Canales silenciosos | Indicativos encontrados (de 49) | Indicativos erroneos |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2, stock | 8,5% | 5,6% | 12,4% | 8,2% | 36 | 7 |
| Cohere Transcribe 2 Nano, stock | 18,2% | 10,4% | 30,1% | 18,3% | 28 | 8 |
| radio-lex-lora-1230 | 9,2% | 4,5% | 17,1% | 5,8% | 43 | 11 |
| radio-lex-nano-0101 (este modelo) | 12,3% | 5,1% | 25,0% | 8,2% | 44 | 6 |
| radio-lex-nano-lora-0101 | 11,6% | 5,5% | 23,1% | 5,8% | 43 | 7 |

Conclusiones declaradas por el autor: frente al Nano stock, aproximadamente un tercio menos de errores de palabra (12,3% frente a 18,2%) y 44 indicativos frente a 28. Frente al modelo mayor radio-lex-lora-1230, queda cerca en llamadas ordinarias y claramente por detras en las dificiles; los modelos Nano corrieron unas cuatro veces mas rapido que el de 2B. El autor advierte que la prueba es pequena, que las llamadas provienen de los mismos repetidores que las de entrenamiento y que no midio la calidad de las marcas de tiempo por palabra.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 456 millones de parametros, los pesos en safetensors ocupan parte de los 0,9 GB del repo, de modo que en GPU cabe holgadamente en memoria de consumo.
- En CPU: etwa 2 GB de memoria y unos 1 GB de disco segun la model card.
- GPU recomendadas: no especificadas; cualquier GPU con suficiente memoria para cargar el modelo (probablemente incluso gama de consumo, aunque no se indica) es compatible via transformers con `device_map="auto"`.
- Cabe en GPU de consumo: no confirmado con datos de VRAM exactos; por tamano del repo (0,9 GB) es esperable que si en GPUs de consumo de gama media, aunque no es un dato publicado.
- Opciones de despliegue: cling-eng (Rust, CPU, metodo preferido por el autor, requiere Rust 1.99+ y la CLI `hf`); transformers >= 5.27.0 con torch y audio para GPU.
- Latencia y throughput: en CPU, un modelo del mismo tamano corrio a 36 veces tiempo real en un Xeon de 10 nucleos de 2013; los Nano corrieron aproximadamente 4 veces mas rapido que el modelo de 2B en pruebas del autor. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | WER (todas) | Indicativos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2, stock | no disponible | 8,5% | 36/49 | Apache 2.0 (base) | Hugging Face (CohereLabs) |
| Cohere Transcribe 2 Nano, stock | 456M (aprox., mismo base) | 18,2% | 28/49 | Apache 2.0 (base) | Hugging Face (CohereLabs) |
| radio-lex-lora-1230 | ~2B (modelo mayor) | 9,2% | 43/49 | no disponible | no disponible en la informacion |
| radio-lex-nano-lora-0101 (hermana) | 456M | 11,6% | 43/49 | no disponible en la informacion | Hermanas del mismo autor |
| radio-lex-nano-0101 | 456M | 12,3% | 44/49 | Apache 2.0 | Hugging Face (iphands) |

La hermana radio-lex-nano-lora-0101 obtiene mejor WER global (11,6% frente a 12,3%) y mejor rendimiento en canales silenciosos (5,8% frente a 8,2%), mientras que este modelo encuentra mas indicativos (44 frente a 43) y comete menos errores de indicativo (6 frente a 7); el autor indica que su prueba no puede decidir cual de las dos es mejor.

## Limitaciones y advertencias

- Los indicativos deben verificarse antes de confiar en ellos: el modelo puede escribir uno incorrecto o que nadie dijo.
- Aprendio de llamadas reales, por lo que nombres e indicativos de esas llamadas pueden aparecer en su salida.
- Las llamadas ruidosas o entrecortadas siguen siendo dificiles (WER 25,0% en llamadas dificiles).
- Entrenado y probado solo con llamadas de radio en ingles; no se han probado otros idiomas.
- No usar en contextos donde un error pueda causar dano, como despacho de emergencias.
- Evaluacion limitada: 102 llamadas de los mismos repetidores que el entrenamiento, por lo que se esperan peores resultados en otros sistemas de radio.
- Se entreno con transcripciones generadas por otro modelo (radio-lex-lora-1230), que arrastra sus propios errores; no se uso texto corregido por humanos.
- La calidad de las marcas de tiempo por palabra no ha sido medida por el autor.
- Licencia Apache 2.0, igual que el modelo base de Cohere Labs; no es un producto de Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iphands/radio-lex-nano-0101
- Modelo base Cohere Transcribe 2 Nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo Cohere Transcribe 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Motor cling-eng (Rust): https://github.com/iphands/cling-eng
- CLI de descarga de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
