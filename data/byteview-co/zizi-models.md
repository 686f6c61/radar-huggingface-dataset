# byteview-co/zizi-models

## Resumen

zizi-models es un repositorio de modelos de reconocimiento automatico del habla (ASR) distribuidos en formato ggml y pensado para su uso con whisper.cpp. Lo publica byteview-co y lo consume la aplicacion Zizi, un grabador y transcriptor de voz que se ejecuta en el propio dispositivo (Android e iOS) y que descarga los pesos directamente desde este repositorio. El repo ocupa 4,1 GB y contiene cuatro ficheros `ggml-*.bin` de modelos Whisper y PhoWhisper, mas un conjunto de ficheros propietarios `zs1-*.bin` agrupados por familias de idiomas.

El interes practico reside en que empaqueta variantes cuantizadas de Whisper small y large-v3-turbo (multilingues) junto con PhoWhisper small y medium, especializados en vietnamita, listas para inferencia local con whisper.cpp. Es un recurso util para desarrolladores que necesiten ASR embebido sin GPU, con verificacion de integridad mediante SHA-256 por fichero.

La licencia es "other": los pesos `ggml-*.bin` se redistribuyen bajo las licencias originales (MIT para Whisper, BSD-3-Clause para PhoWhisper), mientras que los ficheros `zs1-*.bin` se reservan al uso exclusivo de la app Zizi y no otorgan licencia para otros fines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (variantes small, medium y large-v3-turbo); no se detalla en la informacion disponible |
| Parametros totales | No disponible por variante: Whisper small (~244 M), medium (~769 M) y large-v3-turbo (~809 M) segun los modelos originales, sin cifra publicada en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, no explicitada en la model card) |
| Tipos de cuantizacion | q5_1 (Whisper small, PhoWhisper small) y q5_0 (Whisper large-v3-turbo, PhoWhisper medium) |
| Idiomas soportados | Whisper small y large-v3-turbo: multilingue; PhoWhisper: vietnamita. Ficheros `zs1-*.bin` agrupados por idiomas (en, es, it, pt, fr, de, zh, ja, ko, ar, hi, ru, uk, vi, etc.) con licencia restringida a la app |
| Licencia | Other: MIT para los pesos Whisper, BSD-3-Clause para PhoWhisper; `zs1-*.bin` solo para la app Zizi |
| Formato de pesos | ggml (`ggml-*.bin`) para whisper.cpp; `zs1-*.bin` en formato propio de la app |

## Arquitectura y entrenamiento

Los modelos son variantes de Whisper (OpenAI) y PhoWhisper (VinAI Research), ambos del tipo encoder-decoder transformer para reconocimiento automatico del habla. Los ficheros `ggml-*.bin` son copias convertidas a ggml: los de Whisper small y large-v3-turbo son copias sin modificar de las publicadas en ggerganov/whisper.cpp; los de PhoWhisper small y medium se convirtieron y cuantizaron (q5_1 y q5_0 respectivamente) con el script `tools/convert_phowhisper.sh` del codigo fuente de la app Zizi.

No se proporcionan detalles de entrenamiento del repositorio: no se indica numero de tokens, composicion de datos, ni si hubo RLHF/DPO. Segun la model card, PhoWhisper produce texto en minusculas sin puntuacion y carece de tokens de timestamp, por lo que Zizi lo decodifica por segmento de actividad de voz con `no_timestamps`. No se documentan innovaciones tecnicas adicionales.

## Capacidades

- Transcripcion de voz a texto (ASR) para audio multilingue con Whisper small y large-v3-turbo.
- Transcripcion especializada en vietnamita con PhoWhisper small y medium.
- Inferencia local en dispositivos moviles mediante whisper.cpp (Android e iOS).
- Cuantizacion q5_0 y q5_1 para reducir el tamano de pesos y el consumo de memoria.
- Verificacion de integridad de cada fichero mediante SHA-256 publicado en la model card.
- Descarga directa de pesos por URL desde el repositorio (utilizada por la app).
- No se documentan tool calling, agentes, vision, audio de salida ni modo de razonamiento.

## Casos de uso

