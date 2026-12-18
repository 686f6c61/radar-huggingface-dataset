# irabrine/naql-models

## Resumen

`irabrine/naql-models` es un repositorio de artefactos de modelos de voz publicados por el usuario irabrine para probar [naql.rs](https://git.irabrine.com/ira/naql.rs), una herramienta escrita en Rust que combina reconocimiento de voz (STT) y doblaje local (TTS). No es un modelo entrenado desde cero: es un paquete de conversiones y cuantizaciones de dos modelos de terceros, Qwen3-ASR-1.7B para transcripcion y Chatterbox Multilingual para sintesis de voz, empaquetados en formatos especificos del motor `naql`.

El repositorio tiene 9,9 GB y declara 505.891.872 parametros en los metadatos del Hub, un valor que no cuadra con el modelo Qwen3-ASR-1.7B que contiene, por lo que debe interpretarse como el recuento agregado o parcial de los ficheros indexados y no como el tamano real de un modelo unico. Su relevancia es acotada: sirve como banco de pruebas reproducible para un motor de audio en Rust con cuantizacion propia (`.nqa`) y soporte de GGUF para TTS, no como un modelo de proposito general.

La licencia es mixta: los pesos de Qwen3-ASR-1.7B son Apache-2.0, los de Chatterbox son MIT y el codec.cpp es MIT, mientras que los contenedores `.nqa` y el empaquetado son obra del autor bajo la etiqueta `license:other` / `license_name: mixed`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dos modelos distintos: Qwen3-ASR-1.7B para STT y Chatterbox Multilingual para TTS) |
| Parametros totales | 505.891.872 (metadatos del Hub; no coherente con Qwen3-ASR-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 block-quantized (`.nqa`, ~2,5 GB); int4 block-quantized (`.nqa`, ~1,3 GB); GGUF `q8_0` y `q4_k_m` para Chatterbox; safetensors originales en fp16/bf16 |
| Idiomas soportados | no disponibles en la model card; el uso de ejemplo pasa `-l ar` y `-l en`; Chatterbox es multilingue |
| Licencia | mixta: Apache-2.0 (Qwen3-ASR-1.7B), MIT (Chatterbox, codec.cpp, default_voice.wav, tabla Cangjie); empaquetado bajo `license:other` |
| Formato de pesos | `.nqa` (contenedor propio: cabecera JSON + blobs de tensores alineados a 64 bytes, bloques `q8_0`/`q4_0` compatibles con llama.cpp), `.safetensors`, `.gguf`, `.wav`, `.tsv`, `.json` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento propio. Contiene dos componentes de arquitecturas distintas. El primero es Qwen3-ASR-1.7B, un modelo de reconocimiento automatico del habla de la familia Qwen3, distribuido en safetensors originales y reconvertido por el autor a un contenedor `.nqa` mediante la herramienta `nqa_quant`, que aplica cuantizacion por bloques `q8_0` o `q4_0` con la misma disposicion de bloques que llama.cpp. El segundo es Chatterbox Multilingual, un sistema TTS con clonacion de voz que aqui se distribuye como pareja de ficheros GGUF (codec y modelo principal) para el motor `ovtts` que usa `naql --dub`.

La innovacion tecnica del paquete es de infraestructura, no de modelado: el formato `.nqa` con cabecera JSON y blobs alineados a 64 bytes, la verificacion de ficheros safetensors al arranque por parte de `naql`, y la tabla de romanizacion `cangjie.tsv` (derivada de `Cangjie5_TC.json` de ResembleAI/chatterbox) para manejar caracteres chinos en el pipeline de TTS. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO para ninguno de los dos modelos.

## Capacidades

- Reconocimiento automatico del habla (STT) mediante Qwen3-ASR-1.7B, con seleccion de idioma por linea de comandos (`-l ar`, `-l en`).
- Sintesis de voz (TTS) multilingue mediante Chatterbox, con clonacion de voz a partir de un audio de referencia (`default_voice.wav`).
- Doblaje local: combinacion de transcripcion y generacion de voz en un mismo flujo (`naql --dub en`).
- Procesamiento de entrada de video y audio (`-i audio.mp4`, `-i clip.mp4`).
- Ejecucion en CPU o GPU, con control explicito del dispositivo (`--gpu never`) y seleccion de cuantizacion segun memoria disponible.
- Romanizacion de caracteres chinos para el pipeline TTS mediante la tabla Cangjie incluida.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.

## Casos de uso

- Transcripcion de audio en local sin servicios en la nube: `naql --model /path/to/qwen3-asr-1.7b -i audio.mp4 -l ar --no-llm` ejecuta el motor ASR en Rust puro con pesos int8 o int4, adecuado para entornos con requisitos de privacidad o sin conectividad.
- Doblaje de clips de video a otro idioma: el flujo `--ov-models /path/to/chatterbox -i clip.mp4 -l en --no-llm --dub en` transcribe el audio original y genera una pista de voz nueva con Chatterbox, util para prototipos de localizacion de contenido.
- Clonacion de voz para narracion: sustituyendo `default_voice.wav` por una muestra propia se obtiene una voz de referencia para el TTS, aplicable a audiolibros o locuciones internas.
- Despliegue en GPUs de gama baja: con solo `model-q4.nqa` (~1,3 GB) o con `--gpu never` el sistema cabe en GPUs de 4 GB o incluso en CPU, lo que permite ejecutar STT en portatiles y equipos de borde.
- Evaluacion y desarrollo del motor `naql.rs`: el repositorio existe explicitamente como banco de pruebas de `src/engine`, util para validar cambios en el motor de inferencia Rust, el cargador `.nqa` y el pipeline `ovtts`.
- Integracion en pipelines de accesibilidad: generacion de subtitulos y pistas de voz para contenido en multiples idiomas usando un unico binario sin dependencias de Python.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la cuantizacion int4 y la ejecucion en CPU permiten transcripciones masivas con un consumo de memoria reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para STT: aproximadamente 2,5 GB con `model-q8.nqa` y aproximadamente 1,3 GB con `model-q4.nqa`, segun los tamanos indicados en la model card.
- La propia model card advierte que en una GPU de 4 GB el modelo q8 no cabe; en ese caso debe usarse un directorio con solo `model-q4.nqa` o pasar `--gpu never`.
- VRAM estimada para TTS: no disponible; depende del par GGUF elegido (`q8_0` o `q4_k_m`) y del codec.
- GPU recomendadas: no disponibles. El diseno contempla GPUs de 4 GB o menos y ejecucion en CPU.
- Cabe en GPU consumer: si, al menos en el caso q4 con GPUs de 4 GB; no se especifican modelos concretos.
- Opciones de despliegue: binario `naql` (Rust), con soporte de `.nqa` propio y GGUF para el motor `ovtts`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| irabrine/naql-models | Paquete STT + TTS (Qwen3-ASR-1.7B + Chatterbox) | 505.891.872 (metadatos Hub) | no disponible | Mixta (Apache-2.0 / MIT / other) | Hugging Face, 0 descargas |
| Qwen/Qwen3-ASR-1.7B | STT | 1,7 B (segun nombre) | no disponible | Apache-2.0 | Hugging Face |
| ResembleAI/chatterbox | TTS multilingue con clonacion | no disponible | no disponible | MIT | Hugging Face |
| BricksDisplay/Chatterbox-Multilingual-TTS-GGUF | TTS en GGUF | no disponible | no disponible | MIT (derivado) | Hugging Face |

El paquete de irabrine no aporta pesos nuevos: su diferencia frente a los modelos originales es el formato `.nqa`, la cuantizacion int8/int4 por bloques y la integracion en el binario `naql`. Frente a los originales, la ventaja es el despliegue sin Python y con menor huella de memoria; la desventaja es la dependencia de un motor propio y de un formato no estandar.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (18 de diciembre de 2026): no hay evidencia de uso ni validacion por terceros.
- Los metadatos del Hub declaran 505.891.872 parametros, incoherente con un modelo Qwen3-ASR-1.7B; no debe tomarse como especificacion fiable.
- El formato `.nqa` es propietario del proyecto `naql`; no es portable a otras herramientas sin reconversion desde los safetensors.
- `naql` comprueba al arranque la presencia de los safetensors originales, por lo que no basta con distribuir solo los ficheros `.nqa`.
- La licencia es mixta y el empaquetado queda bajo `license:other`; antes de uso comercial hay que verificar por separado las condiciones de Apache-2.0 y MIT de los componentes subyacentes.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de calidad; los ejemplos usan arabe e ingles, pero no hay lista oficial.
- La calidad del doblaje depende de la clonacion de voz, con los riesgos de uso indebido de voz que ello implica.
- No hay informacion sobre latencia, throughput ni requisitos de VRAM para el componente TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/irabrine/naql-models
- Proyecto naql.rs: https://git.irabrine.com/ira/naql.rs
- Qwen3-ASR-1.7B: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Chatterbox Multilingual GGUF: https://huggingface.co/BricksDisplay/Chatterbox-Multilingual-TTS-GGUF
- ResembleAI/chatterbox: https://huggingface.co/ResembleAI/chatterbox
- onnx-community/chatterbox-multilingual-ONNX: https://huggingface.co/onnx-community/chatterbox-multilingual-ONNX
