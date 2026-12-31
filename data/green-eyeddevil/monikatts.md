# Green-eyedDevil/MonikaTTS

## Resumen

MonikaTTS es un paquete de sintesis de voz (text-to-speech) en ingles construido como un bundle autonomo y portable sobre el modelo base Zyphra/ZONOS3-Mini, un modelo TTS de la familia ZONOS de Zyphra. Lo publica el usuario Green-eyedDevil en Hugging Face y su objetivo es clonar y reproducir una voz concreta (la del personaje Monika) de forma 100 % local, sin llamadas a la nube en tiempo de inferencia.

Tecnicamente se trata de un ajuste fino mediante LoRA de rango 32 sobre ZONOS3-Mini, con 886.172.520 parametros en los pesos completos segun los metadatos del Hub. El repositorio no solo incluye los pesos (en variante condicionada por embedding y en variante reference-free, ademas de un GGUF), sino tambien el corpus de entrenamiento (3.251 clips, 3,78 horas a 24 kHz), el codec oficial ZAC-1, el codigo de entrenamiento de Zyphra y dos runtimes de inferencia (SGLang y un servidor ggml CUDA nativo).

Su relevancia practica es que demuestra un flujo completo y reproducible de personalizacion de voz con presupuestos de VRAM muy bajos: 8,4 GB en la ruta SGLang canonica y 2,7 GB en la ruta GGUF reference-free, con latencias de 28 a 31 ms hasta el primer audio. Es un modelo de nicho, orientado a experimentacion y a despliegue local de una voz especifica, no a un uso generalista multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de la familia ZONOS (Zyphra/ZONOS3-Mini) con codec de audio ZAC-1 de 44,1 kHz en doble codec y adaptador LoRA de rango 32 sobre atencion y salida; detalles internos del backbone no disponibles |
| Parametros totales | 886.172.520 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variante reference-free convertida); cuantizaciones concretas no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible en el repositorio; el modelo base Zyphra/ZONOS3-Mini es Apache-2.0 y el trainer Zyphra/ZONOS3_finetuning es Apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en `model/merged/` y `model/merged_refree/`) y GGUF (`software/native/gguf/backbone-monika-refree.gguf`) |

Datos adicionales del bundle: tamano total del repositorio 18,7 GB; pesos fusionados 1,7 GB por variante; codec y registros acompanantes 13 GB; dataset de audio 631 MB (3.251 clips, 3,78 horas, 24 kHz); dataset codificado 9,2 MB; runtime nativo precompilado 1,2 GB.

## Arquitectura y entrenamiento

El modelo parte de ZONOS3-Mini, un sistema de sintesis de voz de Zyphra, y se adapta con un LoRA de rango 32 aplicado a las capas de atencion y de salida. Se publican dos variantes: una condicionada (`model/merged/`), que usa un embedding de hablante MECT de 192 dimensiones y codigos de referencia cacheados (`monika.codes.npy`, 7,9 s de audio, forma [118, 10]), y una variante reference-free (`model/merged_refree/`), en la que la voz queda incorporada en los pesos y no requiere audio ni embedding de referencia en inferencia. El audio se procesa con el codec oficial ZAC-1 en modo dual a 44,1 kHz.

El ajuste fino se realizo con el trainer oficial `Zyphra/ZONOS3_finetuning` (Apache-2.0, incluido en `finetune/`) durante 400 pasos, con batch de 4, learning rate 1e-4 y AdamW, consumiendo 2,5 GiB de VRAM en entrenamiento. La variante condicionada uso `--p-embedding 0.9 --p-reference 0`; la reference-free, `--p-embedding 0 --p-reference 0`. El corpus de entrenamiento son 3,78 horas de clips de la voz de Monika generados offline con el modelo de voz propietario Fish S3 Pro, con transcripciones exactas y recortados para eliminar silencios finales. El repositorio incluye el manifiesto, el dataset codificado y los scripts para reproducir el pipeline completo (`setup.sh`, `preprocess.py`, `finetune.py`, `merge_adapter.py`).