- Grabacion y transcripcion en el dispositivo: la app Zizi descarga `ggml-*.bin` y transcribe audio localmente con whisper.cpp, sin enviar datos a la nube; adecuado porque los pesos cuantizados caben en movil.
- Transcripcion de audio multilingue en aplicaciones moviles: Whisper small (q5_1) ofrece un equilibrio de tamano y calidad para entornos con recursos limitados.
- Transcripcion de alta calidad en escritorio o servidor: Whisper large-v3-turbo (q5_0) para audio largo o multilingue donde se dispone de mas memoria.
- Reconocimiento de vietnamita: PhoWhisper small y medium para transcripciones en vietnamita con menor tamano que Whisper large-v3-turbo.
- Integracion en pipelines de procesado de audio con whisper.cpp: uso de los ficheros ggml en aplicaciones C/C++ o wrappers compatibles.
- Verificacion de integridad y distribucion reproducible: descarga directa por URL con comprobacion SHA-256 para despliegues internos.
- Transcripcion por segmentos de actividad de voz: con PhoWhisper y `no_timestamps` para dividir audio por segmentos VAD y transcribir cada uno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: depende de la variante; Whisper small cuantizado q5_1 es la opcion mas ligera, large-v3-turbo q5_0 la mas exigente. No se publican cifras exactas en la model card.
- GPU recomendadas: no se especifican; el formato ggml/whisper.cpp esta pensado para ejecucion en CPU y en dispositivos moviles.
- Caben en consumer GPU: si, las variantes small y medium; large-v3-turbo requiere mas memoria, aunque el formato cuantizado reduce el consumo.
- Opciones de despliegue: whisper.cpp (formato nativo); la app Zizi para Android e iOS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zizi-models (Whisper small q5_1) | ~244 M (cuantizado) | No disponible | No disponible | MIT (Whisper) | HF, whisper.cpp |
| zizi-models (Whisper large-v3-turbo q5_0) | ~809 M (cuantizado) | No disponible | No disponible | MIT (Whisper) | HF, whisper.cpp |
| ggerganov/whisper.cpp | Mismas variantes Whisper | No disponible | No disponible | MIT | HF, GitHub |
| PhoWhisper (VinAI) | small (~244 M) y medium (~769 M) | No disponible | No disponible | BSD-3-Clause | GitHub, HF |

Los ficheros `zs1-*.bin` no son comparables al no ofrecerse licencia de uso fuera de la app Zizi.

## Limitaciones y advertencias

- Licencia "other": solo los pesos `ggml-*.bin` tienen licencia abierta (MIT o BSD-3-Clause); los ficheros `zs1-*.bin` estan restringidos a la app Zizi y no se autoriza su uso en otros productos.
- PhoWhisper no genera timestamps y produce texto en minusculas sin puntuacion; puede requerir postprocesado.
- Los modelos Whisper pueden alucinar texto en silencios o audio ruidoso; la cuantizacion q5 puede degradar ligeramente la precision.
- No se publican benchmarks ni evaluaciones comparativas en el repositorio.
- No se documentan sesgos conocidos ni el listado de idiomas de los modelos Whisper; los idiomas del repo solo se indican para los ficheros `zs1-*.bin`.
- El repositorio no ofrece detalles de pipeline (`Pipeline: no disponible`), por lo que la integracion requiere conocer whisper.cpp.
- El modelo esta orientado a inferencia local; no se recomienda para transcripcion de audio de alta fidelidad sin evaluacion previa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/byteview-co/zizi-models
- Ejemplo de descarga de pesos: https://huggingface.co/byteview-co/zizi-models/resolve/main/ggml-small-q5_1.bin
- whisper.cpp (ggerganov): https://github.com/ggerganov/whisper.cpp
- Repositorio whisper.cpp en Hugging Face: https://huggingface.co/ggerganov/whisper.cpp
- OpenAI Whisper: https://github.com/openai/whisper
- VinAI Research PhoWhisper: https://github.com/VinAIResearch/PhoWhisper
- Paper PhoWhisper (ICLR 2024 Tiny Papers): https://github.com/VinAIResearch/PhoWhisper
