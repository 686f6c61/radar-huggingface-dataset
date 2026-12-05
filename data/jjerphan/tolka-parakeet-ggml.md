# jjerphan/tolka-parakeet-ggml

## Resumen

Tolka Parakeet GGML es una conversión al formato ggml de whisper.cpp de los modelos Parakeet Ultra y Parakeet Redux de Moondream, pensada para su uso en la aplicación intérprete Tolka. Ambos modelos derivan del ASR Parakeet TDT 0.6B v3 de NVIDIA, que Moondream ha entrenado adicionalmente. El repositorio, publicado por jjerphan, distribuye tres ficheros de pesos cuantizados (q4_K, q3_K y Q2_0 ternario) con licencia CC BY 4.0.

El modelo resuelve reconocimiento automático de voz multilingüe en cinco idiomas (francés, inglés, ruso, español y alemán) con un tamaño muy reducido, lo que permite ejecución local en dispositivos modestos. Es relevante porque demuestra la viabilidad de cuantizaciones agresivas, incluida una ternaria exacta (Q2_0), sobre un modelo ASR de 0,6 mil millones de parámetros sin degradar excesivamente la tasa de error por palabra.

La ficha se centra en los artefactos publicados: pesos ggml derivados de Parakeet TDT 0.6B v3 entrenado por Moondream, con métricas de WER sobre FLEURS para cada cuantización e idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (FastConformer + decodificador TDT), base NVIDIA Parakeet TDT 0.6B v3 |
| Parámetros totales | 0,6 mil millones (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | q4_K, q3_K, Q2_0 (ternaria) |
| Idiomas soportados | fr, en, ru, es, de |
| Licencia | CC BY 4.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp |

## Arquitectura y entrenamiento

El modelo base es Parakeet TDT 0.6B v3 de NVIDIA, un sistema ASR con arquitectura FastConformer y decodificador Token-and-Duration Transducer (TDT). Moondream ha realizado un entrenamiento adicional sobre este modelo, dando lugar a las variantes Parakeet Ultra y Parakeet Redux. No se dispone en la información proporcionada de detalles sobre el volumen de datos, la composición del dataset ni si se empleó RLHF o DPO en ese ajuste adicional.

La innovación técnica destacable está en la conversión y cuantización: Parakeet Redux almacena cada peso del encoder como −1, 0 o +1 multiplicado por una escala de 16 bits por cada 128 pesos, y el tipo Q2_0 de ggml representa exactamente ese esquema. Para cargar Redux es necesario que el cargador de Parakeet de whisper.cpp mantenga en f16 o f32 las capas no ternarias (redes de predicción y conjunta, y dos proyecciones del encoder) cuando el tipo principal es Q2_0; Tolka parchea el cargador en tiempo de compilación. Los ficheros de Ultra cargan en un whisper.cpp sin parchear. El cargador selecciona el formato Parakeet cuando el nombre del fichero contiene "parakeet".

## Capacidades

- Reconocimiento automático de voz (transcripción) en francés, inglés, ruso, español y alemán.
- Decodificación TDT con predicción conjunta de tokens y duraciones, propia de la familia Parakeet.
- Ejecución local mediante whisper.cpp en formato ggml, sin dependencia de servicios en la nube.
- Funcionamiento con cuantizaciones de 2 a 4 bits, incluida una ternaria exacta.
- Integración en la aplicación intérprete Tolka.
- No se documentan en la información disponible capacidades de traducción, diarización, tool calling ni agentes.

## Casos de uso

- Transcripción local en dispositivos de gama baja: los ficheros de 253 a 416 MB permiten ejecutar ASR en CPU o GPU modesta, útil para notas de voz y dictado sin conexión.
- Aplicación de interpretación en tiempo real: Tolka emplea estos pesos para transcribir conversaciones multilingües en fr, en, ru, es y de, aprovechando el tamaño reducido para baja latencia.
- Subtitulado de vídeo o audio en cinco idiomas: el modelo transcribe pistas de audio y el WER de 3,5 a 6,2 % en q4_K es adecuado para subtítulos con revisión ligera.
- Asistentes de voz embebidos: integración en aplicaciones de escritorio o móviles que requieren ASR privado, sin enviar audio a terceros.
- Archivado y búsqueda de grabaciones: transcripción por lotes de reuniones o entrevistas en varios idiomas con un único modelo.
- Prototipado e investigación en ASR cuantizado: el fichero Q2_0 ternario sirve para estudiar el impacto de la cuantización extrema en la precisión de transcripción.
- Accesibilidad: dictado y transcripción para usuarios con dificultades motoras en entornos sin conectividad.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, en porcentaje) sobre 50 frases de test de FLEURS por idioma; menor es mejor:

