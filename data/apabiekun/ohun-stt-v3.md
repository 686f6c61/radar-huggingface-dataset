# apabiekun/ohun-stt-v3

## Resumen

Ohùn v3 es un modelo de reconocimiento automático de voz (ASR) desarrollado por apabiekun dentro del proyecto Ohùn, orientado a cuatro lenguas de Nigeria: yoruba, pidgin nigeriano, hausa e igbo. Se construye sobre la arquitectura Whisper de OpenAI y parte de los pesos del modelo anterior, Ohùn v2, que solo cubría yoruba y pidgin nigeriano. La versión 3 incorpora hausa e igbo manteniendo e incluso mejorando ligeramente el rendimiento en las dos lenguas originales.

El modelo resuelve un problema concreto de cobertura lingüística: Whisper no dispone de token para igbo y su rendimiento en estas lenguas nigerianas es muy deficiente (tasas de error de palabras superiores al 100 % en algunos casos). Ohùn v3 reduce el error a cifras utilizables en producción para yoruba, pidgin y igbo, y a un nivel competitivo aunque algo por detrás del estado del arte en hausa.

Con 808,9 millones de parámetros, un contexto de audio de 30 segundos por ventana y licencia CC BY-SA 4.0, el modelo está pensado para despliegue tanto en servidor como en navegador mediante pesos ONNX de 8 bits. Su relevancia actual radica en que ofrece una alternativa abierta y comercializable para lenguas africanas habitualmente desatendidas por los modelos multilingües generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder estilo Whisper |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (procesamiento por trozos con `chunk_length_s=30`) |
| Tipos de cuantizacion | ONNX de 8 bits disponible en `onnx/`; safetensors en precision original (bf16/fp32 segun pesos) |
| Idiomas soportados | yoruba (yo), pidgin nigeriano (pcm), hausa (ha), igbo (ig, mediante el token `sn` de shona) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX (8 bits) |
| Modelo base | apabiekun/ohun-stt-v2 |
| Tamano del repositorio | 4,1 GB |
| Frecuencia de muestreo | 16 kHz mono |
| Metricas evaluadas | WER (word error rate) |

## Arquitectura y entrenamiento

Ohùn v3 emplea la arquitectura Whisper, un transformer encoder-decoder diseñado para transcripción de audio con ventanas de 30 segundos. El modelo parte de los pesos de Ohùn v2 y se afina durante 6.000 pasos con lotes de 16 clips, una tasa de aprendizaje de 5e-6, optimizador Adafactor y precisión bf16, todo ello en una única GPU NVIDIA L4 durante 8,7 horas. La mezcla de datos de entrenamiento es un 30 % yoruba, 20 % pidgin, 25 % hausa y 25 % igbo.

Los datos de hausa e igbo provienen de WaZoBiaSpeech. Para hausa se conservaron 329 horas tras fragmentar grabaciones largas en piezas de hasta 25 segundos mediante el alineador forzado MMS de torchaudio, descartando fragmentos dudosos y aquellos con palabras marcadas como poco claras. Para igbo se usaron 291 horas de clips de 30 segundos o menos. En el texto de entrenamiento de hausa e igbo se eliminaron las marcas de tono pero se conservaron las letras con gancho y punto (ɓ ɗ ƙ ƴ, ị ọ ụ ṅ). En yoruba se excluyeron los clips sin marcas de tono completas, igual que en v2. Además, se eliminó toda frase de entrenamiento que apareciera también en algún conjunto de test, para evitar contaminación.

Una innovación destacable es la reutilización del token de shona (`sn`) para igbo, ya que Whisper carece de token propio para esta lengua. El modelo aprende igbo sobre ese token, de modo que pasar `language="sn"` produce texto en igbo y no en shona. Esta correspondencia queda registrada en `generation_config.json` como `"ohun_tokens": {"ibo": "sn"}`. El pidgin nigeriano utiliza el token de inglés (`en`).

## Capacidades

