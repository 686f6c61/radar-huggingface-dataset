# Kashif786/raor-cf-checkpoints

## Resumen

`Kashif786/raor-cf-checkpoints` es un repositorio de artefactos de investigación que reúne 72 checkpoints ya entrenados (paso `step_2000`) de XLM-R Base y mBERT, orientados al estudio del olvido catastrófico (catastrophic forgetting) durante el preentrenamiento continuado (continued pretraining) multilingüe. Lo desarrollan Kashif Ali Turk y la Dra. Tafseer Ahmed (C-RAAT, Mohammad Ali Jinnah University, Karachi) y se publica bajo licencia Apache 2.0.

El paquete cubre 8 idiomas (sindhi, urdu, hindi, marathi, nepali, árabe, persa y pastún) en 4 condiciones experimentales (`C1`, `C1b`, `C2`, `C3`) más checkpoints de replay balanceado al 5 % y 10 %. No es un modelo generativo: son modelos de tipo encoder enmascarado (`AutoModelForMaskedLM`) pensados para análisis de retención y transferencia entre escrituras, acompañados de scripts de verificación sin GPU, un notebook de Colab y JSONs con métricas crudas de 120 ejecuciones.

Su relevancia es metodológica: permite reproducir y auditar cómo el ajuste continuado en una lengua de bajos recursos (por ejemplo, sindhi) degrada o preserva el rendimiento en otras lenguas y escrituras, y compara variantes como congelar embeddings o ampliar el vocabulario con 10 000 tokens nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R Base y mBERT), enmascarado tipo MLM |
| Parametros totales | XLM-R Base: ~278 M (estándar); mBERT 12L: ~178 M (estándar). No se indica el recuento exacto en la ficha |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del backbone; XLM-R Base admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | 8 idiomas de entrenamiento continuado: sindhi, urdu, hindi, marathi, nepali, árabe, persa y pastún; el backbone XLM-R/mBERT cubre además sus idiomas originales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 77,9 GB con 72 subcarpetas) |

## Arquitectura y entrenamiento

Los checkpoints derivan de dos backbones encoder: `FacebookAI/xlm-roberta-base` (XLM-R Base) y `google-bert/bert-base-multilingual-cased` (mBERT, 12 capas). Sobre ellos se aplica preentrenamiento continuado enmascarado (MLM) por idioma, con cuatro condiciones experimentales: `C1` (Base + CPT estándar), `C1b` (Base + embeddings congelados), `C2` (ampliación de vocabulario con 10 000 tokens nuevos, sin congelar) y `C3` (ampliación de vocabulario con embeddings antiguos congelados). Además se incluyen variantes de replay balanceado al 5 % y al 10 % para hindi y sindhi en ambos backbones.

El objetivo experimental es medir el olvido catastrófico y la transferencia entre escrituras (árabe-persa-urdu frente a devanagari y otras). El repositorio incluye el script `analysis/analyze_and_verify.py` para verificación sin GPU, el notebook `analysis/Dr_Tafseer_Interactive_Analysis.ipynb` y los JSON de resumen en `analysis/data/` de las 120 ejecuciones. También se documentan ejecuciones de decodificadores Gemma-3 (270 M, 1 B y 4 B) en hindi evaluadas en memoria, cuyas métricas crudas y muestras de generación libre urdu→hindi (paso 0 frente a paso 500) están archivadas en `analysis/data/decoder_gemma3/GEMMA3_3SCALE_DECODER_SUMMARY.json`. Los datos de entrenamiento provienen de los corpus asociados `Kashif786/multilingual-cf-cpt-10lang` y `Kashif786/sindhi-gold-corpus-mlm`; no se detalla el número total de tokens ni la composición exacta del dataset en la información disponible.

## Capacidades

- Representaciones contextuales multilingües mediante MLM enmascarado (relleno de tokens `[MASK]`), no generación autoregresiva.
- Evaluación de retención y olvido catastrófico entre 8 idiomas y varias escrituras (árabe, devanagari, etc.).
- Comparación controlada de estrategias de mitigación: congelación de embeddings, ampliación de vocabulario y replay de datos.
- Extracción de embeddings de frase o token para tareas descendentes (clasificación, NER, similitud) tras fine-tuning.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo instructivo.
- No dispone de modo de pensamiento ni capacidades de visión o audio.
- Los checkpoints de decodificador Gemma-3 mencionados en la ficha se evaluaron solo en memoria y no se distribuyen como pesos en este repositorio.

## Casos de uso

