# InterstellaB/LifeMate-PhoWhisper-large

## Resumen

LifeMate-PhoWhisper-large es un modelo de reconocimiento automatico del habla (ASR) en vietnamita, publicado por el usuario InterstellaB y derivado de `vinai/PhoWhisper-large` mediante ajuste fino completo de todos sus pesos. Fue desarrollado como primer componente de la solucion "LifeMate" para el Zalo AI Challenge 2026, una competicion de IA en vietnamita.

El modelo parte de la arquitectura Whisper large (encoder-decoder transformer) y se ha entrenado durante 13 epocas con tasa de aprendizaje 1e-5 sobre el audio de entrenamiento de la competicion, aplicando aumento de datos de velocidad, ruido, canal de radio y SpecAugment. Una innovacion practica es el uso de *vocabulary prompting*: nombres, nombres de aplicaciones y codigos relevantes pueden pasarse como `prompt_ids` para sesgar la transcripcion; el 30 % de los clips de entrenamiento no llevo prompt, por lo que el modelo tambien funciona sin el.

Su interes actual es acotado: es un checkpoint muy reciente (creado el 30 de diciembre de 2026), con cero descargas y cero likes, orientado a un caso de uso especifico (transcripcion en vietnamita con vocabulario de dominio en un asistente de aplicacion). La licencia BSD-3-Clause facilita su reutilizacion comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large (encoder-decoder transformer com secuencia a secuencia) |
| Parametros totales | 1.609.692.160 (aprox. 1,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de entrada tipica de Whisper: 30 s de audio a 16 kHz; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; en la guia de uso se emplea float16) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `vinai/PhoWhisper-large`, un Whisper large adaptado al vietnamita, con 1.609.692.160 parametros. Se entreno durante 13 epocas con una tasa de aprendizaje de 1e-5 sobre el audio de entrenamiento del Zalo AI Challenge 2026 (datos no liberados publicamente). El regimen de aumento de datos incluyo perturbaciones de velocidad, ruido, simulacion de canal de radio y SpecAugment.

La peculiaridad tecnica destacable es el entrenamiento con *prompts de vocabulario*: durante la generacion pueden pasarse nombres, nombres de aplicaciones y codigos mediante `prompt_ids` para condicionar la salida. Como el 30 % de los clips de entrenamiento se proceso sin prompt, el modelo conserva la capacidad de transcribir sin condicionamiento adicional. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla en vietnamita a partir de audio de 16 kHz mono (float32), con decodificacion por haz (`num_beams=4`, `do_sample=False` en el ejemplo).
- Transcripcion condicionada por vocabulario: admite `prompt_ids` con nombres propios, nombres de aplicaciones y codigos para mejorar la exactitud en entidades de dominio.
- Funciona tanto con prompt como sin el (entrenado con un 30 % de clips sin prompt).
- Compatible con la libreria `transformers` mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de voz en asistentes para aplicaciones moviles en vietnamita: el modelo acepta nombres de apps y codigos como `prompt_ids`, lo que permite sesgar la salida hacia el vocabulario del dominio y reducir errores en entidades concretas.
- Dictado y toma de notas en vietnamita: el pipeline estandar de Whisper sobre audio de 16 kHz permite transcribir grabaciones de reuniones o notas de voz con un script minimo de `transformers`.
- Atencion al cliente por voz: transcripcion de llamadas en vietnamita; el aumento con simulacion de canal de radio durante el entrenamiento resulta adecuado para audio telefonico degradado.
- Subtitulado y generacion de actas: transcripcion de contenido hablado en vietnamita para posterior post-procesado (resumen, indexacion) en un pipeline de ASR mas LLM.
- Busqueda por voz en catalogos o bases de conocimiento: el condicionamiento por vocabulario ayuda a que terminos tecnicos y nombres de producto se transcriban de forma consistente antes de lanzar la consulta.
- Prototipado de investigacion en ASR vietnamita: al ser un ajuste completo sobre `vinai/PhoWhisper-large` con licencia BSD-3-Clause, sirve como punto de partida reproducible para experimentos con prompting de vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,2 GB solo para pesos, mas memoria de activaciones y buffers de decodificacion por haz; en la practica se recomienda reservar 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti/4060 Ti, RTX 3070, RTX 4080, RTX 4090) para inferencia en float16; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float16; con cuantizacion a 8 bits o 4 bits (no verificada por el autor) cabria en tarjetas de 6 GB.
- Opciones de despliegue: `transformers` (confirmado por el autor); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Los tags del Hub incluyen `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LifeMate-PhoWhisper-large | 1.609.692.160 | no disponible (Whisper large, ventanas de 30 s) | vietnamita | BSD-3-Clause | Hugging Face (0 descargas, 0 likes) |
| vinai/PhoWhisper-large (modelo base) | no disponible en la ficha | no disponible | vietnamita | BSD-3-Clause | Hugging Face |
| Whisper large-v3 (OpenAI) | no disponible en la ficha | no disponible (Whisper large, ventanas de 30 s) | multilingue | MIT (segun la informacion publica de OpenAI; no verificado aqui) | Hugging Face / OpenAI |

## Limitaciones y advertencias

- Modelo recien publicado (30 de diciembre de 2026) con cero descargas y cero likes: no existe validacion externa ni evaluaciones independientes.
- Solo soporta vietnamita; no se documenta multilingue.
- Los datos de entrenamiento de la competicion no se han liberado, por lo que la evaluacion y reproduccion del ajuste fino no es posible con los datos originales.
- No se publican benchmarks ni tasas de error (WER) en la informacion disponible; el rendimiento real es desconocido.
- El uso de `prompt_ids` introduce dependencia del formato de prompt del pipeline original; fuera de ese pipeline el comportamiento puede degradarse.
- Licencia BSD-3-Clause: permite uso comercial con atribucion y sin respaldo del autor; no hay garantia.
- Riesgo de alucinacion propio de los modelos Whisper en audio ruidoso o silencios: no hay advertencias especificas del autor en la informacion disponible.
- El codigo de la solucion completa se distribuye por separado y no se ha revisado su calidad ni su mantenimiento.

## Enlaces

- [InterstellaB/LifeMate-PhoWhisper-large en Hugging Face](https://huggingface.co/InterstellaB/LifeMate-PhoWhisper-large)
- [Modelo base vinai/PhoWhisper-large](https://huggingface.co/vinai/PhoWhisper-large)
- [Codigo de la solucion ZAIC-2026-Lifemate (rama v8c-final)](https://github.com/Lam03tn/ZAIC-2026-Lifemate/tree/v8c-final)
