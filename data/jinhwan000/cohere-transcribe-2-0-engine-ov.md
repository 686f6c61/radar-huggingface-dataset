# jinhwan000/cohere-transcribe-2.0-engine-ov

## Resumen

`jinhwan000/cohere-transcribe-2.0-engine-ov` es una conversión no oficial a OpenVINO IR del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0`, publicada por el usuario jinhwan000. El objetivo no es otro que ofrecer grafos optimizados para inferencia en GPUs Intel (discretas e integradas) mediante un motor de *continuous batching*, evitando la copia de tensores K/V entre dispositivos al reutilizar slots del decodificador.

La conversión mantiene los pesos en f16 (excepto las cabezas de alineamiento, en f32) y reorganiza el grafo: la cross-attention del encoder se divide en una salida por emisión, los bloques 9 y 25 se exponen como salidas adicionales para las cabezas de alineamiento, y el decodificador escribe su propio slot K/V construyendo la máscara de self-attention a partir de `position_ids`. El repositorio ocupa 4,3 GB e incluye grafos específicos para GPUs discretas (`*_f16`), GPUs integradas (`single_*`) y un grafo de alineamiento (`align.xml`) para timestamps a nivel de palabra.

El modelo soporta 14 idiomas (árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino) y se distribuye bajo licencia Apache-2.0, la misma que el modelo original de Cohere y Cohere Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (con cabezas CTC y de fronteras de palabra para alineamiento) |
| Parametros totales | No disponible (el encoder pesa 4,0 GB en f16; el decodificador 269 MB; las cabezas de alineamiento 85 MB en f32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fragmentos de audio de 35 s; T (frames de entrada) con padding a 320, 640, 1024, 1536, 2048, 3008 o 3520; S = T/8; P (posiciones K/V) de 64, 192 o 512 según variante |
| Tipos de cuantizacion | f16 para encoder, decodificador y K/V; f32 para las cabezas de alineamiento |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` + `.bin`), más `tokenizer.json` y `meta.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder-decoder transformer para ASR, heredado de `CohereLabs/cohere-transcribe-2.0`. El encoder procesa características log-mel (con el dither determinista del modelo original) y produce representaciones que el decodificador consume mediante cross-attention. Adicionalmente, el modelo incorpora dos cabezas auxiliares: una CTC (`hidden_ctc`) y otra de fronteras de palabra (`hidden_boundary`), ambas de dimensión 1280, que se usan para producir timestamps a nivel de palabra.

La conversión a OpenVINO no introduce nuevos pesos: todos los grafos (`encoder.xml`, `decoder_s<S>_p<P>_b<B>.xml`, `*_f16`, `single_*`, `align.xml`) comparten los ficheros `encoder.bin` y `decoder.bin`. Los cambios son ediciones de grafo: división de la cross-attention K/V en una salida por emisión (`cross_kv_0` … `cross_kv_7`), exposición de los bloques 9 y 25 del encoder como salidas extra para las cabezas de alineamiento, y escritura directa del slot K/V por parte del decodificador. El decodificador usa `position_ids` para construir la máscara de self-attention, lo que permite reutilizar slots sin copiar tensores entre dispositivos. La conversión se realizó desde la revisión `e317dfd` con `openvino.convert_model` sobre OpenVINO 2026.5.1.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automático de voz (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de timestamps a nivel de palabra mediante las cabezas CTC y de fronteras de palabra (`align.xml`, ejecutado en CPU en f32).
- Procesamiento de audio en fragmentos de hasta 35 s con padding dinámico a longitudes predefinidas.
- Continuous batching: hasta B = 8 emisiones simultáneas en GPUs discretas con los grafos `*_f16`; una emisión por vez en GPUs integradas con los grafos `single_*`.
- Decodificación multi-token por paso con `decoder_run_b8_f16.xml` (B = 8, N tokens consecutivos por slot y paso, con `position_ids` independientes por slot).
- Ejecución en GPUs Intel Arc (discretas e integradas) mediante OpenVINO.
- No se mencionan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo procesa segmentos de audio de hasta 35 s y, con el motor de continuous batching, mantiene hasta 8 emisiones en vuelo en una GPU Intel Arc, lo que permite transcribir llamadas completas en streaming por fragmentos. El autor verificó la conversión con 615 segmentos de llamadas en coreano.
- Generación de subtítulos con timestamps por palabra: el grafo `align.xml` produce alineamiento a nivel de palabra en CPU, adecuado para pipelines de subtitulado que necesitan marcas temporales precisas sin depender de la GPU.
- Transcripción multilingüe en portátiles con GPU integrada: los grafos `single_*` están diseñados para GPUs integradas (verificados en Intel Arc 130V con unos 6 GB de memoria GPU compartida), lo que permite desplegar ASR local en equipos sin GPU discreta.
- Procesamiento por lotes en servidores con GPUs Intel discretas: con `encoder_f16.xml` y `decoder_s<S>_p<P>_b<B>_f16.xml`, el motor puede procesar lotes de hasta 8 emisiones con K/V en f16, usando aproximadamente 8-11 GB de VRAM en una Arc B580.
- Integración en pipelines de transcripción de reuniones: el decodificador con `decoder_run_b8_f16.xml` permite alimentar prompts completos en un solo paso mientras otros slots siguen generando, útil para motores que gestionan varias transcripciones concurrentes con distintas longitudes de prompt.
- Transcripción de contenido en español, francés, alemán, italiano, portugués y otros idiomas europeos soportados: el modelo cubre 14 idiomas, aunque el autor solo verificó la conversión con clips en coreano e inglés.
- Investigación en ASR con modelos abiertos: al ser una conversión Apache-2.0 de un modelo de Cohere Labs, sirve como base para experimentos de cuantización, benchmarking de latencia en hardware Intel o comparación de motores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente verificaciones de equivalencia con el modelo original en transformers fp32:

| Verificación | Hardware | Resultado |
|---|---|---|
| Grafos base (f16, lotes de hasta 8, slots mezclados) | Intel Arc B580 | 51 clips en coreano e inglés dieron las mismas secuencias de tokens que transformers fp32 en dos ejecuciones |
| Decodificadores P = 512 | CPU | Verificados con 6 clips |
| Grafos `*_f16` | Intel Arc B580 | 615 segmentos de llamadas en coreano dieron el mismo texto que los grafos base |
| Grafos `single_*` | Intel Arc B580 | 614 de 615 segmentos de llamadas en coreano dieron el mismo texto que los grafos con batching |
| Grafos `single_*` | Intel Arc 130V (integrada, ~6 GB de memoria GPU compartida) | Funcionan |

El autor indica explícitamente que estas pruebas miden acuerdo con el original, no precisión, y que otros idiomas no se verificaron con estos ficheros. No se reportan métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: unos 8 GB para los grafos base en una Intel Arc B580; hasta unos 11 GB en uso con los grafos `*_f16` y los carriles por defecto del motor; unos 6 GB de memoria GPU compartida para los grafos `single_*` en una Intel Arc 130V integrada.
- GPUs recomendadas: Intel Arc B580 (discreta, verificada); Intel Arc 130V (integrada, verificada). No se mencionan GPUs NVIDIA ni AMD.
- Cabe en GPU consumer: sí, en GPUs Intel Arc consumer con al menos 8 GB de VRAM para los grafos con batching, y en GPUs integradas Intel Arc con unos 6 GB de memoria compartida para los grafos `single_*`.
- Opciones de despliegue: OpenVINO (versión 2026.5.1 verificada) con un motor de continuous batching propio; el autor menciona un motor con carriles por defecto pero no detalla su nombre. Para una conversión de forma dinámica simple con ejemplo en Python, el autor remite a `cohere-transcribe-2.0-ov`.
- Latencia y throughput: no disponibles. El autor solo indica que, para pasos de un solo token, `single_decoder_p192.xml` es aproximadamente un 10 % más rápido que `single_decoder_run.xml`.
- Nota de ejecución: hay que poner a cero ambos tensores K/V tras crearlos y dejar al menos una posición de `cross_mask` a verdadero en slots vacíos para evitar NaN. `align.xml` debe ejecutarse en CPU en f32.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jinhwan000/cohere-transcribe-2.0-engine-ov` | No disponible (encoder 4,0 GB f16) | Fragmentos de 35 s; T hasta 3520 frames | 14 | Apache-2.0 | OpenVINO IR en Hugging Face |
| `CohereLabs/cohere-transcribe-2.0` | No disponible | No disponible | 14 | Apache-2.0 | Pesos originales en Hugging Face |
| `jinhwan000/cohere-transcribe-2.0-ov` | No disponible | No disponible | 14 | Apache-2.0 | OpenVINO IR con forma dinámica simple |
| Whisper (variantes de OpenAI) | No disponible en esta ficha | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría más allá de las variantes del propio modelo Cohere Transcribe 2.0.

