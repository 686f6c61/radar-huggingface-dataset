# ekremcet/moonshine-tiny-tr

## Resumen

Moonshine Tiny TR es un modelo de reconocimiento automático del habla (ASR) para turco, desarrollado por el usuario ekremcet a partir de la arquitectura Moonshine de Useful Sensors. Se trata de un encoder-decoder compacto de 20 millones de parámetros, destilado y optimizado específicamente para transcribir habla turca con puntuación y mayúsculas correctas, algo poco habitual en modelos ASR de este tamaño. Su principal atractivo es la eficiencia: el paquete INT8 ONNX ocupa apenas 21,45 MB y funciona en el navegador mediante Transformers.js con WebGPU o WASM, además de en Python con la librería transformers.

El modelo parte de los pesos preentrenados de moonshine-tiny (front-end acústico convolucional y seis capas de encoder y decoder) y sustituye el tokenizador original por un BPE turco de 8.192 tokens que reduce entre 1,9 y 2,15 veces el número de tokens por frase respecto al tokenizador inglés. La entrada es audio crudo a 16 kHz de longitud variable, sin el relleno fijo de 30 segundos que impone Whisper, lo que reduce el coste computacional en clips cortos.

Es relevante ahora porque demuestra que un ASR utilizable en producción para un idioma concreto puede caber en un navegador y ejecutarse a 40-90 veces el tiempo real en CPU, con un WER normalizado de entre el 16,68 % y el 19,63 % en cuatro conjuntos de test turcos sellados. Está publicado con licencia MIT, lo que facilita su integración comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MoonshineForConditionalGeneration) |
| Parámetros totales | 20.014.848 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | max_position_embeddings = 512 tokens de decoder; audio de longitud variable a 16 kHz |
| Tipos de cuantización | INT8/UINT8 ONNX (encoder y decoder), FP32 ONNX, FP32 safetensors |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP32), ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Moonshine: un encoder convolucional (conv1-conv3) seguido de seis capas transformer con d_model=288 y 8 cabezas de atención, y un decoder de seis capas con el mismo ancho. La entrada es forma de onda cruda a 16 kHz sin ventaneo fijo, lo que evita el coste del padding a 30 segundos de Whisper. El tokenizador es un BPE turco nuevo de 8.192 tokens con soporte completo para ç, ğ, ı, İ, ö, ş, ü, apóstrofos y puntuación.

El entrenamiento combina un corpus equilibrado de habla turca real y sintética (Common Voice 27 TR, YODAS2 TR, Khan Academy TR, FLEURS-TR train, Alania CC-BY, dígitos y nombres sintéticos) con etiquetas de puntuación destiladas de un profesor Whisper-Large con filtro de acuerdo, aplicadas sobre los splits de entrenamiento de ISSAI y MediaSpeech. Se aplicaron aumentaciones de velocidad (0,9x-1,1x) y simulación de micrófono/códec de banda estrecha a 8 kHz. Los pesos del front-end acústico y de las seis capas de encoder y decoder se inicializan desde moonshine-tiny; el tokenizador y la cabeza de salida se entrenan desde cero.

## Capacidades

- Transcripción de voz a texto en turco con puntuación y mayúsculas preservadas.
- Entrada de audio crudo a 16 kHz mono de longitud variable, sin recorte fijo a 30 segundos.
- Decodificación greedy y beam search (el autor reporta resultados con num_beams=4).
- Ejecución en navegador mediante Transformers.js con WebGPU o WASM.
- Ejecución en Python con transformers y en ONNX Runtime.
- No soporta tool calling, agentes, visión ni audio más allá de ASR.
- Capacidad multilingüe limitada al turco; no se reportan otros idiomas.
- No dispone de modo thinking ni razonamiento multi-paso.

## Casos de uso

- Subtitulado en directo de contenido turco en el navegador: el modelo puede integrarse en una web con Transformers.js y WebGPU para transcribir audio del usuario sin enviar datos a un servidor, gracias a sus 21,45 MB en INT8 y su RTF de 0,011-0,025 en CPU.
- Transcripción de reuniones y notas de voz en aplicaciones móviles o de escritorio: el tamaño reducido y la entrada de longitud variable permiten procesar clips cortos con latencia de 90-200 ms para un clip de 8,16 segundos.
- Accesibilidad para personas con discapacidad auditiva en vídeos turcos: la preservación de puntuación y mayúsculas facilita la legibilidad de los subtítulos generados.
- Procesamiento por lotes de archivos de audio turcos en servidores sin GPU: el modelo INT8 ONNX se ejecuta en CPU a 40-90 veces el tiempo real, lo que permite transcribir horas de audio en minutos con hardware convencional.
- Asistentes de voz locales para turco: al caber en el navegador y no requerir conexión, se puede usar en aplicaciones de dictado o comandos de voz con privacidad por diseño.
- Análisis de emisiones de televisión turca: el modelo reporta un WER normalizado del 19,63 % en MediaSpeech-TR (retransmisión de TV), lo que lo hace apto para indexación y búsqueda de contenido broadcast.
- Investigación en ASR de bajo recurso: sirve como punto de partida para fine-tuning en otras lenguas túrquicas o para estudiar destilación de puntuación con profesores grandes.

