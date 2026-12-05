# jjerphan/moondream-parakeet-ggml

## Resumen

Moondream Parakeet Ultra y Redux en formato ggml son dos variantes del modelo de reconocimiento automatico del habla (ASR) de NVIDIA Parakeet TDT 0.6B v3, reentrenadas y ajustadas por Moondream y convertidas por el usuario jjerphan al formato ggml propietario de whisper.cpp. El modelo base es un sistema ASR de tipo token-and-duration transducer (TDT) con aproximadamente 0,6 mil millones de parametros, disenado para transcripcion multilingue de audio.

La relevancia de esta publicacion radica en que permite ejecutar un modelo ASR de calidad competitiva en hardware de consumo mediante cuantizaciones agresivas. La variante Redux emplea pesos ternarios (cada peso del encoder se almacena como -1, 0 o +1 multiplicado por una escala de 16 bits por cada 128 pesos) en formato Q2_0 de ggml, reduciendo el modelo a 253 MB, mientras que Ultra en q4_K ocupa 416 MB y en q3_K 335 MB.

Ambos modelos cubren cinco idiomas (frances, ingles, ruso, espanol y aleman) y se distribuyen bajo licencia CC BY 4.0. La model card reporta tasas de error por palabra (WER) sobre 50 frases de test de FLEURS por idioma, con resultados que en varios idiomas superan ligeramente al Parakeet TDT v3 original cuantizado en q4_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (token-and-duration transducer) derivada de NVIDIA Parakeet TDT 0.6B v3 |
| Parametros totales | aproximadamente 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4_K, q3_K (Ultra); Q2_0 ternario (Redux) |
| Idiomas soportados | frances (fr), ingles (en), ruso (ru), espanol (es), aleman (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ggml binario (`.bin`), compatible con whisper.cpp |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TDT (token-and-duration transducer), un diseno de ASR end-to-end que predice conjuntamente tokens y duraciones, en lugar de la arquitectura encoder-decoder clasica de Whisper. Parte de NVIDIA Parakeet TDT 0.6B v3, que Moondream reentreno posteriormente para producir las variantes Ultra y Redux. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el proceso de Moondream.

La innovacion tecnica mas destacable es la cuantizacion ternaria de Redux: todos los pesos del encoder se almacenan como -1, 0 o +1 multiplicados por una escala de 16 bits por cada 128 pesos, lo que el tipo Q2_0 de ggml representa de forma exacta. Para cargar Redux es necesario que el loader de Parakeet de whisper.cpp mantenga en f16 o f32 las capas no ternarias (redes de prediccion y conjunta, y dos proyecciones del encoder) cuando el tipo principal es Q2_0. Los ficheros Ultra cargan en un whisper.cpp sin parchear; el loader selecciona el formato Parakeet cuando el nombre del fichero contiene "parakeet".

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en cinco idiomas: frances, ingles, ruso, espanol y aleman.
- Prediccion conjunta de tokens y duraciones mediante arquitectura TDT, lo que permite alineamiento temporal implicito.
- Ejecucion en CPU y hardware de consumo gracias al formato ggml y a las cuantizaciones de 2 a 4 bits.
- Variante ternaria (Redux) con huella de memoria minima de 253 MB.
- Integracion con el ecosistema whisper.cpp mediante su loader de Parakeet.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: con 253-416 MB de peso, el modelo puede ejecutarse en un portatil sin GPU dedicada para convertir grabaciones en texto en cualquiera de los cinco idiomas soportados.
- Subtitulado automatico de video: la arquitectura TDT predice duraciones, lo que facilita la generacion de marcas temporales para subtitulos en contenido multilingue.
- Asistentes de voz embebidos: la variante Redux de 253 MB cabe en dispositivos con memoria limitada, como Raspberry Pi o moviles, para comandos de voz y dictado.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones en espanol, frances o aleman para su posterior analisis de sentimiento o cumplimiento normativo.
- Herramientas de accesibilidad: dictado en tiempo real para personas con movilidad reducida, ejecutandose integramente en el dispositivo sin enviar audio a la nube.
- Investigacion en ASR multilingue: punto de partida cuantizado para experimentos de evaluacion o fine-tuning sobre whisper.cpp con un coste computacional minimo.

## Benchmarks y rendimiento

Tasa de error por palabra (WER) en porcentaje sobre 50 frases de test de FLEURS por idioma (menor es mejor):

| Modelo / cuantizacion | fr | en | ru | es | de |
|---|---|---|---|---|---|
| Parakeet Ultra, q4_K | 4,4 | 6,2 | 5,5 | 3,5 | 5,0 |
| Parakeet Ultra, q3_K | 6,5 | 6,7 | 6,5 | 4,8 | 5,8 |
| Parakeet Redux, Q2_0 | 7,5 | 7,5 | 8,3 | 4,5 | 7,8 |
| Parakeet TDT v3, q4_K (referencia) | 4,7 | 6,4 | 5,8 | 5,2 | 5,4 |

Ultra en q4_K mejora al modelo base de referencia en los cinco idiomas, con la mayor ganancia en espanol (3,5 frente a 5,2). Redux, pese a su cuantizacion ternaria, mantiene un WER competitivo en espanol (4,5) y degrada mas en ruso (8,3). No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamano en disco: 253 MB (Redux Q2_0), 335 MB (Ultra q3_K), 416 MB (Ultra q4_K).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) acelera la inferencia, pero el modelo cabe holgadamente en cualquier VRAM moderna.
- Cabe en GPU consumer: si, en todas; tambien en dispositivos de placa unica y moviles por el reducido tamano.
- Opciones de despliegue: whisper.cpp (loader de Parakeet); para Redux se requiere un whisper.cpp parcheado que mantenga las capas no ternarias en f16/f32.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet Ultra (q4_K) | ~0,6 B | 5 | ggml | CC BY 4.0 | Mejor WER global de la familia |
| Parakeet Redux (Q2_0) | ~0,6 B | 5 | ggml ternario | CC BY 4.0 | Menor huella (253 MB), WER algo mayor |
| NVIDIA Parakeet TDT 0.6B v3 | ~0,6 B | multilingue | NeMo | no disponible | Modelo base original; referencia q4_K en la tabla |
| Whisper (variantes de tamano similar) | 39 M - 1,5 B | ~99 | ggml | MIT | Alternativa de whisper.cpp con mas idiomas pero arquitectura encoder-decoder |

## Limitaciones y advertencias

- Solo cubre cinco idiomas (fr, en, ru, es, de); no soporta el resto de idiomas de Whisper.
- Los WER reportados se calculan sobre solo 50 frases por idioma, una muestra pequena que limita la significancia estadistica.
- Redux en Q2_0 degrada notablemente en ruso (8,3 % WER) y requiere un whisper.cpp parcheado; los ficheros Ultra cargan sin parchear.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o solapamiento de hablantes, comun en modelos ASR.
- Sesgos linguisticos y demograficos heredados del dataset de entrenamiento de NVIDIA y del reentrenamiento de Moondream, no documentados en la informacion disponible.
- Licencia CC BY 4.0: permite uso comercial con atribucion a Moondream y NVIDIA; no se especifican restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjerphan/moondream-parakeet-ggml
- Modelo base Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base Parakeet Redux: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Organizacion Moondream: https://huggingface.co/moondream
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
