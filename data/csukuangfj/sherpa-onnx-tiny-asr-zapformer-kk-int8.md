# csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk-int8

## Resumen

TinyASR Zapformer (kk) en formato ONNX es una exportación cuantizada a int8 del checkpoint kazajo y kirguís del modelo TinyASR de Telegram Messenger, preparada por csukuangfj para su uso con sherpa-onnx. El modelo resuelve el reconocimiento automático del habla (ASR) en kazajo (código ISO `kk`) con un tamaño muy reducido, apto para despliegue en dispositivos con recursos limitados.

La relevancia de esta ficha radica en que se trata de un artefacto int8 de apenas 0,1 GB, orientado a inferencia en local o en el borde, con licencia Apache 2.0 y exportado mediante ONNX Runtime. La arquitectura Zapformer proviene del modelo base TelegramMessenger/TinyASR, pero los detalles concretos de parámetros, contexto y entrenamiento no figuran en la información proporcionada.

No hay descargas ni datos de benchmarks publicados en la información disponible; la ficha documenta fielmente lo que consta en la model card y marca como "no disponible" todo lo que no se ha facilitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (base: TelegramMessenger/TinyASR); exportada a ONNX (encoder, decoder y joiner) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | kazajo (kk) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`*.int8.onnx`); tokens en `tokens.txt` |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint kazajo y kirguís de TelegramMessenger/TinyASR, identificado con el hash SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`. La exportación se realiza con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, que convierte los grafos FP32 del encoder, decoder y joiner a ONNX y aplica cuantización dinámica de ONNX Runtime para generar los ficheros int8. El archivo `tokens.json` del modelo original se transforma a `tokens.txt`.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas adicionales más allá de la propia arquitectura Zapformer y del proceso de exportación y cuantización.

## Capacidades

- Reconocimiento automático del habla en kazajo (kk).
- Inferencia mediante ONNX Runtime y sherpa-onnx, con modelos separados de encoder, decoder y joiner.
- Cuantización int8 para reducir el tamaño del artefacto (repo de 0,1 GB) y facilitar el despliegue.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada distinto al ASR ni modo de razonamiento.
- Capacidades multilingües: solo kazajo según el campo `language: kk`.

## Casos de uso

- Transcripción de audio en kazajo en dispositivos locales: el modelo ONNX int8 de 0,1 GB puede ejecutarse en entornos con poca memoria gracias al formato cuantizado y a la integración con sherpa-onnx.
- Subtitulado y actas de reuniones en kazajo: se alimentaría audio convertido a PCM de 16 bits y se obtendría la transcripción mediante el pipeline de encoder, decoder y joiner.
- Integración en aplicaciones móviles o de borde: el tamaño reducido y el formato ONNX facilitan el despliegue sin GPU dedicada.
- Procesamiento por lotes de archivos de audio en kazajo: el modelo puede combinarse con scripts de sherpa-onnx para transcribir colecciones de grabaciones.
- Evaluación y prototipado de ASR en kazajo: sirve como base ligera para comparar calidad y latencia frente a otros modelos del mismo idioma.
- Sistemas de voz a texto en entornos sin conexión: al ser un artefacto local con licencia Apache 2.0, permite su uso en aplicaciones que no pueden enviar audio a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio es de 0,1 GB en formato int8, lo que sugiere requisitos muy bajos.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; por el tamaño del artefacto es plausible que funcione en CPU, pero no se confirma en la información.
- Opciones de despliegue: sherpa-onnx y ONNX Runtime, según la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk-int8 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (ONNX) |
| TelegramMessenger/TinyASR (checkpoint kk-ky) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (safetensors FP32) |
| Otros modelos ASR en kazajo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: no se documenta; al ser un modelo ASR, la calidad dependerá de las condiciones acústicas, pero no hay datos al respecto.
- Limitaciones de contexto o idioma: el modelo está orientado a kazajo (`kk`) y no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card remite a la licencia del modelo original para más detalles.
- Caveat para producción: el artefacto es una cuantización int8 derivada de un checkpoint FP32; no se aportan métricas de degradación por cuantización, por lo que conviene validar la precisión en el caso de uso concreto.
- El modelo original corresponde a un checkpoint kazajo y kirguís, pero esta exportación declara únicamente kazajo; el comportamiento en kirguís no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-kk-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR/tree/7a22af6ecb5b28aab96afb92be6b528b079a4d7d
- Checkpoint kk-ky: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Audio de prueba (Google FLEURS, kk_kz): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/kk_kz/audio/test.tar.gz
