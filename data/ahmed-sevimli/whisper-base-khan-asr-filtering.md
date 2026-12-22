# ahmed-sevimli/whisper-base-khan-asr-filtering

## Resumen

Repositorio experimental que agrupa nueve checkpoints de `openai/whisper-base` ajustados para reconocimiento automático del habla (ASR) en turco, fruto de un proyecto académico (BLG 607 Data Mining) sobre filtrado de transcripciones ruidosas en el corpus `ysdede/khanacademy-turkish`. El objetivo no es tanto maximizar el rendimiento como comparar estrategias de selección de datos (conjunto completo, subconjunto estratificado al 70 % por CER bajo y subconjunto aleatorio estratificado al 70 %) bajo un presupuesto de entrenamiento idéntico de 1000 pasos.

Los tres brazos se entrenaron con tres semillas cada uno (42, 43 y 44), lo que permite estimar la variabilidad del ajuste. Los resultados muestran que el filtrado por CER reduce el WER en el conjunto de evaluación específico de Khan Academy (`ka_gold`) de 24,48 % a 19,94 %, mientras que en un conjunto externo (`FLEURS-tr`) el modelo base sin ajustar obtiene mejor WER (30,98 % frente a 32,39–33,27 %), lo que sugiere un sobreajuste al dominio de entrenamiento.