## Benchmarks y rendimiento

Resultados reportados por el autor en cuatro conjuntos de test turcos sellados (sin solapamiento con entrenamiento). WER/CER normalizados aplican minúsculas turcas (İ→i, I→ı) y eliminan puntuación; los raw preservan mayúsculas, apóstrofos y puntuación.

| Split de test | Clips | Beam-4 Norm WER | Beam-4 Norm CER | Greedy Norm WER | Greedy Norm CER | Beam-4 Raw WER |
|---|---:|---:|---:|---:|---:|---:|
| FLEURS-TR test | 743 | 17,66 % | 5,20 % | 20,39 % | 6,13 % | 25,83 % |
| Common Voice 27 TR test | 833 | 16,68 % | 4,76 % | 20,72 % | 6,34 % | 22,40 % |
| MediaSpeech-TR test (TV) | 251 | 19,63 % | 6,70 % | 22,86 % | 8,00 % | 20,48 % |
| ISSAI Turkish test | 796 | 18,65 % | 6,14 % | 22,13 % | 7,61 % | 18,85 % |

En velocidad, el autor reporta 90-200 ms de extremo a extremo en un clip turco de 8,16 segundos con INT8 ONNX en CPU (RTF 0,011-0,025, es decir, 40-90 veces el tiempo real). El ONNX FP32 coincide token a token con la decodificación greedy de PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (pesos de 77 MB en safetensors) y alrededor de 100 MB en INT8 ONNX; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU integrada o dedicada; el modelo está pensado para CPU y navegador. Funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad, y en WebGPU de navegadores modernos.
- Cabe en GPU consumer: sí, en todas, incluidas iGPU y móviles de gama media.
- Opciones de despliegue: transformers (Python), ONNX Runtime, Transformers.js (WebGPU/WASM), y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: 90-200 ms por clip de 8,16 segundos en CPU con INT8 (RTF 0,011-0,025); en GPU la latencia será menor, aunque el autor no reporta cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Moonshine Tiny TR (este) | 20,0 M | audio variable 16 kHz, decoder 512 | turco | MIT | safetensors, ONNX |
| Whisper Tiny | 39 M | audio fijo 30 s | multilingüe (99 idiomas) | MIT | safetensors, ONNX |
| Whisper Base | 74 M | audio fijo 30 s | multilingüe (99 idiomas) | MIT | safetensors, ONNX |
| Moonshine Tiny (original) | 27 M aprox. | audio variable 16 kHz | inglés | MIT | safetensors, ONNX |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la información proporcionada; el autor solo reporta métricas propias en los cuatro conjuntos turcos. Frente a Whisper Tiny y Base, la ventaja de Moonshine Tiny TR es el tamaño (20 M frente a 39 M y 74 M), la entrada de longitud variable sin padding a 30 segundos y el tokenizador turco específico; la desventaja es que solo cubre turco, mientras que Whisper es multilingüe.

## Limitaciones y advertencias

- Solo soporta turco; no se ha entrenado ni evaluado en otros idiomas.
- El WER raw (con mayúsculas y puntuación exactas) sube hasta el 25,83 % en FLEURS-TR, por lo que la salida no es perfecta en cuanto a formato.
- Riesgo de alucinación en audio con ruido, acentos no representados o dominio muy distinto al de entrenamiento; no se reportan métricas fuera de los cuatro conjuntos turcos.
- El modelo se entrenó con etiquetas de puntuación destiladas de Whisper-Large, lo que puede heredar sesgos del profesor en la puntuación.
- Sesgos demográficos y dialectales no documentados por el autor; el corpus incluye Common Voice y datos sintéticos, con posible infrarrepresentación de variedades regionales.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene revisar las licencias de los datos de entrenamiento originales (Common Voice, FLEURS, MediaSpeech, ISSAI) si se redistribuye el modelo.
- No apto para tareas distintas de ASR: no hay tool calling, agentes, visión ni razonamiento.
- El decoder tiene max_position_embeddings=512, lo que limita la longitud de transcripción por segmento; para audios largos hay que segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ekremcet/moonshine-tiny-tr
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Demo en navegador: https://ekrcet.com/asr/
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio de Moonshine (Useful Sensors): no disponible en la información proporcionada
- Paper de Moonshine: no disponible en la información proporcionada
