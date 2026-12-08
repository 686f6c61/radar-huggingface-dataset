# lorneluo/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8

## Resumen

El modelo `sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8` es una exportacion a ONNX en cuantizacion int8 del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3` desarrollado por NVIDIA. Esta publicacion concreta, alojada por el usuario `lorneluo`, es un espejo por fichero del paquete original creado por el proyecto sherpa-onnx (`csukuangfj`), sin modificaciones, pensado para descargas individuales de ficheros. El modelo realiza transcripcion de audio mono a 16 kHz en 25 idiomas europeos.

La relevancia de este paquete reside en que empaqueta un modelo ASR de NVIDIA en formato ONNX listo para produccion, ejecutable con la libreria sherpa-onnx sin dependencias de NeMo ni de PyTorch. La cuantizacion int8 reduce el tamano del repositorio a 0,7 GB y acelera la inferencia en CPU, lo que lo hace adecuado para despliegues en dispositivos de borde y servidores sin GPU.

Arquitectonicamente es un transductor TDT (Token-and-Duration Transducer) compuesto por encoder, decoder y joiner, con aproximadamente 0,6 mil millones de parametros. No es un modelo generativo de texto: su unica funcion es la transcripcion de voz a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (Token-and-Duration Transducer): encoder, decoder y joiner |
| Parametros totales | 0,6 B (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; se recomienda trocear en 15-20 s) |
| Tipos de cuantizacion | int8 (este paquete); existe variante fp32 en el paquete original |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transductor TDT (Token-and-Duration Transducer), una variante de los transductores RNN-T en la que el joiner predice conjuntamente el token y su duracion, lo que reduce el numero de pasos de decodificacion y acelera la inferencia. Se compone de tres subgrafos exportados a ONNX: encoder, decoder y joiner. El encoder incluye metadatos con la cadena `tdt` en su campo `url`, lo que permite a sherpa-onnx cargar el joiner como TDT en lugar de un joiner de transductor simple.

Los pesos originales fueron entrenados por NVIDIA (checkpoint `.nemo`); el proyecto sherpa-onnx se encargo de la exportacion a ONNX. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado. La entrada debe ser audio mono a 16 kHz.

## Capacidades

- Transcripcion de voz a texto (ASR) en 25 idiomas europeos.
- Procesamiento de audio mono a 16 kHz mediante la API `OfflineRecognizer.from_transducer` de sherpa-onnx.
- Decodificacion offline (por fichero o clip completo), no streaming en tiempo real segun la informacion disponible.
- Soporte de cuantizacion int8 para despliegue en CPU.
- No realiza identificacion de idioma: transcribe, pero no informa del idioma detectado.
- No soporta tool calling, agentes ni generacion de texto libre.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte grabaciones de audio en texto en cualquiera de los 25 idiomas soportados, con la salvedad de trocear el audio en segmentos de 15-20 s cortados en silencios.
- Subtitulado de contenido audiovisual: al ser offline y ejecutable en CPU, permite generar subtitulos por lotes en pipelines de postproduccion sin GPU.
- Dictado y accesibilidad: integracion en aplicaciones de escritorio o moviles mediante sherpa-onnx para convertir voz en texto en tiempo casi real en dispositivos de borde.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de un archivo de grabaciones para hacerlas buscables por texto.
- Atencion al cliente con analitica de llamadas: transcripcion de conversaciones telefonicas (previa conversion a 16 kHz mono) para su analisis posterior.
- Investigacion en ASR multilingue: evaluacion y comparacion de sistemas ASR en 25 idiomas con un paquete ONNX ligero y reproducible.

## Benchmarks y rendimiento

Resultados propios del proyecto sherpa-onnx sobre el split de test de FLEURS (300 clips deterministas por idioma, sin puntuacion ni mayusculas), WER en %. No son directamente comparables con benchmarks publicados por NVIDIA.

| Idioma | v3 (este paquete, int8) | v2 (solo ingles) | Ultra (multilingue) |
|---|---|---|---|
| Ingles | 11,16 | 6,48 | 8,56 |
| Aleman | 6,84 | no disponible | 5,20 |
| Frances | 8,69 | no disponible | 7,48 |
| Espanol | 4,55 | no disponible | 3,81 |

Clips cortos de ingles de 15 s o menos (282 clips): v2 6,42, v3 11,01, Ultra 8,56.

Prueba de estres con audio largo (frases FLEURS en ingles concatenadas con silencios de 0,2 s): decodificar el clip completo de 184,6 s dio 66,50 % WER con +1645 MB de RSS; trocear en silencios en bloques de 15 s dio 14,91 % WER con +142 MB.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el paquete int8 ocupa 0,7 GB en disco.
- GPU: no requerida; sherpa-onnx esta optimizado para CPU. No se dispone de datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el modelo int8 esta pensado para CPU y dispositivos de borde.
- Despliegue: libreria sherpa-onnx (Python, C++, etc.) mediante `OfflineRecognizer.from_transducer`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; las mediciones de la prueba de estres son comparativas en una unica maquina Linux con CPU, no universales.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER ingles (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3 int8 (este) | 0,6 B | 25 | 11,16 | CC BY 4.0 | ONNX int8 |
| parakeet-tdt-0.6b-v2 | 0,6 B | 1 (ingles) | 6,48 | CC BY 4.0 | ONNX |
| parakeet-tdt-0.6b-v3 Ultra | 0,6 B | multilingue | 8,56 | CC BY 4.0 | ONNX |

El modelo v2 sigue siendo el mas preciso en ingles; Ultra es el mas preciso en aleman, frances y espanol. v3 ofrece un unico paquete para los 25 idiomas a costa de cierta perdida de precision en ingles.

## Limitaciones y advertencias

- El audio largo debe trocearse en silencios en bloques de 15-20 s; decodificar grabaciones completas degrada gravemente el WER y dispara el consumo de memoria. No usar ventanas fijas.
- El modelo transcribe pero no identifica el idioma; no es un detector de idioma.
- La entrada muy silenciosa se ve afectada por un problema de frontend rastreado en sherpa-onnx (#4024); normalizar la ganancia antes de la inferencia.
- El paquete int8 es mas pequeno y rapido; el fp32 es la referencia y su salida puede diferir ligeramente.
- En ingles, v2 es mas preciso que v3; si la precision en ingles es prioritaria, considerar v2.
- Licencia CC BY 4.0: permite uso comercial con atribucion a NVIDIA. El codigo de sherpa-onnx es Apache-2.0. NVIDIA no respalda este paquete.
- Riesgo de alucinacion en audio ruidoso o fuera de dominio no cuantificado en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion comunitaria de este espejo concreto.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/lorneluo/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Paquete original de sherpa-onnx: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportacion: https://github.com/k2-fsa/sherpa-onnx/tree/master/scripts/nemo/parakeet-tdt-0.6b-v3
- Workflow de exportacion: https://github.com/k2-fsa/sherpa-onnx/blob/master/.github/workflows/export-nemo-parakeet-tdt-0.6b-v2.yaml
- Issue de frontend (audio silencioso): https://github.com/k2-fsa/sherpa-onnx/issues/4024
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia Apache-2.0 de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/blob/master/LICENSE
- KeyMic: https://keymic.io
