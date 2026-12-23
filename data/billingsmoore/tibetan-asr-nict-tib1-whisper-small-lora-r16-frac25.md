# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac25

## Resumen

Adaptador LoRA de rango 16 sobre `openai/whisper-small` para reconocimiento automático del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como parte de un estudio de evaluación y benchmarking sobre ASR tibetano, no como modelo de producción. El adaptador se entrenó sobre el 25 % de los datos de entrenamiento del corpus NICT-Tib1 (dialecto de Lhasa), con el objetivo de medir el efecto del rango LoRA y del volumen de datos frente a un ajuste completo.

El modelo resuelve la transcripción de audio en tibetano a texto, un escenario de bajos recursos donde los modelos Whisper estándar rinden mal por la escasa representación del idioma en sus datos de preentrenamiento. Su relevancia es metodológica: forma parte de una rejilla de ablaciones publicada junto con dos artículos (un preprint en arXiv y un artículo en IEEE Access) que introducen métricas alternativas como BoTok-SWER, BERT-SWER y PER para evaluar ASR tibetano más allá del CER.

El repositorio ocupa unos 0,1 GB y contiene únicamente el adaptador PEFT en safetensors, no un modelo fusionado ni el procesador. El modelo base `openai/whisper-small` tiene 244 millones de parámetros y una ventana de audio de 30 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (rango 16, alpha 32) |
| Parametros totales | 244 M en el modelo base; tamano del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (limite nativo de Whisper); maximo de 444 tokens nuevos en decodificacion |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Tibetano (codigo `bo`), dialecto de Lhasa |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA); requiere cargar el modelo base por separado |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 insertado sobre `openai/whisper-small`, un transformer encoder-decoder con 244 millones de parámetros y ventana de audio de 30 segundos. El adaptador se entrenó sobre un submuestreo del 25 % del conjunto de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de entrenamiento retenidos, y un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos. Se publican los pesos finales, sin selección de checkpoint.

Forma parte de la ablación de rango LoRA por tamaño de datos del preprint de Moore y Li (arXiv:2610.27002), que compara distintos rangos de LoRA y volúmenes de datos frente a ajuste completo en cinco subconjuntos del corpus (Amdo, Kham, Lhasa y Shigatse). El corpus NICT-Tib1 (Soky, Gong y Li, O-COCOSDA 2022) se distribuye en OpenSLR SLR158 bajo licencia CC BY 4.0 y se usó en la versión reempaquetada `billingsmoore/nict-tib1`. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto u-tsang).
- Reconocimiento automático del habla con Whisper Small como base: entrada de audio de hasta 30 segundos por ventana.
- Decodificación greedy con un máximo de 444 tokens nuevos.
- Evaluación multigranular: el modelo se evalúa con CER, SER, BoTok-SWER, BERT-SWER y PER, lo que permite analizar errores a nivel de carácter, sílaba, palabra segmentada y fonología.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de ASR.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada al tibetano; no se ha validado en otros idiomas.

## Casos de uso

- Investigación y reproducción de benchmarks de ASR tibetano: cargar el adaptador sobre `openai/whisper-small` y evaluar sobre NICT-Tib1 test (1.547 enunciados) para comprobar los resultados del estudio (CER 0,1384; SER 0,2233).
- Punto de partida para ajuste adicional: el adaptador sirve como inicialización para fine-tuning con más datos o mayor rango LoRA en proyectos de ASR tibetano con recursos limitados.
- Transcripción de grabaciones de habla de Lhasa en entornos controlados: entrevistas, corpus lingüísticos o material de archivo con condiciones acústicas similares a las del corpus de entrenamiento.
- Evaluación comparativa de métricas: usar el modelo para comparar CER frente a métricas segmentadas (BoTok-SWER, BERT-SWER, PER) en estudios de ASR de bajos recursos.
- Prototipado de pipelines de ASR tibetano: integrar el adaptador en un pipeline de `transformers` + `peft` para validar la viabilidad de transcripción antes de invertir en un modelo de producción.
- Docencia y experimentación con PEFT/LoRA: ejemplo reproducible de adaptación de un modelo Whisper a un idioma de bajos recursos con un adaptador de 0,1 GB.
- Análisis de errores por dialecto: combinado con otros checkpoints de la colección Tibetan ASR, permite estudiar el rendimiento relativo en Lhasa frente a Amdo, Kham y Shigatse.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card, sobre el conjunto de test de NICT-Tib1 (1.547 enunciados, tibetano de Lhasa), con decodificación greedy y micro-promediado:

| Metrica | Valor |
|---|---|
| CER | 0,1384 |
| SER | 0,2233 |
| BoTok-SWER | 0,2812 |
| BERT-SWER | 0,4222 |
| PER | 0,1204 |

Ninguno de los resultados está marcado como verificado (`verified: false`). No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, Whisper Small (244 M) en fp16 requiere aproximadamente 1 GB de VRAM, más el adaptador LoRA (tamaño no especificado, repo de 0,1 GB).
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabe en cualquier GPU consumer con al menos 2-4 GB de VRAM.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, RTX 4090), aunque no se han publicado mediciones concretas.
- Opciones de despliegue: `transformers` + `peft` (carga del adaptador sobre `WhisperForConditionalGeneration`), según el ejemplo de la model card. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este adaptador en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (NICT-Tib1 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac25` | 244 M (base) + LoRA r16 | Audio 30 s | 0,1384 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `openai/whisper-small` (base, sin adaptar) | 244 M | Audio 30 s | no disponible en esta informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de `billingsmoore` (Amdo, Kham, Shigatse, distintos rangos LoRA) | 244 M (base) + LoRA | Audio 30 s | no disponible en esta informacion | Apache 2.0 | Hugging Face |

La model card menciona que el resultado "Standard" de Whisper Small de un artículo previo se evaluó sobre el mismo conjunto de test, pero no se proporciona el valor numérico en la información disponible. No se dispone de datos de otros modelos comparables (por ejemplo, MMS o SeamlessM4T) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el autor indica explícitamente que no es el mejor modelo disponible de ASR tibetano y que se publica para reproducir los resultados del estudio.
- Rendimiento esperado peor en otros hablantes, dialectos (Amdo, Kham, Shigatse) o condiciones de grabación distintas a las del corpus de entrenamiento.
- Entrenado solo con el 25 % de los datos de entrenamiento de NICT-Tib1, lo que limita su cobertura frente a un ajuste con el corpus completo.
- Sesgos conocidos: no se documentan en la información disponible; el corpus es de un único dialecto (Lhasa) y de dominio acotado.
- Riesgo de alucinación en ASR: no se documenta específicamente, pero los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; se recomienda validar sobre datos propios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el corpus de entrenamiento NICT-Tib1 se distribuye bajo CC BY 4.0, que exige atribución.
- Requiere cargar el modelo base y el procesador por separado: el repositorio no contiene un modelo fusionado ni el tokenizador/feature extractor.
- Resultados de benchmark marcados como no verificados (`verified: false`).
- Ventana de audio limitada a 30 segundos por segmento, límite nativo de Whisper Small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r16-frac25
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 reempaquetado: https://huggingface.co/datasets/billingsmoore/nict-tib1
- Corpus original NICT-Tib1 en OpenSLR SLR158: https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