## Capacidades

- Sintesis de voz en ingles a partir de texto, con clonacion de una voz concreta (Monika) en dos modalidades: condicionada por embedding y reference-free.
- Control de velocidad de habla: el cliente aplica `speaking_rate=11.5` en frases interrogativas para mejorar la entonacion de pregunta.
- Inferencia 100 % local, sin llamadas a la nube en tiempo de ejecucion.
- Dos backends de servicio: SGLang (ruta canonica, con FlashInfer) y servidor ggml CUDA nativo precompilado (binarios sm120).
- Cliente Python autonomo (`software/zonos3_backend.py`) sin dependencias del proyecto original, con normalizacion de puntuacion final y una compuerta de tres intentos para garantizar finales limpios.
- Parche de offload a CPU del codificador de referencia, con ahorro de aproximadamente 7 GB de VRAM.
- API compatible con endpoints y servidor HTTP local (puerto 5013 en SGLang, 1919 en nativo).
- No se documentan capacidades de razonamiento, codigo, vision, tool calling, agentes ni modo thinking: el modelo es exclusivamente TTS.

## Casos de uso

- Doblaje y localizacion de contenido en ingles: el modelo sintetiza lineas de dialogo con una voz consistente; en las pruebas con 9 lineas de dialogo de apertura de un juego obtuvo 0,953 de similitud de hablante respecto al corpus de referencia y transcripcion exacta.
- Personajes virtuales y asistentes conversacionales: la ruta nativa reference-free (2,7 GB de VRAM) permite integrar la voz en un asistente local sin gestionar embeddings ni audio de referencia, con 28 a 42 ms hasta el primer audio.
- Prototipado de narrativa interactiva y videojuegos: el cliente Python y el servidor HTTP local permiten generar audio bajo demanda en un pipeline de assets, con 108 a 266 ms por frase en la ruta SGLang.
- Investigacion en ajuste fino de TTS: el bundle incluye dataset, manifiesto, codec y trainer oficial, de modo que sirve como referencia reproducible para entrenar LoRA de voz sobre ZONOS3-Mini con solo 2,5 GiB de VRAM.
- Despliegue en estaciones de trabajo con GPU de gama media: con 2,7 GB de VRAM en ggml CUDA y 8,4 GB en SGLang, cabe en tarjetas de consumo de 4 GB o mas (ruta nativa) sin depender de servicios externos.
- Generacion de locuciones para pruebas de accesibilidad y demos: la latencia de 28 a 31 ms hasta el primer audio y la generacion de 108 a 266 ms por frase permiten respuestas casi en tiempo real en aplicaciones interactivas.
- Evaluacion comparativa de codecs y cuantizaciones: el repositorio incluye el codec ZAC-1, el dataset codificado y dos formatos de pesos (safetensors y GGUF), lo que facilita medir el impacto de la cuantizacion en calidad de voz (0,953 frente a 0,848-0,893 de similitud).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor si publica mediciones propias de inferencia en una RTX 5090:

