# csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8

## Resumen
TinyASR Zipformer (es) es un modelo de reconocimiento automático del habla (ASR) en español, exportado a ONNX con cuantización int8 por csukuangfj a partir del checkpoint multilingüe (inglés, español, italiano y portugués) de TelegramMessenger/TinyASR. El modelo emplea una arquitectura Zipformer, un transformer eficiente para tareas de voz, y se distribuye como tres grafos ONNX (encoder, decoder y joiner) listos para inferencia con sherpa-onnx.

Su relevancia radica en que ofrece ASR en español con un tamaño de repositorio de apenas 0,1 GB y pesos cuantizados a int8, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados, aplicaciones offline y entornos de borde. No es un modelo de propósito general: es un componente especializado de transcripción que debe integrarse dentro del ecosistema sherpa-onnx para funcionar.

La ficha se basa únicamente en la información disponible en la model card; numerosos datos técnicos (número de parámetros, contexto, benchmarks) no están publicados y se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder, decoder y joiner exportados a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (cuantización dinámica de ONNX Runtime); el checkpoint original es FP32 |
| Idiomas soportados | es (español); el checkpoint base cubre inglés, español, italiano y portugués |
| Licencia | gpl-3.0 |
| Formato de pesos | ONNX (*.int8.onnx); checkpoint base en safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Zipformer, una variante de transformer diseñada para reconocimiento de voz que reduce el coste computacional frente a transformers convencionales. La exportación a ONNX separa el modelo en tres componentes: encoder, decoder y joiner, un esquema típico de modelos transducer (RNN-T) empleados en ASR. La cuantización se realiza con cuantización dinámica de ONNX Runtime sobre los grafos FP32 originales, generando los ficheros `*.int8.onnx`.

El checkpoint de origen es el entrenamiento multilingüe en-es-it-pt de TelegramMessenger/TinyASR (SHA-256 `d1e1800a1db4a6ea9c4d1f019bc933efa05076c44087b348a7c77e1a2bc85532`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El tokenizador se convierte desde el `tokens.json` original a `tokens.txt` para su uso con sherpa-onnx.

## Capacidades
- Reconocimiento automático del habla en español a partir de audio convertido a PCM de 16 bits.
- Inferencia mediante sherpa-onnx, con soporte nativo para TinyASR Zipformer a partir del PR 4641 del repositorio.
- Ejecución en formato ONNX cuantizado a int8, orientada a entornos con recursos limitados.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; el modelo es exclusivamente de transcripción.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso
- Transcripción offline en aplicaciones de escritorio o móviles: al distribuirse como ONNX int8 de 0,1 GB, puede integrarse en apps que transcriban audio en español sin conexión mediante sherpa-onnx.
- Subtitulado y dictado en tiempo real en dispositivos de borde: el bajo tamaño permite ejecutar el modelo en Raspberry Pi o dispositivos embebidos para dictado por voz.
- Procesado por lotes de grabaciones en español: integrado en un pipeline con sherpa-onnx, permite transcribir archivos de audio de forma local sin depender de servicios en la nube.
- Asistentes de voz locales: como componente de transcripción en asistentes que operen íntegramente en el dispositivo, preservando la privacidad del audio.
- Indexación y búsqueda de contenido audiovisual: transcripción previa de vídeos o pódcasts en español para generar índices de búsqueda.
- Sistemas de atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad o generación de actas, siempre que la licencia GPL-3.0 sea compatible con el despliegue.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB en int8, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; al ser un modelo ONNX int8 de pequeño tamaño, es viable en CPU y en GPUs consumer de gama baja.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libres, aunque no hay cifras oficiales.
- Opciones de despliegue: sherpa-onnx (requiere una build con soporte TinyASR Zipformer, PR 4641); ONNX Runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo base TelegramMessenger/TinyASR es el punto de partida directo, y esta versión se diferencia por estar cuantizada a int8 y empaquetada para sherpa-onnx.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8 | no disponible | no disponible | gpl-3.0 | ONNX int8 |
| TelegramMessenger/TinyASR (checkpoint en-es-it-pt) | no disponible | no disponible | no disponible en la información | safetensors FP32 |
| Otros modelos ASR en español | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia GPL-3.0: impone obligaciones de copyleft; el uso comercial en productos propietarios requiere evaluar la compatibilidad legal.
- El modelo está especializado exclusivamente en ASR en español; no cubre otras tareas.
- No hay datos publicados sobre sesgos, tasa de alucinación o errores por acento o ruido.
- Requiere una build específica de sherpa-onnx con soporte TinyASR Zipformer (PR 4641); versiones anteriores no funcionarán.
- La cuantización int8 puede degradar la precisión respecto al checkpoint FP32 original; no se han publicado métricas comparativas.
- El audio debe convertirse a PCM de 16 bits antes de la inferencia.
- No se documentan limitaciones de longitud de audio ni de contexto.

## Enlaces
- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-es-int8
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint original (en-es-it-pt): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/en-es-it-pt/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset de prueba (Google FLEURS, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/es_419/audio/test.tar.gz