- Transcripción de voz a texto en yoruba, pidgin nigeriano, hausa e igbo.
- Procesamiento de audio de hasta 30 segundos por ventana, con encadenamiento de trozos para grabaciones más largas mediante `chunk_length_s=30`.
- Escritura de letras con gancho y punto en hausa e igbo (ɓ ɗ ƙ ƴ, ị ọ ụ ṅ).
- Conservación de marcas de tono en yoruba cuando la referencia las incluye, aunque con errores frecuentes.
- Conversión de números a palabras tal como aparecen en los transcripts de entrenamiento (por ejemplo, "goma sha biyar" en lugar de "15").
- Ejecución en navegador mediante pesos ONNX de 8 bits para transformers.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y entrevistas en yoruba o pidgin nigeriano: el modelo gestiona audio de 16 kHz mono y encadena ventanas de 30 segundos, lo que permite procesar grabaciones largas de forma fiable con una tasa de error del 16,3 % en pidgin (conjunto nigerian-pidgin-1.0).
- Subtitulado automático de contenido audiovisual para medios nigerianos: con un WER del 35,7 % en yoruba FLEURS y del 39,5 % en igbo FLEURS, es adecuado para generar subtítulos borrador que después se revisan manualmente, reduciendo el coste frente a la transcripción desde cero.
- Atención al cliente por voz en pidgin nigeriano: el WER del 12,0 % en el conjunto WaZoBiaSpeech de-duplicado lo hace viable para transcribir consultas de usuarios y alimentar un sistema de enrutamiento o búsqueda, aunque requiere post-procesado de números.
- Digitalización de archivos sonoros en hausa: con 329 horas de entrenamiento y un WER del 29,7 % en FLEURS ha_ng, puede transcribir grabaciones etnográficas o radiofónicas, aplicando después la conversión de números a dígitos (`ohun.numbers.hausa_digits`) para reducir el error al 27,6 %.
- Aplicaciones web de dictado sin servidor: los pesos ONNX de 8 bits permiten ejecutar el modelo en el navegador mediante transformers.js, útil para herramientas de accesibilidad o formularios por voz en igbo y yoruba sin enviar audio a un servidor.
- Investigación lingüística y creación de corpus: el modelo facilita la transcripción asistida de grabaciones de campo en las cuatro lenguas, sirviendo como paso previo a la anotación manual de tonos y marcas diacríticas.
- Integración en pipelines de análisis de llamadas: con aproximadamente la mitad del tiempo real en una CPU de 4 núcleos y mucho más rápido en GPU, puede procesar lotes de grabaciones telefónicas para extraer texto y alimentar análisis posteriores, siempre que el audio no sea excesivamente ruidoso.

## Benchmarks y rendimiento

Datos de WER (menor es mejor) publicados en la model card. Entre paréntesis, la cifra que ignora tonos (yoruba) o todas las marcas (hausa, igbo).

| Conjunto de test | Ohùn v3 | Ohùn v2 | MMS-1B (Meta) | NCAIR Hausa-ASR / Igbo-ASR | Whisper-turbo |
|---|---|---|---|---|---|
| Yoruba, FLEURS yo_ng test (831 clips) | 35,7 % (29,4 %) | 36,3 % (30,1 %) | 45,4 % (33,5 %) | - | 102,8 % |
| Pidgin, nigerian-pidgin-1.0 test (892 clips) | 16,3 % | 17,5 % | 47,3 % | - | 48,4 % |
| Pidgin, WaZoBiaSpeech dev_test de-duplicado (70 clips) | 12,0 % | 16,4 % | 39,8 % | - | - |
| Yoruba, WaZoBiaSpeech dev_test limpio (52 clips) | 43,8 % (36,4 %) | 43,8 % (37,2 %) | 58,6 % (51,4 %) | - | - |
| Hausa, FLEURS ha_ng test (621 clips) | 29,7 % (28,6 %) | - | 24,6 % (22,4 %) | 40,1 % (38,7 %) | 127,5 % |
| Igbo, FLEURS ig_ng test (969 clips) | 39,5 % (37,0 %) | - | 42,5 % (39,0 %) | 52,0 % (49,5 %) | - |

