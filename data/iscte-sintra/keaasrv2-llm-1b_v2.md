# Iscte-Sintra/KeaASRv2-LLM-1B_v2

## Resumen

KeaASRv2-LLM-1B_v2-ST-FLEURS es un modelo de reconocimiento automático del habla (ASR) para caboverdiano (`kea`, variante Santiago) desarrollado por Iscte-Sintra. Se trata de un ajuste fino completo del modelo base `omniASR_LLM_1B_v2` de Meta, que emplea la familia arquitectónica `wav2vec2_llama`: un codificador de voz seguido de un decodificador de texto Llama. A diferencia de los sistemas ASR clásicos con salida CTC, este modelo genera transcripciones de forma autorregresiva, condicionado por el identificador de idioma `kea_Latn`.

El modelo aborda un caso de baja disponibilidad de recursos: el caboverdiano cuenta con pocos datos etiquetados y una ortografía estandarizada reciente. El ajuste se realizó sobre `google/fleurs` (configuración `kea_cv`), con 2.715 grabaciones de entrenamiento (10,51 horas) y 366 de validación (1,32 horas), y una extensión de vocabulario derivada exclusivamente del texto de entrenamiento. Su relevancia radica en que demuestra que un modelo multilingüe de Meta puede adaptarse a una lengua de bajos recursos con resultados moderados en lectura de texto, aunque el rendimiento en habla espontánea sigue siendo débil.

El modelo tiene 2.281.715.328 parámetros reales (la etiqueta "1B" procede del nombre de la familia upstream), un vocabulario de 10.545 IDs de salida y se distribuye en FP32 con un tamaño de repositorio de 9,1 GB. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `wav2vec2_llama` (codificador de voz + decodificador de texto Llama), autorregresiva, no CTC |
| Parametros totales | 2.281.715.328 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio máxima de 960.000 muestras = 60 s a 16 kHz) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; no se documentan versiones GGUF, int8 ni int4) |
| Idiomas soportados | Caboverdiano (`kea`, variante Santiago, condicionamiento `kea_Latn`) |
| Licencia | Apache-2.0 (modelo); CC-BY-4.0 (dataset fuente) |
| Formato de pesos | State dictionary FP32 (formato nativo de fairseq2 / Omnilingual ASR), ~9,13 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `wav2vec2_llama` de la familia Omnilingual ASR: un codificador de voz que extrae representaciones acústicas y un decodificador de texto basado en Llama que genera la transcripción token a token de forma autorregresiva. El condicionamiento de idioma se aplica mediante `language_column_name="lang"` con `lang_embeddings_p=1.0`, activado en todos los ejemplos de entrenamiento. El vocabulario final tiene 10.545 IDs de salida y 10.546 filas de embedding de entrada (incluyendo el marcador LID). La extensión de vocabulario se construyó solo con texto de entrenamiento, con un mecanismo de respaldo de 256 tokens de bytes UTF-8; las secuencias UTF-8 inválidas se decodifican como U+FFFD.

El ajuste fino fue completo (no LoRA/QLoRA), con el extractor de características congelado según la receta upstream. Se ejecutó en una única NVIDIA A100 de 80 GB, con AdamW (betas 0,9/0,98, epsilon 1e-8, weight decay 0), LR pico de 1e-5, precisión FP32 con autocast BF16, acumulación de gradiente de 8 microbatches y batching dinámico por longitud (hasta 960.000 muestras de audio por microbatch, 60 segundos a 16 kHz). El total de actualizaciones fue de 3.000 (2.500 iniciales + 500 de continuación). La continuación se debió a que el presupuesto de tiempo se agotó en el paso 2.500 y el checkpoint guardado no incluía estado del optimizador ni del lector de datos: se reiniciaron los momentos de AdamW y el orden de datos, preservando pesos y la cola de decaimiento de LR original (de 1,3572088083e-6 a 5e-7). Es, por tanto, una continuación de pesos, no una reanudación exacta del estado de entrenamiento.

Los datos provienen de `google/fleurs` (configuración `kea_cv`, revisión fijada `70bb2e84b976b7e960aa89f1c648e09c59f894dd`), usando `raw_transcription` (no `transcription`), preservando mayúsculas, acentos, puntuación y espacios originales. No se descargó ni evaluó el split de test. La selección de checkpoint se hizo por menor WER de validación de lectura, con intervalo de 250 actualizaciones.

## Capacidades

- Reconocimiento automático del habla autorregresivo en caboverdiano (`kea`), con condicionamiento de idioma explícito (`kea_Latn`).
- Transcripción de audio mono a 16 kHz, con duración máxima de 60 segundos por segmento en entrenamiento.
- Manejo de ortografía con mayúsculas, acentos y puntuación preservados en las referencias.
- Extensión de vocabulario con respaldo de bytes UTF-8 para caracteres no vistos durante el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del audio.
- No se documenta modo thinking ni capacidades de visión o audio generativo.
- El modelo está orientado exclusivamente a la tarea ASR; no es un LLM de propósito general.

## Casos de uso

