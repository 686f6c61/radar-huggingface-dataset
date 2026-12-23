# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac100

## Resumen

Adaptador LoRA de rango 32 sobre `openai/whisper-small` para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (བོད་སྐད). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como checkpoint de investigacion asociado a un estudio de evaluacion multi-granular de ASR tibetano (arXiv:2610.27002) y a un articulo previo en IEEE Access sobre Segmented Word Error Rate.

El modelo no es un Whisper completo: es un adaptador PEFT de aproximadamente 0,1 GB que se carga sobre los pesos originales de `openai/whisper-small` (244 M de parametros en el modelo base). Se entreno con el 100 % del conjunto de entrenamiento de NICT-Tib1 (tibetano de Lhasa) durante 4,24 epocas, con rango 32 y alpha 64, y se publica con los pesos finales sin seleccion de checkpoint. Su interes es metodologico: permite reproducir la ablacion rango-de-LoRA frente a fraccion-de-datos del estudio, y sirve como punto de partida para ASR en una lengua de bajos recursos.

En el conjunto de test oficial de NICT-Tib1 (1.547 enunciados) obtiene CER 0,0976, SER 0,1448 y BoTok-SWER 0,1694. El propio autor advierte explicitamente de que es un checkpoint de investigacion, no un modelo de produccion, y de que el rendimiento caera con otros hablantes, dialectos o condiciones de grabacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible para el adaptador; modelo base `openai/whisper-small` con 244 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; ventana de audio estandar de Whisper Small (30 s) |
| Tipos de cuantizacion | No disponible (el repo contiene pesos PEFT en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | Tibetano (codigo `bo`), variante Lhasa / U-Tsang |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | Safetensors (adaptador LoRA PEFT; requiere cargar el modelo base por separado) |

## Arquitectura y entrenamiento

El modelo base es Whisper Small, un transformer encoder-decoder de 244 M de parametros disenado para transcripcion de audio de hasta 30 segundos. Sobre el se aplica un adaptador LoRA de rango 32 y alpha 64 mediante la libreria PEFT, lo que congela los pesos originales y solo entrena las matrices de baja dimension insertadas en las capas de atencion. El repositorio no incluye procesador ni tokenizador: hay que cargar `WhisperProcessor` y `WhisperForConditionalGeneration` desde `openai/whisper-small` con `language="bo"` y `task="transcribe"`.

El entrenamiento usa el 100 % del split de entrenamiento de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de validacion del propio corpus y un presupuesto fijo de 4,24 epocas independientemente de la fraccion de datos. No hay seleccion de checkpoint: se publican los pesos finales. Este checkpoint forma parte de una rejilla de ablacion rango-de-LoRA x fraccion-de-datos que compara LoRA con fine-tuning completo; la evaluacion se hace con decodificacion greedy y un maximo de 444 tokens nuevos. No se menciona RLHF, DPO ni datos adicionales fuera de NICT-Tib1.

## Capacidades

- Transcripcion de voz a texto en tibetano de Lhasa (U-Tsang) a partir de audio de hasta 30 segundos por segmento.
- Salida en escritura tibetana (no se documenta transliteracion ni romanizacion).
- Reconocimiento de habla en un unico idioma (`bo`); no se declara soporte multilingue ni traduccion.
- No se documenta tool calling, function calling, modo agente ni razonamiento multi-paso: es un modelo puramente ASR.
- No se documenta soporte de vision, audio generativo ni modo "thinking".
- Integrable en pipelines de `transformers` + `peft`; el adaptador se puede fusionar con el modelo base para exportar a otros formatos, aunque no se documenta el procedimiento en la model card.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el adaptador sobre `openai/whisper-small` y evaluar sobre el split de test de NICT-Tib1 para verificar CER 0,0976 y SER 0,1448 del estudio.
- Punto de partida para fine-tuning adicional: al ser un adaptador LoRA de rango 32, se puede continuar el entrenamiento con datos propios de un dominio concreto (por ejemplo, locucion radiofonica) sin tocar los pesos base.
- Ablaciones controladas de LoRA: comparar este checkpoint (r=32, 100 % de datos) con las otras ejecuciones de la rejilla del estudio para decidir rango y volumen de datos antes de invertir en un modelo mayor.
- Transcripcion de corpus orales de bajos recursos: procesar grabaciones de campo en tibetano de Lhasa para generar transcripciones iniciales que luego se revisan manualmente, aprovechando el CER cercano al 10 %.
- Prototipado de herramientas de accesibilidad para hablantes de tibetano: subtitulado o dictado en entornos controlados, siempre con validacion humana por el caracter de investigacion del checkpoint.
- Baseline en evaluaciones comparativas: usar sus metricas (CER, SER, BoTok-SWER, BERT-SWER, PER) como referencia al evaluar modelos ASR tibetanos mas grandes o con mas datos.
- Estudio de metricas segmentadas: el checkpoint esta asociado al articulo sobre Segmented Word Error Rate, por lo que sirve para reproducir la comparacion entre CER, SER y SWER en tibetano.

## Benchmarks y rendimiento

Evaluacion declarada por el autor sobre el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediado, decodificacion greedy con maximo de 444 tokens nuevos). Los valores no estan verificados de forma independiente (`verified: false` en el model-index).

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,0976 |
| SER (Syllable Error Rate) | 0,1448 |
| BoTok-SWER (Segmented WER) | 0,1694 |
| BERT-SWER | 0,2895 |
| PER (Phonological Error Rate) | 0,0900 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la misma tabla; el autor remite al preprint arXiv:2610.27002 para la rejilla completa de ablaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa unos 0,1 GB; el modelo base `openai/whisper-small` en fp32 ocupa aproximadamente 1 GB de pesos, por lo que la inferencia cabe holgadamente en 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en Apple Silicon via MPS.
- Opciones de despliegue: `transformers` + `peft` (ruta oficial documentada); para servir en produccion habria que fusionar el adaptador con el modelo base (`merge_and_unload`) y exportar a un runtime como vLLM, TGI, llama.cpp (via conversion a GGUF) u ONNX, aunque ninguna de estas rutas esta documentada en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idioma | CER en NICT-Tib1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Whisper Small + LoRA r32) | 244 M base + LoRA | 30 s | Tibetano Lhasa | 0,0976 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| `openai/whisper-small` sin fine-tuning | 244 M | 30 s | Multilingue (tibetano no soportado de forma nativa) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR de `billingsmoore` (Amdo, Kham, Lhasa, Shigatse) | 244 M base + LoRA | 30 s | Tibetano (distintos dialectos) | No disponible en la informacion | Apache 2.0 | Hugging Face (coleccion Tibetan ASR) |