| Modelo / cuantización | fr | en | ru | es | de |
|---|---|---|---|---|---|
| Parakeet Ultra, q4_K | 4,4 | 6,2 | 5,5 | 3,5 | 5,0 |
| Parakeet Ultra, q3_K | 6,5 | 6,7 | 6,5 | 4,8 | 5,8 |
| Parakeet Redux, Q2_0 | 7,5 | 7,5 | 8,3 | 4,5 | 7,8 |
| Parakeet TDT v3, q4_K (referencia) | 4,7 | 6,4 | 5,8 | 5,2 | 5,4 |

Parakeet Ultra en q4_K mejora al Parakeet TDT v3 de referencia en los cinco idiomas. La cuantización q3_K degrada el WER entre 1,3 y 2,1 puntos, y la ternaria Q2_0 entre 1,0 y 3,1 puntos según el idioma. No se han publicado otros benchmarks (p. ej., RTF o throughput) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 416 MB (Ultra q4_K), 335 MB (Ultra q3_K) y 253 MB (Redux Q2_0), lo que implica huellas de memoria en el mismo orden más el overhead del runtime.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o más de VRAM puede alojar cualquiera de las tres variantes; también ejecuta en CPU.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, tarjetas de gama media o integradas son suficientes.
- Despliegue: whisper.cpp (requerido), con integración en Tolka. Para Redux Q2_0 es necesario el cargador parcheado de Tolka; Ultra funciona en whisper.cpp sin parchear.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER (es, referencia) | Licencia | Formato |
|---|---|---|---|---|---|
| Tolka Parakeet Ultra q4_K | 0,6 B | fr, en, ru, es, de | 3,5 | CC BY 4.0 | ggml |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6 B | multilingüe europeo | 5,2 (q4_K) | CC BY 4.0 | NeMo / safetensors |
| Tolka Parakeet Redux Q2_0 | 0,6 B | fr, en, ru, es, de | 4,5 | CC BY 4.0 | ggml ternario |

La comparación directa con otros ASR (Whisper, etc.) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El WER se ha medido sobre solo 50 frases por idioma en FLEURS; la muestra es pequeña y puede no representar dominios ruidosos o acentos no cubiertos.
- Solo se soportan cinco idiomas; no hay transcripción para otras lenguas.
- La cuantización Q2_0 ternaria exige un cargador parcheado (Tolka); en whisper.cpp estándar Redux no cargará correctamente.
- No se documentan sesgos específicos, pero todo ASR puede presentar sesgos por acento, género o dialecto derivados de sus datos de entrenamiento.
- Riesgo de alucinación en audio con ruido, silencios largos o solapamiento de hablantes, habitual en modelos ASR.
- La licencia CC BY 4.0 permite uso comercial con atribución a Moondream y NVIDIA; debe conservarse el crédito.
- No se dispone de información sobre límites de duración de audio, contexto máximo ni requisitos de preprocesado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjerphan/tolka-parakeet-ggml
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Moondream Parakeet Redux: https://huggingface.co/moondream/parakeet-redux
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Organización Moondream en Hugging Face: https://huggingface.co/moondream
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