Es relevante para desarrolladores e investigadores interesados en calidad de datos para ASR de bajo recurso, en técnicas de filtrado de etiquetas ruidosas mediante un modelo maestro (`large-v2`) y en la reproducibilidad de experimentos con múltiples semillas. El tamaño de cada checkpoint es el propio de Whisper-base (unos 74 M de parámetros), aunque el repositorio completo ocupa 2,6 GB por contener los nueve checkpoints y los ficheros del procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, `WhisperForConditionalGeneration`) |
| Parametros totales | ~74 M (heredados de `openai/whisper-base`; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-base procesa ventanas de audio de 30 s; no se indica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en fp16/bf16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | turco (`tr`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors` en cada subcarpeta de brazo/semilla) |

## Arquitectura y entrenamiento

Se parte de `openai/whisper-base`, un transformer encoder-decoder con 74 M de parámetros, ajustado con `language="turkish"`, `task="transcribe"` y `forced_decoder_ids` limpiados. El ajuste se realizó durante 1000 pasos de optimizador con batch 8 × grad-accum 2, learning rate 1e-5, warmup de 50 pasos, precisión fp16 y una GPU T4, con los mismos conjuntos de evaluación y ajustes de decodificación para todos los brazos.

Los tres brazos comparan estrategias de selección sobre `ysdede/khanacademy-turkish`:

- `full`: todos los datos de entrenamiento (2064 enunciados, 6,00 h).
- `sf70`: selección estratificada por duración, conservando el 70 % con menor CER según `large-v2` (≈1444 enunciados, 4,17–4,20 h).
- `sr70`: selección aleatoria estratificada por duración del 70 %, emparejada por semilla (≈1444 enunciados, 4,17–4,20 h).

Cada brazo se entrenó con las semillas 42, 43 y 44, generando nueve checkpoints. El brazo `sfb70` no se entrenó por separado porque el mejor detector (`large-v2`, sin penalización de borde) seleccionó la misma lista de conservación que `sf70`. Los checkpoints `sf70_s42` y `sr70_s42` provienen de la ejecución del 6 de diciembre de 2026; los otros siete se reentrenaron el 21 de diciembre de 2026 con los mismos ajustes.

## Capacidades

- Reconocimiento automático del habla en turco a partir de audio mono a 16 kHz.
- Transcripción con decodificación forzada a idioma turco y tarea `transcribe`.
- Generación de texto asociada a la transcripción (salida de tokens de Whisper).
- No se documentan capacidades de visión, audio más allá de ASR, tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No se documenta soporte multilingüe más allá del turco en estos checkpoints.

## Casos de uso

- Evaluación de estrategias de filtrado de datos para ASR: usar los nueve checkpoints para comparar `sf70`, `sr70` y `full` bajo el mismo presupuesto de pasos y estimar la varianza entre semillas, útil para decidir si merece la pena filtrar etiquetas ruidosas en un corpus propio.
- Transcripción de contenido educativo en turco de dominio Khan Academy: los checkpoints `sf70` y `full` reducen el WER en `ka_gold` a ~19,9 % frente al 24,48 % del modelo base, por lo que son adecuados para transcribir material similar al del corpus de entrenamiento.
- Construcción de un pipeline de limpieza de etiquetas: emplear un modelo maestro (`large-v2`) para puntuar transcripciones por CER y conservar el 70 % de menor error por bin de duración, replicando el procedimiento de `sf70` en otros corpus.
- Investigación reproducible en ASR de bajo recurso: los tres brazos con tres semillas permiten calcular intervalos de confianza y comparaciones bootstrap (ficheros `final_bootstrap.csv` y `hyps_v3.json` citados en la model card).
- Prototipado en entornos con recursos limitados: al ser Whisper-base (~74 M de parámetros), cabe en GPU de consumo y en CPU para pruebas rápidas de transcripción en turco.
- Línea base para comparativas de ajuste fino: usar `sf70_s42` o `full_s42` como referencia frente a modelos Whisper más grandes o a otros esquemas de selección de datos.
- Docencia y proyectos académicos de minería de datos: el repositorio documenta el diseño experimental, la selección de datos y los resultados, lo que facilita reproducir el experimento en un curso.

## Benchmarks y rendimiento

Resultados en porcentaje (media ± desviación estándar muestral sobre las semillas 42/43/44; el zero-shot es una única ejecución). Se reportan WER y CER conjuntamente.

| Brazo | FLEURS-tr WER | FLEURS-tr CER | ka_gold WER | ka_gold CER |
|---|---:|---:|---:|---:|
| zero_shot | 30,98 | 7,97 | 24,48 | 7,62 |
| `sf70` | 32,85 ± 0,27 | 8,24 ± 0,16 | 19,94 ± 0,10 | 4,52 ± 0,06 |
| `sr70` | 33,27 ± 0,32 | 8,40 ± 0,15 | 21,49 ± 0,21 | 4,97 ± 0,15 |
| `full` | 32,39 ± 0,20 | 8,09 ± 0,07 | 19,87 ± 0,31 | 4,46 ± 0,06 |

- `fleurs_tr`: subconjunto de test de 500 frases de `google/fleurs` (`tr_tr`).
- `ka_gold`: subconjunto gold de 121 frases revisadas manualmente del split de hold-out de Khan Academy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de Whisper-base (~74 M de parámetros) el peso en fp16 ronda los 150 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una T4. Para inferencia, cualquier GPU con al menos unos pocos GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060, RTX 4090 o similares; no se aportan mediciones concretas.
- Opciones de despliegue: la model card solo documenta `transformers` (`WhisperProcessor` + `WhisperForConditionalGeneration`) y la descarga con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (ka_gold WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ahmed-sevimli/whisper-base-khan-asr-filtering` (sf70) | ~74 M | no disponible | 19,94 ± 0,10 | MIT | Hugging Face |
| `openai/whisper-base` (zero-shot) | ~74 M | no disponible | 24,48 | MIT | Hugging Face |
| `openai/whisper-large-v2` (detector usado en el filtrado) | ~1550 M | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos comparativos con otros modelos ajustados en turco en la información proporcionada.

## Limitaciones y advertencias

- El ajuste empeora el WER en `FLEURS-tr` respecto al modelo base (30,98 % → 32,39–33,27 %), lo que indica sobreajuste al dominio de Khan Academy y poca generalización fuera de él.
- El conjunto de evaluación `ka_gold` tiene solo 121 frases, por lo que las diferencias entre brazos deben interpretarse con cautela.
- El modelo solo está ajustado para turco; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinación propio de Whisper en segmentos de audio con ruido, silencios o habla no turca; no se documentan medidas específicas para mitigarlo.
- Los checkpoints `sf70_s42` y `sr70_s42` provienen de una ejecución distinta (6 de diciembre de 2026) a la de los otros siete (21 de diciembre de 2026), aunque con los mismos ajustes; conviene tenerlo en cuenta en comparaciones finas.
- El repositorio ocupa 2,6 GB por incluir nueve checkpoints; para producción conviene descargar solo la subcarpeta del brazo/semilla deseado.
- La licencia MIT del modelo base se mantiene en los pesos ajustados, por lo que el uso comercial está permitido, pero no se ofrecen garantías ni soporte.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los dos conjuntos citados.

## Enlaces

- Hugging Face: https://huggingface.co/ahmed-sevimli/whisper-base-khan-asr-filtering
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ysdede/khanacademy-turkish
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
