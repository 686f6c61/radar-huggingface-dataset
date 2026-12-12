# justusraw/Ministral-3-3B-Parakeet-formatter

## Resumen

Ministral-3-3B-Parakeet-formatter es un ajuste fino (fine-tuning) del modelo Ministral-3-3B-Instruct-2512 de Mistral AI, publicado por el usuario justusraw en formato GGUF. Su funcion no es la generacion de texto general, sino el post-procesado de transcripciones de voz a texto (ASR): limpieza de dictado, puntuacion, mayusculas, eliminacion de muletillas, normalizacion de numeros y horas, resolucion de autocorrecciones habladas y conversion de enumeraciones dictadas en listas. Esta pensado para ejecutarse localmente en equipos de sobremesa, con especial enfasis en Apple Silicon, y como alternativa local a servicios en la nube de limpieza de dictado como Wispr Flow.

El modelo hereda la arquitectura y el conocimiento del Ministral-3-3B-Instruct-2512 (3.429.006.336 parametros, licencia Apache 2.0) y anade un comportamiento especifico para limpiar transcripciones sin alterar el idioma ni las palabras del hablante. Es bilingue ingles-aleman y esta distribuido en cuantizaciones Q4_K_M y Q6_K con imatrix, lo que permite ejecutarlo en portatiles con 16 GB de RAM. Segun el autor, la version v4 corre tres veces mas rapido que su predecesor Qwen3.5-4B-Parakeet-formatter en un Apple M2 Pro (0,37 s de latencia mediana frente a 1,10 s), ocupa 2,58 GB de RAM y supera 32 de 32 comprobaciones de autocorreccion y negacion en ingles y aleman.

Su relevancia actual radica en que cubre un hueco concreto: el post-procesado de dictado de alta calidad ejecutado de forma totalmente local y privada, integrable con motores ASR como Parakeet-TDT, Whisper, Cohere Transcribe o Qwen3-ASR, y con aplicaciones de dictado como MacParakeet, Superwhisper o VoiceInk mediante una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Ministral-3-3B-Instruct-2512) |
| Parametros totales | 3.429.006.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion recomendada por el autor) |
| Tipos de cuantizacion | Q4_K_M (imatrix), Q6_K (imatrix) |
| Idiomas soportados | Ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-3B-Instruct-2512-BF16, un transformer denso de aproximadamente 3,4 mil millones de parametros de Mistral AI, y se ha ajustado especificamente para tareas de limpieza de dictado y post-procesado de ASR. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el ajuste fino; esa informacion no esta disponible.

Las innovaciones destacables documentadas por el autor son de caracter practico: el modelo no incorpora modo de razonamiento (no hay etiquetas think que desactivar), lo que simplifica la integracion en pipelines de dictado; las cuantizaciones se generaron con imatrix para preservar calidad en tamanos reducidos; y el modelo esta disenado para responder a un prompt especifico que instruye sobre la tarea de limpieza (idioma, puntuacion, autocorrecciones, muletillas, numeros, errores de ASR y listas). El autor reporta que la version v4 supera 32 de 32 comprobaciones de autocorreccion y negacion en ingles y aleman, y que corre a 0,37 s de latencia mediana en un Apple M2 Pro.

## Capacidades

