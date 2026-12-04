# KlangAI/pianissimo-no-coreml

## Resumen

Klang Pianissimo for Norwegian: CoreML es la conversión a formato CoreML del modelo de reconocimiento automático del habla (ASR) KlangAI/pianissimo-no, desarrollado por KlangAI para el noruego en sus dos estándares escritos, Bokmål y Nynorsk. El modelo original es un FastConformer con decodificador TDT (Token-and-Duration Transducer) entrenado con NeMo, y esta versión empaqueta el encoder, el decoder y la red conjunta en archivos CoreML que se ejecutan en la Neural Engine de los chips Apple silicon (Mac, iPhone, iPad) mediante la librería FluidAudio.

La relevancia de esta ficha está en que el modelo cubre una lengua con pocos recursos ASR de calidad y lo hace en un formato desplegable en dispositivos de consumo, sin GPU dedicada. La conversión mantiene la misma interfaz de entrada que el modelo Parakeet v3 de FluidInference, de modo que puede cargarse como un modelo local más dentro de ese ecosistema. El repositorio ocupa 1,8 GB e incluye tres variantes de pesos: fp32 (2,53 GB), fp16 (1,24 GB) y una versión con el encoder paletizado a 8 bits (649 MB), que es la recomendada por el autor.

El modelo soporta Bokmål y Nynorsk en los mismos archivos, con una tasa de error de palabra (WER) de 11,8 % en Bokmål y 19,7 % en Nynorsk para la versión de 8 bits, medida sobre 200 clips de cada variedad. En un Apple M5 alcanza unas 120 veces tiempo real en la Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer); conversion a CoreML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; FluidAudio trocea el audio en ventanas de 15 segundos |
| Tipos de cuantizacion | fp32 (original NeMo), fp16 y encoder paletizado a 8 bits (256 valores por capa, k-means) |
| Idiomas soportados | noruego: Bokmål (nb) y Nynorsk (nn), etiquetados como `no`, `nb`, `nn` |
| Licencia | CC BY 4.0 |
| Formato de pesos | CoreML (`.mlpackage`/`.mlmodelc`), organizado en carpetas con el mismo layout que Parakeet v3 |
| Tamano del repositorio | 1,8 GB (fp32: 2,53 GB; fp16: 1,24 GB; 8 bits: 649 MB) |
| Entrada/salida | audio a texto; salida adicional `encoder_states` para seleccion de idioma |
| Libreria de inferencia | FluidAudio (Swift), Neural Engine |

## Arquitectura y entrenamiento

El modelo base es un FastConformer, una variante de Conformer con atencion por bloques que reduce el coste computacional del encoder en secuencias de audio largas, acoplado a un decodificador TDT. El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y mejora la eficiencia frente a transductores clásicos. El modelo se entreno con NeMo y conserva el tokenizador de Parakeet v3, cuyos ficheros de vocabulario se reutilizan sin cambios (CC BY 4.0).

La conversión a CoreML se realizo con coremltools y mantiene las mismas entradas que los ficheros de Parakeet v3 de FluidAudio (`Encoder`, `Decoder` y `JointDecisionv3`), añadiendo una salida extra `encoder_states` en el encoder que se usa para seleccionar el idioma de salida. En la variante de 8 bits, los pesos del encoder se paletizan a 256 valores por capa mediante k-means, lo que reduce el tamano a 649 MB con una perdida minima de precision (WER de 11,8 % en Bokmål frente a 12,0 % del fp32). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en noruego, tanto Bokmål como Nynorsk, en los mismos archivos.
- Seleccion de idioma de salida mediante el prompt sobre `encoder_states` (`prompt_index` 104 para Nynorsk, 103 para Bokmål).
- Transcripcion de audio de cualquier duracion: FluidAudio divide las grabaciones de mas de 15 segundos en ventanas y aplica el prompt a cada una.
- Ejecucion en la Neural Engine de Apple silicon con FluidAudio, sin necesidad de GPU dedicada.
- Integracion como modelo local con la misma interfaz que Parakeet v3 (`AsrModels.loadLocal`, `AsrManager`, `TdtDecoderState`).
- No se documentan capacidades de tool calling, agentes, vision, audio generation ni modo de razonamiento; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en Mac: el modelo corre a unas 120 veces tiempo real en un M5, por lo que una hora de audio se transcribe en torno a medio minuto, con soporte de Bokmål y Nynorsk en la misma sesion.
- Subtitulado de contenido audiovisual noruego: la ventana de 15 segundos de FluidAudio permite procesar videos largos por fragmentos y generar subtitulos en el estandar escrito que corresponda.
- Aplicaciones moviles de dictado en iPhone e iPad: al ejecutarse en la Neural Engine y ocupar 649 MB en la variante de 8 bits, cabe en el almacenamiento de un dispositivo movil sin depender de la nube.
- Asistentes de voz para atencion al cliente en noruego: la latencia baja en dispositivo permite conversaciones interactivas sin enviar audio a servidores externos, lo que ayuda con la privacidad.
- Investigacion linguistica y corpus: transcripcion masiva de grabaciones en Bokmål y Nynorsk para construir corpus anotados, con la posibilidad de elegir la variedad por ventana.
- Herramientas de accesibilidad: dictado en tiempo real para usuarios con movilidad reducida en macOS e iOS, aprovechando la ejecucion local.
- Integracion en pipelines de Swift: al exponer la misma API que Parakeet v3, puede sustituir a ese modelo en aplicaciones ya construidas con FluidAudio cambiando solo la carpeta de modelos.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card, medidos sobre 200 clips de Bokmål y 200 de Nynorsk de los conjuntos de test del modelo (menor es mejor):

