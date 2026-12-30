# KitN/yeats

## Resumen

Yeats es un modelo de reconocimiento automático del habla (ASR) desarrollado por Lumbni y publicado bajo el identificador `KitN/yeats` en Hugging Face. Se trata de un ajuste fino (*finetune*) de `CohereLabs/cohere-transcribe-2.0-nano`, orientado a transcripción de inglés, hindi y *hinglish* (mezcla de hindi e inglés en una misma frase), con la particularidad de escribir el hindi en alfabeto latino (romanizado), tal como se teclearía en un mensaje.

El problema que resuelve es el *code-switching* en contextos de habla india: mantiene las palabras inglesas en inglés y transcribe el hindi en script latino, permitiendo cambiar de idioma a mitad de frase sin forzar una traducción. Es relevante porque cubre un nicho poco atendido por los modelos ASR generalistas, que suelen transcribir el hindi en devanagari o degradar la calidad al mezclar idiomas.

El modelo se distribuye en formatos `safetensors` (para `transformers`) y `gguf` (para aplicaciones de dictado local y *webassembly*), con una licencia Apache 2.0 para el código y las contribuciones propias del autor. El repositorio ocupa 2,9 GB. No se dispone de información pública sobre arquitectura interna, número de parámetros ni longitud de contexto, más allá de que deriva del modelo base `cohere-transcribe-2.0-nano`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de `CohereLabs/cohere-transcribe-2.0-nano`; etiqueta `cohere_asr_v2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (distribución principal de dictado); no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (en), hindi (hi); con soporte de *hinglish* y hindi romanizado |
| Licencia | Apache 2.0 (código, documentación y contribuciones de fine-tuning; ver avisos sobre terceros) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna en la documentación disponible. El modelo se etiqueta con `cohere_asr_v2` y deriva por ajuste fino de `CohereLabs/cohere-transcribe-2.0-nano`, por lo que hereda la arquitectura del modelo base de Cohere, cuyos detalles técnicos no se incluyen en la ficha proporcionada.

Los datos de entrenamiento declarados son tres conjuntos: `speechlab/SPRING_INX_R1`, `ai4bharat/IndicVoices` e `ishands/commonvoice-indian_accent`. Los ejemplos de audio incluidos en el repositorio provienen de IndicVoices y LibriSpeech bajo licencia CC BY 4.0. No se especifica el número de tokens, horas de audio, composición exacta del dataset ni si se emplearon técnicas de alineación, RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés, hindi y *hinglish*.
- *Code-switching*: cambio de idioma a mitad de frase manteniendo cada segmento en su idioma original.
- Salida de hindi en alfabeto latino (romanizado), con las palabras inglesas en inglés.
- Reconocimiento de voz en acentos indios (según los datasets de entrenamiento).
- Uso en aplicaciones de dictado local (Spokenly en macOS, Handy, Hex).
- Ejecución en navegador mediante *webassembly* con GGUF Q8_0 (528 MB cargados en la pestaña).
- Servidor local compatible con API OpenAI (`http://127.0.0.1:8178/v1`, modelo `yeats`) mediante el script `spokenly.py`.
- No consta soporte de *tool calling*, agentes, visión ni audio generativo.

## Casos de uso

- Dictado local multilingüe: el modelo permite dictar notas en inglés, hindi o *hinglish* directamente en aplicaciones como Spokenly, Handy o Hex, ejecutando el GGUF Q8_0 en local sin enviar audio a la nube.
- Transcripción de notas de voz de mensajería: conversaciones cotidianas donde el hablante mezcla inglés y hindi (por ejemplo, negociaciones de descuento o planes) se transcriben en script latino listo para pegar en un chat.
- Atención al cliente en el subcontinente indio: agentes que atienden en *hinglish* pueden disponer de transcripciones en tiempo real con la ortografía mixta que usan los clientes.
- Subtitulado y actas de reuniones bilingües: reuniones donde se alterna inglés e hindi se pueden transcribir sin perder palabras por cambio de idioma.
- Búsqueda y indexación de audio: al romanizar el hindi, los transcriptores se pueden indexar con motores de búsqueda latinos sin conversión de script.
- Aplicaciones web sin servidor: la integración *webassembly* con GGUF Q8_0 permite transcripción con privacidad por diseño (el audio permanece en el dispositivo).
- Evaluación de calidad ASR en *code-switching*: investigadores pueden comparar salidas en *hinglish* usando los ejemplos incluidos (`discount.wav`, `party.wav`, `price.wav`, `rain.wav`).

