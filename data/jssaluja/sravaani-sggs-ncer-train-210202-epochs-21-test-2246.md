# jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246

## Resumen

El modelo `jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246` es un sistema de reconocimiento automático del habla (ASR) especializado en punyabí gurbani (recitación del Sri Guru Granth Sahib y kirtan). Lo desarrolla el usuario `jssaluja` como un fine-tune del encoder FastConformer preentrenado SraVaani-1.0 de ARTPARK-IISc, al que se ha añadido una nueva cabeza CTC de 512 piezas y un vocabulario SentencePiece (BPE) específico de gurbani. El resultado es un checkpoint de 433.427.986 parámetros entrenado con 210.202 filas de audio privado y evaluado sobre 2.246 filas.

La relevancia de este modelo radica en su especialización: no es un ASR multilingüe genérico, sino un sistema ajustado para el dominio litúrgico sij, donde el vocabulario y la fonética difieren notablemente del punyabí coloquial. El checkpoint final promedia las cinco últimas épocas (17 a 21) y reporta un WER de 0,1302, CER de 0,0421 y NCER de 0,0305 en el conjunto de evaluación, con un comportamiento diferenciado entre pasajes recitados (paath) y cantados (kirtan).

Se trata de un modelo de investigación con licencia no especificada, distribuido como pesos PyTorch (`model.pt`) y tokenizador SentencePiece, no como checkpoint de Transformers ni como `.nemo` autocontenido, lo que condiciona su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder SraVaani-1.0) + cabeza de convolución 1x1, pérdida CTC |
| Parametros totales | 433.427.986 (pesos y buffers) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada hasta 400 s por lote en entrenamiento) |
| Tipos de cuantizacion | no disponible (se menciona exportación a ONNX, sin cuantizaciones publicadas) |
| Idiomas soportados | punyabí (código `pan`), dominio gurbani |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`final/model.pt`), tokenizador SentencePiece (`final/gurbani_512.model`); exportable a ONNX |

## Arquitectura y entrenamiento

El modelo parte del encoder FastConformer de SraVaani-1.0 (ARTPARK-IISc), un transformer convolucional para ASR, y le añade una cabeza de convolución 1x1 con salida de 512 piezas más el token blank de CTC (id 512, el último). El entrenamiento se realiza de extremo a extremo con pérdida CTC y `train_scope: verse_only`, sobre 210.202 filas de entrenamiento y 2.246 de evaluación, con 209.743 clips de voz y 459 clips solo de música con transcripción vacía muestreados al 1,0 % de cada época. La música de validación procede de 7 vídeos no vistos en entrenamiento.

El procedimiento tiene dos fases: una primera época con el encoder congelado y solo la cabeza entrenable (learning rate 0,001), seguida de 20 épocas de ajuste completo con learning rate 5e-05 para el encoder y 10x para la cabeza, 1.000 pasos de warmup, weight decay 0,01, optimizador AdamW con warmup lineal y decaimiento, aumento de datos SpecAugment heredado del modelo base, autocast bf16, seed 42 y lotes de audio rellenados hasta 400 s agrupados por duración. Los pesos finales son la media de las cinco últimas épocas (17 a 21). El frontend es el de SraVaani con 128 bins y decodificación CTC greedy sobre audio mono de 16 kHz.

## Capacidades

- Reconocimiento automático del habla en punyabí gurbani (paath y kirtan) con salida de texto acústico crudo.
- Transcripción con vocabulario especializado de 512 piezas SentencePiece BPE orientado a gurbani.
- Decodificación CTC greedy sobre audio de 16 kHz mono.
- Discriminación parcial de clips solo musicales: 4 de 117 clips de validación musical emitieron texto (3,42 %).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No es un checkpoint de Transformers: `pipeline()` no lo carga.
- No es un `.nemo` autocontenido: requiere cargar por separado encoder, cabeza, tokenizador y frontend.

## Casos de uso

- Transcripción de recitación de paath: el modelo está ajustado específicamente a pasajes del Sri Guru Granth Sahib, con WER de 0,1198 y NCER de 0,0217 en las 1.569 filas de paath del conjunto de evaluación, lo que lo hace adecuado para digitalizar grabaciones litúrgicas.
- Indexación y búsqueda de kirtan: con WER de 0,1928 y NCER de 0,0821 en las 677 filas de kirtan, permite generar transcripciones aproximadas para buscadores internos de archivos de canto, siempre con una etapa posterior de alineamiento a texto gurbani real.
- Archivado de audio histórico: el modelo procesa audio de hasta 400 s por lote en entrenamiento y decodifica CTC greedy, lo que encaja en pipelines de digitalización por lotes de colecciones de grabaciones.
- Detección de segmentos musicales: al emitir texto en solo el 3,42 % de los clips solo musicales de validación, puede usarse como filtro previo para separar canto con letra de interludios instrumentales.
- Asistencia a la transcripción humana: como el autor advierte que la salida es texto acústico crudo y debe emparejarse con gurbani real antes de mostrarse, encaja en herramientas de pre-anotación donde un revisor corrige contra el texto canónico.
- Investigación en ASR de bajos recursos: el checkpoint y su historial de entrenamiento (`log_history.json`, TensorBoard) sirven como referencia reproducible para fine-tuning de FastConformer en dominios litúrgicos con vocabulario cerrado.

