# chameleon-ai/cohere-transcribe-2.0

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) de pesos abiertos con 2.000 millones de parámetros, desarrollado originalmente por Cohere y Cohere Labs y redistribuido en este repositorio por chameleon-ai como paquetes nativos del runtime OpenASR. Su objetivo es la transcripción multilingüe en 14 idiomas, entre ellos arabe, chino, ingles, japones, coreano, vietnamita y las principales lenguas europeas.

El modelo combina un codificador FastConformer, con rotary position embeddings, QK normalization, SwiGLU y RMSNorm, con un decodificador Transformer ligero que emplea grouped-query attention. Frente al checkpoint original en safetensors, esta variante se distribuye en formato `.oasr` (contenedor basado en GGUF) en tres cuantizaciones —fp16, q8_0 y q4_k— y permite inferencia nativa en CPU y Apple Silicon sin Python en tiempo de ejecución.

Su relevancia actual radica en que habilita transcripción local de audio en hardware modesto: el paquete q4_k ocupa unos 1,29 GB y el q8_0 recomendado unos 2,57 GB, con un factor de tiempo real (RTF) de 0,06x en GPU Apple M1 y 0,17x en CPU M1 para q8_0. Adicionalmente, esta versión incluye las cabezas de alineamiento `aux_ctc.*` necesarias para generar marcas de tiempo por palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (encoder) + Transformer ligero con grouped-query attention (decoder) |
| Parametros totales | 2B (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, q8_0, q4_k |
| Idiomas soportados | 14 idiomas: arabe, chino, ingles, japones, coreano, vietnamita y principales lenguas europeas |
| Licencia | Apache-2.0 (heredada del modelo base CohereLabs/cohere-transcribe-2.0) |
| Formato de pesos | `.oasr` (contenedor basado en GGUF); checkpoint original en safetensors |

## Arquitectura y entrenamiento

El modelo es un sistema encoder-decoder dedicado exclusivamente a reconocimiento del habla. El codificador FastConformer incorpora rotary position embeddings, QK normalization, activaciones SwiGLU y RMSNorm; el decodificador es un Transformer ligero con grouped-query attention que genera la transcripción. El paquete incluye 1.315 tensores en total, de los cuales 33 son `aux_ctc.*` en fp32: una cabeza CTC de marcas de tiempo por palabra en la capa 8 del codificador y una cabeza de limites de palabra en la capa 24, que añaden aproximadamente 81 MiB de pesos fp32 a cada cuantización.

El modelo original fue desarrollado y entrenado por Cohere y Cohere Labs; este repositorio de chameleon-ai no entrena desde cero, sino que convierte el checkpoint fijado (revision `48365bd792a8542f8a833ee468c261106a9dc80d`) mediante el importador de OpenASR. Las unicas modificaciones son la conversion de formato y la cuantizacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto multilingue en 14 idiomas, con deteccion automatica del idioma en modo inferencia.
- Generacion de marcas de tiempo por palabra y por limites de palabra mediante las cabezas CTC incluidas en el paquete.
- Inferencia nativa en CPU y Apple Silicon a traves del runtime OpenASR, sin dependencia de Python durante la ejecucion.
- Ejecucion local con cuantizaciones compactas (q4_k de 1,29 GB y q8_0 de 2,57 GB).
- Alineacion exacta de salida: en la evaluacion interna sobre 28 grabaciones FLEURS en 14 idiomas, q8_0 y fp16 coincidieron con la salida oficial en 28/28 clips.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni modo de razonamiento explicito.

## Casos de uso

- Subtitulado y transcripcion de video: el modelo transcribe audio y genera marcas de tiempo por palabra gracias a las cabezas CTC, lo que permite construir subtitulos SRT/VTT alineados con precisión sobre contenido grabado en cualquiera de los 14 idiomas.
- Notas de reuniones en local: en portatiles con Apple Silicon, la cuantizacion q8_0 procesa audio a 0,06x de tiempo real en GPU M1, lo que permite transcribir reuniones sin enviar datos a la nube.
- Transcripcion en dispositivos sin GPU: el runtime OpenASR ejecuta fp16 y q8_0 en CPU con RTF de 0,17x-0,19x en M1, adecuado para servidores modestos o entornos con privacidad estricta.
- Atencion al cliente por voz: con deteccion automatica de idioma, puede transcribir llamadas en 14 lenguas y alimentar un sistema posterior de analisis o enrutamiento por idioma detectado.
- Archivado y busqueda de archivos de audio: transcripcion por lotes con q4_k (1,29 GB) para indexar grabaciones historicas y hacerlas buscables por texto en multiples idiomas.
- Investigacion en ASR multilingue: al ser un modelo abierto Apache-2.0 con 2B parametros, sirve como baseline reproducible en FLEURS o para experimentos de cuantizacion en entornos academicos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLEURS, 28 clips, 14 idiomas | CER normalizado 6,41% (q4_k con deteccion automatica de idioma en M1 Metal, 266/4.147 ediciones) |
| FLEURS, 28 clips, fp16 oficial | CER normalizado 6,56% (4.147 caracteres) |
| Coincidencia exacta con salida oficial (q4_k) | 17/28 clips |
| Coincidencia exacta con salida oficial (q8_0 y fp16) | 28/28 clips |
| RTF en clip JFK de 11 s (fp16, M1 CPU) | 0,19x |
| RTF en clip JFK de 11 s (fp16, M1 GPU) | 0,06x |
| RTF en clip JFK de 11 s (q8_0, M1 CPU) | 0,17x |
| RTF en clip JFK de 11 s (q8_0, M1 GPU) | 0,06x |
| Pico de RAM (fp16) | 4,45 GB |
| Pico de RAM (q8_0) | 2,67 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al ser un modelo especificamente de ASR.

## Requisitos de hardware

- VRAM/RAM para inferencia: q4_k 1,29 GB de pesos (pico no reportado); q8_0 2,67 GB de pico de RAM; fp16 4,45 GB de pico de RAM.
- GPU recomendadas: Apple Silicon (M1 Metal reportado); no se especifican GPU NVIDIA/CUDA en la informacion disponible.
- Cabe en GPU consumer: si, al menos en Apple Silicon con Metal; la cuantizacion q8_0 requiere poco mas de 2,7 GB de memoria.
- Opciones de despliegue: runtime OpenASR 0.3.1 o superior (CLI `openasr pull` y `openasr transcribe`), disponible para CPU y Apple Silicon; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: RTF de 0,06x en GPU M1 y 0,17x-0,19x en CPU M1, medido en un clip de 11 segundos; es decir, entre 5 y 16 veces mas rapido que tiempo real en esos entornos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos alternativos en la informacion disponible, por lo que no es posible elaborar una comparativa con numeros verificables. Como referencia estructural, el modelo comparte categoria con otros ASR abiertos de tamano 1B-2B como Whisper large-v3 (1,55B) o sistemas basados en Conformer, pero no se dispone de resultados comparativos publicados en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cohere Transcribe 2.0 (variante OpenASR) | 2B | No disponible | Apache-2.0 | Hugging Face, paquetes `.oasr` |
| Whisper large-v3 | ~1,55B | No disponible | MIT | Hugging Face |
| Otros ASR abiertos de tamano similar | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo solo de ASR: no soporta generacion de texto general, codigo, razonamiento, vision ni tool calling.
- Riesgo de alucinacion en audio de baja calidad, con ruido o con idiomas fuera de los 14 soportados; no hay datos de errores por idioma individual.
- La deteccion automatica de idioma puede fallar en clips muy cortos; en la evaluacion de 28 clips con q4_k, 11 de 28 transcripciones difirieron de la salida oficial.
- Las marcas de tiempo dependen de las cabezas `aux_ctc.*`; versiones anteriores al repack no las incluian y no generaban timestamps, por lo que hay que verificar que el paquete descargado sea el repack actual.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero el repositorio exige conservar el copyright y NOTICE de Cohere y Cohere Labs.
- La inferencia esta atada al runtime OpenASR 0.3.1 o superior; el formato `.oasr` no es directamente compatible con safetensors, GGUF estandar ni servidores de inferencia convencionales.
- No se dispone de informacion sobre sesgos por idioma o acento ni sobre la composicion del dataset de entrenamiento.

## Enlaces

- Repositorio del modelo: https://huggingface.co/chameleon-ai/cohere-transcribe-2.0
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio del runtime OpenASR: https://github.com/QuintinShaw/openasr
- Web del runtime: https://openasr.org
- Licencia del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0/blob/48365bd792a8542f8a833ee468c261106a9dc80d/README.md
