# jefersonlop3s/kentron-cohere-transcribe-2.0-onnx

## Resumen

Kentron Cohere Transcribe 2.0 ONNX es un paquete no oficial de conversion a ONNX del modelo CohereLabs/cohere-transcribe-2.0 (2B parametros, licencia Apache-2.0), preparado por jefersonlop3s para el runtime de escritorio opcional de Kentron Music Hub. Incluye grafos ONNX en int8 con ficheros de datos externos, sin dependencias de Python ni PyTorch en inferencia, y expone las cabezas oficiales de marcas temporales a nivel de palabra (CTC a 80 ms) y de limites de palabra (10 ms).

Resuelve el problema de transcribir audio multilingue en 14 idiomas con alineacion temporal precisa en entornos de escritorio sin GPU dedicada. Su relevancia actual radica en que ofrece una alternativa cuantizada y autocontenida (unos 3,0 GB en total) para despliegue local, con soporte de modo verbatim o clean y seleccion de idioma o deteccion automatica.

El modelo base es un encoder-decoder: un encoder Conformer de 48 capas acoplado a un decoder Transformer con atencion grouped-query de 8 capas. La longitud de contexto se gestiona por ventanas de audio de hasta 35 segundos partidas en puntos silenciosos, a 16 kHz mono.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: Conformer encoder de 48 capas + Transformer decoder de 8 capas con GQA |
| Parametros totales | ~2B (modelo base Cohere Transcribe 2.0) |
| Parametros activos | no disponible |
| Longitud de contexto | Ventanas de audio de hasta 35 s a 16 kHz mono |
| Tipos de cuantizacion | int8 (pesos del encoder y decoder, per-channel en decoder); cabezas de alineamiento en fp32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con ficheros externos de datos (.onnx + .onnx_data); tokenizer.json y configuraciones |

## Arquitectura y entrenamiento

El paquete contiene tres grafos: `encoder_model_int8.onnx` (2,71 GB, Conformer de 48 capas, pesos int8) que expone `last_hidden_state`, `timestamp_hidden` (capa 8), `boundary_hidden` (capa 24) y las K/V de cross-attention; `decoder_model_merged_int8.onnx` (202,5 MB, Transformer decoder de 8 capas con GQA y cache KV creciente); y `alignment_head.onnx` (85,0 MB, fp32) con las cabezas oficiales de marcas temporales por palabra (CTC, 80 ms) y de limites de palabra (10 ms).

Procedencia: pesos base de `CohereLabs/cohere-transcribe-2.0` (revision `e7a14c47621a0b2f905fe22e42f601ac0e218201`). El grafo del encoder fue parcheado unicamente para anadir dos salidas (`timestamp_hidden` tras la capa 8 y `boundary_hidden` tras la capa 24) que referencian tensores intermedios existentes. Tokenizer y configuraciones se mantienen sin cambios respecto al repositorio oficial. No se dispone de informacion sobre datos de entrenamiento, volumen de tokens o metodos de alineamiento tipo RLHF/DPO en la informacion proporcionada.

El preprocesado segmenta el audio en ventanas de hasta 35 segundos en puntos silenciosos, con el prompt leido desde la configuracion oficial del procesador (`language` entre los 14 idiomas o `auto`, y modo `verbatim` o `clean`).

## Capacidades

- Reconocimiento automatico de voz multilingue en 14 idiomas con seleccion de idioma explicita o deteccion automatica.
- Modos de transcripcion: `verbatim` (texto literal) y `clean` (texto normalizado).
- Marcas temporales a nivel de palabra mediante cabeza CTC a 80 ms.
- Marcas temporales de limites de palabra a 10 ms mediante cabeza de boundary.
- Inferencia sin Python ni PyTorch, solo ONNX Runtime.
- Procesado por ventanas con puntos de corte en silencios para audios largos.
- Soporte de cache KV incremental en el decoder para decodificacion autoregresiva.
- No consta soporte de vision, audio fuera de transcripcion, tool calling ni razonamiento multi-paso.

## Casos de uso