| Metrica | SGLang + LoRA condicionado | ggml nativo + GGUF reference-free |
|---|---|---|
| Tiempo hasta el primer audio | 28-31 ms | 28-42 ms |
| Tiempo por frase | 108-266 ms | 219-280 ms |
| VRAM del servidor | 8,4 GB | 2,7 GB |
| Similitud de hablante (corpus Fish Audio Monika, dialogo de 9 lineas) | 0,953 | 0,848-0,893 |
| Requiere audio/embedding de referencia | Si (embedding MECT de 192 d y codigos cacheados) | No |
| Entonacion de preguntas | Canonica | Ligeramente menos precisa |

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 10 GB libres para la ruta SGLang canonica (8,4 GB de servidor medidos) y 2 a 4 GB para la ruta ggml CUDA nativa (2,7 GB medidos).
- GPU recomendadas: el autor reporta mediciones en RTX 5090; los binarios nativos son sm120. La ruta SGLang requiere toolkit CUDA 12.8 o 13.5 para compilar los kernels FlashInfer en el primer arranque (`CPATH=/usr/local/cuda-13.5/include`).
- GPU de consumo: la ruta ggml reference-free cabe en tarjetas consumer con 4 GB o mas de VRAM; la ruta SGLang exige al menos unos 10 GB libres.
- Opciones de despliegue: SGLang (`sglang-omni`, servidor local en 127.0.0.1:5013), servidor ggml CUDA nativo precompilado (puerto 1919) y cliente Python propio (`software/zonos3_backend.py`). No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: 28 a 31 ms hasta el primer audio y 108 a 266 ms por frase en SGLang; 28 a 42 ms hasta el primer audio y 219 a 280 ms por frase en nativo (mediciones en RTX 5090).
- Entrenamiento: 2,5 GiB de VRAM con el trainer oficial para el LoRA de rango 32.
- Ahorro adicional: el parche `patches/patch_zonos3_stages.py` aplica offload a CPU del codificador de referencia y libera aproximadamente 7 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonikaTTS (este modelo) | 886.172.520 | No disponible | 28-31 ms hasta primer audio; similitud 0,953 (SGLang) y 0,848-0,893 (GGUF) | No disponible en el repo; base y trainer Apache-2.0 | Hugging Face, bundle local de 18,7 GB |
| Zyphra/ZONOS3-Mini | No disponible | No disponible | Modelo base sin ajuste de voz Monika; sin metricas publicadas en la informacion disponible | Apache-2.0 | Hugging Face |
| Zyphra/ZONOS3_finetuning | No disponible (es un trainer, no un modelo) | No aplica | No aplica | Apache-2.0 | Incluido en `finetune/` |

No se dispone de datos de otros modelos TTS comparables (parametros, contexto o metricas) en la informacion proporcionada, por lo que la comparativa se limita a la relacion con su modelo base y su trainer.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no hay soporte multilingue documentado.
- La licencia del repositorio figura como no disponible, aunque el modelo base y el trainer son Apache-2.0. Antes de un uso comercial hay que verificar la licencia efectiva de los pesos derivados y del bundle.
- El corpus de entrenamiento se genero con el modelo propietario Fish S3 Pro a partir de la voz de un personaje; pueden existir restricciones de derechos sobre la voz clonada que no se detallan en el repositorio.
- La variante reference-free tiene peor calidad de entonacion en preguntas y menor similitud de hablante (0,848-0,893 frente a 0,953).
- El cliente aplica mitigaciones heuristicas (normalizacion de punto final a coma, `speaking_rate=11.5` en interrogativas y compuerta de tres intentos) porque el modelo tiende a cerrar antes de tiempo y recortar consonantes finales; esto implica posibles reintentos y latencia adicional en frases con finales problematicos.
- La ruta SGLang requiere CUDA 12.8 o 13.5 y compilacion JIT de FlashInfer en el primer arranque; los binarios nativos precompilados son sm120, por lo que en otras arquitecturas de GPU puede ser necesario recompilar.
- El repositorio pesa 18,7 GB, de los cuales 13 GB corresponden al codec y registros, lo que puede ser un cuello de botella para despliegues con almacenamiento limitado.
- Riesgo de alucinacion a nivel de contenido: como todo TTS, la fidelidad a la transcripcion debe validarse; el autor reporta transcripcion exacta en el dialogo de prueba, pero no hay evaluacion sistematica con un conjunto amplio.
- No se documentan sesgos de genero, acento o prosodia mas alla de la voz unica clonada.
- No hay informacion sobre longitud de contexto, limites de duracion de audio por peticion ni rendimiento en GPUs distintas de la RTX 5090.

## Enlaces

- Hugging Face: https://huggingface.co/Green-eyedDevil/MonikaTTS
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini
- Trainer oficial: https://huggingface.co/Zyphra/ZONOS3_finetuning (incluido en `finetune/` del repositorio)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
