# billingsmoore/tibetan-asr-tibmd-amdo-whisper-tiny

## Resumen

`tibetan-asr-tibmd-amdo-whisper-tiny` es un checkpoint de reconocimiento automático del habla (ASR) para tibetano en su variante amdo, obtenido mediante ajuste fino de `openai/whisper-tiny` sobre el subconjunto amdo del corpus TIBMD@MUC (distribuido en OpenSLR SLR124). Lo publica el investigador Jacob Moore (usuario `billingsmoore`) como material reproducible de un estudio de evaluación sobre ASR tibetano, no como modelo listo para producción.

El modelo tiene 37,76 millones de parámetros y hereda la arquitectura encoder-decoder Transformer de Whisper Tiny, con el mismo vocabulario y extractor de características del modelo base. Su interés radica en que el tibetano es un idioma de bajos recursos con muy pocos modelos ASR públicos, y este checkpoint aporta métricas de referencia (CER 0,1741 y SER 0,2919 sobre el conjunto de test del propio corpus) junto con una metodología de evaluación multigranular publicada en arXiv y en IEEE Access.

El autor lo describe explícitamente como un checkpoint de investigación: se entrenó con un presupuesto fijo y sin selección de checkpoint, y se publica para que los resultados del estudio puedan verificarse y reproducirse. Cualquier uso fuera del conjunto de evaluación original debe validarse primero con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Tiny (encoder-decoder Transformer) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no confirmado en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tibetano (`bo`), variante amdo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-tiny`, un encoder-decoder Transformer con 37,76 millones de parámetros. No se modifican ni el extractor de características ni el tokenizer del modelo base, por lo que el checkpoint no incluye processor propio y debe cargarse con `WhisperProcessor.from_pretrained("openai/whisper-tiny", language="bo", task="transcribe")`. La tarea configurada es transcripción (`transcribe`) en idioma tibetano.

El ajuste fino se realizó en dominio sobre el subconjunto amdo de TIBMD@MUC, corpus recogido por el grupo de Yue Zhao en la Universidad de Minzu de China y distribuido en OpenSLR SLR124 bajo licencia CC BY-SA 4.0. El entrenamiento se ejecutó con un presupuesto fijo y se publicaron los pesos finales sin selección de checkpoint. El estudio asociado (arXiv:2610.27002) evalúa la adaptación a cinco subconjuntos del corpus (amdo, kham, lhasa y shigatse) y un ablation de rango LoRA frente a volumen de datos. La evaluación se hizo con decodificación greedy y un máximo de 444 tokens nuevos, sobre un split de test speaker-disjoint de 4134 enunciados.

## Capacidades

- Transcripción de voz a texto en tibetano amdo (script tibetano) mediante la API de `transformers`.
- Reconocimiento de habla en un único idioma (`bo`), heredado del ajuste fino específico.
- Decodificación greedy con control de longitud (hasta 444 tokens nuevos en la evaluación del autor).
- Compatible con el pipeline `automatic-speech-recognition` de Hugging Face y con endpoints compatibles.
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni modo de razonamiento: es un modelo ASR puro.
- No se documentan capacidades multilingües más allá del tibetano amdo.

## Casos de uso

- Transcripción de grabaciones de campo en tibetano amdo: el modelo puede procesar audio de investigación lingüística o etnográfica y devolver texto en script tibetano, útil como paso inicial de anotación que después se revisa manualmente.
- Evaluación comparativa de ASR de bajos recursos: sirve como línea base reproducible frente a otros checkpoints tibetanos, gracias a sus métricas publicadas sobre TIBMD@MUC amdo.
- Prototipado de sistemas de subtitulado para contenido en tibetano amdo: con 37,76 M de parámetros el modelo es lo bastante ligero para ejecutarse en CPU o GPU modesta durante pruebas de concepto.
- Investigación en métricas de evaluación ASR: el checkpoint acompaña a un estudio sobre BoTok-SWER y BERT-SWER, por lo que es adecuado para reproducir y extender esos análisis.
- Generación de transcripciones preliminares para corpus de entrenamiento: las salidas pueden servir como pseudoetiquetas para filtrar y ampliar datasets de tibetano, siempre con verificación humana.
- Integración en pipelines de `transformers` para experimentos de adaptación de dominio: al cargar el processor desde `openai/whisper-tiny`, se puede reutilizar el flujo estándar de Whisper para comparar ajustes finos sobre otros subconjuntos del corpus.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de TIBMD@MUC (subconjunto amdo, 4134 enunciados, speaker-disjoint, micro-promediados, decodificación greedy con máximo de 444 tokens nuevos). No están verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| CER | 0,1741 |
| SER | 0,2919 |
| BoTok-SWER (Segmented WER) | 0,4086 |
| BERT-SWER | 0,4715 |
| PER (Phonological Error Rate) | 0,1349 |

No se han publicado en la información disponible resultados comparativos con otros modelos en la misma tabla de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (37,76 M de parámetros, unos 151 MB de pesos) y del orden de 0,3 GB en el repositorio completo; el consumo real depende del búfer de audio de 30 s de Whisper.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo con holgura.
- Cabe en GPU consumer y en CPU: el tamaño del checkpoint (0,3 GB en el Hub) permite inferencia en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` (flujo nativo documentado por el autor), endpoints compatibles de Hugging Face; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `billingsmoore/tibetan-asr-tibmd-amdo-whisper-tiny` | 37,76 M | no disponible | CER 0,1741 / SER 0,2919 en TIBMD@MUC amdo | Apache 2.0 | Hugging Face, 18 descargas |
| `openai/whisper-tiny` (base) | 39 M aprox. | no disponible | no disponible para tibetano amdo en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Otros checkpoints de la colección Tibetan ASR de `billingsmoore` | no disponible | no disponible | no disponible | no disponible | Hugging Face (coleccion Tibetan ASR) |

