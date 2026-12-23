# funasr/conformer-en

## Resumen

Conformer-en es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FunASR, el ecosistema de código abierto impulsado por Alibaba DAMO Academy. Implementa una arquitectura Conformer, que combina bloques de auto-atención con convoluciones, junto con un decodificador basado en atención para transcribir grabaciones cortas de audio en inglés.

El modelo está pensado para transcripción de audio de 16 kHz mono y se distribuye a través de Hugging Face con un tamaño de repositorio de aproximadamente 1,0 GB. Su relevancia radica en que forma parte del conjunto de modelos de FunASR, una alternativa open source a soluciones propietarias de ASR, y permite ejecución en CPU mediante la librería `funasr` y PyTorch/TorchAudio.

La información pública disponible es limitada: no se detallan parámetros, contexto ni composición del dataset de entrenamiento en la model card. La ficha refleja únicamente los datos verificables y marca como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) con decodificador de atención |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (orientado a grabaciones cortas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | model-license (other); enlace a FunASR en GitHub |
| Formato de pesos | no disponible (checkpoint gestionado por FunASR; repo de 1,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, un híbrido que integra módulos de auto-atención multi-cabeza con capas convolucionales para capturar dependencias locales y globales en la secuencia de audio. Sobre el encoder Conformer se sitúa un decodificador de atención que genera la transcripción token a token.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente describe el uso mediante la API `AutoModel` de FunASR y menciona que el modelo está orientado a grabaciones cortas en inglés a 16 kHz mono.

## Capacidades

- Transcripción de voz a texto en inglés para grabaciones cortas.
- Entrada de audio WAV a 16 kHz mono.
- Ejecución en CPU mediante `funasr`, `torch`, `torchaudio`, `soundfile` y `huggingface_hub`.
- Integración con el ecosistema FunASR (`AutoModel`).
- No se documentan capacidades de tool calling, agentes, visión, audio multilingüe ni modo de razonamiento.

## Casos de uso

- Transcripción de notas de voz cortas en inglés: el modelo convierte grabaciones breves a texto en local, sin depender de servicios en la nube, usando la API de FunASR en CPU.
- Subtitulado de clips cortos en inglés: adecuado para fragmentos de audio de pocos segundos, como los ejemplos de la model card.
- Procesamiento por lotes de audios de atención al cliente en inglés: al ejecutarse con PyTorch/TorchAudio, puede integrarse en pipelines locales de transcripción.
- Verificación de instalaciones de FunASR: la model card lo propone como modelo de referencia para comprobar que el entorno funciona correctamente.
- Comparación de reconocedores: la propia documentación sugiere compararlo con Paraformer-en sobre grabaciones propias para medir precisión y latencia.
- Prototipado de aplicaciones de voz en inglés: útil para pruebas de concepto en entornos sin GPU, dado que la model card demuestra ejecución en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica únicamente que, sobre el clip de ejemplo de 2,2 segundos, tanto Conformer-en como Paraformer-en devolvieron las mismas palabras ("he tried to think how it could be"). No se aportan métricas cuantitativas como WER, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse en CPU según la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la documentación demuestra ejecución en CPU.
- Opciones de despliegue: librería `funasr` con PyTorch/TorchAudio; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Tamaño del repositorio: 1,0 GB, lo que condiciona el espacio en disco y la descarga inicial del checkpoint.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| funasr/conformer-en | Conformer + decodificador de atención | Inglés | model-license (other) | Hugging Face, vía FunASR |
| funasr/paraformer-en | Paraformer | Inglés | no disponible en esta ficha | Hugging Face, vía FunASR |
| Otros ASR open source (p. ej. Whisper) | no disponible en la información proporcionada | no disponible | no disponible | no disponible |

La model card menciona explícitamente a Paraformer-en como alternativa comparable dentro del mismo ecosistema FunASR, con la que comparte el clip de ejemplo y obtiene la misma transcripción. No se aportan datos de parámetros, contexto ni rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card advierte de que el archivo `example/asr_example.wav` de este repositorio contiene habla en español, no en inglés; debe usarse el ejemplo de Paraformer-en para verificar la instalación.
- El modelo está orientado a grabaciones cortas; no se documenta su comportamiento con audios largos.
- Solo se declara soporte para inglés; no hay información sobre otros idiomas.
- La licencia es "other" (model-license) con enlace a FunASR en GitHub; deben revisarse las condiciones antes de un uso comercial.
- No se dispone de datos sobre sesgos, tasas de alucinación o robustez frente a ruido.
- La información pública es escasa (36 descargas, 3 likes), por lo que la validación en producción requiere pruebas propias.
- No se documentan formatos de cuantización ni opciones de despliegue en servidores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/funasr/conformer-en
- Paraformer-en (ejemplo de audio en inglés): https://huggingface.co/funasr/paraformer-en
- FunASR en GitHub: https://github.com/modelscope/FunASR
- FunASR en GitHub (DAMO Academy): https://github.com/alibaba-damo-academy/FunASR
- Guía de Python de FunASR: https://www.funasr.com/en/docs/python-api.html
