# GustavoDLRA/speecht5_finetuned_voxpopuli_es

## Resumen

`speecht5_finetuned_voxpopuli_es` es un modelo de síntesis de voz (text-to-speech) obtenido mediante fine-tuning del checkpoint `microsoft/speecht5_tts` sobre el subconjunto en castellano del dataset VoxPopuli. Lo publica el usuario GustavoDLRA en Hugging Face bajo licencia MIT y está pensado para generar audio a partir de texto en espanol con la arquitectura SpeechT5 original de Microsoft.

El modelo conserva la arquitectura encoder-decoder de SpeechT5, con un total de 144.433.890 parametros, y se distribuye en formato safetensors dentro de un repositorio de 2,3 GB. El entrenamiento se realizo con el `Trainer` de Transformers, con una tasa de aprendizaje de 1e-05, batch efectivo de 32 y 4.000 pasos, alcanzando una perdida de validacion de 0,4600.

Su relevancia es acotada pero practica: ofrece un punto de partida abierto y ligero para TTS en espanol, reutilizable con la pipeline `text-to-speech` de Transformers y desplegable en infraestructura modesta. No obstante, la model card es practicamente automatica y no documenta evaluaciones subjetivas (MOS), cobertura de hablantes ni limitaciones, por lo que debe tratarse como un checkpoint experimental mas que como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con prenet de hablante y postnet) |
| Parametros totales | 144.433.890 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | espanol (fine-tuning sobre VoxPopuli es); resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Dataset de entrenamiento | qmeeus/voxpopuli (subconjunto es) |
| Libreria | transformers (probado con 5.24.0) |
| Tamano del repositorio | 2,3 GB |

## Arquitectura y entrenamiento

SpeechT5 es una arquitectura encoder-decoder unificada para tareas de habla y texto. En su variante TTS, el encoder procesa la secuencia de texto y el decoder autoregresivo genera un mel-espectrograma, que se convierte en audio mediante un vocoder (HiFi-GAN) externo. El modelo incorpora un embedding de hablante (x-vector) que condiciona la voz generada, por lo que en inferencia es necesario aportar un embedding de hablante ademas del texto. El checkpoint base `microsoft/speecht5_tts` fue preentrenado por Microsoft sobre corpus de habla en ingles; este fine-tuning lo adapta al espanol.

El entrenamiento se realizo sobre el split en castellano de VoxPopuli con los siguientes hiperparametros: learning rate 1e-05, batch de entrenamiento 4 con acumulacion de gradientes de 8 (batch efectivo 32), batch de evaluacion 2, optimizador AdamW fused (betas 0,9/0,999, epsilon 1e-08), scheduler lineal con 500 pasos de warmup, 4.000 pasos totales y precision mixta AMP nativa, con semilla 42. La perdida de validacion evoluciono de 0,4790 (paso 1.000) a 0,4600 (paso 4.000), con una perdida de entrenamiento en torno a 3,95-4,17. No se documenta el numero exacto de horas de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en TTS).

## Capacidades

- Sintesis de voz a partir de texto en espanol (pipeline `text-to-speech` de Transformers).
- Generacion de mel-espectrogramas condicionados por un embedding de hablante, lo que permite fijar una voz concreta o experimentar con distintas voces.
- Integracion directa con el ecosistema `transformers` y con `SpeechT5Processor` / `SpeechT5ForTextToSpeech` / `SpeechT5HifiGan`.
- Compatible con `endpoints_compatible` segun los tags del repositorio, lo que facilita su despliegue en Inference Endpoints.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de audio.
- No se documentan capacidades multilingues mas alla del espanol ni modos especiales (thinking, vision, audio de entrada).

## Casos de uso

