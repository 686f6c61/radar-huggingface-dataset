# billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75

## Resumen

`billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75` es un adaptador LoRA de rango 8 sobre `openai/whisper-small`, entrenado para reconocimiento automatico del habla (ASR) en tibetano de Lhasa (dialecto u-tsang). Lo publica Jacob Moore (usuario `billingsmoore`) como checkpoint de investigacion asociado a un estudio de evaluacion de ASR tibetano publicado en arXiv (2610.27002) y en IEEE Access.

El modelo resuelve la transcripcion de audio en tibetano a texto en un escenario de bajos recursos, donde los modelos multilingues genericos tienen un rendimiento pobre. Se trata de un adaptador PEFT que debe cargarse junto al modelo base `openai/whisper-small` y su procesador; no es un modelo fusionado ni un checkpoint listo para produccion. El autor lo describe explicitamente como una pieza para reproducir y verificar los resultados del estudio, no como el mejor ASR tibetano disponible.

Es relevante porque aporta una referencia reproducible con metricas a nivel de caracter, silaba y palabra segmentada (BoTok-SWER, BERT-SWER, PER) sobre el conjunto de test de NICT-Tib1, un corpus publico de tibetano de Lhasa, y porque forma parte de una ablacion sistematica de rango LoRA frente a tamano de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) con adaptador LoRA (rango 8, alpha 16) |
| Parametros totales | No disponible (adaptador LoRA sobre Whisper Small; el modelo base tiene 244 M de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper Small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tibetano (`bo`), dialecto de Lhasa (u-tsang) |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | `openai/whisper-small` |
| Libreria | `peft` |
| Dataset de entrenamiento | `billingsmoore/nict-tib1` (submuestra del 75 %) |
| Tamano del repositorio | 0.0 GB (solo adaptador) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 y alpha 16 insertado en `openai/whisper-small`, un transformer encoder-decoder de tipo seq2seq disenado para ASR. No se ha fusionado con el modelo base: el repositorio contiene unicamente los pesos del adaptador, y el feature extractor y el tokenizer son los originales de Whisper Small.

El entrenamiento se realizo sobre una submuestra del 75 % de NICT-Tib1 (tibetano de Lhasa), con tasa de aprendizaje 1e-3 elegida sobre dos hablantes de entrenamiento reservados, y un presupuesto de 4.24 epocas independiente de la fraccion de datos. Se publican los pesos finales sin seleccion de checkpoint. Forma parte de una ablacion de rango LoRA frente a tamano de datos descrita en el preprint de Moore y Li (arXiv:2610.27002), que compara LoRA de distintos rangos con ajuste completo. La evaluacion se realizo con decodificacion greedy y un maximo de 444 tokens nuevos.

## Capacidades

- Reconocimiento automatico del habla en tibetano de Lhasa (u-tsang) a texto.
- Transcripcion de audio de hasta 30 segundos por ventana (limite propio de Whisper Small).
- Evaluacion con metricas a nivel de caracter (CER), silaba (SER) y palabra segmentada (BoTok-SWER, BERT-SWER), ademas de tasa de error fonologico (PER).
- No dispone de capacidades de generacion de texto general, razonamiento, codigo, vision, tool calling ni agentes: es exclusivamente un modelo ASR.
- Soporte multilingue limitado al tibetano; no se ha verificado su comportamiento en otros idiomas ni en otros dialectos tibetanos (Amdo, Kham, Shigatse).

## Casos de uso

- Investigacion y reproducibilidad en ASR de bajos recursos: cargar el adaptador sobre `openai/whisper-small` para reproducir las metricas publicadas sobre NICT-Tib1 y verificar los resultados del estudio.
- Punto de partida para ajuste adicional: usar el adaptador como inicializacion en nuevos fine-tunings de ASR tibetano con datos propios o de otros dialectos.
- Transcripcion de corpus de investigacion linguistico: procesar grabaciones de tibetano de Lhasa para generar transcripciones preliminares que luego revisa un anotador humano.
- Evaluacion comparativa de metricas: servir de referencia en estudios que comparan CER, SER y SWER frente a otros enfoques de adaptacion (LoRA de distinto rango, ajuste completo).
- Prototipado de aplicaciones de dictado o subtitulado en tibetano: como base para validar viabilidad antes de invertir en un modelo de produccion, siempre con evaluacion previa sobre datos propios.
- Analisis de dialectos: combinado con los demas checkpoints de la coleccion Tibetan ASR del autor, para comparar el rendimiento entre dialectos (Amdo, Kham, Lhasa, Shigatse).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de NICT-Tib1 (1,547 enunciados, micro-promediado, decodificacion greedy, maximo 444 tokens nuevos). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| CER | 0.1116 |
| SER | 0.1707 |
| BoTok-SWER | 0.2064 |
| BERT-SWER | 0.3382 |
| PER | 0.1004 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en forma de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Whisper Small (244 M de parametros) en precision fp16 ocupa aproximadamente 0.5 GB de pesos, mas el adaptador LoRA (unos pocos MB), aunque esta cifra no se declara en la model card.
- GPU recomendadas: no especificadas. Por el tamano del modelo base, cabe en GPU consumer de gama media y en CPU.
- Opciones de despliegue: carga mediante `transformers` + `peft` (ejemplo incluido en la model card). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER / WER en NICT-Tib1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LoRA r8, 75 % datos) | Adaptador sobre Whisper Small (244 M base) | 30 s de audio | CER 0.1116 / SER 0.1707 | Apache 2.0 | Hugging Face |
| `openai/whisper-small` (sin ajustar) | 244 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros checkpoints de la coleccion Tibetan ASR del autor | No disponible | No disponible | No disponible | No disponible | Coleccion de Hugging Face |
| Whisper Small "Standard" del estudio base | 244 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la informacion solo indica que el estudio compara LoRA de distintos rangos con ajuste completo y evalua varios subconjuntos de corpus (Amdo, Kham, Lhasa y Shigatse).

