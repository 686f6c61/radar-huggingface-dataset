# adityanft/flow-asr-models-test

## Resumen

`adityanft/flow-asr-models-test` es un repositorio de pruebas que agrupa modelos de reconocimiento automatico del habla (ASR) empaquetados para su uso con sherpa-onnx, el runtime de inferencia ONNX de la familia k2-fsa. No se trata de un modelo unico ni de un entrenamiento propio: es una coleccion de 20 carpetas, cada una con un modelo ASR de origen distinto (NVIDIA NeMo, ai4bharat IndicConformer, Moonshine, Parakeet, Qwen3-ASR, Nemotron, Zipformer, Kroko y Silero VAD/LID), acompanado de un fichero `catalog.json` con metadatos por carpeta.

El autor lo publica explicitamente como repositorio de test para las builds de su aplicacion Flow, con la advertencia de que no debe usarse en produccion ni redistribuirse. La unica modificacion propia declarada es la compresion de pesos a int4 weight-only en ocho carpetas (hindi, bengali, marathi, tamil, telugu, frances, neerlandes y ruso); el resto son copias byte a byte de las descargas originales de sherpa-onnx.

Su relevancia practica es la de un catalogo de referencia: permite comparar en un solo lugar modelos ASR ligeros (60-430 MB) para 15 idiomas mas un pack multilingue, con licencias heterogeneas, modos streaming y offline, y metricas de error por 100 palabras sobre un test propio de 50 clips de FLEURS. Es util como punto de partida para elegir un modelo ASR on-device, no como modelo a desplegar directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea: Conformer (IndicConformer, FastConformer, Parakeet TDT), Zipformer, Moonshine, Qwen3-ASR, Nemotron; VAD y LID de Silero |
| Parametros totales | No disponible por carpeta; el mayor es Qwen3-ASR 0.6B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelos ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | int4 weight-only en 8 carpetas propias; pesos originales en el resto |
| Idiomas soportados | 15 idiomas (bn, de, en, es, fr, hi, it, ja, ko, mr, nl, ru, ta, te, zh) mas LID de 95 idiomas |
| Licencia | `other` a nivel de repo; cada carpeta conserva su licencia original (MIT, CC-BY-4.0, CC-BY-SA, Apache-2.0, OpenMDW-1.1, NGC Terms of Use, Moonshine non-commercial, no verificada) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada carpeta contiene un modelo ASR ya entrenado por su autor original y exportado a ONNX para sherpa-onnx. Las arquitecturas presentes son diversas: Conformer hibrido CTC/RNNT en las variantes IndicConformer de ai4bharat (bn, hi, mr, ta, te); FastConformer hibrido con CTC y transducer en las variantes NVIDIA NeMo (en, fr, nl, ru, it); Parakeet TDT 0.6B v3 en la carpeta `big-parakeet-v3-int4`; Qwen3-ASR 0.6B en `big-qwen3-asr-0.6b-int4`; Nemotron 3.5 ASR streaming 0.6B en `big-nemotron-3.5-streaming-int4`; Zipformer CTC pequeno para chino; Moonshine tiny/base para es, ja y ko; y Kroko streaming para aleman. Ademas incluye Silero VAD (1 MB) y Silero LID para 95 idiomas (16 MB).

La unica aportacion tecnica del autor es la compresion a int4 weight-only de los pesos de ocho modelos (los IndicConformer de bn, hi, mr, ta, te y los FastConformer de fr, nl, ru), declarada como "only change". No se documenta el metodo de cuantizacion, el calibrado ni la perdida de precision asociada. Los modelos `big-*` tambien aparecen comprimidos a int4, pero las versiones sin comprimir permanecen en el repo aunque no figuren en `catalog.json`. No hay informacion sobre datasets de entrenamiento, numero de tokens, RLHF ni innovaciones de decodificacion mas alla de las propias de cada arquitectura upstream.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en 15 idiomas, con modos streaming y offline segun la carpeta.
- Deteccion de actividad de voz (VAD) mediante Silero VAD, aplicable a cualquier idioma.
- Identificacion de idioma entre 95 lenguas mediante Silero LID.
- Modelos "big all-rounder" multilingues: Parakeet TDT 0.6B v3, Qwen3-ASR 0.6B y Nemotron 3.5 streaming 0.6B.
- Soporte de streaming en tiempo real en `de-kroko-streaming`, `big-nemotron-3.5-streaming-int4` y, segun arquitectura, en los IndicConformer hibridos.
- Salida CTC y RNNT/transducer en los modelos hibridos, lo que permite elegir entre latencia y precision.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.

## Casos de uso