- Narracion de articulos y blogs: dado un texto en castellano, generar audio con una voz fija mediante un embedding de hablante precalculado; adecuado por su tamano contenido y su licencia permisiva.
- Accesibilidad web: convertir contenido dinamico de una pagina en audio para lectores de pantalla, desplegando el modelo en un servicio interno con la pipeline de Transformers.
- Prototipado de asistentes de voz: generar respuestas habladas en espanol en un pipeline de dialogo, sustituyendo el TTS por este checkpoint para iterar rapido sin coste de licencia.
- Generacion de audiolibros o podcasts de bajo presupuesto: sintetizar capitulos completos por fragmentos y concatenar los audios, con control de la voz mediante el embedding de hablante.
- Pruebas de calidad (QA) de sistemas TTS: usar el modelo como referencia base para comparar con otros motores en espanol, dado que su perdida de validacion esta documentada (0,4600).
- Investigacion academica en TTS: punto de partida reproducible (semilla 42, hiperparametros publicados) para experimentos de fine-tuning o adaptacion a dominios especificos.
- Generacion de avisos y locuciones cortas: mensajes de sistemas de megafonia, notificaciones o IVR con textos acotados, donde la latencia y el coste de inferencia son moderados.

## Benchmarks y rendimiento

La model card declara un `model-index` sin resultados (`results: []`). El unico dato cuantitativo publicado es la perdida de validacion del entrenamiento:

| Metrica | Valor |
|---|---|
| Validation loss (paso 4.000) | 0,4600 |
| Training loss (paso 4.000) | 3,9574 |
| Epochs aproximadas | 21,86 |

No se han publicado resultados de benchmarks (MOS, WER, MCD, RTF) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp32 ocupa aproximadamente 0,58 GB (144,4 M de parametros); con el vocoder HiFi-GAN y el procesador, el consumo total ronda 1-2 GB, por lo que cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). Para lotes grandes o servicio concurrente, se recomienda A10G, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier tarjeta moderna; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline `text-to-speech` de Transformers, `text-generation-inference` no aplica (no es un LLM), Inference Endpoints (tag `endpoints_compatible`), y servidores propios con FastAPI + PyTorch. No se documentan variantes GGUF/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un modelo de este tamano se espera inferencia en tiempo real o superior en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Contexto / tarea | Disponibilidad |
|---|---|---|---|---|---|
| GustavoDLRA/speecht5_finetuned_voxpopuli_es | 144,4 M | es | MIT | TTS | Hugging Face |
| microsoft/speecht5_tts | ~144 M | en (principalmente) | MIT | TTS | Hugging Face |
| Coqui TTS (modelos VITS) | variable (decenas de M) | multi | MPL-2.0 / otras | TTS | GitHub / Hugging Face |
| Piper (voces es) | variable (ligeros) | multi | MIT / otras | TTS | GitHub |

La comparacion se limita a la categoria TTS; no se dispone de resultados de benchmarks comunes que permitan una comparacion cuantitativa fiable con estas alternativas.

## Limitaciones y advertencias

- La model card es practicamente automatica y no documenta usos previstos, limitaciones ni evaluacion subjetiva; la calidad percibida de la voz no esta validada.
- Riesgo de artefactos y pronunciacion incorrecta en palabras no vistas, nombres propios, siglas y numeros, habitual en TTS con fine-tuning limitado.
- El fine-tuning se realizo sobre VoxPopuli (es), un corpus de discursos parlamentarios; la voz resultante puede heredar sesgos de estilo formal y de las voces originales, y no se documenta la diversidad de hablantes cubierta.
- Requiere aportar un embedding de hablante en inferencia; sin uno adecuado, la salida puede ser inestable.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni soporta tool calling.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la procedencia del dataset VoxPopuli para usos sensibles.
- Alucinacion en sentido estricto no aplica, pero si puede generar audio plausible para texto mal normalizado; se recomienda normalizacion de texto previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GustavoDLRA/speecht5_finetuned_voxpopuli_es
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Dataset: https://huggingface.co/datasets/qmeeus/voxpopuli
- Documentacion de SpeechT5 en Transformers: https://huggingface.co/docs/transformers/model_doc/speecht5
- Paper de SpeechT5: https://arxiv.org/abs/2110.07205
