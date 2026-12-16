# danew87/speecht5-librispeech-audio-course

## Resumen

`danew87/speecht5-librispeech-audio-course` es un ajuste fino experimental del modelo Microsoft SpeechT5 TTS, publicado por el usuario danew87 como material didactico de la Unidad 6 de un curso de audio. El modelo adapta unicamente la capa postnet del decodificador de voz sobre 73 clips cortos de validacion de LibriSpeech (subconjunto dummy), manteniendo congelado el resto de SpeechT5. Se trata, por tanto, de un ejercicio de fine-tuning de un solo pase con AdamW, learning rate 1e-5 y vector de hablante a cero, no de un modelo TTS listo para produccion.

El modelo hereda la arquitectura SpeechT5 de microsoft/speecht5_tts (un transformer encoder-decoder con prenet y postnet para sintesis de habla) y contiene aproximadamente 144,4 millones de parametros. Solo soporta ingles y no cuenta con evaluacion independiente de calidad. Su relevancia es puramente pedagogica: ilustra como adaptar la postnet de un TTS preentrenado con un dataset minimo y sin evaluacion formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (transformer encoder-decoder con prenet y postnet para TTS) |
| Parametros totales | 144.433.890 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de texto generativo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | text-to-speech |
| Libreria | transformers |
| Tamano del repo | 0,6 GB |
| Modelo base | microsoft/speecht5_tts |
| Dataset de ajuste | hf-internal-testing/librispeech_asr_dummy |
| Frecuencia de muestreo | 16 kHz |

## Arquitectura y entrenamiento

SpeechT5 es un modelo unificado de habla y texto basado en un transformer encoder-decoder con modulos especificos de prenet y postnet para tareas de sintesis y reconocimiento. En esta variante solo se ha ajustado la postnet del decodificador de voz; el resto de los pesos permanece congelado respecto al modelo base microsoft/speecht5_tts.

El ajuste consistio en un unico pase sobre 73 clips cortos de validacion de LibriSpeech del subconjunto dummy, remuestreados a 16 kHz. Cada actualizacion utilizo un solo ejemplo, optimizador AdamW con learning rate de 0,00001 y vector de hablante a cero. No se realizo ninguna evaluacion independiente de calidad. El modelo requiere un vocoder compatible (por ejemplo, HiFi-GAN de SpeechT5) para generar la forma de onda final.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de texto.
- Generacion de caracteristicas acusticas (mel spectrogramas) que deben convertirse a audio mediante un vocoder externo compatible.
- Voz condicionada por vector de hablante, aunque en este ajuste se uso siempre un vector de hablante a cero.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingue: solo ingles.
- No dispone de modo de razonamiento ni capacidades de vision o audio de entrada.
- Capacidad experimental limitada a la postnet; el resto del modelo es el base sin modificar.

## Casos de uso

- Evaluacion educativa de fine-tuning TTS: el modelo sirve para demostrar en un curso como adaptar la postnet de SpeechT5 con un dataset minimo y observar el efecto en la sintesis, sin pretensiones de calidad final.
- Practica de pipelines de transformers: permite a estudiantes cargar un modelo text-to-speech, generar mel spectrogramas y conectarlos a un vocoder compatible para obtener audio.
- Comparacion didactica antes/despues: al derivar de microsoft/speecht5_tts, se puede contrastar el comportamiento del modelo base frente a la version ajustada en los 73 clips de LibriSpeech dummy.
- Experimentos de reproducibilidad: el ajuste documentado (AdamW, lr 1e-5, un ejemplo por paso, 16 kHz) permite replicar el procedimiento en entornos docentes.
- Pruebas de integracion de la pipeline text-to-speech de transformers: util para verificar que el flujo de carga, tokenizacion y generacion de audio funciona en un entorno de desarrollo.
- Demostraciones de limitaciones de evaluacion: sirve como ejemplo de por que no se debe desplegar un modelo sin evaluacion independiente de calidad, al no haberse medido MOS ni inteligibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se realizo ninguna evaluacion independiente de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB de pesos, mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16/bf16: aproximadamente 0,3 GB de pesos, mas overhead.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien es viable en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: transformers (libreria nativa), con vocoder compatible para generar la forma de onda; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| danew87/speecht5-librispeech-audio-course | 144,4 M | No aplica (TTS) | Ingles | No disponible | Hugging Face |
| microsoft/speecht5_tts | ~144 M (modelo base) | No aplica (TTS) | Ingles (principalmente) | No disponible en la informacion | Hugging Face |
| Otros TTS de transformers | No disponible | No aplica | No disponible | No disponible | No disponible |

El modelo es un derivado directo de microsoft/speecht5_tts con la misma arquitectura y numero de parametros; la diferencia es el ajuste de la postnet sobre 73 clips. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Modelo experimental y educativo: la model card indica explicitamente "Use only for educational evaluation".
- Sin evaluacion independiente de calidad: no se midio MOS, inteligibilidad ni naturalidad; no es apto para produccion.
- Ajuste muy limitado: solo 73 clips cortos de validacion de LibriSpeech dummy, un ejemplo por actualizacion y un unico pase, lo que puede provocar sobreajuste o degradacion respecto al modelo base.
- Vector de hablante a cero: no se ha condicionado por identidad de hablante, por lo que la voz generada no esta controlada.
- Requiere vocoder externo compatible para generar audio; el modelo por si solo produce caracteristicas acusticas.
- Solo ingles; no soporta otros idiomas.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue.
- Riesgo de artefactos y alucinaciones acusticas propio de un TTS ajustado con datos minimos.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danew87/speecht5-librispeech-audio-course
- Modelo base: https://huggingface.co/microsoft/speecht5_tts
- Dataset de ajuste: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
