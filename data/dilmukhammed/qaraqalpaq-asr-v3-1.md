# Dilmukhammed/qaraqalpaq-asr-v3.1

## Resumen

Qaraqalpaq ASR v3.1 es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Dilmukhammed, orientado especificamente al karakalpak (codigo ISO `kaa`), una lengua turquica hablada principalmente en la Republica de Karakalpakstan (Uzbekistan). El modelo aborda un problema poco cubierto por los sistemas ASR comerciales: la transcripcion de karakalpak en su ortografia oficial Latn16, incluyendo el cambio de codigo natural karakalpak-ruso que caracteriza el habla cotidiana de la region.

Tecnicamente se trata de un modelo Conformer con decodificador RNNT (Recurrent Neural Network Transducer) de 776 millones de parametros, capaz de operar tanto en modo offline como en streaming con estado, con lookaheads configurables de 160, 320 y 640 ms. Los pesos se distribuyen en formato safetensors con licencia Apache-2.0, y el repositorio ocupa aproximadamente 1,6 GB.

Su relevancia actual radica en dos factores: por un lado, cubre una lengua de bajos recursos practicamente ausente en los sistemas ASR multilingues mainstream; por otro, ofrece un rendimiento medido y verificado en sus propios conjuntos de evaluacion (7,81 % WER en karakalpak limpio, 1,93 % WER en ruso), lo que lo convierte en una referencia practica para aplicaciones de transcripcion en Asia Central.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con decodificador RNNT (transducer) |
| Parametros totales | 776.478.887 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de lookahead de 160/320/640 ms en streaming) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; inferencia documentada en bfloat16) |
| Idiomas soportados | karakalpak (`kaa`), ruso (`ru`), ingles (`en`); cambio de codigo kaa-ru |
| Licencia | Apache-2.0 (pesos y config); MIT (codigo de inferencia `modeling_qaraqalpaq_asr.py`) |
| Formato de pesos | safetensors (con `custom_code`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (convoluciones + autoatencion) como encoder acustico, acoplada a un decodificador RNNT. Esta combinacion es habitual en ASR de produccion porque permite decodificacion streaming con estado sin necesidad de ventanas completas de audio. El modelo incorpora soporte nativo para streaming con paquetes de aproximadamente 57 ms y lookahead configurable (160/320/640 ms), lo que habilita transcripcion de baja latencia.

El modelo esta disenado para producir salida en la ortografia oficial Latn16 del karakalpak (caracteres `á, ǵ, ı, ń, ó, ú`) y permite conversion determinista a cirilico karakalpak mediante `script="cyrl"` o `model.to_cyrillic(...)`, preservando las inserciones en ruso. Tambien maneja palabras hibridas con raiz rusa y sufijos karakalpak (por ejemplo, `документlerdi`, `заявкаnı`). No se especifican en la informacion disponible el numero de horas de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o aumentacion de datos concretas.

## Capacidades

- Reconocimiento de voz offline en karakalpak, ruso e ingles, con deteccion automatica de idioma (`language="kaa"`, `"ru"`, `"en"`).
- Transcripcion con cambio de codigo natural karakalpak-ruso: salida en Latn16 para palabras karakalpak y cirilico para inserciones rusas.
- Conversion determinista Latn16 a cirilico karakalpak preservando el ruso inline.
- Streaming con estado de baja latencia (lookahead de 160, 320 o 640 ms) mediante `create_stream` y `transcribe_partial`.
- Manejo de prestamos asimilados y palabras hibridas con morfologia karakalpak.
- API Python basada en `transformers` con `AutoModel` y `trust_remote_code=True`.
- Salida estructurada con resultado end-to-end (`res["e2e"].text`).

## Casos de uso

- Transcripcion de reuniones y entrevistas en karakalpak: el modo offline con 7,81 % WER en karakalpak limpio permite generar actas y subtitulos de calidad para organismos publicos y ONG en Karakalpakstan.
- Subtitulado en directo de emisiones de television o radio: el streaming con 160 ms de lookahead y ~57 ms por paquete habilita subtitulos casi en tiempo real con un WER de 18,73 % en habla espontanea de YouTube.
- Atencion al cliente bilingue: el modelo transcribe conversaciones donde el hablante alterna karakalpak y ruso, incluyendo prestamos hibridos, lo que encaja con la realidad linguistica de la region.
- Documentacion clinica y administrativa: dictado de informes donde aparecen terminos rusos (`поликлиника`, `очередь`) y karakalpak, con conversion a cirilico para sistemas legacy.
- Investigacion linguistica y preservacion del patrimonio oral: transcripcion de corpus de habla karakalpak para archivos digitales, con salida en Latn16 normalizada.
- Asistentes de voz embebidos: al requerir ~1,52 GB de VRAM en bfloat16 en una RTX 4060 Laptop, puede desplegarse en estaciones de trabajo modestas para dictado o comandos por voz.
- Analisis de contenido audiovisual: indexacion y busqueda de videos en karakalpak y ruso mediante transcripcion por lotes.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Benchmark | Modo | WER | CER | Muestras |
|---|---|---:|---:|---:|
| `kaa_gold_test` (karakalpak limpio Latn16) | Offline | 7,81 % | 2,30 % | 400 |
| `kaa_real_yt_dev` (habla espontanea de YouTube) | Offline | 18,90 % | 6,76 % | 72 |
| `kaa_ru_cs_synth` (cambio de codigo kaa-ru) | Offline | 17,82 % | 7,94 % | 150 |
| `ru_auto` (ruso) | Offline | 1,93 % | 0,43 % | 200 |
| `en_auto` (ingles) | Offline | 3,49 % | 1,44 % | 200 |
| YouTube real (streaming 160 ms) | Streaming | 18,73 % | no disponible | 72 |
| YouTube real (streaming 320 ms) | Streaming | 19,32 % | no disponible | 72 |
| YouTube real (streaming 640 ms) | Streaming | 19,83 % | no disponible | 72 |

No se proporcionan comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,52 GB en bfloat16 para streaming en una RTX 4060 Laptop GPU (dato del autor). En float32 se estima el doble (~3 GB), aunque no se documenta explicitamente.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; RTX 4060 Laptop, RTX 3060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, RTX 3050/4060 en adelante).
- Opciones de despliegue: inferencia nativa via `transformers` con `AutoModel` y `trust_remote_code=True`; el modelo incluye codigo propio (`modeling_qaraqalpaq_asr.py`, licencia MIT). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (son frameworks orientados a LLM de texto, no a ASR).
- Latencia y throughput: ~57 ms por paquete en streaming con estado; lookahead de 160/320/640 ms configurable. No se publica throughput agregado (horas de audio por hora de GPU).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas ASR | Contexto/streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qaraqalpaq ASR v3.1 | 776 M | kaa, ru, en | Streaming 160-640 ms | Apache-2.0 | Hugging Face |
| Whisper large-v3 (OpenAI) | ~1.550 M | multilingue (~99) | Solo offline (ventanas de 30 s) | MIT | Hugging Face, ampliamente desplegado |
| Whisper small (OpenAI) | ~244 M | multilingue | Solo offline | MIT | Hugging Face |
| NVIDIA NeMo Conformer-CTC/RNNT | variable (decenas-cientos de M) | depende del checkpoint | Streaming nativo | Apache-2.0 (mayoria) | NGC, Hugging Face |

