# csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky-int8

## Resumen

TinyASR Zapformer (ky) es una exportación a ONNX con cuantización dinámica INT8 de un modelo de reconocimiento automático del habla (ASR) para kirguís, derivado del checkpoint multiidioma kazajo-kirguís incluido en `TelegramMessenger/TinyASR`. Lo publica el usuario de Hugging Face `csukuangfj`, autor principal de la herramienta sherpa-onnx, que se encarga del pipeline de exportación y cuantización a partir del modelo FP32 original.

El modelo resuelve la transcripción de voz a texto en kirguís en entornos donde el despliegue tiene que ser ligero: al estar en formato ONNX con cuantización INT8, puede ejecutarse con sherpa-onnx en CPU, dispositivos embebidos y móviles sin depender de PyTorch ni de GPUs dedicadas. Su relevancia radica precisamente en ese nicho: el kirguís es un idioma con pocos recursos para ASR y este tipo de exportaciones compactas facilita integrarlo en aplicaciones reales de transcripción.

La arquitectura Zapformer corresponde a un sistema end-to-end tipo transducer (encoder, decoder y joiner, habituales en la familia Zipformer/Zapformer de k2-fsa). No se dispone en la información proporcionada del número de parámetros, la longitud de contexto ni los detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder-decoder-joiner tipo transducer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (cuantizacion dinamica de ONNX Runtime) a partir de grafos FP32 |
| Idiomas soportados | kirguís (código `ky`) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`*.int8.onnx` para encoder, decoder y joiner) |

## Arquitectura y entrenamiento

El modelo es un transducer ASR de la familia Zapformer, exportado desde el checkpoint FP32 `kk-ky` de `TelegramMessenger/TinyASR` (SHA-256 `6748de2ff5ff57b2bd66dd311b00f47c011f0611f72989808fcb1d1514f58bb3`). La exportación la realiza sherpa-onnx mediante el script `scripts/tiny_asr/export_onnx.py`, que separa las tres componentes del transducer —encoder, decoder y joiner— y aplica cuantización dinámica de ONNX Runtime para generar los ficheros INT8. También convierte el `tokens.json` original en `tokens.txt`.

No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo base estaba entrenado conjuntamente para kazajo y kirguís, pero esta exportación está etiquetada únicamente para kirguís.

## Capacidades

- Reconocimiento automático del habla en kirguís a partir de audio convertido a PCM de 16 bits.
- Despliegue en sherpa-onnx con ejecución en CPU y modelos cuantizados a INT8.
- Transcripción de audio de test procedente de Google FLEURS (subconjunto `ky_kg`).
- Estructura transducer encoder-decoder-joiner, adecuada para decodificación en streaming o por lotes según la configuración de sherpa-onnx.
- No se documentan capacidades de traducción, identificación de idioma, diarización, puntuación ni marcas de tiempo.

## Casos de uso

- **Transcripción de voz en aplicaciones móviles para kirguís**: el formato ONNX INT8 y el tamaño reducido del repo (0,1 GB) permiten embarcar el modelo en aplicaciones Android/iOS con sherpa-onnx y hacer ASR offline sin conexión.
- **Subtitulado y actas de reuniones en centros de atención ciudadana**: se puede desplegar en servidores sin GPU para transcribir reuniones o llamadas en kirguís, procesando audio PCM de 16 bits en tiempo real o por lotes.
- **Integración en asistentes de voz comunitarios**: el modelo sirve como primer eslabón ASR en pipelines locales que alimentan a un LLM o a un sistema de comandos por voz, evitando enviar audio a servicios en la nube.
- **Investigación sobre ASR de bajos recursos**: al estar exportado desde TinyASR, facilita reproducir y comparar resultados en kirguís sin tener que montar la infraestructura de entrenamiento original.
- **Transcripción de archivos de audio históricos o archivísticos en kirguís**: su carácter compacto permite ejecutar transcripciones masivas en CPU en un tiempo razonable para corpus de tamaño medio.
- **Prototipado de interfaces de voz para educación o administración pública**: se integra mediante sherpa-onnx en scripts de Python o C++ para validar requisitos funcionales de un sistema de voz antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo no requiere GPU; el repo completo ocupa 0,1 GB y los ficheros son ONNX INT8, diseñados para ejecución en CPU.
- GPU recomendadas: no aplica; puede ejecutarse tanto en CPU como en GPU con ONNX Runtime, aunque no se documentan requisitos.
- Cabe en GPU de consumo: sí, aunque su perfil de uso es CPU/móvil.
- Opciones de despliegue: sherpa-onnx (principal), ONNX Runtime; también es posible el uso indirecto vía llama.cpp/Ollama si se conecta a un pipeline externo, pero el modelo no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos comparativos con otros modelos ASR para kirguís o de la familia TinyASR.

## Limitaciones y advertencias

- **Licencia GPL-3.0**: cualquier distribución o uso comercial debe cumplir las obligaciones copyleft de la licencia, incluida la publicación del código derivado.
- **Solo kirguís**: el modelo está etiquetado únicamente para `ky`; no debe esperarse buen rendimiento en kazajo u otros idiomas aunque el checkpoint de origen fuera bilingüe.
- **Riesgo de alucinación y errores de transcripción**: como todo ASR neuronal, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con acentos fuertes o con vocabulario técnico poco representado.
- **Cuantización INT8**: la cuantización dinámica puede degradar ligeramente la precisión respecto al checkpoint FP32 original; no se incluyen métricas WER/CER oficiales del modelo base.
- **Datos escasos**: no se documentan parámetros, contexto ni detalles de entrenamiento; conviene validar con un conjunto propio antes de usarlo en producción.
- **Tamaño del repo**: 0,1 GB, coherene con un modelo pequeño, pero no se especifica cuántas horas de audio admite ni cómo gestiona audios largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zapformer-ky-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 original (kk-ky): https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/kk-ky/model.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset Google FLEURS (audio de test, CC BY 4.0): https://huggingface.co/datasets/google/fleurs/resolve/70bb2e84b976b7e960aa89f1c648e09c59f894dd/data/ky_kg/audio/test.tar.gz