La comparativa se limita al modelo base y a la colección del mismo autor, ya que no se han encontrado en la información proporcionada otros modelos ASR públicos para tibetano amdo con métricas comparables.

## Limitaciones y advertencias

- Checkpoint de investigación, no modelo de producción: el autor advierte explícitamente que se entrenó para un estudio de evaluación y benchmarking y que no es el mejor modelo ASR tibetano disponible.
- Entrenado con presupuesto fijo y sin selección de checkpoint, por lo que los pesos publicados son los finales del entrenamiento, no los mejores.
- Rendimiento dependiente del dominio: las métricas corresponden al propio conjunto de test de TIBMD@MUC amdo; se esperan más errores con otros hablantes, dialectos o condiciones de grabación.
- Cobertura lingüística limitada a tibetano amdo; no se documenta rendimiento en kham, lhasa, shigatse ni otros dialectos en este checkpoint.
- Riesgo de alucinación propio de Whisper en segmentos de silencio o audio ruidoso; no se documentan mitigaciones específicas.
- Sesgos: no se documentan análisis de sesgo por hablante, género o edad en la información disponible.
- Restricciones de licencia: el modelo es Apache 2.0, pero el corpus de entrenamiento TIBMD@MUC se distribuye bajo CC BY-SA 4.0, lo que puede afectar a la redistribución de datos derivados.
- El checkpoint no incluye processor; es obligatorio cargarlo desde `openai/whisper-tiny` para que la inferencia funcione correctamente.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billingsmoore/tibetan-asr-tibmd-amdo-whisper-tiny
- Colección Tibetan ASR: https://huggingface.co/collections/billingsmoore/tibetan-asr-6b297ea763ed64dff0417ab2
- Preprint arXiv:2610.27002: https://arxiv.org/abs/2610.27002
- Paper IEEE Access (doi:10.1109/ACCESS.2026.3709206): https://doi.org/10.1109/ACCESS.2026.3709206
- Corpus TIBMD@MUC en OpenSLR SLR124: https://openslr.org/124/
- Modelo base: https://huggingface.co/openai/whisper-tiny