- Transcripcion on-device en aplicaciones moviles: los modelos de 60-130 MB (es-moonshine-base-es, en-nemo-fastconformer-ctc, zh-zipformer-ctc-small) caben en memoria de un telefono y permiten dictado sin conexion.
- Subtitulado en tiempo real: `de-kroko-streaming` (68 MB) y `big-nemotron-3.5-streaming-int4` (359 MB) procesan audio por tramos y encajan en pipelines de subtitulos con latencia baja.
- Asistentes de voz multilingues: el pack `it-nemo-10lang-transducer` cubre en/de/it/es/fr/ru y sirve para enrutar consultas de usuarios europeos con un solo modelo.
- Preprocesado de audio en pipelines de datos: Silero VAD (1 MB) filtra silencios antes de enviar audio a un ASR mayor, reduciendo coste de inferencia.
- Enrutado por idioma: Silero LID (16 MB, 95 idiomas) selecciona el modelo ASR adecuado en un sistema con varios idiomas desplegados.
- Transcripcion de idiomas indios: los IndicConformer de bn, hi, mr, ta y te (74-84 MB) cubren casos de atencion al cliente o accesibilidad en esas lenguas con licencia MIT.
- Prototipado y evaluacion: el `catalog.json` con error por 100 palabras sobre FLEURS permite comparar modelos antes de comprometerse con uno en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER sobre LibriSpeech, Common Voice, etc.) en la informacion disponible. El autor unicamente reporta, por carpeta en `catalog.json`, el error por 100 palabras (caracteres para zh/ja/ko) medido sobre un test propio de 50 clips de FLEURS. Esa metrica no se ha incluido en esta ficha porque los valores concretos no se han proporcionado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todos los casos; los modelos pequenos (60-130 MB) caben en CPU y en GPUs integradas.
- Los tres modelos `big-*` int4 (345-430 MB) requieren menos de 1 GB de memoria y son aptos para GPUs de consumo (RTX 3060, RTX 4060, RTX 4090) y para Apple Silicon.
- Despliegue recomendado: sherpa-onnx, el runtime para el que estan empaquetados; tambien son compatibles con ONNX Runtime directamente.
- No se documentan latencia ni throughput concretos; el modo streaming de Kroko y Nemotron esta pensado para inferencia en tiempo real en CPU.
- Para los modelos sin comprimir (`big-parakeet-v3`, `big-qwen3-asr-0.6b`, `big-nemotron-3.5-streaming`), el consumo de memoria es mayor pero sigue siendo inferior a 2 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| flow-asr-models-test (este repo) | 0.6B max por carpeta | no disponible | Mixta por carpeta | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | no disponible | CC-BY-4.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B | 0.6B | no disponible | Apache-2.0 | Hugging Face |
| ai4bharat/indicconformer_stt_* | no disponible | no disponible | MIT | Hugging Face |

La comparativa relevante es que este repositorio agrega en un solo lugar versiones ONNX de modelos que de otro modo habria que exportar uno a uno, con la contrapartida de una licencia agregada `other` y de que el propio autor prohibe su uso en produccion.

## Limitaciones y advertencias

- Repositorio de test: el autor declara explicitamente que no es para produccion ni redistribucion.
- Licencias heterogeneas y en algunos casos incompatibles con uso comercial: Moonshine (es, ja, ko) es non-commercial; el modelo NeMo de 10 idiomas se rige por los NGC Terms of Use; Kroko es CC-BY-SA; la licencia del modelo chino figura como UNVERIFIED.
- La licencia a nivel de repo es `other`, lo que no aclara los terminos de uso del conjunto.
- La compresion int4 es una modificacion propia sin evaluacion publicada de perdida de precision; el error por 100 palabras de FLEURS sobre 50 clips es una muestra muy pequena.
- No hay informacion sobre sesgos, alucinacion (poco aplicable a ASR, pero si a errores de transcripcion en audio ruidoso) ni cobertura de acentos.
- Los modelos `big-*` sin comprimir permanecen en el repo pero no estan listados en `catalog.json`, lo que puede confundir al consumidor del catalogo.
- Arabe y Whistle no estan incluidos, pese a poder esperarse en un catalogo multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/adityanft/flow-asr-models-test
- ai4bharat IndicConformer (bn): https://huggingface.co/ai4bharat/indicconformer_stt_bn_hybrid_ctc_rnnt_large
- ai4bharat IndicConformer (hi): https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- ai4bharat IndicConformer (mr): https://huggingface.co/ai4bharat/indicconformer_stt_mr_hybrid_ctc_rnnt_large
- ai4bharat IndicConformer (ta): https://huggingface.co/ai4bharat/indicconformer_stt_ta_hybrid_ctc_rnnt_large
- ai4bharat IndicConformer (te): https://huggingface.co/ai4bharat/indicconformer_stt_te_hybrid_ctc_rnnt_large
- Kroko ASR: https://huggingface.co/Banafo/Kroko-ASR
- NVIDIA FastConformer CTC en: https://huggingface.co/nvidia/stt_en_fastconformer_ctc_large
- NVIDIA FastConformer fr: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- NVIDIA FastConformer nl: https://huggingface.co/nvidia/stt_nl_fastconformer_hybrid_large_pc
- NVIDIA FastConformer ru: https://huggingface.co/nvidia/stt_ru_fastconformer_hybrid_large_pc
- NVIDIA NeMo multilingue (NGC): https://catalog.ngc.nvidia.com/orgs/nvidia/teams/nemo/models/stt_multilingual_fastconformer_hybrid_large_pc
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- NVIDIA Nemotron 3.5 ASR streaming 0.6B: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Moonshine (repositorio): https://github.com/moonshine-ai/moonshine
- Moonshine tiny ja: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Moonshine tiny ko: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Silero VAD: https://github.com/snakers4/silero-vad
- Modelos sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
