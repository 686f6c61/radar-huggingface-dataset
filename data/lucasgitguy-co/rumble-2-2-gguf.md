# Lucasgitguy-co/Rumble-2.2-GGUF

## Resumen

Rumble-2.2-GGUF es la version cuantizada en formato GGUF de Rumble-2.2, un modelo de reconocimiento automatico del habla (ASR) desarrollado por Lucasgitguy-co y derivado del modelo base Reson8/Rumble-2-Flash. Su proposito es permitir la transcripcion de audio en local mediante llama.cpp, sin depender de infraestructura en la nube, gracias a una arquitectura multimodal que combina un codificador de audio y un decodificador de texto basado en Qwen3-ASR.

El modelo ocupa 322,26 millones de parametros y se distribuye como dos piezas separadas: el decodificador de texto (en cuantizaciones BF16, Q8_0, Q5_K_M y Q4_K_M) y el codificador de audio en formato `mmproj` (F16 y Q8_0). Cubre 16 idiomas, entre ellos el gales y el suajili, dos de los idiomas peor cubiertos por los sistemas ASR comerciales habituales.

Su relevancia actual radica en que el autor publica una evaluacion honesta con un veredicto explicito: el modelo solo supera a alternativas en gales y en suajili sobre Common Voice, mientras que para el resto de idiomas el modelo original Rumble-2-Flash es igual o mejor. Es, por tanto, una ficha de interes para quien necesite ASR local en idiomas de bajos recursos y quiera ejecutarlo en hardware modesto con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto: codificador de audio (audio tower) + proyector multimodal + decodificador de texto Qwen3-ASR |
| Parametros totales | 322.255.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en el ejemplo de `llama-server` con `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0, Q5_K_M, Q4_K_M (decodificador); F16 y Q8_0 (codificador de audio `mmproj`) |
| Idiomas soportados | 16: cy, sw, ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors BF16 |

## Arquitectura y entrenamiento

Rumble-2.2 es un modelo de reconocimiento automatico del habla con arquitectura de dos torres: un codificador de audio que procesa la senal acustica y un decodificador de texto de tipo Qwen3-ASR que genera la transcripcion. Entre ambos se situa un proyector multimodal (`multi_modal_projector.linear_1/2`) que alinea las representaciones de audio con el espacio de tokens del decodificador. El modelo emplea M-RoPE con secciones (24, 20, 20), un esquema de codificacion posicional rotatoria multidimensional que el autor tuvo que escribir explicitamente durante la conversion a GGUF.

Los datos de entrenamiento se apoyan en tres corpus publicos: `google/fleurs`, `espnet/yodas2.1` y `fixie-ai/common_voice_17_0`. No se dispone de informacion sobre el numero total de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit 1579b0254) y requirio tres parches documentados en el repositorio: reutilizar el pre-tokenizer de Qwen2, mapear los nombres de tensor de Transformers 5 (`model.audio_tower.*` y `multi_modal_projector.linear_1/2`) a los esperados por llama.cpp y escribir las secciones M-RoPE.

## Capacidades

- Transcripcion de audio a texto (ASR) en 16 idiomas, con deteccion automatica del idioma cuando no se especifica.
- Seleccion manual del idioma mediante `chat_template_kwargs` con la clave `language`, lo que mejora la precision en idiomas de bajos recursos.
- Opciones de transcripcion configurables via `chat_template_kwargs`: `verbatim` (transcripcion literal), `digits` (formato de numeros) y `filler` (muletillas).
- Entrada de audio en WAV a 16 kHz, enviada como `input_audio` en la API compatible con OpenAI de `llama-server`.
- Modo de deteccion de idioma: sin `language`, la respuesta comienza con el prefijo `language X<asr_text>`.
- Plantilla de chat propia embebida en el GGUF.
- No se documentan capacidades de vision, generacion de texto general, tool calling ni razonamiento multi-paso; el modelo esta especializado en ASR.

## Casos de uso

- Transcripcion local de reuniones y entrevistas: el modelo procesa audio WAV de 16 kHz en `llama-server` con contexto de 4096 tokens, lo que permite transcribir fragmentos de varios minutos sin enviar datos a servicios externos.
- Subtitulado de contenido en gales o suajili: es el caso en el que el autor recomienda explicitamente este modelo frente a alternativas, con tasas de error de 37,90 % en gales y 26,86 % en suajili en FLEURS (Transformers, fp16).
- Despliegue en dispositivos con recursos limitados: la combinacion Q8_0 (330 MB) + `mmproj` F16 (361 MB) ocupa menos de 700 MB en disco, apta para portatiles sin GPU dedicada mediante llama.cpp.
- Procesamiento por lotes de audio en servidores internos: la API compatible con OpenAI de `llama-server` permite integrar la transcripcion en pipelines existentes sin cambiar el codigo cliente.
- Aplicaciones de accesibilidad en 16 idiomas: la deteccion automatica de idioma simplifica el soporte de usuarios multilingues sin configuracion previa.
- Investigacion en ASR para idiomas de bajos recursos: el codigo de entrenamiento y evaluacion esta publicado en GitHub, lo que facilita reproducir y extender los experimentos con FLEURS, YODAS2.1 y Common Voice 17.
- Transcripcion con control de formato: las opciones `verbatim`, `digits` y `filler` permiten adaptar la salida a requisitos de transcripcion literal o normalizada segun el caso.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre 20 clips de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma indicado. El autor advierte de que 20 clips es una muestra pequena y que diferencias de uno o dos puntos entre filas son mayoritariamente ruido.

| Runtime y archivos | Gales | Suajili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| GGUF BF16 + mmproj F16 (llama.cpp) | 39,52 | 31,41 | 4,83 | 3,89 | 6,45 | 3,34 |
| GGUF Q8_0 + mmproj F16 (llama.cpp) | 39,11 | 31,41 | 4,43 | 4,30 | 6,12 | 3,34 |
| GGUF Q5_K_M + mmproj F16 (llama.cpp) | 38,71 | 29,98 | 5,63 | 3,69 | 6,90 | 4,80 |
| GGUF Q4_K_M + mmproj F16 (llama.cpp) | 46,17 | 39,09 | 7,04 | 5,74 | 7,23 | 4,38 |
| GGUF Q4_K_M + mmproj Q8_0 (llama.cpp) | 45,77 | 38,61 | 7,04 | 5,74 | 7,34 | 4,18 |

Conclusiones declaradas por el autor: la pareja recomendada es Q8_0 o Q5_K_M con `mmproj` F16; Q4_K_M pierde unos 8 puntos en gales y 12 en suajili; incluso en BF16, llama.cpp queda unos 4,5 puntos por detras de Transformers en suajili con estos clips. El `mmproj` Q8_0 solo se evaluo con Q4_K_M, donde igualo al `mmproj` F16.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB con la pareja Q8_0 (330 MB) + `mmproj` F16 (361 MB); en torno a 1 GB con BF16 (619 MB) + `mmproj` F16 (361 MB).
- GPU recomendadas: no se especifican modelos concretos; el autor evaluo la version Transformers en MPS fp16 (Apple Silicon) y la version GGUF en llama.cpp. Por tamano, cualquier GPU consumer con 2 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, Apple Silicon, etc.) y tambien en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con soporte de API compatible con OpenAI. El autor indica que los archivos se probaron con el build 12977 (commit 1579b0254) y que builds anteriores pueden no cargar el codificador de audio de Qwen3-ASR.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.2-GGUF | 322 M | 4096 | 16 | Apache 2.0 | GGUF en HF (llama.cpp) |
| Rumble-2.1 | no disponible | no disponible | no disponible | no disponible | HF; recomendado por el autor para suajili en FLEURS |
| Rumble-2-Flash | no disponible | no disponible | no disponible | Apache 2.0 | HF; modelo base, igual o mejor en el resto de idiomas |

La comparativa se limita a la propia familia Rumble porque la informacion proporcionada no incluye datos de modelos ASR de terceros. Segun el autor, el veredicto de la evaluacion es "FAILED": Rumble-2.2 es la mejor opcion medida para gales y para suajili en Common Voice, pero para suajili en FLEURS conviene usar Rumble-2.1 y para el resto de idiomas Rumble-2-Flash es igual o mejor.

## Limitaciones y advertencias

- Veredicto de evaluacion explicito del autor: "Gate: FAILED". El modelo no mejora a su predecesor en la mayoria de idiomas.
- Riesgo de alucinacion en la transcripcion no cuantificado en la informacion disponible; en ASR los errores se manifiestan como sustituciones, omisiones o inserciones de texto.
- La cuantizacion Q4_K_M degrada notablemente la precision: unos 8 puntos en gales y 12 en suajili frente a Q8_0.
- Diferencia de rendimiento entre runtimes: llama.cpp queda unos 4,5 puntos por detras de Transformers en suajili incluso en BF16.
- La evaluacion se basa en solo 20 clips por idioma, por lo que las diferencias pequenas entre configuraciones no son estadisticamente concluyentes.
- Dependencia de version de llama.cpp: los archivos requieren el build 12977 (commit 1579b0254) o posterior; builds anteriores pueden no cargar el codificador de audio.
- Requiere dos archivos (decodificador y `mmproj`); no funciona con un unico GGUF.
- Entrada de audio restringida a WAV de 16 kHz en el ejemplo documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (FLEURS, YODAS2.1, Common Voice 17) para usos concretos.
- No se documentan sesgos conocidos ni limitaciones especificas por idioma mas alla de las tasas de error reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-GGUF
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Modelo base original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Script de conversion GGUF: https://huggingface.co/Lucasgitguy-co/Rumble-2.2/blob/main/code/gguf_convert.py
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas2.1: https://huggingface.co/datasets/espnet/yodas2.1
- Dataset fixie-ai/common_voice_17_0: https://huggingface.co/datasets/fixie-ai/common_voice_17_0