- Transcripción de lectura de textos en caboverdiano: el modelo está ajustado sobre habla leída de FLEURS y obtiene 18,08 % WER en validación de lectura, por lo que es adecuado para digitalizar locuciones leídas de forma controlada.
- Archivado y documentación de patrimonio oral: permite transcribir grabaciones de habla leída en caboverdiano para construir corpus escritos que alimenten futuros ajustes o recursos lingüísticos.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia reproducible (revisión de dataset fijada, métricas recalculadas) para medir el impacto de técnicas de adaptación en lenguas con pocos datos.
- Integración en pipelines de investigación con fairseq2/Omnilingual ASR: al compartir framework con el modelo base de Meta, se puede desplegar dentro de la misma infraestructura de inferencia y experimentación.
- Generación de subtítulos para contenido de lectura en caboverdiano: con segmentos de hasta 60 segundos y 16 kHz, encaja en flujos de subtitulado de vídeos o audios leídos.
- Base para ajustes posteriores en variedades o dominios específicos: al ser un fine-tune completo con licencia Apache-2.0, puede reentrenarse con datos adicionales de Santiago u otras variedades.
- Prototipado de asistentes de voz en caboverdiano para dominios acotados: aunque el rendimiento en habla espontánea es débil (58,72 % WER en KEA_AUDIO Santiago), puede usarse en entornos controlados de lectura o dictado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Dataset | Metrica | Valor |
|---|---|---|---|
| KeaASRv2-LLM-1B_v2-ST-FLEURS | FLEURS Kabuverdianu validation (`kea_cv`, split validation, rev. 70bb2e84) | WER (%) | 18,0758 |
| KeaASRv2-LLM-1B_v2-ST-FLEURS | FLEURS Kabuverdianu validation (`kea_cv`, split validation, rev. 70bb2e84) | CER (%) | 5,0427 |

Datos adicionales de evaluación reportados en la model card:

| Metrica | Valor |
|---|---|
| WER, validación con referencias exactas | 18,0758 % |
| CER, validación con referencias exactas | 5,0427 % |
| Ediciones de palabra / palabras de referencia | 1.379 / 7.629 |
| Ediciones de carácter / caracteres de referencia | 2.230 / 44.222 |
| Ejemplos de validación | 366 |
| Loss de validación nativo registrado | 0,4306855 |
| KEA_AUDIO Santiago validation (284 clips) | 58,7154 % WER / 30,4869 % CER |

Notas metodológicas: el WER usa palabras separadas por espacios; el CER usa puntos de código Unicode incluyendo espacios, sin minúsculas, sin eliminación de acentos, sin eliminación de puntuación y sin normalización Unicode. El campo de loss nativo de la receta se llama `CTC Loss`, pero este modelo usa entropía cruzada autorregresiva, no CTC. Los resultados son de conjuntos de desarrollo, no de test retenido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP32 ocupan aproximadamente 9,13 GB, por lo que se necesita al menos ~10-12 GB de VRAM para cargar el modelo completo en FP32, más memoria para activaciones y buffers de audio.
- GPU recomendadas: una NVIDIA A100 de 80 GB fue la hardware usada para el ajuste fino; para inferencia, GPUs con 16 GB o más (A10, L4, RTX 4080/4090) son suficientes en FP32.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más de VRAM (RTX 4080, RTX 4090, RTX 3090) en FP32; no se documentan versiones cuantizadas que reduzcan el requisito.
- Opciones de despliegue: framework Omnilingual ASR sobre fairseq2 (librería declarada `omnilingual-asr`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio max. | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeaASRv2-LLM-1B_v2-ST-FLEURS | 2.281.715.328 | 60 s (960.000 muestras a 16 kHz) | 18,08 % WER / 5,04 % CER en FLEURS kea_cv validation | Apache-2.0 | Hugging Face (Iscte-Sintra) |
| omniASR_LLM_1B_v2 (Meta, base) | Familia "1B" (no se detalla el conteo total) | No disponible | No disponible para caboverdiano en la información proporcionada | No disponible en la información proporcionada | Descarga directa desde dl.fbaipublicfiles.com |
| Otros modelos ASR para caboverdiano | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base upstream y a la ausencia de alternativas documentadas para caboverdiano.

## Limitaciones y advertencias

- El rendimiento en habla espontánea de Santiago es débil: 58,7154 % WER y 30,4869 % CER en KEA_AUDIO Santiago validation (284 clips). La etiqueta `ST` identifica Santiago como variedad de aplicación prevista, pero no implica buen rendimiento en esa variedad.
- Los resultados reportados son de conjuntos de desarrollo (validación), no de test retenido; no se descargó ni evaluó el split de test.
- Riesgo de alucinación y errores de transcripción: al ser un modelo autorregresivo, puede generar texto plausible pero incorrecto, especialmente en audio ruidoso o con acentos no representados en entrenamiento.
- Sesgo de dominio: entrenado solo con habla leída de FLEURS; no hay garantía de generalización a otros dominios, canales o estilos de habla.
- Limitación de duración: la entrada de audio en entrenamiento está limitada a 60 segundos (960.000 muestras a 16 kHz); audios más largos requieren segmentación previa.
- Cobertura lingüística restringida a caboverdiano (`kea_Latn`); no se documenta soporte multilingüe.
- Restricciones de licencia: el modelo es Apache-2.0, pero el dataset fuente `google/fleurs` es CC-BY-4.0, por lo que su uso debe respetar la atribución del dataset.
- La continuación del entrenamiento reinició los momentos de AdamW y el orden de datos, por lo que el estado final no equivale a una ejecución continua exacta de 3.000 pasos.
- El campo de loss nativo se denomina `CTC Loss` en la receta upstream, pero el modelo no usa CTC; no debe interpretarse como una métrica CTC.
- No se documentan versiones cuantizadas ni soporte en motores de inferencia populares (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue fuera de fairseq2/Omnilingual ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Iscte-Sintra/KeaASRv2-LLM-1B_v2
- Modelo base (Meta): https://dl.fbaipublicfiles.com/mms/omniASR-LLM-1B-v2.pt
- Repositorio Omnilingual ASR: https://github.com/facebookresearch/omnilingual-asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Run inicial de entrenamiento (W&B): https://wandb.ai/iscteiul/LLM-CCV-Speech
- Run de continuación final (W&B): https://wandb.ai/iscteiul/LLM-CCV-Speech/runs/9di3exgw
