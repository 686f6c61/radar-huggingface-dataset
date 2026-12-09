# bhanuprakashg/voice-amount-guard-whisper-lora

## Resumen

voice-amount-guard-whisper-lora es un adaptador LoRA entrenado sobre el modelo de reconocimiento automatico del habla openai/whisper-small, orientado especificamente a la transcripcion de cantidades monetarias dictadas por voz en contextos bancarios. Lo desarrolla bhanuprakashg como proyecto personal de investigacion y portafolio, y su proposito es convertir expresiones habladas como "one fifty" en una transcripcion en palabras que un parser posterior transforma en un valor numerico. El adaptador tiene rango r=32 y se distribuye como pesos PEFT en formato safetensors con licencia Apache 2.0.

El modelo base whisper-small es un transformer encoder-decoder de aproximadamente 244 millones de parametros con una ventana de audio de 30 segundos por inferencia. El adaptador no modifica la arquitectura, solo anade matrices de bajo rango en las capas del modelo, de modo que el repositorio ocupa unos 0,1 GB. La relevancia actual del proyecto es acotada: demuestra una receta de ajuste fino con datos sinteticos y una estrategia de "confirmar cuando hay duda" basada en la probabilidad minima de los tokens numericos, pero no esta pensado como control de pagos ni como componente de produccion.

