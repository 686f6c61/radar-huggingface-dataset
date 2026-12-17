# jorge-menjivar/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice GGUF es una conversion a formato GGUF del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, realizada por el usuario jorge-menjivar con llama.cpp. Se trata de un modelo text-to-speech de 1.733 millones de parametros que genera audio a partir de texto y permite controlar la voz mediante la eleccion de uno de nueve hablantes integrados (serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan) y una instruccion opcional. La variante CustomVoice no incluye codificador de hablante, por lo que no admite clonacion de voz por audio de referencia.

La relevancia de esta publicacion radica en que permite ejecutar el modelo en CPU con llama.cpp sin necesidad de GPU, algo poco habitual en modelos TTS de este tamano. La conversion sigue el mismo esquema que la version Base publicada por ggml-org: un fichero "talker" (modelo de texto) y un fichero `mmproj` que contiene el predictor de codigos y el decodificador de codec (code2wav). El repositorio ocupa 2,8 GB e incluye cuantizaciones Q4_K_M estaticas y con matriz de importancia (i1), ademas del parche local usado para convertir checkpoints sin codificador de hablante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de texto tipo transformer (talker) mas predictor de codigos y decodificador de codec neuronal (code2wav) a 12 Hz |
| Parametros totales | 1.733.157.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (estatico) y Q4_K_M con matriz de importancia (i1); mmproj en BF16/F16/F32 |
| Idiomas soportados | no disponible (la CLI de llama-tts acepta un parametro `--tts-lang`, por ejemplo `english`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-CustomVoice es un sistema de sintesis de voz de Qwen que opera con tokens de codec a 12 Hz. En la conversion a GGUF se separan dos componentes: el "talker", que es el modelo de texto que procesa el prompt y produce tokens de codec, y el `mmproj`, que agrupa el predictor de codigos y el decodificador code2wav que convierte esos tokens en forma de onda. El talker cuantizado en Q4_K_M ocupa aproximadamente 1,036 GB y el mmproj en BF16 unos 676 MB.

La cuantizacion Q4_K_M emplea Q4_K para las matrices y para `token_embd` (con `text_projection` plegado por el conversor y la tabla de codec de 155.008 filas), Q6_K para `attn_v` y `ffn_down` en 14 de las 28 capas seleccionadas por `use_more_bits`, Q6_K para la cabeza `output` y F32 para las normas. El reparto de tipos de tensor es identico, tensor a tensor, al de la version Base de ggml-org. La variante i1 aplica una matriz de importancia calculada con `llama-imatrix` sobre un corpus de texto; el autor advierte de que esa matriz procede de texto mientras el talker lee principalmente tokens de codec, por lo que su beneficio no esta medido. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles, con salida en fichero WAV mediante `llama-tts`.
- Seleccion de voz entre nueve hablantes integrados: serena, vivian, uncle_fu, ryan, aiden, ono_anna, sohee, eric y dylan.
- Control opcional mediante instruccion para modular el estilo de la voz.
- Los tokens de hablante estan en el vocabulario (`<|spk_vivian|>` y similares, con ids de codec desplazados respecto al vocabulario de texto), de modo que un runtime puede insertarlos como hace el codigo original.
- Ejecucion en CPU con llama.cpp, sin requerir GPU.
- No soporta clonacion de voz por audio de referencia: la variante CustomVoice carece de codificador de hablante y el parche del conversor omite el codificador de referencia del tokenizador de voz.

## Casos de uso

- Narracion de articulos y documentacion en local: el modelo puede generar audio a partir de texto en CPU con llama.cpp, lo que permite integrar narracion en pipelines de publicacion sin depender de servicios en la nube.
- Generacion de avisos y locuciones para aplicaciones de escritorio: con un fichero Q4_K_M de 1,036 GB y el mmproj de 676 MB, cabe en equipos sin GPU dedicada y se puede invocar desde un script que llame a `llama-tts` con el texto y el idioma.
- Prototipado de asistentes de voz con voces diferenciadas: los nueve hablantes integrados permiten asignar voces distintas a personajes o roles en una demo sin entrenar ni clonar voces.
- Pruebas de accesibilidad en entornos con recursos limitados: la ejecucion en CPU facilita generar lecturas de pantalla o audiolibros de prueba en maquinas modestas.
- Evaluacion comparativa de cuantizaciones TTS: el repositorio ofrece Q4_K_M estatico y Q4_K_M con imatrix, lo que permite medir calidad subjetiva y velocidad de ambos ficheros en el mismo runtime.
- Integracion en herramientas de linea de comandos: `llama-tts` admite prompt, idioma y fichero de salida, por lo que encaja en scripts de automatizacion que conviertan texto a WAV de forma por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una comprobacion cualitativa: `llama-tts` en CPU con cada fichero talker y una frase en ingles, transcrita palabra por palabra por Qwen3-ASR-1.7B.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; en CPU el conjunto Q4_K_M (talker de 1,036 GB mas mmproj de 676 MB) requiere alrededor de 1,7 GB de memoria para los pesos, mas el overhead del runtime.
- GPU recomendadas: no disponible; el autor solo verifica la ejecucion en CPU con llama.cpp.
- Cabe en GPU de consumo: si, en principio cualquier GPU con al menos 2-3 GB de VRAM libre, aunque no se han publicado mediciones.
- Opciones de despliegue: llama.cpp (`llama-tts` con `--mmproj`); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-CustomVoice GGUF (este) | 1.733 M | no disponible | GGUF | Apache 2.0 | Conversion comunitaria, nueve voces integradas, sin clonacion |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice | 1.733 M | no disponible | pesos originales | Apache 2.0 | Modelo base oficial de Qwen |
| ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF | 1.7 B | no disponible | GGUF | Apache 2.0 | Variante Base en GGUF publicada por ggml-org, con codificador de hablante para referencia de voz |

## Limitaciones y advertencias

- La variante CustomVoice no incluye codificador de hablante: no se puede clonar una voz a partir de un audio de referencia.
- En el commit de llama.cpp usado (`b8d32bd`), `llama-tts` no permite elegir uno de los hablantes integrados; sin un runtime que inserte los tokens de hablante, el modelo habla con una voz elegida por el mismo.
- El beneficio de la cuantizacion i1 no esta medido, porque la matriz de importancia se calculo sobre texto y el talker procesa principalmente tokens de codec.
- Los idiomas soportados no estan documentados en la ficha; la CLI admite `--tts-lang`, pero solo se verifica una frase en ingles.
- Es una conversion no oficial: no esta hecha por ni afiliada al equipo de Qwen.
- No hay datos publicados de latencia, throughput ni calidad objetiva (MOS u similares).
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo cuantizado.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/jorge-menjivar/Qwen3-TTS-12Hz-1.7B-CustomVoice-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice
- Version Base en GGUF de ggml-org: https://huggingface.co/ggml-org/Qwen3-TTS-12Hz-1.7B-Base-GGUF
- Repositorio Qwen3-TTS: https://github.com/QwenLM/Qwen3-TTS
- Licencia Apache 2.0 del proyecto: https://github.com/QwenLM/Qwen3-TTS/blob/main/LICENSE
- Commit de llama.cpp usado: https://github.com/ggml-org/llama.cpp/commit/b8d32bd4fb5af838843a6616776b9a44dc3ac0b3
- Corpus de calibracion para imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8/2c64bb691316d32915b188e495754ef34931ae71
