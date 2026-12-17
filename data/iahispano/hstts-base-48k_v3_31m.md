# IAHispano/HSTTS-Base-48k_v3_31M

## Resumen

HSTTS Base 48k V3 (31M) es un modelo de síntesis de voz (text-to-speech) desarrollado por IAHispano, diseñado para generar audio a 48 kHz en nueve idiomas: árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita. Forma parte de un ecosistema de dos piezas junto al decodificador HSVC V3 (21M), que aporta las voces integradas o admite ajustes finos compatibles.

El modelo se entrenó durante 60.000 pasos sobre 286.950 clips procedentes del corpus de preentrenamiento de HSVC V3, utilizando transcripciones existentes cuando estaban disponibles y transcripciones de Whisper para un subconjunto del mismo audio. El checkpoint incluye una calibración de duración específica para español empleada en la verificación de la release.

Su relevancia radica en ofrecer una alternativa ligera (31M de parámetros, checkpoint FP16 de 61,4 MB) y de licencia MIT para TTS multilingüe de alta frecuencia de muestreo, integrable en herramientas como HSVC y Applio sin depender de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS neuronal; se usa junto al decodificador HSVC V3) |
| Parametros totales | 31M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint distribuido en FP16) |
| Idiomas soportados | Árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita |
| Licencia | MIT |
| Formato de pesos | Checkpoint FP16 (61,4 MB) con archivo SHA-256 de verificación |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, representación acústica o vocoder). Se trata de un componente TTS que sintetiza audio a 48 kHz y que requiere el decodificador HSVC V3 (21M) para producir las voces finales, ya sea con las voces integradas del decodificador o con un ajuste fino compatible de HSVC V3.

El entrenamiento se realizó durante 60.000 pasos sobre 286.950 clips del corpus de preentrenamiento de HSVC V3. Las transcripciones provienen de fuentes existentes cuando estaban disponibles y de Whisper para un subconjunto del audio. El checkpoint incorpora una calibración de duración para español usada en la verificación de la release. No se especifican en la información disponible detalles sobre datos de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Síntesis de voz (text-to-speech) a 48 kHz de frecuencia de muestreo.
- Soporte multilingüe en nueve idiomas: árabe, inglés, español, hindi, portugués, ruso, tamil, turco y vietnamita.
- Selección de voz mediante las voces integradas del decodificador HSVC V3 o mediante ajustes finos compatibles.
- Calibración de duración específica para español incluida en el checkpoint.
- Integración con la herramienta de línea de comandos HSVC (`hsvc tts --lang ... --text ... --output ...` y `hsvc tts --list-speakers`).
- Integración con Applio mediante la opción TTS → Native HSVC, con descarga automática del checkpoint en la primera generación.
- No se documentan en la información disponible capacidades de clonación de voz, control de emoción, tool calling ni razonamiento multi-paso.

## Casos de uso

- Narración de contenidos en español: el modelo genera voz a 48 kHz con calibración de duración específica para español, adecuado para audiolibros, artículos locutados o vídeos divulgativos donde la naturalidad y la fidelidad de la duración importan.
- Atención al cliente con respuestas habladas: puede integrarse en un pipeline que convierta texto generado por un LLM en audio multilingüe, cubriendo usuarios en español, inglés, portugués o árabe con un único modelo.
- Accesibilidad y lectura de pantalla: síntesis de texto a voz para aplicaciones de lectura asistida en entornos de escritorio o web, aprovechando el tamaño reducido del checkpoint (61,4 MB en FP16) para despliegues locales.
- Localización de vídeo y pódcast: generación de pistas de voz en varios idiomas a partir de guiones traducidos, usando las voces integradas del decodificador HSVC V3.
- Prototipado de asistentes de voz en Applio: elección de idioma y voz desde la interfaz TTS → Native HSVC para validar experiencias conversacionales sin infraestructura adicional.
- Generación de avisos y mensajes automáticos en sistemas embebidos o de bajo consumo: el tamaño reducido del modelo permite ejecutarlo en hardware modesto junto al decodificador de 21M.
- Investigación en TTS multilingüe: base reproducible (licencia MIT, corpus y transcripciones públicos) para experimentos de ajuste fino o comparación de voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint FP16 ocupa 61,4 MB, por lo que el modelo base es muy ligero y el consumo vendrá dominado por el decodificador HSVC V3 (21M) y el búfer de audio.
- GPU recomendadas: no disponible. Por el tamaño de ambos componentes (31M + 21M), es razonable esperar ejecución en GPU de consumo, aunque la información disponible no lo confirma.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño reducido de los pesos lo hace plausible.
- Opciones de despliegue: HSVC (línea de comandos `hsvc tts`) y Applio (TTS → Native HSVC). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia estructural, el modelo requiere el decodificador HSVC V3 (21M) del mismo autor, pero no se ofrecen métricas ni comparaciones con otros sistemas TTS.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HSTTS Base 48k V3 | 31M | No disponible | No disponible | MIT | Hugging Face (IAHispano) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos en la información disponible, aunque al entrenarse sobre un corpus multilingüe con transcripciones parciales de Whisper pueden existir sesgos de idioma y de calidad de transcripción.
- Riesgo de errores de pronunciación o prosodia en idiomas con menos datos en el corpus; no se aportan métricas por idioma.
- La calidad final depende del decodificador HSVC V3 y de la voz seleccionada; el modelo base no genera audio por sí solo.
- No se especifican limitaciones de longitud de texto ni de contexto; conviene probar con fragmentos representativos antes de producción.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright y la atribución correspondiente.
- El modelo se publicó con 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es muy limitada.
- La información sobre arquitectura, cuantizaciones y rendimiento es escasa; para producción conviene verificar el comportamiento con el decodificador y el corpus asociados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IAHispano/HSTTS-Base-48k_v3_31M
- Decodificador HSVC V3: https://huggingface.co/IAHispano/HSVC-Base-48k_v3_21M
- Dataset de transcripciones: https://huggingface.co/datasets/IAHispano/hsvc-48k-flac-756h-transcripts
- Repositorio HSVC: https://github.com/IAHispano/HSVC
- Repositorio Applio: https://github.com/IAHispano/Applio
