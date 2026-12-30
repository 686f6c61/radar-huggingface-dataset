# kweiza/cohere-transcribe-2.0-encoder-w8-sm8650

## Resumen

`kweiza/cohere-transcribe-2.0-encoder-w8-sm8650` es una conversion no oficial del **encoder** de `CohereLabs/cohere-transcribe-2.0` a binarios de contexto QNN para la NPU Hexagon del Snapdragon 8 Gen 3 (SM8650, HTP v75). El modelo base es un sistema de reconocimiento automatico del habla de Cohere Labs; esta variante conserva unicamente la mitad encoder y la compila para ejecutarse en hardware movil Android, cuantizando los pesos de las MatMul a 8 bits simetricos en grupos de 32 mientras la computacion permanece en FP16.

No es un modelo autonomo de transcripcion: el decoder debe ejecutarse fuera del dispositivo (por ejemplo, en CPU de un PC), y su salida se enlaza con la del encoder. La relevancia practica radica en que demuestra inferencia de ASR de gran tamano directamente en la NPU de un telefono de gama alta: una ventana fija de 35 segundos se procesa en 0,70-0,74 s en el encoder, con una fidelidad casi identica al modelo oficial (382 de 382 transcripciones identicas en FLEURS ko_kr).

El repositorio ocupa 2,3 GB e incluye un unico bundle concatenado de los 16 ficheros QNN/ONNX mas un `manifest.json` con offsets y hashes SHA-256. La licencia es Apache-2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (solo encoder dividido en 8 partes de 6 bloques); compilado a binarios de contexto QNN para NPU Hexagon HTP v75 |
| Parametros totales | No disponible (solo se publica el tamano del bundle: 2.332.126.281 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 35 segundos por inferencia |
| Tipos de cuantizacion | W8 simetrico por grupos de 32 en pesos MatMul; activaciones sin cuantizar, computo en FP16 |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Bundle concatenado de pares `partN_ctx.onnx` + `partN_ctx_qnn.bin` (EPContext de ONNX Runtime con QNN Execution Provider) |

## Arquitectura y entrenamiento

La pieza publicada es exclusivamente el encoder del modelo Cohere Transcribe 2.0. El encoder original se ha troceado en 8 segmentos de 6 bloques cada uno, de modo que cada segmento se compila como un contexto QNN independiente (`partN_ctx.onnx` + `partN_ctx_qnn.bin`). Los pesos de las multiplicaciones de matrices se han cuantizado a enteros de 8 bits simetricos con granularidad de grupo 32; las activaciones y las operaciones intermedias se mantienen en FP16. El resultado se ha compilado con QNN SDK 2.53.0 y la revision base del modelo es `e7a14c47621a0b2f905fe22e42f601ac0e218201`.

No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni innovaciones de arquitectura mas alla de la cuantizacion y el particionado para NPU. Tampoco se incluyen las librerias de Qualcomm en el repositorio: el usuario debe aportar el runtime QNN correspondiente al dispositivo. El bundle se distribuye como un unico fichero que se corta aplicando los offsets del `manifest.json` para recuperar los 16 ficheros originales, cargables mediante ONNX Runtime con el QNN Execution Provider en modo EPContext.

## Capacidades

- Codificacion de audio para reconocimiento automatico del habla en coreano, con ventanas fijas de 35 segundos.
- Produccion de representaciones del encoder que se alimentan al decoder oficial de `CohereLabs/cohere-transcribe-2.0` ejecutado fuera del dispositivo.
- Ejecucion acelerada en la NPU Hexagon (HTP v75) del Snapdragon 8 Gen 3 bajo Android.
- Fidelidad alta frente al modelo oficial: transcripciones identicas en 382 de 382 enunciados de FLEURS `ko_kr` y discrepancias de 1 caracter sobre 2.723 en audio continuo de 12 minutos y de 3 sobre 12.379 en audio de 57,5 minutos.
- No incluye decoder, no genera texto por si mismo y no soporta tool calling, agentes ni modos de razonamiento (son capacidades del sistema completo, no de este artefacto).
- No se documentan capacidades multilingues distintas del coreano ni funciones de vision o audio adicionales.

## Casos de uso

- **Transcripcion en dispositivo Android de fabricantes con SM8650**: integrar el encoder en una app que capture audio del microfono, ejecute la inferencia en la NPU y envie las representaciones al decoder en local o remoto; encaja porque el modelo esta compilado especificamente para ese SoC y latencias de ~0,72 s por ventana de 35 s.
- **Subtitulado y actas en tiempo casi real**: procesar audio en ventanas de 35 segundos de forma encadenada para generar subtitulos o notas de reunion en coreano; el throughput observado (una ventana cada ~0,7 s) deja margen para un pipeline en streaming.
- **Prototipado de pipelines ASR hibridos movil-PC**: usar el telefono como front-end de codificacion y un PC con el decoder oficial para tareas de investigacion en las que se quiera medir el impacto de la cuantizacion W8 en la calidad final.
- **Evaluacion de cuantizacion W8 en NPU**: el bundle y su `manifest.json` permiten reproducir comparativas de fidelidad frente al modelo FP32/BF16 oficial, como las cifras de FLEURS y audios largos ya publicadas.
- **Aplicaciones offline con requisito de privacidad**: al residir el encoder en el dispositivo, el audio crudo puede permanecer en el telefono mientras solo se transfieren representaciones o texto, reduciendo exposicion de datos sensibles.
- **Benchmarking de rendimiento de NPU Hexagon**: servir como referencia reproducible para medir latencia, carga de contextos QNN y consumo en dispositivos SM8650 frente a ejecuciones en CPU o GPU.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| FLEURS `ko_kr`, 382 enunciados | Texto identico en 382 de 382 frente al modelo oficial (FP32) |
| Audio continuo de 12 minutos | 1 caracter distinto de 2.723 frente al modelo oficial (BF16) |
| Audio continuo de 57,5 minutos | 3 caracteres distintos de 12.379 frente al modelo oficial (BF16) |
| Latencia del encoder en Galaxy S24 Ultra | 0,70-0,74 s por ventana de 35 segundos (sin contar la carga de las partes) |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un encoder de ASR, ni cifras de WER sobre otros conjuntos. Otras lenguas, reuniones reales y otros dispositivos no se midieron.

## Requisitos de hardware

- **Dispositivo objetivo**: exclusivamente Snapdragon 8 Gen 3 (SM8650, HTP v75) con Android; los binarios de contexto QNN estan ligados al chip para el que se compilaron y no funcionan en otros SoC.
- **VRAM/espacio**: el bundle ocupa 2,3 GB en almacenamiento; la memoria de trabajo depende del runtime QNN y no se detalla en la informacion disponible.
- **GPU de escritorio**: no aplica para el encoder; el decoder oficial debe ejecutarse aparte, en CPU o GPU, y sus requisitos no se especifican aqui.
- **Cabe en GPU de consumo**: no es el escenario de diseno; no hay datos de ejecucion del encoder en GPU de consumo.
- **Opciones de despliegue**: ONNX Runtime con el QNN Execution Provider (modelos EPContext) tras cortar el bundle segun `manifest.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia**: 0,70-0,74 s por ventana de 35 s en el encoder sobre Galaxy S24 Ultra, excluyendo el tiempo de carga de las 8 partes.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kweiza/cohere-transcribe-2.0-encoder-w8-sm8650 | Encoder ASR cuantizado W8 para NPU SM8650 | 35 s por ventana | Apache-2.0 | Hugging Face (conversion no oficial) |
| CohereLabs/cohere-transcribe-2.0 | Modelo ASR completo oficial (encoder + decoder) | No disponible | Apache-2.0 | Hugging Face |
| Decoder oficial ejecutado en PC | Complemento necesario para transcribir | No disponible | Apache-2.0 | Incluido en el modelo base |

No se dispone de datos en la informacion proporcionada para comparar frente a otros encoders ASR cuantizados para NPU de terceros.

## Limitaciones y advertencias

- **No transcribe por si mismo**: solo contiene el encoder; sin el decoder oficial no produce texto.
- **Compatibilidad restringida al SM8650**: los binarios QNN dependen del chip; no hay soporte para otros Snapdragon ni para GPUs o CPUs de escritorio.
- **Idioma unico**: solo coreano; no se han medido otros idiomas.
- **Ventana fija de 35 segundos**: audios mas largos requieren segmentacion y ensamblado manual.
- **Conversion no oficial**: no esta respaldada por Cohere ni por Qualcomm.
- **Librerias ausentes**: el repositorio no incluye las librerias de Qualcomm necesarias para ejecutar; el usuario debe obtenerlas por su cuenta con QNN SDK 2.53.0 o compatible.
- **Sesgos y alucinaciones**: no se documentan sesgos ni tasas de alucinacion; las mediciones publicadas se limitan a fidelidad frente al modelo oficial en coreano.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de las librerias QNN de Qualcomm, que se distribuyen aparte.
- **Sin datos de produccion**: no hay mediciones en reuniones reales, ruido de fondo ni dispositivos distintos al Galaxy S24 Ultra.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kweiza/cohere-transcribe-2.0-encoder-w8-sm8650
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Revision base citada: `e7a14c47621a0b2f905fe22e42f601ac0e218201`
