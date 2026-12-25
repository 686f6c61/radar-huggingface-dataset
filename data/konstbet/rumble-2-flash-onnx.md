# konstbet/Rumble-2-Flash-ONNX

## Resumen

Rumble-2-Flash ONNX es una exportación en formato ONNX del modelo de reconocimiento automático del habla (ASR) Reson8/Rumble-2-Flash, realizada por el usuario konstbet. El modelo original está publicado bajo licencia Apache-2.0 y esta versión ha sido convertida específicamente para su uso en un worker de ASR local en navegador mediante WebGPU y WASM ("Brevier's local WebGPU/WASM ASR worker").

Se trata de un modelo encoder-decoder con decoder dividido en dos etapas (`decoder_init` y `decoder_step`), lo que indica una arquitectura de decodificación autorregresiva con caché de estado. Se distribuye en dos variantes cuantizadas: `q4f16` (encoder en fp16 y decodificador en int4 con fp16) para WebGPU con soporte de `shader-f16`, y `q4` (encoder y decodificador en int4) para CPU/WASM y WebGPU sin dicha extensión.

Su relevancia radica en que permite ejecutar reconocimiento de voz completamente en el navegador del cliente, sin enviar audio a servidores externos, con descargas comprimidas de en torno a 556-588 MB. El repositorio ocupa 2,7 GB e incluye ficheros comprimidos con zstd, filtros mel, tokenizador y configuraciones auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (transformer) para ASR, con decodificador dividido en `decoder_init` y `decoder_step` |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 (variante `q4`), q4f16 (decodificador int4 + encoder fp16), int8 para embeddings |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (variantes `.onnx`, `.onnx.data`), más `embed_tokens.int8.bin`, `embed_scales.f32.bin`, `tokenizer.json`, `mel_filters.json`, `prompt_config.json` y copias `.zst` |

## Arquitectura y entrenamiento

La model card describe el modelo como una exportación ONNX de Reson8/Rumble-2-Flash destinada a ejecución en navegador. La estructura de ficheros evidencia una arquitectura encoder-decoder típica de los modelos ASR tipo Whisper: un encoder que procesa características mel-espectrales (a partir de `mel_filters.json`) y un decodificador autorregresivo separado en inicialización (`decoder_init`) y paso incremental (`decoder_step`), con pesos del decodificador en un fichero `.data` aparte.

Los embeddings de tokens se almacenan en `embed_tokens.int8.bin` con escalas en fp32 (`embed_scales.f32.bin`), lo que indica cuantización por tensores o bloques a int8. El repo prepara dos variantes de precisión distinta según el hardware del cliente. No se proporcionan detalles sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales del modelo original. Tampoco se documenta si el entrenamiento del modelo base Reson8/Rumble-2-Flash incorpora técnicas específicas más allá de las propias de un ASR encoder-decoder.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Ejecución local en navegador mediante ONNX Runtime con backends WebGPU y WASM.
- Soporte de WebGPU con `shader-f16` (variante `q4f16`) y sin él (variante `q4`, compatible con CPU/WASM).
- Decodificación autorregresiva con dos etapas (`decoder_init` / `decoder_step`) orientada a inferencia incremental.
- Carga diferida con ficheros comprimidos en zstd (nivel 9) para reducir descarga, con tamaños verificables vía `file_sizes` en `prompt_config.json`.
- Compartición de tokenizador y filtros mel entre ambas variantes, lo que facilita preprocesado coherente.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- **Transcripción de voz en aplicaciones web sin servidor**: integración del worker WebGPU/WASM en una aplicación o PWA para dictado o subtitulado local, evitando enviar audio a infraestructuras externas.
- **Dictado en herramientas ofimáticas web**: captura de voz del usuario con transcripción en tiempo real sobre WebGPU, con la variante `q4` como fallback en equipos sin `shader-f16`.
- **Accesibilidad en sitios web**: subtitulado local de audio o vídeo embebido en páginas, ejecutado en el cliente con descargas controladas por los ficheros `.zst`.
- **Edición de notas y borradores en campo**: uso offline (PWA) en dispositivos con portátiles con WebGPU para transcribir reuniones o entrevistas sin conexión.
- **Prototipado de ASR en el navegador**: evaluación rápida del modelo original Reson8/Rumble-2-Flash usando ONNX Runtime y el worker de Brevier antes de desplegar en servidor.
- **Pipeline de transcripción con preprocesado compartido**: aprovechamiento de `mel_filters.json` y `tokenizer.json` comunes para construir herramientas de post-procesado y alineación en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: la model card no indica cifras de VRAM; como referencia, las variantes `q4f16` y `q4` ocupan en disco del orden de 556 MB y 588 MB comprimidas con `.zst` respectivamente, y el repositorio completo ocupa 2,7 GB.
- **GPU recomendadas**: no especificadas en la model card. La variante `q4f16` requiere una GPU/navegador con soporte de WebGPU y extensión `shader-f16`; la variante `q4` sirve para WebGPU sin `shader-f16` y para CPU/WASM.
- **Compatibilidad con GPU de consumo**: al estar diseñado para navegador, se apunta a GPUs integradas o de consumo en clientes con WebGPU, pero no hay lista de modelos concretos (A100, H100, RTX 4090, etc.) validada.
- **Opciones de despliegue**: ONNX Runtime en navegador vía WebGPU/WASM; el worker de Brevier mencionado en la model card; el formato ONNX también es admisible en servidores con ONNX Runtime, pero no está documentado por el autor.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Cuantizacion | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2-Flash ONNX | Encoder-decoder ONNX para ASR | q4, q4f16, int8 embeddings | Apache-2.0 | No disponible | Hugging Face (konstbet/Rumble-2-Flash-ONNX) |
| Reson8/Rumble-2-Flash | Modelo original | No aplica (pesos sin cuantizar, presumiblemente) | Apache-2.0 | No disponible | Hugging Face (Reson8/Rumble-2-Flash) |
| Otros modelos ASR ONNX de navegador | No disponible | No disponible | No disponible | No disponible | No disponible |

No se conocen en la informacion proporcionada alternativas concretas de la misma categoría (ASR ejecutable en navegador con WebGPU/WASM) para una comparativa cuantitativa con parametros, benchmarks y contexto.

## Limitaciones y advertencias

- La model card no documenta los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingüe.
- No existe ninguna información sobre sesgos, robustez ante ruido, acentos o dominios específicos.
- Riesgo de alucinación no evaluado; los modelos ASR encoder-decoder pueden generar transcripciones plausibles aunque inexactas en audio ruidoso o silencioso.
- No se especifica la longitud máxima de audio admitida ni la ventana de contexto del decoder.
- La variante `q4` (int4) puede degradar la calidad respecto a fp16 en audio difícil; `q4f16` requiere hardware y navegador con `shader-f16`, reduciendo la compatibilidad.
- Los ficheros comprimidos con zstd exigirán lógica de descompresión y comprobación de integridad en el cliente; el autor recomienda mantener los ficheros sin comprimir como fallback.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo original Reson8/Rumble-2-Flash (también Apache-2.0 según lo indicado) y las dependencias del worker de Brevier.
- No hay garantías publicadas de latencia, throughput ni consumo de memoria en dispositivos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/konstbet/Rumble-2-Flash-ONNX
- Modelo original: https://huggingface.co/Reson8/Rumble-2-Flash
- ONNX Runtime: https://onnxruntime.ai/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
