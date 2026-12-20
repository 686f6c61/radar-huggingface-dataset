# jorge-menjivar/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-VoiceDesign es un modelo de sintesis de voz (text-to-speech) de la familia Qwen3-TTS desarrollada por el equipo Qwen de Alibaba Cloud. La variante VoiceDesign permite describir la voz deseada mediante una instruccion en lenguaje natural, en lugar de seleccionar un hablante predefinido o clonar un audio de referencia. El modelo opera con una frecuencia de muestreo de 12 Hz en la representacion de tokens de audio y cuenta con 1.733.157.888 parametros totales.

Esta ficha corresponde a la conversion a formato GGUF realizada por el usuario jorge-menjivar, pensada para su uso con llama.cpp. La conversion separa los pesos en dos ficheros: un "talker" (modelo de texto cuantizado a Q4_K_M) y un fichero `mmproj` con el predictor de codigos y el decodificador de codec (code2wav) en BF16. Es una conversion no oficial, sin afiliacion con el equipo Qwen.

Su relevancia practica radica en que permite ejecutar un modelo TTS de 1.7B en hardware de consumo mediante llama.cpp, con un peso combinado de aproximadamente 1,7 GB entre ambos ficheros, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de Qwen3-TTS con "talker" (modelo de texto) + predictor de codigos + decodificador de codec (code2wav); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 1.733.157.888 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el talker (169 tensores Q4_K, 29 Q6_K, 113 F32); mmproj en BF16/F16/F32 |
| Idiomas soportados | No disponible en los metadatos; el ejemplo de uso emplea `--tts-lang english` |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp): `Qwen3-TTS-12Hz-1.7B-VoiceDesign-Q4_K_M.gguf` (talker, 1.035.971.520 bytes) y `mmproj-Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16.gguf` (676.507.744 bytes) |

## Arquitectura y entrenamiento

La informacion disponible describe la estructura de la conversion pero no la arquitectura interna completa del modelo original. La conversion GGUF separa los pesos en dos componentes: un fichero "talker" que corresponde al modelo de texto y un fichero `mmproj` que contiene el predictor de codigos y el decodificador de codec (code2wav). El talker procesa texto y tokens de habla conjuntamente, segun se indica en la model card.

La cuantizacion del talker se realizo con `llama-quantize` estandar a Q4_K_M, sin overrides ni importance matrix: matrices y `token_embd` en Q4_K (con `text_projection` plegado por el conversor, seguido de la tabla de codec de 155.008 filas), `attn_v` y `ffn_down` en Q6_K en las capas seleccionadas por `use_more_bits`, y `output` (cabeza de codec) en Q6_K, con las normas en F32. Se probo una version con importance matrix y se descarto: la matriz se genero con texto generico, pero el talker lee texto y tokens de habla a la vez, y en las pruebas empeoro la calidad del habla (mayor tasa de error de palabras y algunas frases corruptas). El `mmproj` se mantiene a precision completa (171 F32, 102 BF16, 29 F16); el conversor fuerza F16 o F32 en kernels de convolucion y en el `ffn_down` del predictor de codigos.

La conversion se realizo con llama.cpp `master` en el commit `b8d32bd`, con una correccion en `conversion/qwen3tts.py` para escribir solo el lado de generacion (predictor de codigos + decodificador de codec) en checkpoints sin speaker encoder, como es el caso de VoiceDesign. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con la particularidad de VoiceDesign: la voz se describe mediante una instruccion en lenguaje natural.
- Generacion de habla en ingles segun el ejemplo de uso (`--tts-lang english`); el conjunto completo de idiomas no esta documentado en la informacion disponible.
- Salida en audio WAV mediante la herramienta `llama-tts` de llama.cpp.
- Funciona en CPU: la verificacion reportada se realizo con `llama-tts` en CPU sobre una frase en ingles.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision en la informacion disponible; es un modelo especializado en TTS.

## Casos de uso

