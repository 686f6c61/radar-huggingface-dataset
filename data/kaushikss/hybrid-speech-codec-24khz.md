# kaushikss/hybrid-speech-codec-24khz

## Resumen

Hybrid Speech Codec · 24 kHz es un códec neuronal de audio desarrollado por el usuario kaushikss, orientado a la reconstrucción de voz mono a partir de códigos discretos. Convierte un segundo de audio en 75 tramas de 32 índices cada una, mediante cuantización vectorial residual (RVQ), lo que arroja una tasa nominal de 21,6 kbps. Los pesos publicados corresponden al paso 400.000 de un entrenamiento de 600.000 actualizaciones, seleccionado por menor pérdida de reconstrucción en validación.

El modelo cuenta con 27,44 millones de parámetros (27.443.073) y se distribuye en safetensors con PyTorch. No es un modelo generativo de texto ni un sistema de síntesis de voz a partir de texto: exige una forma de onda como entrada y reconstruye la señal tras codificarla y decodificarla. Su relevancia reside en que compite con EnCodec en tareas de compresión de voz a bitrates cercanos, con resultados de fidelidad de forma de onda notablemente superiores en las pruebas reportadas, y en que su tamaño permite experimentación académica con RVQ sin grandes infraestructuras.

La documentación del autor es inusualmente detallada en métricas de reconstrucción (STOI, SI-SDR, pérdida espectral, RTF) y compara el modelo con EnCodec en tres bitrates y con dos pilotos propios de 6 kbps. No obstante, el conjunto de evaluación es pequeño (8 clips de una conversación, 24 clips de validación) y la generalización queda limitada por el número de hablantes y la semilla única de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Códec neuronal de audio con cuantización vectorial residual (RVQ); detalles internos del encoder/decoder no disponibles |
| Parámetros totales | 27.443.073 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; procesa clips de audio (tramas de 75 por segundo, 32 índices por trama) |
| Tipos de cuantización | RVQ con 32 índices por trama y 75 tramas por segundo (21,6 kbps nominales); cuantizaciones de pesos no disponibles |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo implementa un códec neuronal de voz con cuantización vectorial residual: un encoder transforma la forma de onda de entrada en representaciones latentes que se discretizan en 32 índices por trama, a razón de 75 tramas por segundo, y un decoder reconstruye la señal mono a 24 kHz. El autor etiqueta el modelo como "neural-audio-codec" dentro de la familia de códecs híbridos, pero no detalla en la información disponible la composición exacta de encoder y decoder (convolucional, transformer u otra) ni el número de libros de códigos empleados, más allá de los 32 índices por trama.

El entrenamiento abarcó 600.000 actualizaciones y los pesos liberados corresponden al paso 400.000, que obtuvo la menor pérdida de reconstrucción en validación. El conjunto de datos citado es TheAgenticDataCompany/open-yap-1k y el idioma declarado es inglés. No se especifica el número de tokens de audio, la composición del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicables en un códec de reconstrucción). El autor reporta además dos pilotos previos de 6 kbps (Transformer pilot y Residual pilot) con unos 0,84 M de parámetros y 2.000 actualizaciones cada uno, entrenados como líneas base de comparación.

## Capacidades

- Codificación y decodificación de voz mono a 24 kHz a partir de una forma de onda de entrada.
- Compresión a 21,6 kbps nominales mediante 75 tramas por segundo de 32 índices RVQ.
- Reconstrucción end-to-end (encoder, cuantizador y decoder) orientada a fidelidad de forma de onda.
- Evaluación de inteligibilidad (STOI) y fidelidad (SI-SDR, pérdida espectral) según los datos del autor.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no; el modelo declara únicamente inglés.
- Capacidades especiales (modo think, visión, audio generativo, texto a voz): no; el modelo no genera respuestas ni sintetiza voz desde texto.

## Casos de uso

