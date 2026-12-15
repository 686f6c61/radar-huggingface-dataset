# justusraw/Ministral-3-3B-Parakeet-formatter

## Resumen

Ministral-3-3B-Parakeet-formatter es un ajuste fino (fine-tune) del modelo Ministral-3-3B-Instruct-2512 de Mistral AI, publicado por el usuario justusraw en formato GGUF cuantizado con imatrix. Su proposito es actuar como post-procesador de transcripciones de voz (ASR): recibe texto crudo generado por motores como Parakeet-TDT, Whisper, Cohere Transcribe o Qwen3-ASR y devuelve texto limpio con puntuacion, mayusculas, correccion de errores tipicos de ASR, eliminacion de muletillas, normalizacion de numeros y horas, resolucion de autocorrecciones habladas y conversion de enumeraciones dictadas en listas.

El modelo tiene 3.429.006.336 parametros (aproximadamente 3,4 mil millones) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial. Esta orientado a ejecucion local en Apple Silicon y portatiles, con dos cuantizaciones disponibles (Q4_K_M y Q6_K) que ocupan entre 2,00 y 2,63 GiB en disco y requieren aproximadamente 2,58 a 3,2 GB de RAM. Segun la model card, la version v4 es tres veces mas rapida que la anterior Qwen3.5-4B-Parakeet-formatter (0,34 s frente a 1,10 s de latencia mediana en un Apple M2 Pro) y supera 32/32 pruebas de autocorreccion y negacion en ingles y aleman.

Es relevante ahora porque ofrece una alternativa local y privada a aplicaciones de limpieza de dictado en la nube como Wispr Flow, integrándose con MacParakeet, LM Studio, Ollama y llama.cpp mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada en la model card) |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q6_K (imatrix) |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3B-Instruct-2512 de Mistral AI, un transformer denso de aproximadamente 3,4 mil millones de parametros, y ha sido ajustado especificamente para tareas de limpieza de dictado y post-procesamiento de ASR. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO durante el ajuste fino; estos datos figuran como no disponibles.

La innovacion principal es el enfoque de tarea: en lugar de un asistente general, el modelo esta especializado en transformaciones deterministas de texto dictado (puntuacion, truecasing, casing de sustantivos en aleman, eliminacion de muletillas, normalizacion de numeros y horas, resolucion de autocorrecciones como "Tuesday no Thursday" frente a negaciones reales como "Tuesday not Thursday", y conversion de enumeraciones habladas en listas numeradas). La model card indica que el modelo base no incorpora modo de razonamiento (thinking mode), por lo que no requiere ediciones de plantilla de chat para desactivarlo. Las cuantizaciones emplean imatrix, lo que mejora la fidelidad respecto a cuantizaciones estandar en modelos pequenos.

## Capacidades

- Limpieza de transcripciones ASR: puntuacion, mayusculas, truecasing y casing de sustantivos en aleman.
- Eliminacion de muletillas y ruido conversacional ("um", "eh", etc.).
- Normalizacion de numeros, horas y fechas ("three PM" a "3 pm", "zehn Uhr" a "10 Uhr").
- Resolucion de autocorrecciones habladas ("Tuesday no Thursday" a "Thursday") preservando negaciones reales ("Tuesday not Thursday").
- Correccion de errores tipicos de reconocimiento de voz.
- Conversion de enumeraciones dictadas en listas numeradas o con guiones.
- Preservacion del idioma y las palabras del hablante (no reescribe ni resume).
- Soporte bilingue ingles-aleman.
- Salida en texto plano (no JSON), pensada para integrarse en pipelines de dictado.
- Compatible con tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo esta orientado a una unica transformacion de texto.
- Capacidades de vision o audio: no disponibles (el audio lo procesa el motor ASR externo).

## Casos de uso