- Generacion de locuciones para contenido divulgativo o educativo: el modelo sintetiza texto a audio desde CPU con llama.cpp, lo que permite generar narraciones en lote sin depender de servicios en la nube.
- Prototipado de interfaces de voz: al poder describir la voz en lenguaje natural (variante VoiceDesign), se pueden explorar distintos estilos de locucion antes de fijar una voz definitiva en produccion.
- Audiolibros y lectura de articulos: el modelo convierte parrafos de texto en audio WAV, adecuado para pipelines por lotes en maquinas sin GPU dedicada dado su tamano reducido (aproximadamente 1,7 GB en Q4_K_M + mmproj BF16).
- Sistemas de accesibilidad: lectura en voz alta de contenido textual para usuarios con discapacidad visual, ejecutandose localmente con llama.cpp sin envio de datos a terceros.
- Integracion en aplicaciones de escritorio o embebidas: el formato GGUF y el soporte de llama.cpp facilitan la distribucion junto a una aplicacion nativa, con la licencia Apache 2.0 permitiendo uso comercial.
- Evaluacion y experimentacion en investigacion: el modelo sirve como referencia TTS de 1.7B cuantizado para comparar calidad de sintesis con otras aproximaciones, aunque la model card advierte de que esta variante no paso la prueba de escucha extensa realizada con los ficheros CustomVoice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es cualitativa: con `llama-tts` en CPU y una frase en ingles, el modelo Qwen3-ASR-1.7B transcribio la salida palabra por palabra. La model card indica ademas que esta variante no se incluyo en la prueba de escucha mas larga realizada con los ficheros CustomVoice, aunque usa la misma cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los ficheros suman aproximadamente 1,71 GB en disco (talker Q4_K_M de 1.035.971.520 bytes + mmproj BF16 de 676.507.744 bytes), por lo que la huella en memoria es del orden de 2 GB mas overhead de ejecucion.
- GPU recomendadas: no se especifican; el modelo cabe en GPU de consumo por tamano, pero la informacion disponible solo documenta ejecucion en CPU.
- Cabe en GPU de consumo: si, por el tamano de los ficheros (aproximadamente 1,7 GB), aunque no hay datos de pruebas en GPU concretas.
- Opciones de despliegue: llama.cpp (`llama-tts` con `-m` y `--mmproj`). No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign (GGUF, esta ficha) | 1.733.157.888 | No disponible | GGUF (talker Q4_K_M + mmproj BF16) | Apache 2.0 | Variante VoiceDesign: voz descrita por instruccion en lenguaje natural; conversion no oficial |
| Qwen3-TTS-12Hz-1.7B-Base (GGUF de ggml-org) | 1,7B (misma familia) | No disponible | GGUF | Apache 2.0 | Version Base oficial en GGUF; la cuantizacion Q4_K_M de esta ficha replica su colocacion de tensores |
| Qwen3-TTS-12Hz-1.7B-CustomVoice | 1,7B (misma familia) | No disponible | No disponible | Apache 2.0 | Variante con speaker encoder; no convertible a GGUF en el commit usado sin la correccion descrita |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: los ficheros no estan hechos ni afiliados por el equipo Qwen; los cambios respecto al original son la conversion a GGUF y la cuantizacion.
- Limitacion de la herramienta: en el commit de llama.cpp usado, `llama-tts` no tiene opcion para pasar la instruccion de descripcion de voz, por lo que sintetiza sin ella y el modelo elige una voz. Solo un runtime que construya el prompt upstream (turno de instruccion antes del texto) puede aprovechar VoiceDesign tal cual.
- La version con importance matrix se descarto por degradar el habla (mayor tasa de error de palabras y frases corruptas); no se recomienda regenerar con imatrix generica.
- Requiere ambos ficheros (talker y `mmproj`); usar solo uno no es funcional.
- La verificacion reportada es una unica frase en ingles; la calidad en otros idiomas o frases largas no esta documentada.
- Esta variante no paso la prueba de escucha extensa realizada con los ficheros CustomVoice.
- Idiomas soportados no documentados en los metadatos; no asumir cobertura multilingue sin validacion.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; en TTS, la calidad de pronunciacion y prosodia depende del texto de entrada y de la instruccion de voz.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el fichero LICENSE se copia del repositorio QwenLM/Qwen3-TTS (Copyright 2026 Alibaba Cloud).
- Los tensores se escriben con las 4 dimensiones (con unos finales); un lector debe descartarlas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign
- GGUF oficial de la variante Base: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