- Limpieza de transcripciones de voz a texto: puntuacion, mayusculas, capitalizacion de sustantivos en aleman y eliminacion de muletillas.
- Resolucion de autocorrecciones habladas (por ejemplo, "Tuesday no Thursday" se convierte en "Thursday") manteniendo las negaciones reales (por ejemplo, "Tuesday not Thursday").
- Normalizacion de numeros, horas y expresiones habladas (por ejemplo, "three PM" pasa a "3 pm").
- Conversion de enumeraciones dictadas en listas numeradas o con guiones.
- Correccion de errores comunes de ASR.
- Preservacion del idioma y las palabras del hablante.
- Soporte bilingue ingles-aleman.
- Salida en texto plano (no genera JSON).
- Sin modo de razonamiento (no emplea etiquetas think).
- Compatibilidad con endpoints compatibles con OpenAI (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Dictado local en MacParakeet: el modelo se conecta mediante el proveedor compatible con OpenAI apuntando a LM Studio, Ollama o `llama-server`, y limpia la transcripcion antes de pegarla en la aplicacion activa. Es adecuado por su baja latencia (0,37 s en M2 Pro) y su bajo consumo de RAM (2,58 GB).
- Post-procesado de Whisper o Parakeet-TDT en pipelines propios: tras ejecutar el motor ASR, se envia la transcripcion cruda al modelo con el prompt de limpieza para obtener texto con puntuacion y formato correctos.
- Alternativa local a Wispr Flow: sustituye el servicio en la nube por inferencia local, manteniendo la privacidad del audio y del texto dictado.
- Dictado bilingue ingles-aleman: el modelo conserva el idioma del hablante y aplica reglas especificas como la capitalizacion de sustantivos en aleman.
- Integracion con Superwhisper, VoiceInk, Handy o MacWhisper: cualquiera de estas aplicaciones puede apuntar a un endpoint local compatible con OpenAI para limpiar el dictado.
- Perfiles por aplicacion: el prompt admite un campo `App:` (code, messaging, email, browser, notes, docs, terminal) para adaptar el formato de salida al contexto de destino.
- Despliegue en portatiles con 16 GB de RAM: la cuantizacion Q4_K_M (2,00 GiB, ~2,58 GB de RAM) permite ejecutar el modelo junto con el motor ASR en equipos de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor unicamente reporta metricas propias de la tarea:

| Metrica | Valor reportado |
|---|---|
| Latencia mediana (Apple M2 Pro) | 0,37 s (frente a 1,10 s del Qwen3.5-4B-Parakeet-formatter v3) |
| RAM en Apple Silicon (Q4_K_M) | ~2,58 GB |
| RAM en Apple Silicon (Q6_K) | ~3,2 GB |
| Comprobaciones de autocorreccion y negacion (en + de) | 32/32 superadas |
| Temperatura de evaluacion | 0,0 |

## Requisitos de hardware

- VRAM/RAM estimada: ~2,58 GB con Q4_K_M y ~3,2 GB con Q6_K en Apple Silicon.
- GPU recomendadas: no se especifican GPU dedicadas en la informacion disponible; el autor enfatiza Apple Silicon (probado en M2 Pro).
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 3-4 GB de VRAM libre para Q4_K_M; tambien en CPU.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/justusraw/Ministral-3-3B-Parakeet-formatter:Q4_K_M`), `llama.cpp` (`llama-server`), Jan, KoboldCpp y cualquier runner GGUF compatible con OpenAI.
- Latencia y throughput: 0,37 s de latencia mediana en Apple M2 Pro con Q4_K_M a temperatura 0,0; no se documenta throughput en tokens por segundo.
- Configuracion recomendada: contexto de 4096 tokens, maximo de 1536 tokens de salida, temperatura 0,0 (o 0,2 segun el cliente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Ministral-3-3B-Parakeet-formatter (este) | 3,43 B | 4096 (recomendado) | Limpieza de dictado en/de | Apache 2.0 | GGUF |
| Qwen3.5-4B-Parakeet-formatter v3 | ~4 B (no confirmado) | no disponible | Limpieza de dictado | no disponible | GGUF |
| Ministral-3-3B-Instruct-2512 (base) | 3,43 B | no disponible | Instrucciones generales | Apache 2.0 | BF16, GGUF |

El autor compara explicitamente con su version anterior basada en Qwen3.5-4B, senalando que la nueva version es tres veces mas rapida en M2 Pro (0,37 s frente a 1,10 s), ocupa menos RAM y no requiere desactivar modo de razonamiento. No se dispone de datos de benchmarks comparativos adicionales.

## Limitaciones y advertencias

- Modelo especializado: no esta pensado para generacion de texto general, razonamiento complejo, codigo ni matematicas; su rendimiento fuera de la tarea de limpieza de dictado no esta documentado.
- Solo admite ingles y aleman; otros idiomas pueden degradarse o no estar soportados.
- Salida en texto plano: no genera JSON, lo que provoca respuestas vacias o truncadas si se usa con esquemas estrictos como el proveedor LM Studio integrado en MacParakeet.
- Contexto limitado a 4096 tokens en la configuracion recomendada, adecuado para dictados pero no para documentos largos.
- Riesgo de alucinacion o de alterar el contenido original al "corregir" transcripciones ambiguas; se recomienda temperatura 0,0 y revision en casos sensibles.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de las 32 comprobaciones de autocorreccion y negacion.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la mayoria de referencias habituales; conviene verificar la vigencia del repositorio antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/justusraw/Ministral-3-3B-Parakeet-formatter
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Version anterior del autor: https://huggingface.co/justusraw/Qwen3.5-4B-Parakeet-formatter
- No se han proporcionado enlaces adicionales (papers, blogs, repos, demos) en la informacion disponible.