El autor declara explicitamente que se trata de resultados experimentales, con datos sinteticos o de dominio publico, sin afiliacion a ninguna entidad y sin garantia de ningun tipo. La model card reporta mejoras notables frente a whisper-small sin ajustar en exactitud de cantidades (0,997 frente a 0,85 en el conjunto de test), a costa de un empeoramiento del WER en habla real (0,240 frente a 0,202).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r=32) sobre openai/whisper-small (transformer encoder-decoder para ASR) |
| Parametros totales | No disponible (el adaptador LoRA es una fraccion del modelo base de ~244 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo base procesa ventanas de audio de 30 segundos |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (la model card no especifica idiomas; el entrenamiento usa voces sinteticas Kokoro-82M y frases de Banking77, en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre openai/whisper-small, un transformer encoder-decoder con atencion estandar entrenado originalmente por OpenAI para transcripcion y traduccion de voz. El ajuste se realiza mediante LoRA con rango 32, lo que congela los pesos del modelo base y entrena unicamente las matrices de bajo rango insertadas en las capas. El repositorio se publica con la libreria peft y ocupa 0,1 GB.

Los datos de entrenamiento de la version 2 combinan voz sintetica generada con Kokoro-82M (voces de tipo stock) simulando peticiones bancarias, mas 600 frases de Banking77 que no contienen cantidades. El objetivo de salida es la transcripcion con los numeros escritos en palabras ("one fifty"), que un parser del proyecto convierte despues en un valor numerico. La version 1, entrenada solo con voz sintetica, con learning rate mas alto y 3 epocas, obtuvo 0,81 en el conjunto held-out y un WER de 0,334 en habla real, ademas de inventar palabras numericas; la version 2 corrige en gran medida esos fallos anadiendo frases sin cantidades, aunque persiste cierto olvido catastrofico en habla real. La innovacion destacable es el mecanismo "confirm-when-unsure": un umbral sobre la probabilidad mas baja de los tokens numericos que solicita confirmacion al interlocutor cuando la confianza es insuficiente.

## Capacidades

- Reconocimiento automatico del habla especializado en cantidades monetarias dictadas en ingles.
- Transcripcion con numeros en palabras ("one fifty", "one point five k") para su posterior parseo a valor numerico.
- Deteccion de incertidumbre mediante umbral sobre la probabilidad minima de los tokens numericos, con peticion de confirmacion al usuario.
- Manejo de cinco intenciones plantilladas del dominio bancario.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento y la evaluacion se limitan a ingles.
- No se documentan capacidades de vision, audio mas alla del ASR ni modo de razonamiento explicito.

## Casos de uso

- Prototipo de captura de importes por voz en banca telefonica: el adaptador transcribe la cantidad dictada y el parser la convierte en numero, con peticion de confirmacion cuando la confianza es baja (11,7 % de las peticiones de test y 35,3 % de las held-out).
- Investigacion sobre ajuste fino de ASR con datos sinteticos: sirve como referencia reproducible de una receta LoRA r=32 sobre whisper-small con evaluacion de exactitud de cantidades y WER.
- Estudio de calibracion de confianza en ASR: el umbral sobre la probabilidad de los tokens numericos es un ejemplo concreto de estimacion de incertidumbre para dominios sensibles a errores.
- Generacion de datos de evaluacion para pipelines de voz: el conjunto sintetico de peticiones bancarias puede reutilizarse para probar sistemas de parseo de cantidades.
- Docencia y portafolio: demuestra el ciclo completo de ajuste fino, evaluacion con conjuntos test y held-out, y analisis de olvido catastrofico.
- Pruebas de concepto de asistentes de voz para consulta de saldos o transferencias, siempre con validacion humana y sin uso como control de pagos.

## Benchmarks y rendimiento

Resultados reportados en la model card (300 clips por conjunto, una semilla, fichero `results/asr_whisper_small_lora_v2_scored.json`):

| Conjunto | Exactitud de cantidad (adaptador) | Exactitud de cantidad (whisper-small sin ajustar) |
|---|---|---|
| test (voces y patrones familiares) | 0,997 | 0,85 |
| held-out (voces y beneficiarios no vistos, dos patrones de cantidad no vistos) | 0,973 | 0,88 |

| Metrica adicional | Adaptador v2 | whisper-small sin ajustar |
|---|---|---|
| WER en habla real (numeros eliminados) | 0,240 | 0,202 |

Datos complementarios de la model card: la version 1 obtuvo 0,81 en held-out (0,33 en el patron no visto "one point five k") y WER 0,334 en habla real; la version 2 obtiene 0,973 y 0,930 en held-out segun dos semillas. El mecanismo de confirmacion pide confirmar en el 11,7 % de las peticiones de test sin importes erroneos silenciosos, y en el 35,3 % de las held-out con un 1,7 % de importes erroneos silenciosos (intervalo [0,5 %, 3,0 %]; 2,7 % si nunca se pidiera confirmacion).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base whisper-small ronda los 1 GB en fp16; el adaptador LoRA anade una fraccion minima, por lo que la inferencia completa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de gama media.
- Opciones de despliegue: transformers con peft para cargar el adaptador, y servidores de inferencia compatibles con transformers; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI (estos ultimos orientados a modelos de texto, no a este adaptador ASR).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud de cantidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-amount-guard-whisper-lora (este) | Adaptador LoRA sobre ~244 M | Ventana de audio de 30 s | 0,997 test / 0,973 held-out | Apache 2.0 | Hugging Face (40 descargas, 1 like) |
| openai/whisper-small sin ajustar | ~244 M | Ventana de audio de 30 s | 0,85 test / 0,88 held-out | Apache 2.0 | Hugging Face (ampliamente usado) |
| openai/whisper-base | ~74 M | Ventana de audio de 30 s | No disponible | Apache 2.0 | Hugging Face |
| openai/whisper-medium | ~769 M | Ventana de audio de 30 s | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de whisper-base ni whisper-medium en la informacion proporcionada; la comparativa con ellos se limita a tamano, licencia y disponibilidad.

## Limitaciones y advertencias

- Las voces sinteticas de entrenamiento son mas limpias que las de interlocutores reales; el WER en habla real (0,240) es peor que el del modelo sin ajustar (0,202), lo que indica olvido catastrofico parcial.
- Los clips reales de dominio publico (PolyAI/minds14, google/fleurs, CC-BY-4.0) no tienen etiquetas de cantidad, por lo que solo se evaluo WER en ellos y nunca se entrenó con ellos.
- Solo se cubren cinco intenciones plantilladas del dominio bancario; fuera de ese dominio el comportamiento no esta caracterizado.
- La exactitud held-out varia entre semillas (0,973 y 0,930), lo que refleja variabilidad en el ajuste.
- La senal de confianza es descrita por el propio autor como "cruda"; el umbral no garantiza ausencia de importes erroneos silenciosos (1,7 % en held-out).
- Riesgo de alucinacion de palabras numericas, documentado en la version 1 y mitigado solo parcialmente en la version 2.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos por acento, genero o edad.
- Limitaciones de idioma: el entrenamiento y la evaluacion se realizan en ingles; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el proyecto como experimental, "as is" y sin garantia, y advierte explicitamente que no es un control de pagos ni asesoramiento legal o financiero.
- No apto para produccion sin validacion humana adicional y sin un parser robusto que verifique las cantidades transcritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bhanuprakashg/voice-amount-guard-whisper-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Libreria PEFT: https://huggingface.co/docs/peft
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Dataset PolyAI/minds14: https://huggingface.co/datasets/PolyAI/minds14
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Modelo Kokoro-82M (generacion de voz sintetica): https://huggingface.co/hexgrad/Kokoro-82M