## Limitaciones y advertencias

- Checkpoint de investigacion, no modelo de produccion: el autor advierte explicitamente que no es el mejor ASR tibetano disponible y que debe evaluarse sobre datos propios antes de usarlo.
- Es un adaptador LoRA: requiere cargar `openai/whisper-small` y su procesador; no funciona de forma autonoma.
- Rendimiento esperado peor fuera del conjunto de test: se anticipan mas errores con otros hablantes, otros dialectos (Amdo, Kham, Shigatse) y otras condiciones de grabacion.
- Sesgos y cobertura: entrenado solo con tibetano de Lhasa (u-tsang) de NICT-Tib1; no hay evidencia de generalizacion a otros dialectos ni a habla espontanea o ruidosa.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible; es un riesgo conocido en modelos Whisper en condiciones de audio adversas.
- Restricciones de licencia: Apache 2.0, heredada del modelo base, permite uso comercial; el dataset NICT-Tib1 se distribuye bajo CC BY 4.0 y requiere atribucion.
- Metricas no verificadas: los valores de CER/SER/SWER son declaraciones del autor con `verified: false` en el model-index.
- Sin seleccion de checkpoint: se publican los pesos finales, lo que puede no coincidir con el mejor punto de validacion.
- Licencia y atribucion: si se usa, el autor pide citar el preprint (arXiv:2610.27002) y el articulo de IEEE Access.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-nict-tib1-whisper-small-lora-r8-frac75
- Dataset NICT-Tib1 (repackaged): https://huggingface.co/datasets/billingsmoore/nict-tib1
- Coleccion Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Articulo IEEE Access: doi 10.1109/ACCESS.2026.3709206
- Corpus original NICT-Tib1 en OpenSLR (SLR158): https://www.openslr.org/158/
- Articulo del corpus (O-COCOSDA 2022): https://doi.org/10.1109/O-COCOSDA202257103.2022.9997917
- Modelo base: https://huggingface.co/openai/whisper-small
