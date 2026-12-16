# HalfModest/sonadra-models

## Resumen

HalfModest/sonadra-models es un repositorio de respaldo (backup) publicado en Hugging Face que agrupa copias sin modificar de los ficheros GGUF que utiliza Sonadra, una aplicacion de escritorio para Windows orientada a la generacion de voces, musica y efectos de sonido para videojuegos. No se trata de un modelo unico entrenado por HalfModest, sino de un paquete que reune varios modelos de terceros (Qwen3-TTS, ACE-Step 1.5, Qwen3-Embedding-0.6B y MOSS-SoundEffect v2.0) en formato GGUF, listos para inferencia local.

El proposito del repositorio es la resiliencia: si el repositorio original de alguno de los modelos deja de estar disponible, Sonadra descarga la misma copia desde aqui. Los pesos son copias exactas de las versiones que la aplicacion usa, y cada modelo conserva su licencia original (Apache 2.0 o MIT). El repo ocupa 31,6 GB y los metadatos del Hub indican 1.854.243.840 parametros agregados, aunque esa cifra corresponde a la suma aproximada de los distintos componentes, no a un unico modelo.

Es relevante porque ofrece un punto unico de descarga para un pipeline completo de audio generativo (TTS con clonacion de voz, sintesis musical, efectos de sonido y codificador de texto) en formato GGUF, lo que facilita el despliegue en local con herramientas como llama.cpp o servidores compatibles con la API de endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples modelos: TTS (Qwen3-TTS), LM musical (ACE-Step 1.5), encoder de texto (Qwen3-Embedding), modelo de efectos de sonido (MOSS-SoundEffect v2.0) |
| Parametros totales | 1.854.243.840 (agregado de todos los componentes segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE unico) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, BF16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | other (open-model-licences); componentes individuales Apache 2.0 y MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura propia, sino que empaqueta varios modelos independientes en formato GGUF. Por un lado, Qwen3-TTS (del equipo Qwen de Alibaba Cloud) incluye un codec de audio (`qwen-tokenizer-12hz-Q8_0.gguf`), un modelo VoiceDesign de 1,7B en Q8_0 y Q4_K_M, y modelos Base para clonacion de voz de 1,7B y 0,6B en Q8_0. Por otro, ACE-Step 1.5 (de ACE Studio y StepFun) aporta un LM compositor de canciones (`acestep-5Hz-lm-1.7B` y `4B`), modelos musicales turbo y base (`acestep-v15-turbo`, `acestep-v15-xl-turbo`, `acestep-v15-base`) y un decodificador de audio VAE en BF16. Se incluye tambien Qwen3-Embedding-0.6B como encoder de texto para ACE-Step y MOSS-SoundEffect v2.0 (OpenMOSS) para efectos de sonido.