- Investigación sobre olvido catastrófico: cargar pares de checkpoints (`xlmr/hindi_c1` frente a `xlmr/hindi_replay10`) y medir la caída de precisión en tareas MLM o de clasificación en lenguas no objetivo para cuantificar el efecto del replay.
- Análisis de transferencia entre escrituras: comparar `xlmr/urdu_c1` con `xlmr/sindhi_c1` en un conjunto de prueba compartido para estudiar si el ajuste en una escritura árabe beneficia o perjudica a las demás.
- Estudio de expansión de vocabulario: evaluar `xlmr/hindi_ext10k_c2` frente a `xlmr/hindi_ext10k_c3` para determinar si congelar los embeddings antiguos reduce la degradación en lenguas originales del backbone.
- Reproducción de experimentos: ejecutar `analysis/analyze_and_verify.py` sin GPU para validar métricas publicadas y regenerar los JSON de resumen de las 120 ejecuciones.
- Punto de partida para fine-tuning en lenguas de bajos recursos: usar `xlmr/sindhi_c1` o `mbert/sindhi_c1` como inicialización para tareas descendentes en sindhi (clasificación de texto, NER) cuando no se dispone de un modelo específico.
- Auditoría docente o de revisión por pares: el notebook de Colab permite inspeccionar curvas de retención y muestras cualitativas sin infraestructura dedicada.
- Línea base para comparativas con decodificadores: los JSON de Gemma-3 en hindi permiten contrastar el comportamiento de encoders y decodificadores bajo el mismo protocolo de preentrenamiento continuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha menciona métricas crudas de 120 ejecuciones en `analysis/data/`, pero no se incluyen valores numéricos (por ejemplo, MMLU, HumanEval o perplejidad) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: un checkpoint XLM-R Base (~278 M de parámetros) ocupa aproximadamente 1,1 GB en fp32 y unos 560 MB en fp16; mBERT (~178 M) ronda 710 MB en fp32 y 355 MB en fp16. Los valores son estimaciones basadas en el tamaño estándar de los backbones, no en datos de la ficha.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia de un checkpoint individual; para fine-tuning se recomienda una RTX 3090/4090 (24 GB) o una A100/H100 si se procesan lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1660, RTX 3060 o superiores, siempre que se cargue un único subdirectorio.
- Opciones de despliegue: `transformers` con `AutoModelForMaskedLM` y `AutoTokenizer` indicando `subfolder`; también es posible exportar a ONNX o usar `optimum` para inferencia optimizada. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son adecuadas para un encoder MLM.
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 77,9 GB; conviene descargar solo la subcarpeta necesaria mediante `subfolder` o descarga selectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Kashif786/raor-cf-checkpoints` (XLM-R Base) | ~278 M (estándar) | no disponible (hasta 512 en el backbone) | Encoder MLM multilingüe con CPT | Apache 2.0 | Hugging Face, 72 subcarpetas |
| `FacebookAI/xlm-roberta-base` | ~278 M | 512 tokens | Encoder MLM multilingüe | MIT | Hugging Face |
| `google-bert/bert-base-multilingual-cased` | ~178 M | 512 tokens | Encoder MLM multilingüe | Apache 2.0 | Hugging Face |
| `Kashif786/multilingual-cf-cpt-10lang` (dataset) | no aplica | no aplica | Corpus de preentrenamiento continuado | no disponible en la ficha | Hugging Face |

La comparativa se limita a los backbones de origen y al corpus asociado; no se dispone de datos de rendimiento para contrastar con alternativas específicas de sindhi o urdu.

## Limitaciones y advertencias

- No es un modelo generativo ni instructivo: no debe esperarse diálogo, razonamiento ni tool calling.
- Los checkpoints son artefactos de investigación en paso 2000; no se documenta su convergencia ni su idoneidad para producción sin fine-tuning adicional.
- La ficha no detalla la composición de los datos de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones MLM sesgadas hacia los corpus de CPT, que pueden estar desequilibrados por idioma.
- La licencia Apache 2.0 permite uso comercial, pero los corpus asociados tienen licencia no especificada en la información disponible; conviene verificar antes de reutilizarlos.
- El repositorio pesa 77,9 GB y contiene 72 subcarpetas; descargar el conjunto completo es costoso y probablemente innecesario.
- Los resultados de Gemma-3 mencionados corresponden a ejecuciones en memoria sin pesos publicados, por lo que no son reproducibles directamente desde este repositorio.
- No se han publicado métricas de benchmarks en la información disponible, lo que impide validar afirmaciones de rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Kashif786/raor-cf-checkpoints
- Corpus multilingüe asociado: https://huggingface.co/datasets/Kashif786/multilingual-cf-cpt-10lang
- Corpus sindhi: https://huggingface.co/datasets/Kashif786/sindhi-gold-corpus-mlm
- Backbone XLM-R Base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Backbone mBERT: https://huggingface.co/google-bert/bert-base-multilingual-cased