## Benchmarks y rendimiento

El model-index oficial no declara resultados (`results: []`). Los datos disponibles provienen de la model card y corresponden al modelo final (media de épocas 17 a 21, CTC greedy):

| Metrica | Valor |
|---|---|
| WER | 0,1302 |
| CER | 0,0421 |
| NCER | 0,0305 |
| CCER | 0,0480 |
| Kirtan (677 filas): WER / CER / CCER / NCER | 0,1928 / 0,0792 / 0,0881 / 0,0821 |
| Paath (1.569 filas): WER / CER / CCER / NCER | 0,1198 / 0,0359 / 0,0411 / 0,0217 |
| Validación solo musical | 4 de 117 clips emitieron texto (3,42 %) |

Evolución por época (extracto de la tabla de entrenamiento):

| Epoca | Fase | WER | CER | NCER | Kirtan WER | Clips musicales con texto |
|---|---|---|---|---|---|---|
| 1 | 1 | 0,5512 | 0,2008 | 0,1553 | 0,7305 | 5/117 |
| 5 | 2 | 0,2355 | 0,0725 | 0,0488 | 0,3408 | 3/117 |
| 10 | 2 | 0,1922 | 0,0617 | 0,0433 | 0,2656 | 4/117 |
| 15 | 2 | 0,1507 | 0,0486 | 0,0357 | 0,2193 | 2/117 |
| 21 | 2 | 0,1331 | 0,0430 | 0,0313 | 0,2034 | 3/117 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 433,4 M de parámetros en fp32 el peso ronda 1,7 GB, y en bf16/fp16 aproximadamente 0,87 GB, a lo que hay que sumar activaciones del encoder FastConformer para audio largo.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo con al menos 4-8 GB de VRAM en precisión reducida, aunque el autor no publica mediciones.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 o superiores, sin datos oficiales de latencia.
- Opciones de despliegue: carga directa en PyTorch con NeMo (fork de AI4Bharat) usando `final/model.pt`, `final/gurbani_512.model` y el frontend de 128 bins de SraVaani; exportación a ONNX mediante `export_sravaani_onnx.py`. No es compatible con `transformers` ni con `pipeline()`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246 | 433,4 M | audio hasta 400 s por lote en entrenamiento | WER 0,1302; CER 0,0421 (gurbani) | no disponible | Hugging Face, 242 descargas |
| ARTPARK-IISc/SraVaani-1.0 (modelo base) | no disponible | no disponible | no disponible en la información proporcionada | no disponible | Hugging Face |
| Otros modelos ASR en punyabí | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- La salida es texto acústico crudo y debe emparejarse con gurbani real antes de mostrarse a usuarios; no es una transcripción lista para producción sin post-proceso.
- El rendimiento en kirtan (WER 0,1928) es notablemente peor que en paath (WER 0,1198), por lo que el uso con canto requiere expectativas más bajas o corrección posterior.
- El 3,42 % de los clips solo musicales de validación emiten texto, lo que implica falsos positivos en audio sin voz.
- Licencia no disponible: no puede asumirse uso comercial sin aclaración del autor.
- No es un checkpoint de Transformers ni un `.nemo` autocontenido; requiere montaje manual de encoder, cabeza, tokenizador y frontend, lo que complica el despliegue estándar.
- Los archivos ONNX de otras releases no son pesos válidos para este checkpoint.
- El conjunto de entrenamiento es privado y no se publican los nombres de las colecciones fuente, lo que limita la reproducibilidad y la evaluación de sesgos.
- El modelo cubre únicamente punyabí gurbani; no es multilingüe ni apto para punyabí coloquial general sin validación.
- El repositorio ocupa 116,2 GB, lo que exige planificación de almacenamiento.
- No se han publicado resultados de benchmarks en el model-index oficial; las métricas proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0
- TensorBoard: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246/tensorboard
- Historial de entrenamiento: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-210202-epochs-21-test-2246/blob/main/log_history.json
- Script de exportación ONNX: https://github.com/jsaluja/gurbani-asr-tools/blob/main/export_sravaani_onnx.py