No se dispone de resultados de benchmarks comparativos directos entre este modelo y las alternativas en karakalpak, ya que Whisper y NeMo no cubren dicha lengua de forma especifica. La ventaja diferencial del modelo es la cobertura nativa de `kaa` con ortografia Latn16 y cambio de codigo kaa-ru; su desventaja es el limitado tamano de los conjuntos de evaluacion (72-400 muestras).

## Limitaciones y advertencias

- Los conjuntos de evaluacion son pequenos (72 muestras en YouTube, 150 en cambio de codigo), por lo que las cifras de WER pueden tener alta varianza.
- El WER en habla espontanea (18,90 %) es notablemente superior al de karakalpak limpio (7,81 %); en entornos ruidosos o con acentos marcados el rendimiento puede degradarse.
- Riesgo de alucinacion en segmentos con silencio, ruido o audio musical, comun en decodificadores RNNT.
- Posibles sesgos hacia el registro y vocabulario de los datos de entrenamiento (no documentados en detalle), lo que puede penalizar vocabulario tecnico o dialectos.
- La salida mezcla alfabetos (Latn16 para karakalpak, cirilico para ruso); los consumidores downstream deben normalizar si requieren un unico alfabeto.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar `modeling_qaraqalpaq_asr.py` antes de desplegarlo en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente nula.
- Aunque la licencia Apache-2.0 permite uso comercial con atribucion, el codigo de inferencia es MIT; verificar el cumplimiento de ambas al redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Dilmukhammed/qaraqalpaq-asr-v3.1
- Codigo de inferencia incluido en el repo: `modeling_qaraqalpaq_asr.py` (licencia MIT)
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
