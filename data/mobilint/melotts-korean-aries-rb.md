# mobilint/MeloTTS-Korean-aries-rb

## Resumen

MeloTTS-Korean-aries-rb es la variante de MeloTTS en coreano compilada por Mobilint para su acelerador NPU aries-rb. Parte del checkpoint `myshell-ai/MeloTTS-Korean` (commit `0207e5ad`) y empaqueta grafos de sintesis ya compilados en formato MXQ junto con un BERT encoder cuantizado que solo contiene las capas usadas por el pipeline de TTS. No es un modelo nuevo de investigacion: es un artefacto de despliegue listo para cargar en el runtime `melotts-mblt` sobre hardware aries-rb.

El paquete resuelve el problema de llevar un modelo TTS abierto a inferencia cuantizada sobre un NPU concreto: incluye manifiesto de runtime, configuracion de compilacion, pesos de las dos componentes del sintetizador (`trn0` y `trn1`) y el BERT auxiliar, todo con precision mixta de 8 y 16 bits definida por capa. El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT heredada del upstream.

Su relevancia es limitada fuera del ecosistema aries-rb: los archivos `.mxq` y la libreria `melotts-mblt` son especificos de ese NPU, por lo que no se puede ejecutar en CUDA o CPU sin volver al modelo base. Aun asi, el paquete documenta con trazabilidad completa (hashes, commit fijado, dataset de calibracion y evaluacion) un caso real de cuantizacion de un TTS y su retencion de calidad (96,21 % de CER respecto al modelo en coma flotante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Renderizador TTS MeloTTS con encoder BERT auxiliar (componentes `bert`, `trn0`, `trn1`), compilado para NPU |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta de 8 y 16 bits por capa (pesos 8 bits y activaciones 8/16 bits; overrides de 8/16 bits por capa configurados en compile); formato propietario MXQ |
| Idiomas soportados | Coreano (ko_kr, segun el benchmark FLEURS-TTS) |
| Licencia | MIT (MeloTTS); BERT LM-kor incluido bajo Apache 2.0 |
| Formato de pesos | MXQ para NPU (`trn0.mxq`, `trn1.mxq`, `bert.mxq`) y safetensors para el BERT (`bert/model.safetensors`) |

## Arquitectura y entrenamiento

El modelo se basa en MeloTTS, el sistema TTS de MyShell.ai que combina un encoder BERT para procesar el texto y renderizadores acusticos propios. El repositorio no entrena nada: fija el checkpoint `myshell-ai/MeloTTS-Korean` (commit `0207e5adfc90129a51b6b03d89be6d84360ed323`) y recompila sus grafos para el dispositivo `aries-rb`, con nucleo objetivo `0:0` y variante `baseline`. La componente `bert` usa esquema de inferencia `all` y contiene solo las capas del encoder necesarias para la sintesis; las componentes `trn0` y `trn1` usan esquema `single`.

La cuantizacion es de precision mixta: pesos en 8 bits de forma general, con activaciones a 8 bits en query, key, value, head y router y a 16 bits en output y las proyecciones FFN; `trn1` aplica overrides adicionales (`activation16Bits` en 908 capas, `weight16Bits` en 199 y `weight8Bits` en 5). La calibracion se realizo con el conjunto de 1346 frases `fleurs_tts-train-ko_kr-sentences`. La evaluacion se ejecuto con `melotts-mblt` 0.1.1 frente al modelo en coma flotante sobre las mismas muestras.

## Capacidades

- Sintesis de voz en coreano a partir de texto (pipeline `text-to-speech`).
- Soporte de numero de hablante en la API (`tts_to_file(texto, speaker_id, fichero)`), con id de hablante 0 en el ejemplo documentado.
- Procesamiento de texto mediante encoder BERT requerido por el pipeline.
- Ejecucion en el NPU aries-rb a traves del runtime `melotts-mblt`.
- No incluye tool calling, agentes, vision, audio de entrada ni modo de razonamiento.
- No hay soporte multilingue declarado: la licencia y los tags apuntan solo al coreano.

## Casos de uso

- Sintesis de voz en aplicaciones embebidas sobre NPU aries-rb: el modelo esta compilado para ese acelerador, por lo que permite generar audio coreano con una carga de 1,6 GB de artefactos y sin depender del modelo en coma flotante.
- Asistentes de voz en coreano en dispositivos de borde: la API de `melotts_mblt` permite integrar `tts_to_file` en un flujo de atencion al cliente o en un asistente local cuyo backend sea un NPU aries-rb.
- Generacion de narraciones para contenido editorial coreano: con una retencion de CER del 96,21 % frente al modelo float, es adecuado para locuciones relativamente controladas donde la fidelidad de pronunciacion es importante.
- Lectura de texto en pantalla (accesibilidad): el pipeline texto a voz cubre la lectura de documentos, notificaciones o articulos en coreano, con latencia determinada por el NPU destino.
- Locucion de audiolibros o guiones con control de hablante: la API expone un identificador de hablante, lo que permite generar avisos diferenciados si el checkpoint upstream soporta varios.
- Evaluacion comparativa de cuantizacion NPU frente a float: el paquete incluye protocolo y resultados (FLEURS-TTS CER), lo que lo hace util como referencia para otros despliegues de TTS sobre aries-rb.
- Banco de pruebas de runtime: al fijar commits, hashes y version de `melotts-mblt`, sirve para validar builds del runtime sin cambiar el modelo.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs_tts_cer | fleurs_tts_cer/fleurs-tts-whisper-korean-cer@1 | fleurs_tts/test/ko_kr-sentences-270 | 270 | CER | 0,0556 | 0,0535 | 96,21 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo unico: NPU Mobilint aries-rb (nucleo `0:0`). Los archivos MXQ no son portables a CUDA, CPU o otras NPU.
- VRAM/memoria: no disponible; los artefactos suman aproximadamente 1,6 GB en disco (`trn1.mxq` ocupa unos 797 MB, `bert/model.safetensors` 130 MB, `bert.mxq` 76 MB, `trn0.mxq` 31 MB).
- GPU recomendadas: no aplica; el modelo no incluye pesos en formato ejecutable por GPU.
- Consumer GPU: no cabe plantearlo, no hay backend CUDA documentado.
- Despliegue: paquete `melotts-mblt` (`pip install melotts-mblt`), descarga con `melotts-mblt download` y carga local via `snapshot_download` con `local_files_only=True` y `trust_remote_code=False`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Como alternativa general, el modelo base `myshell-ai/MeloTTS-Korean` puede ejecutarse en Python/CUDA si se necesita fuera de aries-rb, aunque aqui no se documentan sus requisitos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|---|
| mobilint/MeloTTS-Korean-aries-rb | TTS cuantizado para NPU | Repositorio de 1,6 GB; parametros no disponibles | Coreano | MIT (MeloTTS), BERT bajo Apache 2.0 | NPU aries-rb | CER 0,0556 en FLEURS-TTS test ko_kr (NPU) frente a 0,0535 float |
| myshell-ai/MeloTTS-Korean | TTS en coma flotante (modelo base) | No disponible | Coreano | MIT | Python/CUDA (no documentado en esta ficha) | CER 0,0535 en el mismo conjunto de evaluacion |
| Otros TTS coreanos abiertos | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El paquete solo funciona en NPU aries-rb con el runtime `melotts-mblt`; no es utilizable en GPU o CPU sin recurrir al modelo base.
- El BERT incluido (`bert`) solo contiene las capas del encoder usadas para la sintesis: no es un BERT general reutilizable.
- La licencia del BERT auxiliary no queda resuelta del todo: el repositorio de origen `kykim/bert-kor-base` en Hugging Face no declara licencia; el autor se apoya en que el README del repositorio LM-kor indica Apache 2.0 y menciona un MOU para uso comercial gratuito. Para despliegues comerciales conviene revisar esa clausula con el titular.
- El TTS sintetiza solo en coreano; no hay soporte multilingue declarado.
- Riesgo de alucinacion acustica o mala pronunciacion fuera de la distribucion de entrenamiento y calibracion; el CER medido (0,0556) es el unico indicador disponible.
- La evaluacion se limita a 270 muestras de FLEURS-TTS y a una metrica CER; no hay medidas de naturalidad (MOS) ni de latencia.
- No se documentan sesgos de generacion ni datos de voces/hablantes; el ejemplo usa `speaker_id` 0 y no se indica cuantos hablantes soporta.
- El repositorio conserva la licencia y atribucion upstream y no concede derechos adicionales.
- El artefacto fija commits y hashes, por lo que actualizar el runtime `melotts-mblt` sin revisar compatibilidad podria romper la carga.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/MeloTTS-Korean-aries-rb
- Modelo base: https://huggingface.co/myshell-ai/MeloTTS-Korean
- Checkpoint exacto: `myshell-ai/MeloTTS-Korean@0207e5adfc90129a51b6b03d89be6d84360ed323`
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/fleurs_tts-train-ko_kr-sentences-1346_CalibrationDataset/tree/f96d3ecb63b400f0accf6957208b433dac545f57
- Licencia MeloTTS: https://github.com/myshell-ai/MeloTTS/blob/209145371cff8fc3bd60d7be902ea69cbdb7965a/LICENSE
- Licencia LM-kor (Apache 2.0): https://github.com/kiyoungkim1/LM-kor/blob/a0212cd0841e03579c6dbfbb55dd1aead457db20/LICENSE
- README de LM-kor: https://github.com/kiyoungkim1/LM-kor/blob/a0212cd0841e03579c6dbfbb55dd1aead457db20/README.md
