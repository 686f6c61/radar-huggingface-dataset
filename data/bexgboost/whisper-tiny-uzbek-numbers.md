# bexgboost/whisper-tiny-uzbek-numbers

## Resumen

whisper-tiny-uzbek-numbers es un ajuste fino de openai/whisper-tiny (37,8 millones de parametros) desarrollado por el usuario bexgboost para una tarea muy concreta: convertir audio de un numero cardinal hablado en uzbeko (del 0 al 9.999.999) directamente a sus digitos, sin pasar por palabras. Es decir, resuelve el paso de normalizacion inversa de texto (inverse text normalisation) en una sola pasada, algo que los modelos de reconocimiento de voz generalistas no hacen bien porque transcriben los numeros como palabras y a menudo las escriben mal.

El modelo parte de los pesos originales de Whisper tiny y se ajusta con todas las capas entrenables sobre un corpus sintetico de 13.573 clips generados con TTS Navoiy (32 voces clonadas) y 763 clips reales de voluntarios. La motivacion es practica: campos de entrada por voz que aceptan un unico numero, como formularios de cantidad, importes o identificadores, donde se necesita el digito exacto y no una transcripcion ortografica.

Su relevancia radica en el tamano: con 37,8 millones de parametros y 151 MB en fp32, cabe en CPU y ofrece una latencia mediana de 148 ms por clip con 4 hilos en un Apple M1 Max. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), todas las capas ajustadas |
| Parametros totales | 37.760.640 (37,8 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (Whisper tiny usa ventanas de audio de 30 s; el modelo esta pensado para clips de un solo numero) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor publica pesos en fp32 (151 MB) y safetensors |
| Idiomas soportados | Uzbeko (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder con aproximadamente 37,8 millones de parametros, entrenado originalmente por OpenAI para transcripcion y traduccion de voz. En este ajuste no se congela ninguna capa; se parte de los pesos originales de openai/whisper-tiny y se entrenan todas las capas para que la salida sea unicamente digitos (por ejemplo, `1005`), sin palabras, espacios ni comas.

El entrenamiento se realizo durante 10 epocas (4.960 pasos) con batch de 32, learning rate de 3,75e-5 con decaimiento lineal y 100 pasos de calentamiento, optimizador AdamW y precision bf16. Los datos combinan 13.573 clips sinteticos de 32 voces clonadas generadas con Navoiy TTS (5.573 clips de numeros de 1 a 7 digitos y 8.000 clips adicionales de 4 a 7 digitos) y 763 clips reales de 26 hablantes voluntarios (incluidos dos ninos que leyeron numeros de 1 a 4 digitos). Cada clip real se repite 3 veces por epoca, de modo que la voz real representa el 14% de cada epoca. La validacion usa 140 clips reales, 43 de ellos de un hablante adulto ausente del entrenamiento. No se menciona RLHF ni DPO; el ajuste es supervisado sobre etiquetas de digitos.

## Capacidades

- Reconocimiento de voz restringido a numeros cardinales en uzbeko del 0 al 9.999.999, con salida directa en digitos.
- Normalizacion inversa de texto integrada: no genera palabras intermedias, solo el numero final.
- Decodificacion con beam search de 5 haces, que es la configuracion usada para obtener las metricas publicadas.
- Entrada de audio crudo a 16 kHz mono (sin necesidad de FFmpeg si se pasa el array con `raw` y `sampling_rate`).
- No soporta tool calling, function calling, agentes, vision ni audio mas alla de la tarea de transcripcion de numeros.
- Capacidad multilingue limitada al uzbeko; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Formularios de voz para importes o cantidades: el modelo convierte una locucion como "bir ming besh" en `1005`, lo que permite rellenar campos numericos en aplicaciones moviles sin teclado y sin postprocesado de texto.
- Introduccion de identificadores numericos por voz: numeros de telefono parciales, codigos postales o referencias de pedido dictados por el usuario, con salida directa en digitos lista para validacion.
- Atencion al cliente telefonica: captura del numero de cuenta o del importe reclamado en un IVR, donde la exactitud del digito importa mas que la transcripcion literal de la frase.
- Dispositivos empotrados o de bajo consumo: al caber en CPU y ocupar 151 MB en fp32, puede desplegarse en Raspberry Pi o portatiles sin GPU para tareas de dictado numerico.
- Accesibilidad: entrada de datos numericos para personas con movilidad reducida que prefieren dictar en lugar de teclear, con latencia inferior a 200 ms por clip.
- Preprocesado en pipelines de voz: primer paso de un sistema mayor que necesita extraer el numero dictado antes de pasarlo a un motor de reglas o a una base de datos.
- Control por voz de parametros numericos en electrodomesticos o paneles industriales (temperatura, temporizador, cantidad), donde el vocabulario cerrado de numeros reduce la ambiguedad.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card, con metrica de exact match (la salida debe coincidir exactamente con los digitos de la etiqueta, sin espacios):

| Sistema | Parametros | Holdout real (188 clips, 4 hablantes) | Voces sinteticas nuevas (1.406 clips, 8 voces) |
|---|---|---|---|
| Whisper tiny sin ajustar + reglas | 37,8 M | 0% (0/188) | 1% (14/1.406) |
| navai-uz/whisper-small-uzbek + reglas | 242 M | 51% (95/188) | 76% (1.062/1.406) |
| whisper-tiny-uzbek-numbers (este modelo) | 37,8 M | 84% (158/188), IC 95% 78%-89% | 99,6% (1.401/1.406) |

Datos adicionales aportados por el autor: en el holdout real, el modelo acerto 25 de 27 numeros de un digito y 19 de 25 numeros de siete digitos. En la prueba pareada sobre los mismos 188 clips reales, este modelo solo acerto 71 clips frente a 8 de whisper-small-uzbek con reglas (test exacto de McNemar, p < 0,001). Las cifras sobre voces sinteticas nuevas son mas favorables porque proceden del mismo sistema TTS que los datos de entrenamiento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (151 MB de pesos mas activaciones y buffers de audio); en fp16 o int8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; el modelo no necesita A100 ni H100. Una RTX 4090 o una T4 lo ejecutan con holgura, pero no es su objetivo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en iGPU.
- Despliegue en CPU: el autor reporta 148 ms de mediana por clip con 4 hilos y 204 ms con 1 hilo en un Apple M1 Max.
- Opciones de despliegue: pipeline de transformers (documentado), y por compatibilidad con safetensors y la arquitectura Whisper, tambien vLLM, TGI o llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Throughput estimado: no disponible mas alla de la latencia por clip citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tarea | Exact match holdout real | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny-uzbek-numbers | 37,8 M | Numeros uz 0-9.999.999 a digitos | 84% (158/188) | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | 37,8 M | Transcripcion general multilingue | 0% con parser de reglas | MIT | Hugging Face |
| navai-uz/whisper-small-uzbek | 242 M | Transcripcion uzbeko (753 h de entrenamiento) | 51% con parser de reglas | No disponible en la informacion | Hugging Face |

La comparativa se limita a estos tres sistemas porque son los que el autor evalua en la model card. No se dispone de datos de otros modelos especializados en numeros en uzbeko.

## Limitaciones y advertencias

- Solo reconoce numeros cardinales en uzbeko; no transcribe frases, nombres ni otro vocabulario.
- El rendimiento cae en voces reales (84%) frente a voces sinteticas (99,6%); el holdout real es pequeno (188 clips de 4 hablantes), por lo que la incertidumbre es alta (IC 95%: 78%-89%).
- Los datos reales de entrenamiento, validacion y test son privados y no se publican; las puntuaciones con voz real no son reproducibles por terceros.
- Riesgo de alucinacion en audios ambiguos o con ruido: al estar forzado a emitir digitos, puede devolver un numero incorrecto en lugar de abstenerse.
- No se documentan sesgos especificos, pero el corpus real incluye principalmente familiares y conocidos del autor, lo que puede limitar la diversidad de acentos y edades.
- No se han publicado datos de cuantizacion ni de despliegue en otros formatos; el uso en produccion requerira validar el pipeline de audio a 16 kHz mono.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bexgboost/whisper-tiny-uzbek-numbers
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset de entrenamiento: https://huggingface.co/datasets/bexgboost/uzbek-spoken-numbers
- TTS Navoiy: https://huggingface.co/aisha-org/navoiy-tts
- Modelo comparado navai-uz/whisper-small-uzbek: https://huggingface.co/navai-uz/whisper-small-uzbek
