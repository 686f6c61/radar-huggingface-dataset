# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8

## Resumen

`csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8` es una exportación a ONNX con cuantización dinámica INT8 del checkpoint en coreano de TinyASR Zapformer, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por Telegram Messenger y derivado del repositorio `TelegramMessenger/TinyASR`. El modelo resultante está pensado para su uso directo con el runtime sherpa-onnx (k2-fsa), que divide la inferencia en tres grafos: encoder, decoder y joiner.

La relevancia de esta publicación radica en que permite ejecutar ASR en coreano con un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace apto para despliegues en dispositivos con recursos limitados (edge, móvil, Raspberry Pi). La cuantización INT8 reduce el peso de los pesos FP32 originales manteniendo la estructura del modelo base.

No se dispone de información pública sobre número de parámetros, arquitectura interna detallada ni resultados de benchmarks en la ficha del autor; los datos disponibles se limitan a metadatos del repositorio, licencia, idioma y proceso de exportación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR Zapformer (estructura tipo transducer con encoder, decoder y joiner; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime sobre grafos FP32) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx`), acompanado de `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es una adaptación del TinyASR Zapformer de Telegram Messenger, exportada a ONNX mediante el script `scripts/tiny_asr/export_onnx.py` del proyecto sherpa-onnx. La exportación separa el modelo en tres componentes: encoder, decoder y joiner, que son los grafos típicos de un sistema ASR de tipo transducer. Posteriormente, ONNX Runtime aplica cuantización dinámica para convertir los grafos FP32 originales en archivos `*.int8.onnx`. El tokenizador del modelo original se convierte de `tokens.json` a `tokens.txt` para uso con sherpa-onnx.

El checkpoint de origen en coreano se encuentra en el repositorio `TelegramMessenger/TinyASR` con hash SHA-256 `a1f5fc11fbc3a370d5abb2e7c1e827d029091cd56b7a11e9b00385eea2cf8eb4`. No se dispone de detalles sobre el volumen de datos de entrenamiento, la composición del dataset ni la aplicación de técnicas como RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano.
- Inferencia sobre audio mediante el runtime sherpa-onnx, en formato ONNX cuantizado INT8.
- Diseñado para integración ligera en aplicaciones con presupuesto de memoria reducido.
- Compatible con el ecosistema sherpa-onnx (k2-fsa) para decodificación de streams de audio.
- No se documentan capacidades de generación de texto, tool calling, agentes, vision ni multilingüismo más allá del coreano.

## Casos de uso

- **Transcripción de voz en dispositivos embebidos**: gracias al formato ONNX INT8 y al tamaño de repositorio de unos 0,1 GB, el modelo puede ejecutarse en placas como Raspberry Pi o dispositivos Android para transcribir audio en coreano en local.
- **Subtitulado automático de contenido en coreano**: integrado en pipelines de procesamiento de vídeo o audio para generar subtítulos en tiempo casi real sin depender de la nube.
- **Asistentes locales con reconocimiento de voz**: usar el modelo como componente ASR en aplicaciones de escritorio o móviles que necesiten privacidad y funcionamiento offline.
- **Transcripción de reuniones o llamadas**: en combinación con un sistema de VAD (detección de actividad de voz) y sherpa-onnx, para segmentar y transcribir conversaciones en coreano.
- **Prototipado rápido de aplicaciones ASR**: al ser compatible con sherpa-onnx, permite validar ideas con una API estable antes de invertir en modelos mayores.
- **Sistemas de kiosco o automatización industrial con comandos de voz en coreano**: el bajo consumo de recursos permite integrar el reconocimiento en equipos embebidos con configuración sencilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB, por lo que la huella en memoria es reducida (del orden de cientos de MB en ejecución, sin cifra oficial).
- GPU recomendadas: no se especifica; el modelo está pensado para inferencia en CPU por su formato ONNX INT8.
- Cabe en GPU de consumo general y en dispositivos sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (k2-fsa), directamente con los grafos `*.int8.onnx`; ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Formato | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8` | Coreano | ONNX | INT8 | GPL-3.0 | Exportación ligera (~0,1 GB) para sherpa-onnx |
| `TelegramMessenger/TinyASR` | Multilingue (incluye `ko`) | Safetensors | FP32 | No especificado en la ficha | Modelo base del que deriva esta exportacion |
| `k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24` | Coreano | ONNX | Varios | No disponible | Otro modelo coreano del ecosistema sherpa-onnx citado en la model card |

No hay datos de rendimiento comparados disponibles para realizar una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta coreano (`ko`); no está entrenado ni validado para español u otros idiomas.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden condicionar el uso en productos comerciales cerrados; conviene revisar el cumplimiento legal antes de desplegar.
- Al estar cuantizado dinámicamente a INT8, puede haber una ligera pérdida de precisión respecto al checkpoint FP32 original.
- No se publican métricas de calidad (WER, CER) ni benchmarks, por lo que el rendimiento real no está validado públicamente.
- No se detalla la composición del dataset de entrenamiento ni los sesgos potenciales del modelo.
- El autor y los likes/descargas son cero en el momento de la consulta, lo que sugiere un artefacto recién creado y sin validación comunitaria.
- Requiere el runtime sherpa-onnx y sus archivos de configuración (`tokens.txt`); no funciona con herramientas genéricas sin adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ko-int8
- Repositorio base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 coreano: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/ko/model.safetensors
- Sherpa-onnx (k2-fsa): https://github.com/k2-fsa/sherpa-onnx
- Repositorio de audio de prueba relacionado: https://huggingface.co/k2-fsa/sherpa-onnx-zipformer-korean-2024-06-24/tree/4eecf29bd7799383116985ee57ec79239dbab8b4/test_wavs
