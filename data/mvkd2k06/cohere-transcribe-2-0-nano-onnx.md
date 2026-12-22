# Mvkd2k06/cohere-transcribe-2.0-nano-onnx

## Resumen

`Mvkd2k06/cohere-transcribe-2.0-nano-onnx` es una conversion no oficial a formato ONNX del modelo de reconocimiento automatico del habla Cohere Transcribe 2.0 Nano de Cohere Labs. No se trata de un fine-tune ni de un modelo nuevo, sino de un port de formato que permite ejecutar el modelo original fuera de PyTorch, concretamente mediante ONNX Runtime, con el objetivo declarado de integrarlo en la aplicacion Muesli para Windows escrita en C#.

El modelo resuelve transcripcion de voz a texto multilingue en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) con un pipeline de tipo encoder-decoder con atencion cruzada, y admite dos modos de transcripcion: `clean` y `verbatim`, ademas de seleccion automatica de idioma. Se distribuye en dos variantes cuantizadas: FP16 para GPU CUDA (921 MB) e INT8 para CPU (692 MB).

Su relevancia ahora es practica: ofrece una via de despliegue en entornos .NET/Windows y en CPU sin dependencias de PyTorch, con una comprobacion de paridad frente al modelo original que reporta transcripciones identicas en 27 fragmentos de audio en ingles, aleman, espanol y frances (0 de 5.393 caracteres distintos en modo `clean`). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer con atencion cruzada (4 capas de decoder, 8 cabezas, dimension de cabeza 128); front end mel integrado en el grafo del encoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; en la practica, Muesli trocea el audio en pasadas de hasta 35 segundos |
| Tipos de cuantizacion | FP16 (pesos FP16, front end mel FP32) e INT8 (MatMulNBits, bloques de 32, simetrico) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas, con token `auto` para deteccion automatica) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17) empaquetado en tar: `encoder.*.onnx` y `decoder.*.onnx` con ficheros externos `.onnx.data`, mas `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo es un sistema de reconocimiento automatico del habla de tipo encoder-decoder con atencion cruzada. El grafo `encoder` recibe audio float32 mono a 16 kHz con forma `(1, samples)` e incluye internamente el front end mel, el encoder, el proyector y las proyecciones de clave/valor de atencion cruzada de todas las capas del decoder, produciendo `cross_k` y `cross_v` con forma `(4 capas, 8 cabezas, frames, 128)`. El grafo `decoder` recibe `input_ids`, las claves/valores propios (`past_k`/`past_v`) y los de atencion cruzada, y devuelve `logits` de la ultima posicion junto con `new_k`/`new_v` para actualizar la cache de autoatencion. La generacion es autoregresiva: primero se ejecuta el prompt y despues un token por paso hasta EOS (id 3) o pad (id 2).

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO: esta ficha describe un port de formato, no el entrenamiento del modelo base. La innovacion tecnica del repositorio es la propia conversion a ONNX (opset 17) y la cuantizacion INT8 con MatMulNBits, que permiten ejecutar el modelo en CPU y en GPU CUDA a traves de ONNX Runtime 1.24. El tokenizador (`tokenizer.json`) incluye las piezas de token, los ids especiales, la cabecera del prompt, los tokens de modo `clean` y `verbatim` y los tokens de idioma.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas, con deteccion automatica de idioma mediante el token `auto`.
- Dos modos de transcripcion: `clean` (texto limpio) y `verbatim` (transcripcion literal).
- Generacion autoregresiva con cache de autoatencion y atencion cruzada, adecuada para streaming por pasos de token.
- Ejecucion en CPU (variante INT8) y en GPU CUDA (variante FP16) mediante ONNX Runtime.
- Integracion en aplicaciones .NET/C# (caso de uso declarado: Muesli en Windows).
- No incluye las cabezas de marcas de tiempo por palabra ni de limites de palabra.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en Windows: integrar los grafos ONNX en una aplicacion .NET que trocee el audio en pasadas de hasta 35 segundos (como hace Muesli) y reconstruya el texto completo con el tokenizador incluido.
- Subtitulado y actas en tiempo casi real: usar la variante FP16 en GPU CUDA con generacion token a token sobre la cache de autoatencion para transcribir flujos de audio de 16 kHz mono.
- Procesado por lotes en servidores sin GPU: la variante INT8 (692 MB, MatMulNBits con bloques de 32) permite transcribir archivos en CPU con ONNX Runtime, sin dependencias de PyTorch.
- Atencion al cliente multilingue: transcribir llamadas o notas de voz en cualquiera de los 14 idiomas soportados usando el token `auto` para no fijar el idioma de antemano.
- Extraccion de texto literal para analisis forense o legal: el modo `verbatim` conserva la transcripcion literal, util cuando no se quiere normalizacion del habla.
- Integracion en pipelines de datos: el formato ONNX con ficheros `.onnx.data` externos y `tokenizer.json` facilita el despliegue en entornos de inferencia heterogeneos (Windows, Linux, contenedores) sin reexportar el modelo.
- Prototipado de ASR en C#: los scripts de reproduccion (`nano_export.py`, `nano_quantize.py`, `nano_check.py`, `nano_package.py`) permiten regenerar y verificar las variantes a partir del modelo base de Cohere Labs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medida reportada es una comprobacion de paridad frente al modelo PyTorch original en 27 fragmentos de audio en ingles, aleman, espanol y frances: en modo `clean`, ambas variantes produjeron exactamente la transcripcion del modelo original, con 0 de 5.393 caracteres distintos. El autor indica explicitamente que esta comprobacion no mide la tasa de error por palabra (WER) ni la madurez para produccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la variante FP16 ocupa 921 MB en disco y la INT8 692 MB, por lo que el consumo en memoria es del orden de 1 GB o inferior segun el runtime.
- GPU recomendadas: la variante FP16 esta pensada para GPU CUDA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; la variante INT8 esta orientada a CPU.
- Opciones de despliegue: ONNX Runtime 1.24 (probado por el autor), en C#/.NET (Muesli) o cualquier binding de ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Mvkd2k06/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible (pasadas de hasta 35 s) | 14 | Apache 2.0 | ONNX (FP16, INT8) | Port no oficial; paridad verificada en 27 fragmentos |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | 14 | Apache 2.0 | PyTorch (modelo base) | Modelo original de Cohere Labs; el port deriva de la revision `d99838e` |
| Alternativas ASR open source (p. ej. Whisper) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Es un port no oficial de formato: no es un fine-tune y no ha sido validado por Cohere Labs.
- La comprobacion de paridad es pequena (27 fragmentos, 4 idiomas, modo `clean`) y no mide WER ni readiness para produccion.
- No incluye las cabezas de marcas de tiempo por palabra ni de limites de palabra, por lo que no sirve para alineacion temporal fina.
- El audio se procesa en pasadas de hasta 35 segundos (comportamiento de Muesli); audios mas largos requieren troceado externo en un punto silencioso.
- Audios de menos de un segundo se centran en un segundo de silencio en la implementacion de referencia.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion; consultar `LICENSE` y `NOTICE.md` del repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion por terceros.
- No se documentan requisitos de version de ONNX Runtime distintos de la 1.24 probada por el autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mvkd2k06/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Revision fijada del modelo base: `d99838e261282b5198596c33d7a106ca66230ff0`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
