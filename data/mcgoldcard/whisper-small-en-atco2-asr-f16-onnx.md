# mcgoldcard/whisper-small.en-atco2-asr-f16-ONNX

## Resumen

`mcgoldcard/whisper-small.en-atco2-asr-f16-ONNX` es una exportación en formato ONNX de precisión media (float16) del modelo Whisper small fine-tuneado para reconocimiento automático del habla en comunicaciones de control de tráfico aéreo (ATCO2). Lo publica el usuario `mcgoldcard` el 27 de diciembre de 2026 y deriva de `jlvdoorn/whisper-small.en-atco2-asr`, que a su vez parte de Whisper small de OpenAI.

El modelo no introduce cambios arquitectónicos ni de entrenamiento: es una repackaging orientada a la ejecución en navegador mediante Transformers.js sobre WebGPU. El encoder se convierte a float16 y el decoder conserva cuantización de 4 bits (`decoder_model_merged_q4f16`), por lo que requiere la extensión `shader-f16` de WebGPU. No hay archivos en precisión completa ni orientados a CPU en este repositorio.

Su relevancia es práctica: permite desplegar transcripción especializada en dominios de aviación directamente en cliente, sin backend, con un tamaño reducido y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder) |
| Parametros totales | no disponible (hereda los del modelo base Whisper small; el repositorio no lo explicita) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small trabaja sobre ventanas de audio de 30 s en la arquitectura original; no se indica en la model card) |
| Tipos de cuantizacion | float16 en el encoder (`encoder_model_fp16`), 4 bits en el decoder (`decoder_model_merged_q4f16`) |
| Idiomas soportados | no disponible (el sufijo `.en` del modelo base sugiere inglés, pero no se declara en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (para Transformers.js / WebGPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper small, un transformer encoder-decoder para reconocimiento automático del habla. Sobre ese modelo base, `jlvdoorn/whisper-small.en-atco2-asr` fue fine-tuneado con el corpus ATCO2, un conjunto de audio de comunicaciones reales entre controladores y pilotos de tráfico aéreo. Esta exportación no modifica ni configuración ni tokenizer (según la model card, son copias sin cambios del export previo).

El proceso de conversión parte de `dudiiiy/whisper-small.en-atco2-asr-ONNX`: el encoder se convierte a float16 y el decoder mantiene pesos de 4 bits. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, orientado a comunicaciones de control de tráfico aéreo.
- Transcripción de audio con terminología y patrones propios del dominio ATC.
- Ejecución en navegador mediante Transformers.js con dispositivo WebGPU.
- Inferencia con precisión reducida (fp16 en encoder, 4 bits en decoder) para ahorrar memoria y ancho de banda.
- No se documentan capacidades de tool calling, agentes, visión, audio genérico ni modo de razonamiento.

## Casos de uso

- Transcripción en cliente de grabaciones de torre y control: el modelo procesa audio ATC directamente en el navegador con WebGPU, sin enviar datos a un servidor, lo que reduce latencia y problemas de privacidad.
- Aplicaciones de formación para controladores aéreos: permite transcribir sesiones de práctica y generar transcripciones de referencia para evaluación.
- Análisis de seguridad operacional: transcripción de grabaciones históricas para búsqueda de patrones, incidencias o palabras clave en comunicaciones radio.
- Herramientas web offline-first: una aplicación PWA puede transcribir audio de aviación sin conexión con el backend, delegando el cómputo a la GPU local.
- Prototipado rápido en investigación: la exportación permite cargar el modelo con `pipeline` de Transformers.js en pocas líneas para experimentar con ASR específico de dominio.
- Integración en paneles de monitorización de radio: transcripción en vivo en un navegador conectado a un stream de audio de frecuencia ATC, con el modelo ejecutándose en la GPU del cliente.
- Sistemas embebidos en navegador para revisión de audio: al estar en fp16 y q4f16, reduce el peso descargado respecto a un export en precisión completa, útil en entornos con ancho de banda limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al ser Whisper small en fp16/q4f16 debería caber en GPU de consumo, pero no se aportan cifras.
- GPU recomendadas: cualquier GPU con soporte WebGPU y la extensión `shader-f16` (la model card lo exige explícitamente).
- Cabe en consumer GPU: sí, en teoría, al ser un Whisper small con encoder fp16 y decoder q4f16, pero no se documentan requisitos mínimos concretos.
- Opciones de despliegue: Transformers.js con `device: "webgpu"` y `dtype: { encoder_model: "fp16", decoder_model_merged: "q4f16" }`. No hay archivos para vLLM, llama.cpp ni Ollama en este repositorio; para esos casos la model card remite al export `dudiiiy/whisper-small.en-atco2-asr-ONNX` o al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mcgoldcard/whisper-small.en-atco2-asr-f16-ONNX` | no especificado (Whisper small) | no disponible | sin benchmarks | apache-2.0 | ONNX WebGPU (fp16 + q4f16) |
| `jlvdoorn/whisper-small.en-atco2-asr` | Whisper small | no disponible | sin benchmarks en la información disponible | no disponible | modelo base (formato original) |
| `dudiiiy/whisper-small.en-atco2-asr-ONNX` | Whisper small | no disponible | sin benchmarks en la información disponible | no disponible | ONNX (soporte CPU / precisión completa) |
| Whisper small de OpenAI | Whisper small | ventana de 30 s (arquitectura original) | benchmarks públicos de ASR general | MIT (según el original) | múltiples formatos |

## Limitaciones y advertencias

- Es una exportación cuantizada: el decoder en 4 bits puede degradar la precisión de transcripción respecto a la versión en precisión completa.
- Requiere WebGPU con `shader-f16`; en navegadores o GPUs sin esa extensión no funcionará y habrá que usar el export de `dudiiiy`.
- No incluye archivos para CPU ni precisión completa en este repositorio.
- El modelo está especializado en inglés y en dominio ATC; no se garantiza un buen rendimiento en otros idiomas ni en audio general.
- No hay benchmarks publicados en la información disponible, por lo que no se puede verificar su calidad frente a alternativas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del corpus ATCO2 original antes de producción.
- Como todo modelo ASR, puede alucinar transcripciones ante silencio, ruido o audio fuera de dominio; en contextos ATC esto es crítico y requiere validación humana.

## Enlaces

- Hugging Face: https://huggingface.co/mcgoldcard/whisper-small.en-atco2-asr-f16-ONNX
- Modelo base: https://huggingface.co/jlvdoorn/whisper-small.en-atco2-asr
- Export ONNX previo: https://huggingface.co/dudiiiy/whisper-small.en-atco2-asr-ONNX
