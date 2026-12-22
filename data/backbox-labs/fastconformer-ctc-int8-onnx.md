# backbox-labs/fastconformer-ctc-int8-onnx

## Resumen

FastConformer CTC int8 ONNX es un paquete de modelos de reconocimiento automático del habla (ASR) en cinco idiomas (ingles, espanol, frances, aleman e italiano) derivados de los checkpoints FastConformer Hybrid Large de NVIDIA. Cada modelo se ha reducido a su rama CTC, exportado a ONNX y cuantizado a int8 en los pesos de las multiplicaciones matriciales, con el objetivo de ejecutarse en CPU y en navegador mediante ONNX Runtime Web sin enviar audio a ningun servidor.

El modelo resuelve dictado y transcripcion en dispositivo con un tamano de 173-174 MB por idioma, lo que permite cargarlo en una pestana del navegador. La cuantizacion int8 se aplica solo a las matrices de pesos, dejando el resto en fp32, y produce una degradacion minima frente al export fp32 (9,9 % frente a 9,5 % de tasa de error de palabra en ingles sobre las mismas 100 muestras). Los modelos escriben puntuacion y mayusculas.

BackBox Labs no entreno los modelos: NVIDIA es el autor original, OpenVoiceOS exporto el ingles a ONNX y ryusei.io exporto y cuantizo los otros cuatro, que se redistribuyen sin cambios para reunir los cinco en un mismo formato y lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer Hybrid Large (rama CTC), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio variable; entrada [B, 80, T]) |
| Tipos de cuantizacion | int8 en pesos de multiplicaciones matriciales; resto en fp32 |
| Idiomas soportados | en, es, fr, de, it (un modelo por idioma, sin deteccion automatica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (int8), 173-174 MB por idioma, repo total 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es FastConformer Hybrid Large de NVIDIA, un modelo conformer con rama CTC y rama de transcripcion (RNNT). Este paquete conserva unicamente la rama CTC, que produce log-probabilidades por fotograma y se decodifica de forma voraz: se eliminan repeticiones, se descarta el token blank (ultima entrada de `vocab.txt`) y el simbolo `▁` marca inicio de palabra. La entrada son caracteristicas log-mel de 80 bandas: audio mono a 16 kHz, pre-enfasis 0,97, ventana Hann simetrica de 400 muestras centrada en una FFT de 512, hop 160, 80 bandas mel Slaney, log(x + 2^-24) y normalizacion por banda sobre el enunciado completo. La salida tiene forma [B, T/8, V], es decir, un factor de reduccion temporal de 8.

El entrenamiento original lo realizo NVIDIA; BackBox Labs solo cuantizo el modelo ingles con `quantize.py` y redistribuye los otros cuatro tal como los cuantizo ryusei.io. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La innovacion tecnica del paquete es la cuantizacion selectiva: cuantizar solo las matrices de pesos y no las convoluciones mantiene la tasa de error igual que la cuantizacion completa de OpenVoiceOS (9,9 %) pero con 1,7 veces menos tiempo de ejecucion.

## Capacidades

- Reconocimiento automatico del habla en cinco idiomas: ingles, espanol, frances, aleman e italiano, con un modelo independiente por idioma.
- Salida con puntuacion y mayusculas.
- Transcripcion de audio de duracion variable, procesado por lotes (dimension B) y con longitud de fotogramas explicita.
- Ejecucion en CPU y en navegador mediante ONNX Runtime Web (probado con la version 1.31.1 en un hilo).
- Compatibilidad con la estructura de carpetas `nemo-conformer-ctc` de onnx-asr.
- No soporta deteccion automatica de idioma: cada modelo transcribe solo su idioma.
- No dispone de tool calling, agentes, vision, audio de salida ni modo de razonamiento.

## Casos de uso

- Dictado en navegador: el modelo de 174 MB se carga en una pestana con ONNX Runtime Web y transcribe en local sin enviar audio a ningun servidor, adecuado para aplicaciones web de dictado con requisitos de privacidad.
- Subtitulado y transcripcion de reuniones en dispositivo: con 16 kHz mono y procesado por lotes, puede transcribir grabaciones completas en CPU en portatiles sin GPU.
- Asistentes de voz para aplicaciones de escritorio: la latencia de un modelo int8 en CPU permite reconocimiento en tiempo casi real en aplicaciones nativas con ONNX Runtime.
- Transcripcion multilingue de contenidos: al reunir los cinco idiomas en un mismo formato, un pipeline puede seleccionar el modelo segun el idioma del audio (por ejemplo, en un CMS o plataforma de podcast).
- Sistemas empotrados y dispositivos sin GPU: 174 MB y cuantizacion int8 lo hacen viable en Raspberry Pi u otros dispositivos con CPU ARM, siempre que se verifique previamente la presencia de voz.
- Procesamiento por lotes en servidores sin acelerador: en entornos donde no hay GPU disponible, la rama CTC con decodificacion voraz evita la complejidad del decodificador RNNT y reduce el coste computacional.
- Integracion en pipelines de accesibilidad: transcripcion de audio a texto para lectores de pantalla o generacion de subtitulos en aplicaciones web.

## Benchmarks y rendimiento

Tasa de error de palabra (WER) medida sobre 100 clips del split dev de FLEURS por idioma, transcritos completos con ONNX Runtime Web 1.31.1 en un hilo, ignorando mayusculas, puntuacion y acentos. Los numeros escritos en palabras cuentan como error cuando la referencia usa digitos.

| Idioma | Archivo | Tamano | Palabras erroneas (WER) |
|---|---|---|---|
| Ingles | `en/model.int8.onnx` | 174 MB | 9,9 % de 2.051 palabras |
| Espanol | `es/model.int8.onnx` | 174 MB | 8,1 % de 2.431 palabras |
| Frances | `fr/model.int8.onnx` | 174 MB | 11,3 % de 2.470 palabras |
| Aleman | `de/model.int8.onnx` | 174 MB | 8,4 % de 2.014 palabras |
| Italiano | `it/model.int8.onnx` | 173 MB | 9,6 % de 2.263 palabras |

Comparacion en las mismas 100 muestras de ingles: el export fp32 obtiene 9,5 % de WER; este archivo int8 obtiene 9,9 %; el archivo int8 de OpenVoiceOS (que cuantiza tambien las convoluciones) obtiene tambien 9,9 % pero tarda 1,7 veces mas.

## Requisitos de hardware

- VRAM: no aplica en el caso previsto; el modelo esta pensado para ejecucion en CPU. En GPU, 174 MB de pesos int8 caben en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y navegador.
- GPU consumer: cabe en cualquier GPU con mas de 1 GB de memoria, aunque no es el escenario de uso principal.
- Opciones de despliegue: ONNX Runtime (nativo), ONNX Runtime Web (navegador), onnx-asr (estructura de carpetas compatible).
- Latencia y throughput: no disponibles de forma absoluta. Se conoce que la cuantizacion selectiva de este paquete es 1,7 veces mas rapida que la de OpenVoiceOS en las 100 muestras de ingles, ejecutando en un solo hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| backbox-labs/fastconformer-ctc-int8-onnx (en) | no disponible | audio variable | 9,9 % WER (100 clips FLEURS) | CC BY 4.0 | Hugging Face, ONNX int8 |
| OpenVoiceOS-Model-Exports/stt_en_fastconformer_hybrid_large_pc_onnx | mismo modelo base | audio variable | 9,9 % WER, 1,7x mas lento | CC BY 4.0 | Hugging Face, ONNX int8 |
| ryusei-46/fastconformer-ctc-eu-ONNX | mismo modelo base | audio variable | no disponible | CC BY 4.0 | Hugging Face, ONNX int8 |
| nvidia/stt_*_fastconformer_hybrid_large_pc (fp32) | no disponible | audio variable | 9,5 % WER en ingles | CC BY 4.0 | Hugging Face, NeMo |

## Limitaciones y advertencias

- Cada modelo transcribe solo su idioma y no detecta otro: es necesario seleccionar el modelo correcto para el audio.
- Sobre silencio o ruido constante puede generar palabras que nadie dijo; se recomienda comprobar primero si hay voz.
- La decodificacion es voraz sobre la rama CTC, sin modelo de lenguaje ni rescoring, lo que limita la correccion de errores frente a pipelines con decodificador RNNT.
- Los numeros escritos en palabras cuentan como error cuando la referencia usa digitos, lo que penaliza la metrica en dominios numericos.
- No se dispone de informacion sobre sesgos; el paquete no documenta evaluaciones de sesgo ni de robustez acustica mas alla de las 100 muestras de FLEURS.
- La licencia CC BY 4.0 permite uso comercial con atribucion a NVIDIA y a los conversores (OpenVoiceOS y ryusei.io).
- Ni NVIDIA ni los conversores respaldan este paquete.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- Los modelos se actualizaron por ultima vez el 22 de diciembre de 2026; no se indica mantenimiento posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/backbox-labs/fastconformer-ctc-int8-onnx
- Export ONNX de ingles (OpenVoiceOS): https://huggingface.co/OpenVoiceOS-Model-Exports/stt_en_fastconformer_hybrid_large_pc_onnx
- Conversion de ryusei.io: https://huggingface.co/ryusei-46/fastconformer-ctc-eu-ONNX
- Repositorio onnx-asr: https://github.com/istupakov/onnx-asr
- Modelo base ingles: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_pc
- Modelo base espanol: https://huggingface.co/nvidia/stt_es_fastconformer_hybrid_large_pc
- Modelo base frances: https://huggingface.co/nvidia/stt_fr_fastconformer_hybrid_large_pc
- Modelo base aleman: https://huggingface.co/nvidia/stt_de_fastconformer_hybrid_large_pc
- Modelo base italiano: https://huggingface.co/nvidia/stt_it_fastconformer_hybrid_large_pc
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