## Benchmarks y rendimiento

La model card declara las métricas WER y CER, pero no se proporcionan resultados numéricos en la información disponible.

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- El GGUF Q8_0 utilizado en la demo en navegador carga 528 MB en la pestaña, lo que da una referencia práctica del orden de magnitud del modelo cuantizado.
- El repositorio completo ocupa 2,9 GB (incluye safetensors, GGUF y ejemplos).
- GPU recomendadas: no disponibles. Por el tamaño del GGUF Q8_0 (528 MB), la inferencia cuantizada es compatible con GPU de consumo y con ejecución en CPU, aunque no hay cifras oficiales de latencia ni de VRAM.
- Opciones de despliegue: `transformers` (safetensors), GGUF mediante aplicaciones compatibles con `cohere_v2` (Handy, Hex), servidor local OpenAI-compatible vía `spokenly.py`, y *webassembly* en navegador.
- Latencia y throughput: no disponibles. En la demo se observa que una transcripción de ejemplo contiene un error de reconocimiento (*«soch ke rakhi hai»* transcrito como *«sochke rahe the»*), pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yeats (`KitN/yeats`) | no disponible | no disponible | en, hi, hinglish | Apache 2.0 (con avisos sobre terceros) | Hugging Face, GGUF, web |
| Cohere transcribe 2.0 nano (`CohereLabs/cohere-transcribe-2.0-nano`) | no disponible | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Alternativas ASR multilingües (Whisper, etc.) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y los datos de arquitectura y contexto no están publicados.
- Riesgo de alucinación y errores de transcripción: en el propio ejemplo de la model card, *«soch ke rakhi hai»* se transcribe como *«sochke rahe the»*, lo que indica errores léxicos en habla coloquial.
- Cobertura limitada a inglés, hindi, *hinglish* y hindi romanizado; no consta soporte de otras lenguas indias ni de otros idiomas.
- La salida en script latino puede ser inadecuada si se espera devanagari u ortografía normalizada.
- Licencia: Apache 2.0 cubre el código, la documentación y las contribuciones de fine-tuning del autor, pero la model card remite a `NOTICES.md` por términos de terceros de SPRING-INX y de la generación de etiquetas antes de uso comercial o redistribución; conviene revisarlo antes de producción.
- En la demo de navegador se indica cargar 528 MB en la pestaña y que el audio no sale del dispositivo; no hay datos oficiales de latencia para producción.
- La versión distribuida de referencia es `v0.1.6-preview`, lo que indica un estado de vista previa.
- El modelo no está pensado para tareas generativas, *tool calling* ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/KitN/yeats
- Demo en el navegador: https://huggingface.co/spaces/KitN/yeats
- GGUF de dictado: https://huggingface.co/KitN/yeats/resolve/v0.1.6-preview/hex/Yeats-Q8_0.gguf?download=true
- Licencia Apache 2.0: https://huggingface.co/KitN/yeats/blob/main/LICENSE-APACHE-2.0.txt
- Avisos sobre terceros: https://huggingface.co/KitN/yeats/blob/main/NOTICES.md
- Créditos de los audios de ejemplo: https://huggingface.co/KitN/yeats/blob/main/examples/README.md
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset SPRING-INX: https://huggingface.co/datasets/speechlab/SPRING_INX_R1
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset CommonVoice Indian accent: https://huggingface.co/datasets/ishands/commonvoice-indian_accent
- Handy: https://handy.computer
- Hex: https://github.com/anomalyco/hex
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
