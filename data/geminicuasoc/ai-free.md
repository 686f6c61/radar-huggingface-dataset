# geminicuasoc/ai-free

## Resumen

AIFree Web Models es un paquete de artefactos ONNX y diccionarios G2P derivados de VieNeu-TTS v3 Nano (fp16), preparados por el usuario geminicuasoc para ejecutar sintesis de voz (text-to-speech) completamente en el navegador mediante `onnxruntime-web`, WebAssembly y OPFS, sin inferencia en servidor. El modelo subyacente, VieNeu-TTS v3 Nano, es un sistema TTS desarrollado por Pham Nguyen Ngoc Bao (repositorio `pnnbao97/VieNeu-TTS`), orientado a vietnamita e ingles, y redistribuido aqui bajo licencia Apache 2.0 con atribucion a los proyectos originales.

El repositorio no contiene pesos en formato safetensors ni un modelo de lenguaje generativo, sino un conjunto de grafos ONNX (encoder de texto, predictor de duracion, estimador vectorial y decodificador de codec) junto con datos externos fragmentados (`vector_estimator.data0/1`, `codec_decoder.data0/1`), un binario empaquetado de voces predefinidas (`voices_v3_nano.bin`) y un diccionario fonetico comprimido con gzip (`sea_g2p.bin.gz`). Su relevancia radica en que permite sintetizar voz en cliente, reduciendo costes de servidor y latencia de red, a cambio de descargar aproximadamente 0,2 GB de artefactos al navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS neural con grafos ONNX separados (text encoder, duration predictor, vector estimator y codec decoder); arquitectura interna del modelo original no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo TTS) |
| Tipos de cuantizacion | fp16 (ONNX); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con datos externos fragmentados (`.data0`, `.data1`), binario float32 little-endian y diccionario gzip |

## Arquitectura y entrenamiento

El paquete expone un pipeline TTS dividido en cuatro grafos ONNX: `text_encoder.onnx`, `duration_predictor.onnx`, `vector_estimator.onnx` y `codec_decoder.onnx`. Los dos ultimos usan datos externos fragmentados en ficheros `.data0` y `.data1`, una tecnica habitual para superar limites de tamano de tensor en ONNX Runtime Web. El modelo original VieNeu-TTS v3 Nano corresponde al commit `aba295eb96a6fa6003ebe417cc1f2802a7adc1dc` de `pnnbao-ump/VieNeu-TTS-v3-Nano`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las modificaciones documentadas por el autor del repositorio consisten en: reempaquetar `constants.npz` (`null_spk`, `null_style`) y `voices_v3_nano.json` (11 voces predefinidas) en un unico binario `voices_v3_nano.bin` para carga sin copias en el navegador; comprimir `sea_g2p.bin` con gzip nivel 9; y omitir los modelos de clonacion de voz. El paquete incluye un `manifest.json` con `transferBytes`, `rawBytes`, `compression` y `sha256` calculado sobre los bytes sin comprimir.

## Capacidades