- Reconstrucción de clips cortos de voz: el modelo toma una forma de onda mono a 24 kHz y devuelve la señal reconstruida, útil para medir la degradación introducida por la cuantización RVQ en fragmentos de pocos segundos.
- Comparación de códecs neuronales: el autor proporciona métricas frente a EnCodec en 6, 12 y 24 kbps, lo que permite usar el modelo como referencia en estudios comparativos de códecs de voz.
- Experimentación con cuantización vectorial residual: con 27,44 M de parámetros y un repositorio de 0,1 GB, es viable en una sola GPU consumer para probar variantes de RVQ, número de libros o pasos de cuantización.
- Investigación en compresión de voz de bajo bitrate: los resultados a 21,6 kbps frente a EnCodec a 24 kbps lo hacen candidato para estudiar el compromiso entre tasa y fidelidad espectral en rangos de 20-24 kbps.
- Análisis de inteligibilidad en telecomunicaciones: el uso de STOI como métrica principal permite integrarlo en pipelines de evaluación de calidad percibida (sin puntuaciones de escucha humana, que no se recogieron).
- Docencia y formación en procesado de audio: por su tamaño reducido y documentación de métricas, sirve como ejemplo práctico de arquitectura encoder-cuantizador-decoder con RVQ.
- Generación de datos de entrenamiento para tareas posteriores de audio: los códigos discretos producidos (75×32 por segundo) pueden servir como representación intermedia para modelos que operen sobre tokens de audio.

## Benchmarks y rendimiento

El autor publica resultados de reconstrucción end-to-end sobre tres conjuntos: test de 8 clips de una conversación, validación de 24 clips de tres conversaciones y un subconjunto test de dos clips.

| Códec | kbps | STOI ↑ | SI-SDR (dB) ↑ | Pérdida espectral ↓ | RTF ↓ |
|---|---:|---:|---:|---:|---:|
| Hybrid 400k (test, 8 clips) | 21,6 | 0,9396 | 9,68 | 0,4612 | 0,00240 |
| EnCodec 6 | 6 | 0,9075 | 1,14 | 0,6421 | 0,00413 |
| EnCodec 12 | 12 | 0,9443 | 3,45 | 0,5690 | 0,00439 |
| EnCodec 24 | 24 | 0,9590 | 4,30 | 0,5321 | 0,00490 |
| Transformer pilot | 6 | 0,5068 | -21,27 | 1,4363 | 0,00089 |
| Residual pilot | 6 | 0,6195 | -30,32 | 1,3523 | 0,00108 |

| Códec | kbps | STOI ↑ | SI-SDR (dB) ↑ | Pérdida espectral ↓ | RTF ↓ |
|---|---:|---:|---:|---:|---:|
| Hybrid 400k (validación, 24 clips) | 21,6 | 0,9518 | 16,83 | 0,2943 | 0,00244 |
| EnCodec 6 | 6 | 0,9084 | 7,05 | 0,4970 | 0,00592 |
| EnCodec 12 | 12 | 0,9427 | 10,13 | 0,4151 | 0,00438 |
| EnCodec 24 | 24 | 0,9584 | 11,60 | 0,3755 | 0,00490 |
| Transformer pilot | 6 | 0,4543 | -18,56 | 1,3697 | 0,00260 |
| Residual pilot | 6 | 0,5874 | -30,71 | 1,2267 | 0,00111 |

| Códec | kbps | STOI ↑ | SI-SDR (dB) ↑ | Pérdida espectral ↓ | RTF ↓ |
|---|---:|---:|---:|---:|---:|
| Hybrid 400k (subconjunto test 2 clips) | 21,6 | 0,9069 | 8,36 | 0,5330 | 0,00242 |
| EnCodec 6 | 6 | 0,8626 | -1,80 | 0,6887 | 0,00417 |
| EnCodec 12 | 12 | 0,9117 | 0,25 | 0,6424 | 0,00443 |
| EnCodec 24 | 24 | 0,9338 | 0,86 | 0,6152 | 0,00495 |
| Transformer pilot | 6 | 0,3884 | -18,01 | 1,5072 | 0,00091 |
| Residual pilot | 6 | 0,4811 | -28,97 | 1,4013 | 0,00110 |