- Dictado en MacParakeet: el modelo se conecta como proveedor compatible con OpenAI en LM Studio, Ollama o llama-server y limpia cada transcripcion antes de pegarla en la aplicacion activa, con perfiles por aplicacion (codigo, mensajeria, correo, notas, terminal).
- Alternativa local a Wispr Flow: sustituye la limpieza en la nube por inferencia local en Apple Silicon, manteniendo la privacidad del texto dictado y eliminando la dependencia de servicios externos.
- Post-procesamiento de Whisper o Parakeet-TDT en pipelines propios: cualquier flujo que llame a un endpoint local `/v1/chat/completions` puede insertar este modelo entre el ASR y el consumidor final del texto.
- Notas de reunion y actas: convierte enumeraciones habladas ("first..., second..., third...") en listas estructuradas y normaliza horas y cifras, lo que facilita el posterior procesamiento o almacenamiento.
- Dictado bilingue ingles-aleman: al preservar el idioma del hablante, es adecuado para usuarios que alternan entre ambos idiomas en un mismo dia o contexto profesional.
- Integracion en editores y terminales: con el prompt y el perfil `App: code` o `App: terminal`, el modelo produce texto limpio para comandos o fragmentos de codigo dictados, reduciendo errores de puntuacion y formato.
- Automatizacion de correo y mensajeria: con los perfiles `App: email` y `App: messaging`, el modelo aplica un formato coherente con el canal de destino sin reescribir el contenido.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Latencia mediana en Apple M2 Pro | 0,34 s (frente a 1,10 s de Qwen3.5-4B-Parakeet-formatter v3) |
| RAM necesaria (Q4_K_M) | ~2,58 GB |
| RAM necesaria (Q6_K) | ~3,2 GB |
| Pruebas de autocorreccion y negacion (en/de) | 32/32 superadas |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~2,58 GB con Q4_K_M y ~3,2 GB con Q6_K en Apple Silicon (unified memory).
- GPU recomendadas: no se especifican GPU dedicadas en la model card; el enfoque declarado es Apple Silicon (probado en M2 Pro) y portatiles con 16 GB de RAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM para Q4_K_M y 5 GB para Q6_K, aunque no hay datos de rendimiento especificos en GPU dedicada.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/justusraw/Ministral-3-3B-Parakeet-formatter:Q4_K_M`), llama.cpp (`llama-server`), Jan, KoboldCpp y cualquier runner GGUF compatible con OpenAI.
- Latencia y throughput estimados: 0,34 s de latencia mediana en Apple M2 Pro con Q4_K_M; throughput no disponible.
- Configuracion recomendada: contexto de 4096 tokens, maximo de 1536 tokens de salida, temperatura 0.0 (o 0.2 si el cliente la fija).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-3B-Parakeet-formatter | 3,43 B | 4096 | Limpieza de dictado en/de | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-4B-Parakeet-formatter v3 | ~4 B | no disponible | Limpieza de dictado | no disponible | GGUF en Hugging Face |
| Ministral-3-3B-Instruct-2512 (base) | 3,43 B | no disponible | Asistente general | Apache 2.0 | BF16 en Hugging Face |

Frente a Qwen3.5-4B-Parakeet-formatter v3, este modelo es tres veces mas rapido en latencia mediana (0,34 s frente a 1,10 s) y no requiere desactivar modo de razonamiento. Frente al modelo base Ministral-3-3B-Instruct-2512, el ajuste fino especializa la salida en tareas de limpieza de dictado con formatos verificados.

## Limitaciones y advertencias

- Solo soporta ingles y aleman; otros idiomas no estan cubiertos.
- La salida es texto plano, no JSON. En MacParakeet debe usarse el proveedor "OpenAI-compatible" en lugar del proveedor integrado "LM Studio", que fuerza un esquema JSON y provoca respuestas vacias o truncadas.
- El contexto recomendado es de 4096 tokens; transcripciones muy largas pueden requerir fragmentacion.
- El modelo no realiza reconocimiento de voz: depende de un motor ASR externo (Parakeet-TDT, Whisper, Cohere Transcribe, Qwen3-ASR).
- Riesgo de alucinacion: no se documenta en la model card; al estar orientado a transformaciones deterministas con temperatura 0.0, el riesgo deberia ser bajo, pero no hay evaluacion publicada al respecto.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Ministral-3-3B-Instruct-2512 de Mistral AI.
- El modelo esta pensado para preservar el idioma y las palabras del hablante; no debe usarse como asistente conversacional general ni para tareas de razonamiento complejo.
- Los datos de rendimiento se limitan a una prueba en Apple M2 Pro; no hay mediciones publicadas en GPU dedicada ni en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/justusraw/Ministral-3-3B-Parakeet-formatter
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Version anterior: https://huggingface.co/justusraw/Qwen3.5-4B-Parakeet-formatter