- Sintesis de voz (text-to-speech) para vietnamita e ingles mediante diccionario fonetico `sea_g2p`.
- Ejecucion 100% en cliente con `onnxruntime-web`, WebAssembly y almacenamiento OPFS, sin servidor de inferencia.
- 11 voces predefinidas empaquetadas en `voices_v3_nano.bin`.
- Soporte de tensores CFG incondicionales (`null_spk` de dimension 192 y `null_style` de dimension 50x256) para guiado por classifier-free guidance.
- Verificacion de integridad mediante manifiesto con hashes SHA-256.
- No incluye clonacion de voz (los modelos de clonacion fueron omitidos en el reempaquetado).
- No es un modelo de lenguaje: no realiza generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Lectura por voz en aplicaciones web: integrar el pipeline en una pagina con `onnxruntime-web` para leer articulos o notificaciones en vietnamita o ingles sin enviar texto a un servidor, aprovechando la carga desde OPFS tras la primera descarga.
- Asistentes de accesibilidad en navegador: convertir contenido dinamico en audio para usuarios con discapacidad visual, con la ventaja de que los datos del usuario no salen del dispositivo.
- Aprendizaje de idiomas: reproducir frases en vietnamita e ingles con las 11 voces predefinidas para practicar pronunciacion, usando el diccionario `sea_g2p` para una conversion fonetica consistente.
- Prototipado de interfaces conversacionales sin backend: validar experiencias de voz en demos estaticas o entornos sin servidor, donde el coste de infraestructura debe ser cero.
- Sistemas con requisitos de privacidad: aplicaciones sanitarias o educativas que no pueden transmitir texto a servicios externos, ya que toda la sintesis ocurre en el cliente.
- Distribucion offline en PWA: cachear los aproximadamente 0,2 GB de artefactos en OPFS para ofrecer TTS sin conexion en aplicaciones web progresivas.
- Pruebas de integracion de pipelines ONNX fragmentados: servir como referencia para empaquetar modelos con datos externos y manifiestos de integridad en entornos web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ejecutarse en navegador mediante WebAssembly, el consumo depende de la memoria del dispositivo cliente y del backend de ejecucion (CPU o GPU via WebGPU/WebGL si `onnxruntime-web` lo habilita).
- GPU recomendadas: no aplica en servidor; en cliente se beneficia de cualquier GPU con soporte WebGPU, aunque no se documentan modelos concretos.
- Cabe en GPU de consumo: si, en el sentido de que la inferencia ocurre en el dispositivo del usuario; el requisito principal es almacenamiento para aproximadamente 0,2 GB de artefactos y memoria RAM suficiente para los grafos ONNX en fp16.
- Opciones de despliegue: `onnxruntime-web` con WebAssembly y OPFS; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Ejecucion | Disponibilidad |
|---|---|---|---|---|---|
| AIFree Web Models (VieNeu-TTS v3 Nano ONNX fp16) | TTS neural en ONNX | vi, en | Apache 2.0 | Cliente (navegador, WebAssembly/OPFS) | Hugging Face, repo de 0,2 GB |
| VieNeu-TTS v3 Nano (original) | TTS neural | vi, en | Apache 2.0 | Servidor o local segun runtime | Hugging Face (`pnnbao-ump/VieNeu-TTS-v3-Nano`) |
| sonabooks-vieneu-onnx | Conversion ONNX fp16 de VieNeu | vi, en | Apache 2.0 | Local/servidor con ONNX Runtime | GitHub (`khanhphan/sonabooks-vieneu-onnx`) |
| vieneu-web-models | Diccionario G2P recortado vi+en | vi, en | Apache 2.0 | Soporte auxiliar | Hugging Face (`duyquangnvx/vieneu-web-models`) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria ni evidencia de uso en produccion.
- No incluye los modelos de clonacion de voz del proyecto original; solo las 11 voces predefinidas.
- La cobertura linguistica se limita a vietnamita e ingles; no hay soporte documentado para castellano.
- El tamano de descarga (aproximadamente 0,2 GB) puede ser prohibitivo en conexiones lentas o dispositivos con poco almacenamiento.
- La ejecucion en WebAssembly puede tener latencia superior a una inferencia en servidor con GPU; no se publican mediciones.
- Al ser un reempaquetado de terceros, la trazabilidad depende de los hashes del manifiesto y de los commits citados; conviene verificar `manifest.json` antes de desplegar.
- La licencia Apache 2.0 permite uso comercial, pero exige mantener las atribuciones a VieNeu-TTS, sea-g2p, sonabooks-vieneu-onnx y vieneu-web-models.
- No es adecuado para tareas de generacion de texto, razonamiento o codigo; es exclusivamente un sistema TTS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/geminicuasoc/ai-free
- Modelo original VieNeu-TTS v3 Nano: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Nano
- Repositorio VieNeu-TTS: https://github.com/pnnbao97/VieNeu-TTS
- Repositorio sea-g2p: https://github.com/pnnbao97/sea-g2p
- Conversion ONNX sonabooks-vieneu-onnx: https://github.com/khanhphan/sonabooks-vieneu-onnx
- Diccionario vieneu-web-models: https://huggingface.co/duyquangnvx/vieneu-web-models