## Limitaciones y advertencias

- Es una conversión no oficial: el autor la publica bajo Apache-2.0 heredando la licencia del modelo original, pero no está respaldada por Cohere ni por Cohere Labs.
- Las verificaciones de equivalencia solo cubren coreano e inglés; el comportamiento en los otros 12 idiomas soportados no se ha comprobado con estos ficheros.
- Las pruebas miden acuerdo de tokens con transformers fp32, no precisión de transcripción; no hay métricas de WER publicadas.
- Los grafos con batching tienen B ≤ 8 y longitudes de padding fijas (T a 320, 640, 1024, 1536, 2048, 3008 o 3520; S = T/8), lo que introduce relleno y puede desperdiciar cómputo en audios cortos.
- En `decoder_run_b8_f16.xml`, la restricción `position + N ≤ P` debe respetarse; el padding de prompts se oculta a posiciones anteriores pero se sobrescribe después.
- Riesgo de NaN si no se ponen a cero los tensores K/V tras crearlos o si todos los slots vacíos tienen `cross_mask` a falso.
- `align.xml` debe ejecutarse en CPU en f32; no se ha verificado en GPU.
- Los grafos `single_*` procesan una emisión por vez, por lo que el throughput en GPUs integradas es menor que con batching.
- No se han documentado sesgos del modelo original en la información disponible; al ser un modelo ASR, los sesgos de reconocimiento dependen del dataset de entrenamiento de Cohere Transcribe 2.0, no detallado aquí.
- No se mencionan capacidades de traducción, diarización de hablantes ni puntuación automática.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-engine-ov
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión OpenVINO de forma dinámica simple: https://huggingface.co/jinhwan000/cohere-transcribe-2.0-ov
- Licencia: fichero `LICENSE` incluido en el repositorio (Apache-2.0)