Las conversiones a GGUF fueron realizadas por Serveurperso y ilintar, y los ficheros son copias exactas de los commits referenciados en la model card. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) mediante Qwen3-TTS, con variantes de diseno de voz y clonacion de voz.
- Generacion de musica a partir de texto mediante ACE-Step 1.5, con modelos turbo y base.
- Generacion de efectos de sonido mediante MOSS-SoundEffect v2.0.
- Codificacion de texto con Qwen3-Embedding-0.6B como componente auxiliar del pipeline musical.
- Decodificacion de audio a traves del VAE BF16 de ACE-Step.
- Ejecucion local en formato GGUF, compatible con herramientas de inferencia basadas en llama.cpp.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Produccion de voces para videojuegos: usar Qwen3-TTS VoiceDesign y Base para generar dialogos de personajes con voces personalizadas o clonadas, integrandolo en el flujo de trabajo de Sonadra o en un pipeline propio con llama.cpp.
- Generacion de bandas sonoras de juego: emplear ACE-Step 1.5 (modelos turbo para iteracion rapida y base para mayor calidad) para crear temas musicales a partir de descripciones textuales.
- Efectos de sonido procedurales: utilizar MOSS-SoundEffect v2.0 para sintetizar efectos (impactos, ambientes, UI) sin banco de samples.
- Prototipado de audio en local sin conexion: al estar en GGUF y ser copias completas, permite montar un entorno offline de generacion de audio para pruebas o demos.
- Respaldo de dependencias en produccion: si los repositorios originales caen, un pipeline que apunte a este repo sigue funcionando sin cambios, ya que los ficheros son identicos.
- Investigacion comparativa de codecs y modelos de audio: el repositorio reune en un solo lugar codec TTS, LM musical y modelo de efectos, util para experimentar con combinaciones.
- Generacion de audio en entornos con GPU consumer: las cuantizaciones Q4_K_M y Q8_0 permiten ejecutar los modelos de 0,6B-1,7B en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del componente. Los modelos de 0,6B-1,7B en Q8_0 requieren aproximadamente 1-2 GB de VRAM, y los de 4B en Q8_0 alrededor de 4-5 GB. El VAE en BF16 y los modelos XL turbo pueden requerir mas.
- GPU recomendadas: no disponible en la informacion; por tamano, los modelos de 1,7B y 0,6B caben en GPUs consumer como RTX 3060/4060 en adelante, y los de 4B en RTX 4070/4080 o superiores.
- Cabe en GPU consumer: si, para los componentes de menor tamano en cuantizacion Q4_K_M o Q8_0; el conjunto completo (31,6 GB de repo) no cabe en una sola GPU consumer.
- Opciones de despliegue: llama.cpp y servidores compatibles con GGUF/endpoints; la model card no detalla otras herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HalfModest/sonadra-models (paquete) | ~1,85B agregados | no disponible | other (Apache 2.0 / MIT por componente) | Hugging Face, GGUF |
| Qwen3-TTS (original, Serveurperso/Qwen3-TTS-GGUF) | 0,6B-1,7B | no disponible | Apache 2.0 | Hugging Face |
| ACE-Step 1.5 (original, Serveurperso/ACE-Step-1.5-GGUF) | 1,7B-4B | no disponible | MIT | Hugging Face |
| MOSS-SoundEffect v2.0 (ilintar/moss-soundeffect-gguf) | no disponible | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal frente a los modelos individuales es que este repositorio agrupa todos los componentes en un solo lugar como respaldo, sin cambios en los pesos ni en las licencias.

## Limitaciones y advertencias

- No es un modelo unico: es un paquete de respaldo; el rendimiento y las limitaciones dependen de cada componente individual.
- Los metadatos del Hub agregan parametros de modelos distintos (1.854.243.840), por lo que esa cifra no debe interpretarse como el tamano de un solo modelo.
- La licencia del repositorio es "other" (open-model-licences); es necesario revisar las licencias individuales (Apache 2.0 y MIT) antes de uso comercial.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni limitaciones de contexto.
- El repo ocupa 31,6 GB, lo que exige espacio en disco considerable y descargas largas.
- Al ser copias de terceros, la actualizacion y el mantenimiento dependen de los repositorios originales y de los conversores (Serveurperso, ilintar).
- No se documentan benchmarks ni metricas de calidad objetivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HalfModest/sonadra-models
- Licencia Apache 2.0: https://huggingface.co/HalfModest/sonadra-models/blob/main/LICENSE-Apache-2.0.txt
- Qwen3-TTS (GitHub): https://github.com/QwenLM/Qwen3-TTS
- ACE-Step 1.5 (GitHub): https://github.com/ace-step/ACE-Step-1.5
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- MOSS-SoundEffect v2.0: https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0
- Conversiones GGUF (Qwen3-TTS): https://huggingface.co/Serveurperso/Qwen3-TTS-GGUF
- Conversiones GGUF (ACE-Step 1.5): https://huggingface.co/Serveurperso/ACE-Step-1.5-GGUF
- Conversiones GGUF (MOSS-SoundEffect): https://huggingface.co/ilintar/moss-soundeffect-gguf