Notas: MMS tiene licencia solo para uso no comercial; los modelos de NCAIR son para investigación y con límite de usuarios. El guion indica que no se evaluó en ese conjunto. En WaZoBiaSpeech igbo (habla espontánea) el modelo obtiene un 78,8 % (51,1 % sin marcas), atribuido en gran parte a inconsistencias de anotación de tonos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-3,2 GB en fp16/bf16 para los 808,9 millones de parámetros, más overhead de activaciones y audio; en ONNX de 8 bits baja a alrededor de 0,8-1 GB.
- GPU recomendadas: NVIDIA L4 (usada en entrenamiento), A100, H100 para alto throughput; RTX 4090 y RTX 3090 sobradas para inferencia individual.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.), y en CPU.
- En CPU de 4 núcleos transcribe a aproximadamente la mitad del tiempo real; en GPU es mucho más rápido.
- Opciones de despliegue: transformers con pipeline de `automatic-speech-recognition`, transformers.js con los pesos ONNX de 8 bits para navegador; también es compatible con servidores de inferencia basados en transformers (TGI, vLLM con soporte de audio segun version) y con llama.cpp no aplica por ser modelo de audio.
- Latencia y throughput: no se han publicado cifras detalladas de throughput más allá de la referencia de media velocidad en tiempo real en CPU de 4 núcleos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas nigerianos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ohùn v3 | 808,9 M | 30 s por ventana | yoruba, pidgin, hausa, igbo | CC BY-SA 4.0 | Hugging Face, ONNX, demo en navegador |
| Ohùn v2 | no disponible | 30 s por ventana | yoruba, pidgin | CC BY-SA 4.0 (segun modelo base) | Hugging Face |
| Whisper-turbo (OpenAI) | no disponible | 30 s por ventana | sin soporte específico; WER >100 % en yoruba y hausa | MIT (modelo original) | Hugging Face, ampliamente desplegado |
| MMS-1B (Meta) | 1.000 M | no disponible | yoruba, hausa, igbo (no pidgin) | solo uso no comercial | Hugging Face |
| NCAIR Hausa-ASR / Igbo-ASR | no disponible | no disponible | hausa, igbo | solo investigación, con límite de usuarios | no disponible |

Ohùn v3 supera a Whisper-turbo de forma muy amplia en yoruba, hausa y pidgin, y es el único de la comparativa con licencia que permite uso comercial entre los que cubren las cuatro lenguas (MMS y NCAIR tienen restricciones). Frente a MMS-1B, gana en yoruba, pidgin e igbo, pero pierde en hausa (29,7 % frente a 24,6 %).

## Limitaciones y advertencias

- Las marcas de tono del yoruba siguen siendo frecuentemente incorrectas: alrededor de 6 puntos del WER de FLEURS corresponden solo a tonos.
- Los nombres propios salen distorsionados en todas las lenguas.
- Hausa e igbo se entrenaron sin marcas de tono, por lo que el modelo no las genera; solo escribe las letras con gancho y punto.
- El pidgin no tiene ortografía fija y los transcripts de entrenamiento mezclan grafías inglesas y de pidgin, de modo que el modelo produce ambas ("people" y "pipo", "their" y "dia").
- Los números se escriben con palabras y a veces de forma incorrecta, especialmente los años; en hausa FLEURS esto cuesta unos 2 puntos de WER, que se recuperan parcialmente con la conversión a dígitos.
- No se ha probado en llamadas telefónicas ruidosas, voces infantiles ni code-switching intenso con inglés.
- El rendimiento en habla espontánea de igbo (WaZoBiaSpeech) es notablemente peor (78,8 %), en parte por anotación inconsistente de tonos, no verificada clip a clip.
- La licencia CC BY-SA 4.0 exige compartir las obras derivadas bajo la misma licencia y atribuir al autor, lo que puede condicionar su uso en productos propietarios.
- El uso del token `sn` para igbo es una solución de compromiso: cualquier herramienta que espere el token `ig` de Whisper fallará o producirá resultados incorrectos.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de silencio o ruido, no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apabiekun/ohun-stt-v3
- Modelo base Ohùn v2: https://huggingface.co/apabiekun/ohun-stt-v2
- Demo en navegador: https://huggingface.co/spaces/apabiekun/ohun
- Paper de referencia de Whisper (arXiv 2010.11123): https://arxiv.org/abs/2010.11123
- Dataset Africanvoice/yoruba_african_voices: https://huggingface.co/datasets/Africanvoice/yoruba_african_voices
- Dataset Africanvoice/naija_african_voices: https://huggingface.co/datasets/Africanvoice/naija_african_voices
- Dataset Africanvoice/hausa_african_voices: https://huggingface.co/datasets/Africanvoice/hausa_african_voices
- Dataset Africanvoice/igbo_african_voice: https://huggingface.co/datasets/Africanvoice/igbo_african_voice
- Dataset asr-nigerian-pidgin/nigerian-pidgin-1.0: https://huggingface.co/datasets/asr-nigerian-pidgin/nigerian-pidgin-1.0
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