| Version | Pesos del encoder | Descarga | WER Bokmål (%) | WER Nynorsk (%) |
|---|---|---:|---:|---:|
| Original fp32 (NeMo) | fp32 | 2,53 GB | 12,0 | 18,6 |
| CoreML 8 bits (recomendada) | paletizado 8 bits | 649 MB | 11,8 | 19,7 |
| CoreML fp16 | fp16 | 1,24 GB | 12,0 | 19,7 |

En un Apple M5, ambas versiones CoreML alcanzan aproximadamente 120 veces tiempo real en la Neural Engine. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos ASR.

## Requisitos de hardware

- Ejecucion exclusiva en Apple silicon (Mac, iPhone, iPad) mediante CoreML y la Neural Engine; no hay soporte para GPU NVIDIA ni CPU x86 documentado.
- VRAM: no aplica en el sentido tradicional; el consumo es memoria unificada del dispositivo. El modelo ocupa 649 MB (8 bits), 1,24 GB (fp16) o 2,53 GB (fp32) en disco.
- GPU recomendadas: no disponibles; el modelo esta pensado para la Neural Engine de los chips M-series y A-series.
- Cabe en cualquier Mac, iPhone o iPad con Apple silicon; no requiere GPU dedicada.
- Despliegue: FluidAudio (Swift Package) cargando la carpeta como modelo local con `AsrModels.loadLocal(from:version:.v3)`.
- Latencia y throughput: aproximadamente 120 veces tiempo real en un Apple M5.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KlangAI/pianissimo-no-coreml | FastConformer + TDT, CoreML | Noruego (Bokmål, Nynorsk) | Ventanas de 15 s (FluidAudio) | CC BY 4.0 | Hugging Face |
| FluidInference/parakeet-tdt-0.6b-v3-coreml | FastConformer + TDT, CoreML | Multiples (incluye noruego segun el autor) | Ventanas de 15 s | CC BY 4.0 | Hugging Face |
| KlangAI/pianissimo-no | FastConformer + TDT, NeMo | Noruego (Bokmål, Nynorsk) | no disponible | CC BY 4.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre noruego (Bokmål y Nynorsk); no es un modelo multilingue general.
- El WER en Nynorsk (19,7 %) es notablemente superior al de Bokmål (11,8 %), lo que refleja menos datos o mayor variabilidad en esa variedad.
- La seleccion de idioma requiere invocar el prompt sobre `encoder_states` con el `prompt_index` correcto (104 para Nynorsk, 103 para Bokmål) en cada ventana; omitirlo produce Bokmål por defecto.
- FluidAudio trocea el audio en ventanas de 15 segundos, lo que puede introducir errores en las fronteras de las ventanas en grabaciones largas.
- No se documentan sesgos conocidos ni datos sobre alucinacion; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es necesario citar a Klang segun el BibTeX de la model card.
- La ejecucion esta limitada a Apple silicon; no hay versiones para otras plataformas en este repositorio.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no puede evaluarse la cobertura de dominios o acentos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KlangAI/pianissimo-no-coreml
- Modelo base (NeMo): https://huggingface.co/KlangAI/pianissimo-no
- FluidAudio (repositorio): https://github.com/FluidInference/FluidAudio
- Parakeet v3 CoreML (referencia de layout y vocabulario): https://huggingface.co/FluidInference/parakeet-tdt-0.6b-v3-coreml
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
