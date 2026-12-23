# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac50

## Resumen

`tibetan-asr-nict-tib1-whisper-small-lora-r32-frac50` es un adaptador LoRA de rango 32 sobre `openai/whisper-small`, desarrollado por Jacob Moore (usuario `billingsmoore`) para reconocimiento automático del habla (ASR) en tibetano de Lhasa. El modelo transcribe audio en tibetano (código de idioma `bo`) a texto y se publica como checkpoint de investigación para un estudio de evaluación y benchmarking sobre ASR tibetano, no como modelo de producción.

El adaptador se entrenó sobre el 50 % de los datos de entrenamiento del corpus NICT-Tib1 (tibetano de Lhasa), con un presupuesto fijo de 4,24 épocas independientemente de la fracción de datos, como parte de una ablación de rango LoRA frente a tamaño de datos. El repositorio ocupa 0,1 GB y contiene únicamente los pesos PEFT del adaptador, no el modelo completo fusionado ni el procesador.

Su relevancia radica en que el tibetano es un idioma de bajos recursos con poca cobertura en sistemas ASR comerciales, y este checkpoint forma parte de una colección de adaptadores que permiten reproducir y auditar los resultados de un estudio publicado en arXiv (2610.27002) y en IEEE Access sobre métricas de error a múltiples granularidades (carácter, sílaba, palabra segmentada y error fonológico).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder para ASR) con adaptador PEFT LoRA de rango 32 y alpha 64 |
| Parametros totales | No disponible (el adaptador LoRA sobre Whisper Small; el modelo base tiene 244 M de parámetros, dato no declarado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de Whisper Small de 30 s, no declarada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), concretamente tibetano de Lhasa (u-tsang) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | safetensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT LoRA (rango 32, alpha 64) acoplado a `openai/whisper-small`, un transformer encoder-decoder de Whisper diseñado para transcripción de voz. El adaptador no modifica el extractor de características ni el tokenizador del modelo base, que deben cargarse por separado desde `openai/whisper-small`.

El entrenamiento se realizó sobre una submuestra del 50 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 seleccionada sobre dos hablantes de entrenamiento retenidos de NICT-Tib1, y un presupuesto de épocas fijado en 4,24 épocas independientemente de la fracción de datos. Se libera con los pesos finales, sin selección de checkpoint. Forma parte de la rejilla de ablación de rango LoRA frente a tamaño de datos del estudio, que compara adaptación LoRA con ajuste completo. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en tibetano de Lhasa (dialecto u-tsang).
- Reconocimiento automático del habla (ASR) con decodificación greedy y un máximo de 444 tokens nuevos.
- Evaluación a múltiples granularidades: error a nivel de carácter (CER), sílaba (SER), palabra segmentada (BoTok-SWER, BERT-SWER) y error fonológico (PER).
- Capacidad multilingüe: limitada al tibetano (`bo`); no se documentan otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Investigación y reproducción de benchmarks: el checkpoint permite verificar los resultados del estudio de ablación LoRA rango-datos sobre NICT-Tib1, cargando el adaptador sobre `openai/whisper-small` con el mismo protocolo de evaluación (decodificación greedy, 444 tokens).
- Punto de partida para ajuste adicional: al ser un adaptador LoRA ligero (0,1 GB), sirve como inicialización para experimentos posteriores de ASR tibetano con otros corpus o dialectos, sin necesidad de reentrenar el modelo base.
- Transcripción de audio en tibetano de Lhasa en entornos de investigación: útil para prototipos de transcripción de grabaciones en u-tsang, siempre que se evalúe previamente sobre los propios datos.
- Estudio comparativo de métricas ASR: permite comparar CER, SER, BoTok-SWER, BERT-SWER y PER frente a otros checkpoints de la colección Tibetan ASR en condiciones controladas.
- Evaluación de adaptación eficiente de parámetros (PEFT): sirve para analizar el compromiso entre rango LoRA y fracción de datos de entrenamiento en un idioma de bajos recursos.
- Base para herramientas de documentación lingüística: transcripción asistida de corpus orales tibetanos en proyectos académicos, con revisión humana obligatoria dado el carácter de investigación del checkpoint.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test original de NICT-Tib1 (1.547 enunciados, micro-promediados, decodificación greedy con máximo de 444 tokens nuevos):

| Metrica | Valor |
|---|---|
| CER | 0.1125 |
| SER | 0.1717 |
| BoTok-SWER | 0.2069 |
| BERT-SWER | 0.3369 |
| PER (Phonological Error Rate) | 0.1010 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la model card; los valores anteriores son los únicos datos de benchmark declarados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; el adaptador LoRA ocupa 0,1 GB y se suma al modelo base Whisper Small (244 M de parámetros), que en precisión completa requiere del orden de 1 GB de VRAM, aunque este dato no está declarado por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base Whisper Small, aunque no se documenta en la ficha.
- Opciones de despliegue: carga mediante `peft` y `transformers` (`PeftModel.from_pretrained` sobre `WhisperForConditionalGeneration`); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. El autor indica que el checkpoint forma parte de una colección de adaptadores Tibetan ASR y de una rejilla de ablación LoRA rango-datos, pero no se publican en la ficha los valores de los modelos alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tibetan-asr-nict-tib1-whisper-small-lora-r32-frac50 | Adaptador LoRA rango 32 sobre Whisper Small | No disponible | CER 0.1125, SER 0.1717 | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR | No disponible | No disponible | No disponible | No disponible | Hugging Face (colección del autor) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: el autor advierte explícitamente que se entrenó para un estudio de evaluación y benchmarking, no para ser el mejor modelo disponible de ASR tibetano.
- Rendimiento limitado al conjunto de test del estudio: se esperan más errores con otros hablantes, dialectos o condiciones de grabación.
- Solo cubre tibetano de Lhasa (u-tsang); no se documenta cobertura de Amdo, Kham u otros dialectos en este checkpoint concreto.
- Es un adaptador LoRA, no un modelo fusionado: requiere cargar el modelo base `openai/whisper-small` y el procesador por separado; no incluye extractor de características ni tokenizador.
- Sin selección de checkpoint: se liberan los pesos finales tras 4,24 épocas, lo que puede no corresponder al mejor punto de la curva de entrenamiento.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible (no se documenta para este checkpoint).
- Restricciones de licencia: Apache 2.0 heredada del modelo base, permite uso comercial; el dataset NICT-Tib1 se distribuye bajo CC BY 4.0 y requiere atribución.
- Caveat para producción: evaluar sobre datos propios antes de cualquier uso real; los resultados declarados no están verificados (`verified: false` en el model-index).

## Enlaces

- Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r32-frac50
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset NICT-Tib1 (repackaging): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Dataset original OpenSLR SLR158: https://www.openslr.org/158/
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv: https://arxiv.org/abs/2610.27002
- Paper IEEE Access (DOI): https://doi.org/10.1109/ACCESS.2026.3709206
- Paper NICT-Tib1 (DOI): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
