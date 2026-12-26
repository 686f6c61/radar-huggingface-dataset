# DictionLabs/koasr-nano-450m-coreml

## Resumen

KoASR Nano 450M Core ML es la conversión a formato Core ML del modelo de reconocimiento automático del habla KoASR-Nano-450M (V5.1.3), un modelo especializado en transcripción de coreano desarrollado por Woonggi Min (`minpeter`) y afinado a partir de Cohere Transcribe 2.0 Nano de Cohere Labs. DictionLabs publica esta rama con pesos en fp16 listos para ejecutarse en dispositivos Apple mediante Core ML, con un tamaño de repositorio de 1,3 GB.

El modelo resuelve la transcripción de audio de 16 kHz en ventanas de 35 segundos (3.500 tramas mel) y genera texto mediante decodificación voraz sobre un vocabulario de 16.384 tokens, con soporte declarado para coreano, inglés, japonés, alemán, francés y chino. Su relevancia radica en que permite ejecutar un modelo ASR de 450 millones de parámetros en el Neural Engine y la CPU de dispositivos con iOS 17 o macOS 14, sin necesidad de GPU dedicada ni de servicios en la nube.

La conversión se realizó con coremltools 9.0 y torch 2.7.1 a partir de la revisión `7dd0d3a` del modelo base, sin entrenamiento adicional ni cambios funcionales más allá del cambio de formato. La licencia es Apache-2.0 en toda la cadena de modelos (base, upstream y conversión).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR (Cohere Transcribe 2.0 Nano), con atención cruzada y caché externa de 256 slots en el decoder |
| Parametros totales | 450M (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 35 s (3.500 tramas mel a 16 kHz); 438 posiciones de estado oculto en el encoder |
| Tipos de cuantizacion | fp16 (rama `main`) e int8 (rama `int8`) |
| Idiomas soportados | ko, en, ja, de, fr, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (`.mlmodelc` compilado): `cohere_encoder_v3.mlmodelc`, `cohere_cross_kv.mlmodelc`, `cohere_decoder_cache_external_v5.mlmodelc` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de Cohere Transcribe 2.0 Nano, con tres componentes separados en la conversión Core ML: un encoder que recibe `input_features` de forma `[1,128,3500]` en f32 más `feature_length` i32 y produce `hidden_states` de forma `[1,438,1024]` en fp16; un módulo `cross_kv` que calcula las claves y valores de atención cruzada (`cross_k_0..3` / `cross_v_0..3` de forma `[1,8,438,128]` fp16) una vez por ventana; y un decoder de un paso que, a partir de `input_id`, `position_id`, máscaras de atención, las claves/valores cruzados y una caché externa de 256 slots, produce `logits` de forma `[1,16384]` en f32 y la caché actualizada.

No hubo entrenamiento durante esta conversión: el autor indica explícitamente que los cambios respecto al modelo upstream son solo de formato. El modelo base KoASR-Nano-450M fue afinado por Woonggi Min a partir de Cohere Transcribe 2.0 Nano de Cohere Labs, ambos bajo Apache-2.0. La decodificación es voraz y arranca desde el prompt `13764, 7, 4, 5, 222, 110`, donde `222` selecciona modo limpio y `221` modo verbatim, y `110` indica coreano; la generación termina en el token `3`. La conversión se hizo con coremltools 9.0 y torch 2.7.1, con objetivo mínimo iOS 17 / macOS 14, y se compiló con `xcrun coremlcompiler compile`. Los nombres de fichero y el layout de tensores coinciden con los que carga `CoherePipeline` de FluidAudio (0.18.8, modelo `.transcribe2Nano`). No se incluyen las cabeceras de marcas temporales por palabra.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en ventanas de 35 s a 16 kHz.
- Decodificación voraz con dos modos de salida: limpio (`222`) y verbatim (`221`), seleccionables mediante el prompt inicial.
- Soporte multilingüe declarado para coreano, inglés, japonés, alemán, francés y chino, con selección de idioma coreano mediante el token `110` en el prompt.
- Ejecución en el Neural Engine y en la CPU de dispositivos Apple con iOS 17 o macOS 14 como mínimo.
- Integración con el pipeline `CoherePipeline` de FluidAudio 0.18.8 (modelo `.transcribe2Nano`) mediante carga desde carpeta local.
- No incluye cabeceras de marcas temporales por palabra.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible.

## Casos de uso

- Transcripción de reuniones en dispositivos Apple: el modelo procesa audio en ventanas de 35 s y puede encadenarse para cubrir grabaciones largas, ejecutándose en el Neural Engine sin enviar audio a la nube.
- Subtitulado de vídeo en coreano con modo verbatim: el prompt con el token `221` permite conservar muletillas y repeticiones, útil para subtítulos fieles o análisis de discurso.
- Dictado y notas de voz en aplicaciones iOS o macOS: al compilarse como `.mlmodelc` con objetivo iOS 17 / macOS 14, se integra directamente en apps nativas con latencia local.
- Transcripción de llamadas de atención al cliente en coreano: el modo limpio (`222`) elimina ruido verbal y produce texto más adecuado para indexación y búsqueda posterior.
- Pipeline de análisis de audio multilingüe: con seis idiomas declarados (ko, en, ja, de, fr, zh), puede usarse como primer eslabón de un sistema de clasificación o resumen que después pase el texto a un LLM.
- Procesamiento por lotes en servidores macOS: la variante int8 reduce el tamaño de pesos y permite desplegar la transcripción en granjas de equipos Apple sin GPU dedicada.
- Prototipado de ASR embebido: la separación en tres grafos (encoder, cross_kv y decoder con caché externa) permite reutilizar la caché de claves y valores por ventana y medir el coste de cada etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,3 GB y los pesos se distribuyen en fp16 (rama `main`) e int8 (rama `int8`).
- GPU recomendadas: no aplica GPU discreta; el modelo está compilado para el Neural Engine y la CPU de Apple.
- Compatibilidad con hardware consumer: sí, en dispositivos Apple con iOS 17 o macOS 14 como mínimo (Neural Engine o CPU).
- Opciones de despliegue: Core ML (`xcrun coremlcompiler compile` para generar los `.mlmodelc`), carga mediante `CoherePipeline` de FluidAudio 0.18.8 con el modelo `.transcribe2Nano`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| DictionLabs/koasr-nano-450m-coreml | 450M | 35 s de audio (3.500 tramas mel) | ko, en, ja, de, fr, zh | Apache-2.0 | Core ML (fp16 / int8) | Hugging Face, repo de 1,3 GB |
| DictionLabs/koasr-nano-450m | 450M | no disponible | no disponible en esta ficha | Apache-2.0 (según model card) | no disponible | Hugging Face |
| minpeter/koasr-nano-450m | 450M | no disponible | no disponible en esta ficha | Apache-2.0 | no disponible | Hugging Face (upstream) |
| CohereLabs/cohere-transcribe-2.0-nano | 450M (según nombre del derivado) | no disponible | no disponible en esta ficha | Apache-2.0 | no disponible | Hugging Face (modelo base) |

Los datos de parámetros, contexto y licencia de los modelos comparables provienen únicamente de las referencias incluidas en la model card de esta conversión; el resto de especificaciones figura como no disponible.

## Limitaciones y advertencias

- La conversión no añade entrenamiento ni cambios funcionales: hereda cualquier sesgo o limitación del modelo upstream KoASR-Nano-450M y de Cohere Transcribe 2.0 Nano.
- Riesgo de alucinación en ASR: la decodificación voraz sin mecanismos adicionales puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- Ventana fija de 35 s: los audios más largos requieren segmentación y ensamblado manual; no se incluyen cabeceras de marcas temporales por palabra, lo que dificulta la alineación fina.
- Selección de idioma limitada en el prompt documentado: el ejemplo utiliza el token `110` para coreano; no se documenta el token correspondiente al resto de idiomas declarados.
- Restricción de plataforma: el formato Core ML y el objetivo mínimo iOS 17 / macOS 14 impiden su uso en Linux, Windows o versiones anteriores de los sistemas Apple.
- Dependencia de FluidAudio: los nombres de fichero y el layout de tensores están diseñados para `CoherePipeline` 0.18.8 (`.transcribe2Nano`); otros entornos de carga pueden requerir adaptaciones.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se han identificado restricciones adicionales en la información disponible.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de validación en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DictionLabs/koasr-nano-450m-coreml
- Modelo base de la conversión: https://huggingface.co/DictionLabs/koasr-nano-450m
- Modelo upstream: https://huggingface.co/minpeter/koasr-nano-450m
- Modelo base upstream: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