- Subtitulado automatico de podcasts y videos: el modelo genera marcas temporales por palabra y limites a 10 ms, utiles para alinear subtitulos SRT/VTT en multiples idiomas.
- Transcripcion de reuniones largas: el particionado en ventanas de hasta 35 s en puntos silenciosos permite procesar audios extensos en equipos de escritorio sin GPU dedicada.
- Archivado de contenido en 14 idiomas: con deteccion automatica de idioma, un mismo pipeline atiende contenido en arabe, chino, japones, coreano, europeo y vietnamita.
- Integracion en reproductores musicales o gestores de media: el paquete esta disenado para el runtime de escritorio de Kentron Music Hub, con 3,0 GB de huella en disco y sin dependencias Python.
- Indexacion y busqueda de audio: las marcas temporales a nivel de palabra permiten generar indices que mapean frases a instantes exactos del audio.
- Generacion de transcripciones literales frente a normalizadas: el modo `verbatim` sirve para documentacion forense o estudio linguistico, y `clean` para contenido publicado.
- Pipelines de reconocimiento en servidores sin PyTorch: al ser ONNX puro, puede servir con ONNX Runtime en contenedores minimos o entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella en disco de los tres grafos int8: aproximadamente 2,99 GB (mas metadatos).
- VRAM estimada para inferencia: no disponible de forma explicita; con pesos int8 de ~3 GB se espera un consumo en torno a 3-4 GB de memoria si se carga completo en GPU, aunque el paquete esta orientado a CPU.
- GPU recomendadas: no especificadas; por tamano, cabe en GPUs con >= 4 GB de VRAM (por ejemplo RTX 3050, GTX 1660 Ti) y con holgura en RTX 4090, A100 o H100.
- Ejecucion en CPU: el diseno sin Python ni PyTorch y con pesos int8 lo hace apto para portatiles de escritorio actuales, aunque no se aportan cifras de latencia.
- Opciones de despliegue: ONNX Runtime (unica libreria declarada); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas son stacks de LLM y no de ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| jefersonlop3s/kentron-cohere-transcribe-2.0-onnx | ~2B | Ventanas de 35 s | Apache-2.0 | ONNX int8 | Incluye marcas temporales por palabra; conversion no oficial |
| CohereLabs/cohere-transcribe-2.0 | ~2B | no disponible | Apache-2.0 | Pesos originales | Modelo base oficial; precision fp32 |
| Masterx/cohere-transcribe-2.0-ONNX | ~2B | no disponible | Apache-2.0 | ONNX int8 | Conversion previa; sin las salidas extra de marcas temporales |
| Bundles "Nano" de Kentron | no disponible | Ventanas de 35 s | no disponible | ONNX | Mismo esquema de particionado, tamano inferior |

Las alternativas de tipo Whisper no aparecen en la informacion proporcionada, por lo que no se compara su rendimiento numericamente.

## Limitaciones y advertencias

- Conversion no oficial: no esta avalada por Cohere Labs, Hugging Face ni Masterx.
- Sin benchmarks publicados: no hay evidencia numerica comparativa de precision WER frente al modelo base fp32 tras la cuantizacion int8.
- Precision reducida por cuantizacion: encoder y decoder estan en int8; las cabezas de alineamiento permanecen en fp32.
- Limite de ventana de 35 s: audios largos dependen del corte en puntos silenciosos; cortes mal situados podrian afectar la continuidad.
- Sin pruebas de robustez al ruido, acentos ni habla solapada en la informacion disponible.
- Riesgo de alucinacion en ASR: posible texto repetido o inventado en segmentos de silencio o ruido, aunque no se documenta una mitigacion concreta.
- Cobertura de 14 idiomas sin informar de variantes dialectales ni codigos de idioma regionales.
- Licencia Apache-2.0 permisiva para uso comercial, con obligacion de conservar LICENSE y NOTICE y de atribuir al autor original; conviene verificar `provenance.json` y `SHA256SUMS` al desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ausencia de validacion por la comunidad.

## Enlaces

- Paquete ONNX: https://huggingface.co/jefersonlop3s/kentron-cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de ONNX de origen: https://huggingface.co/Masterx/cohere-transcribe-2.0-ONNX
- Runtime de escritorio Kentron Music Hub: https://github.com/jefersonlop3s/kentron-music
