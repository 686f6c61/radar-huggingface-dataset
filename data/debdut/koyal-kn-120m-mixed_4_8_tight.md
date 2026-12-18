# debdut/koyal-kn-120m-mixed_4_8_tight

## Resumen

koyal-kn-120m-mixed_4_8_tight es una version convertida y cuantizada del modelo de reconocimiento automatico del habla (ASR) `adalat-ai/koyal-kn-120m-1.0`, especializado en kannada (escritura kannada). Lo publica el usuario `debdut` en Hugging Face y esta orientado a transcripcion offline de audio de 16 kHz mono con decodificacion TDT greedy.

El modelo emplea una arquitectura hibrida Conformer con cabeceras TDT-CTC de 17 capas y dimension de modelo 512, con 80 filtros mel y un factor de estride x4. El repositorio ocupa aproximadamente 0,1 GB (105,1 MB en disco) y los metadatos del Hub indican 37.686.718 parametros totales, muy por debajo de los 120 M que sugiere el nombre, lo que es coherente con un proceso de cuantizacion agresiva.

Su relevancia radica en que ofrece una alternativa compacta y rapida (RTFx de 132,9x, carga en 0,09 s y pico de memoria de 570,6 MB) para transcripcion de kannada en entornos con recursos limitados, con preservacion de ortografia rica (puntuacion y numerales) y un WER/CER reportado de 17,21 % / 3,51 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido TDT-CTC (17 capas, d_model=512, 80 mels, estride x4, duraciones 0-4) |
| Parametros totales | 37.686.718 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de texto) |
| Tipos de cuantizacion | no disponible (el autor indica "quantized" sin detallar el esquema) |
| Idiomas soportados | Kannada (escritura kannada) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer hibrida con cabeceras TDT (Token-and-Duration Transducer) y CTC, compuesta por 17 capas con dimension de modelo 512. Procesa audio de 16 kHz mono con 80 bandas mel, aplica un estride x4 y modela duraciones en el rango 0-4, lo que permite decodificacion TDT greedy sin necesidad de un modelo de lenguaje externo. Esta combinacion Conformer + TDT es habitual en ASR moderno porque captura dependencias locales (convoluciones) y globales (autoatencion) en la misma pila.

No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El modelo es una conversion y cuantizacion del original `adalat-ai/koyal-kn-120m-1.0`, por lo que las innovaciones tecnicas atribuibles al proceso de conversion se limitan a la reduccion de huella (105,1 MB en disco) y a la preservacion de las capacidades de decodificacion TDT y ortografia rica del modelo base.

## Capacidades

- Reconocimiento automatico del habla en kannada (escritura kannada) sobre audio offline de 16 kHz mono.
- Decodificacion TDT greedy con modelado de duraciones 0-4.
- Preservacion de ortografia rica: puntuacion y numerales en la transcripcion.
- Procesamiento por lotes mediante el binario KoyalBench incluido en el flujo de evaluacion del autor.
- No se documentan capacidades de traduccion, diarizacion, puntuacion automatica adicional, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones y notas de voz en kannada: el modelo procesa audio de 16 kHz mono de forma offline y con un pico de memoria de 570,6 MB, lo que permite ejecutarlo en portatiles o servidores modestos para convertir grabaciones en texto con puntuacion y numerales.
- Subtitulado de contenido audiovisual en kannada: con un RTFx de 132,9x, un audio de una hora puede transcribirse en decenas de segundos en CPU, facilitando la generacion de subtitulos en pipelines de postproduccion.
- Atencion al cliente en kannada: integrado en un sistema de telefonia o mensajeria de voz, el modelo transcribe llamadas para su posterior analisis o enrutamiento, gracias a su baja latencia de carga (0,09 s) y su huella reducida.
- Archivado y busqueda de audio historico: digitalizacion de grabaciones en kannada para construir indices de texto buscables, aprovechando la preservacion de puntuacion y numerales para mejorar la legibilidad de las transcripciones.
- Evaluacion comparativa de ASR en lenguas indias: el binario KoyalBench y el manifiesto de evaluacion permiten reproducir el WER/CER reportado (17,21 % / 3,51 %) y comparar frente a otros modelos en el mismo conjunto de datos.
- Despliegue en dispositivos con recursos limitados: el tamano de 105,1 MB y el pico de memoria inferior a 600 MB lo hacen apto para entornos edge o contenedores pequenos donde no caben modelos ASR de mayor tamano.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER | 17,21 % |
| CER | 3,51 % |
| RTFx | 132,9x |
| Tamano en disco | 105,1 MB |
| Tiempo de carga | 0,09 s |
| Pico de memoria | 570,6 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de memoria reportado de 570,6 MB, por lo que cabe en cualquier GPU consumer con 2 GB o mas, e incluso en CPU.
- GPU recomendadas: no se especifican; por el perfil de memoria, cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada, y el modelo esta disenado para funcionar tambien en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: el autor documenta el binario KoyalBench (`swift/IndicFlexBench/.build/release/KoyalBench`) y la descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo ASR de este tipo.
- Latencia y throughput: RTFx de 132,9x, es decir, procesa audio aproximadamente 133 veces mas rapido que tiempo real en el entorno de evaluacion del autor.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `adalat-ai/koyal-kn-120m-1.0` seria el referente natural, pero no se incluyen sus metricas para contrastar el impacto de la cuantizacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koyal-kn-120m-mixed_4_8_tight | 37.686.718 (metadatos Hub) | no disponible | WER 17,21 % / CER 3,51 % | no disponible | Hugging Face |
| adalat-ai/koyal-kn-120m-1.0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado solo en kannada, no se espera soporte para otras lenguas ni para cambios de codigo.
- Riesgo de alucinacion: como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso, con acentos no vistos o con solapamiento de hablantes.
- Limitaciones de contexto o idioma: soporta exclusivamente kannada (escritura kannada) y audio offline de 16 kHz mono; no se documenta streaming.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no puede confirmarse el uso comercial sin consultar el repositorio original `adalat-ai/koyal-kn-120m-1.0`.
- Caveats para produccion: el modelo es una conversion cuantizada de terceros con 0 descargas y 0 likes en el momento de la consulta; no se detalla el esquema de cuantizacion ni si el WER/CER reportado se midio tras la cuantizacion o sobre el modelo original. Conviene validar el rendimiento en el dominio objetivo antes de desplegarlo.
- La discrepancia entre el nombre (120m) y los parametros reportados por el Hub (37,7 M) sugiere una compresion fuerte; debe verificarse que la calidad se mantiene en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/koyal-kn-120m-mixed_4_8_tight
- Modelo original: https://huggingface.co/adalat-ai/koyal-kn-120m-1.0