Según el autor, frente a EnCodec a 24 kbps el modelo Hybrid obtiene 5,39 dB más de SI-SDR medio y un 13,3 % menos de pérdida espectral, mientras que EnCodec puntúa 0,0194 más en STOI. Los resultados proceden de clips de 2,56 segundos; el STOI se calcula con siete clips con suficiente habla (23 en validación) y no se recogieron puntuaciones de escucha humana. El RTF se midió en una NVIDIA RTX PRO 6000 Blackwell Server Edition: unos 6,1 ms por clip para Hybrid frente a 12,5 ms para EnCodec 24.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la documentación; con 27,44 M de parámetros en safetensors y un repositorio de 0,1 GB, la huella de pesos es muy reducida (decenas de MB en fp32) y el cuello de botella será la memoria de activaciones para clips de audio, no los pesos.
- GPU recomendadas: por tamaño de modelo, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; el autor reporta mediciones en NVIDIA RTX PRO 6000 Blackwell Server Edition con un RTF de 0,00240 (unos 6,1 ms por clip de 2,56 s).
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se publican requisitos mínimos exactos.
- Opciones de despliegue: solo se indica PyTorch con safetensors. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI (no aplican habitualmente a códecs de audio).
- Latencia y throughput: RTF de 0,00240-0,00244 en Hybrid frente a 0,0049 en EnCodec 24, medido a nivel de clip completo. El autor advierte de que estos tiempos excluyen E/S de archivos y no permiten predecir latencia en streaming.

## Comparativa con modelos similares

| Modelo | Parámetros | Bitrate | Contexto / tasa | STOI (test 8 clips) | SI-SDR (test 8 clips) | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---:|---|---|
| Hybrid Speech Codec 24 kHz | 27,44 M | 21,6 kbps | 75 tramas/s × 32 índices | 0,9396 | 9,68 dB | No disponible | Hugging Face (kaushikss) |
| EnCodec 24 kHz | 14,85 M | 24 kbps (hasta 6/12/24) | Múltiples bitrates configurables | 0,9590 | 4,30 dB | A determinar en el repositorio de referencia (facebook/encodec_24khz) | Hugging Face (facebook) |
| Transformer pilot (autor) | ~0,84 M | 6 kbps | 2.000 actualizaciones | 0,5068 | -21,27 dB | No disponible | Resultados en la model card; pesos no disponibles |
| Residual pilot (autor) | ~0,84 M | 6 kbps | 2.000 actualizaciones | 0,6195 | -30,32 dB | No disponible | Resultados en la model card; pesos no disponibles |

El autor advierte de que la comparación con EnCodec emplea presupuestos de entrenamiento distintos y que los tres conjuntos de evaluación son pequeños. En inteligibilidad EnCodec 24 y EnCodec 12 superan ligeramente al modelo Hybrid, mientras que Hybrid domina en fidelidad de forma de onda y pérdida espectral.

## Limitaciones y advertencias

- Licencia no disponible en los metadatos ni en la model card: no se puede asumir uso comercial sin consultar al autor.
- El modelo no genera respuestas a preguntas ni sintetiza voz a partir de texto; requiere una forma de onda como entrada.
- Evaluación limitada: 8 clips de una única conversación y 2 hablantes en test, 24 clips de tres conversaciones en validación, con una sola semilla de entrenamiento y bitrates no equivalentes entre modelos.
- La validación guio la selección del checkpoint, por lo que los resultados de validación no son independientes.
- No se recogieron puntuaciones de escucha humana; las métricas son objetivas (STOI, SI-SDR, pérdida espectral).
- El autor advierte de que los tiempos de ejecución son por clip completo y excluyen E/S, por lo que no predicen latencia en streaming.
- El idioma declarado es inglés; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe pérdida de información intrínseca a la cuantización RVQ, apreciable en los SI-SDR por clip, que llegan a 0,50 dB en el clip 3.
- Sesgos conocidos: no disponible.
- El modelo se publicó el 2026-12-30 con 0 descargas y 0 likes; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaushikss/hybrid-speech-codec-24khz
- Resultados agregados (CSV): https://huggingface.co/kaushikss/hybrid-speech-codec-24khz/resolve/main/scores.csv
- Resultados por clip (CSV): https://huggingface.co/kaushikss/hybrid-speech-codec-24khz/resolve/main/clips.csv
- Índices distintos usados por libro de códigos (CSV): https://huggingface.co/kaushikss/hybrid-speech-codec-24khz/resolve/main/codebooks.csv
- Curva de entrenamiento (CSV): https://huggingface.co/kaushikss/hybrid-speech-codec-24khz/resolve/main/training-curve.csv
- Referencia de EnCodec 24 kHz: https://huggingface.co/facebook/encodec_24khz/tree/c1dbe2ae3f1de713481a3b3e7c47f357092ee040
- Dataset citado: TheAgenticDataCompany/open-yap-1k (identificador de dataset del Hub; enlace directo no disponible en la información proporcionada)