La comparativa cuantitativa con otros modelos ASR tibetanos no esta disponible en la informacion proporcionada; el autor remite al preprint y al articulo de IEEE Access para los resultados cruzados.

## Limitaciones y advertencias

- Checkpoint de investigacion, no de produccion: el autor lo declara explicitamente y recomienda evaluarlo en datos propios antes de cualquier uso real.
- Entrenado y evaluado solo en tibetano de Lhasa (U-Tsang); se espera un aumento notable de errores con otros dialectos (Amdo, Kham, Shigatse), otros hablantes o condiciones acusticas distintas.
- Riesgo de alucinacion en ASR: como cualquier Whisper, puede generar texto plausible en segmentos con ruido, silencio o audio fuera de dominio; no se documenta mecanismo de mitigacion.
- No incluye procesador ni tokenizador: es obligatorio cargar `WhisperProcessor` desde `openai/whisper-small` con `language="bo"`; un uso incorrecto del idioma degrada la salida.
- Licencia Apache 2.0 heredada del modelo base; el dataset NICT-Tib1 tiene licencia CC BY 4.0, por lo que la atribucion al corpus es necesaria si se redistribuyen derivados.
- Pesos finales sin seleccion de checkpoint: no hay garantia de que sean el mejor punto de la curva de entrenamiento.
- Metricas no verificadas de forma independiente (`verified: false` en el model-index).
- No se documenta soporte de cuantizacion ni de despliegue en runtimes de alto rendimiento; el repo solo contiene el adaptador en safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac100
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original en OpenSLR (SLR158): https://www.openslr.org/158/
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access (doi): https://doi.org/10.1109/ACCESS.2026.3709206
- Articulo NICT-Tib1 (doi): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
