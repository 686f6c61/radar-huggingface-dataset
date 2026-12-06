# balllvin/Marauder-Sentiment-Decision-v1

## Resumen

Marauder-Sentiment-Decision-v1 es un encoder bidireccional compacto desarrollado por el usuario balllvin, afinado a partir de `answerdotai/ModernBERT-base` (aproximadamente 149,6 millones de parametros). Esta especializado en una unica tarea de clasificacion de texto: determinar la postura y el tono personales del autor de un post financiero, etiquetandolo como bajista (-1), neutral (0) o alcista (+1), en lugar de evaluar el impacto de mercado implicito del titular. Cubre 12 sectores macro y de renta variable.

El modelo resuelve un problema concreto y mal atendido por los clasificadores de sentimiento genericos: distinguir un titular factual de una reaccion subjetiva del autor. Segun la model card, los modelos generalistas tienden a clasificar titulares neutros como direccionales entre el 67 % y el 75 % de las veces, mientras que este modelo se entrena explicitamente con pares de contraste entre titular desnudo y reaccion. La longitud maxima de secuencia es de 256 tokens y el idioma soportado es unicamente el ingles.

Es relevante por su enfoque de destilacion y calibracion: emplea el modelo profesor `BSD-1.0-Flash` para adjudicar etiquetas sobre datos historicos y reduce el peso del vocabulario consensuado para que el 86,5 % de la masa de gradiente provenga de adjudicaciones puras de postura. Se distribuye con pesos en safetensors y una implementacion nativa en MLX optimizada para Apple Silicon, con un rendimiento declarado de 581,8 posts por segundo en FP16 sobre un M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (ModernBERT) |
| Parametros totales | 149.607.171 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | FP16 y INT8 (via MLX); BF16 en PyTorch |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); compatible con transformers/PyTorch |
| Tarea | Clasificacion de texto (3 clases: -1, 0, +1) |
| Modelo base | answerdotai/ModernBERT-base |
| Modelo profesor | balllvin/BS-D-1.0-Flash |
| Tamano del repo | 0,6 GB |
| Libreria | MLX |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder bidireccional de tipo transformer con atencion lineal y sesgo rotatorio, afinado como clasificador de secuencias de tres clases. La cabeza de clasificacion se entrena sobre entradas con un prefijo normalizado de la forma `Sector: {SECTOR} | {texto limpio}`, donde se eliminan menciones y URLs pero se preservan cashtags, numeros, porcentajes, emojis y jerga.

El pipeline de entrenamiento se apoya en el modelo profesor `BSD-1.0-Flash`, validado al 97,22 % (70/72) sobre el conjunto adversarial `gold_stance_72`. Los conjuntos de datos se dividen sin fuga temporal: entrenamiento con fecha menor o igual a 2026-09-19, y calibracion y evaluacion con fecha posterior. El conjunto de entrenamiento `train_stance_v3_refined` contiene 39.548 filas, de las cuales 4.448 son adjudicaciones del profesor sobre casos dificiles, 600 pares de contraste titular-reaccion y 34.500 filas de regularizacion por consenso historico. Tras diagnosticar errores de calibracion iniciales, el peso del consenso se redujo de 0,45 a 0,08. La calibracion de temperatura se ajusta con `T = 0,947526` sobre 600 posts, y la seleccion del mejor checkpoint se hace por macro-F1. No se menciona uso de RLHF ni DPO; el ajuste es supervisado con destilacion del profesor.

## Capacidades

- Clasificacion de sentimiento financiero en tres clases segun la postura del autor, no el impacto del titular.
- Distincion entre titular factual (neutral) y reaccion subjetiva (alcista o bajista), incluyendo sarcasmo, critica y entusiasmo.
- Interpretacion de emojis direccionales (cohete, fuego, calavera, grafico descendente) y jerga financiera.
- Procesamiento de cashtags, cifras, porcentajes y enlaces normalizados.
- Cobertura de 12 sectores macro y de renta variable mediante prefijo de sector.
- Salida calibrada con probabilidades ajustadas por temperatura.
- Inferencia nativa en MLX con compilacion por buckets para alto throughput en Apple Silicon.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Analisis de sentimiento en tiempo real de X (Twitter) financiero: el modelo clasifica posts por sector y postura del autor, con throughput de 581,8 posts por segundo en FP16 sobre M5 Pro, adecuado para ingesta continua de streams.
- Filtrado de titulares frente a opiniones en agregadores de noticias: permite separar informacion factual de reacciones subjetivas, evitando el sesgo de los clasificadores genericos que marcan titulares neutros como direccionales.
- Senal de sentimiento para estrategias cuantitativas: la etiqueta de postura del autor y su probabilidad calibrada pueden alimentar modelos de senal de trading a corto plazo por sector.
- Monitorizacion de reputacion y narrativa de marca: detecta tono bajista o critico hacia empresas o sectores concretos en conversaciones sociales.
- Investigacion academica sobre comportamiento de inversores: la rubrica de postura del autor permite etiquetar corpus historicos con criterios consistentes y auditables.
- Moderacion y priorizacion de contenido en foros financieros: clasifica posts por tono y sector para enrutar o priorizar revision.
- Enriquecimiento de datasets de entrenamiento: sirve como etiquetador automatico de postura para generar datos de ajuste en modelos de mayor tamano.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto `stance_v3`:

| Modelo | Precision / F1 heldout | temporal_ood | hard_disagreement | live_xapi_anon | gold_stance_72 | Bare pos/neg |
|---|---|---|---|---|---|---|
| d1-omni-600M (MLX 8-bit) | 0,4875 / 0,4846 | 0,5400 | 0,3825 | 0,5541 | 0,7222 / 0,6822 | 0,2500 / 0,3333 |
| ettin-encoder-32m | 0,5972 / 0,5964 | 0,6067 | 0,5850 | 0,5924 | 0,8194 / 0,8073 | 0,5833 / 0,5000 |
| ettin-encoder-68m | 0,6258 / 0,6238 | 0,6267 | 0,6350 | 0,5987 | 0,8333 / 0,8313 | 0,7500 / 0,6667 |
| ModernBERT-base sin refinar | 0,6448 / 0,6423 | 0,6583 | 0,6350 | 0,6178 | 0,8750 / 0,8737 | 0,7500 / 0,7500 |
| Marauder (MLX FP16) | 0,6863 / 0,6740 | 0,7100 | 0,6675 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |
| Marauder (MLX INT8) | 0,6897 / 0,6783 | 0,7150 | 0,6700 | 0,6433 | 0,9583 / 0,9582 | 1,0000 / 1,0000 |

Rendimiento en Apple M5 Pro (64 GB):

| Runtime | Carga | Throughput heldout | Lote 18 | Lote 128 |
|---|---|---|---|---|
| MLX FP16 (mx.compile) | 0,160 s | 581,8 posts/s | 71,64 ms | 291,65 ms |
| MLX INT8 (mx.compile) | 0,171 s | 557,2 posts/s | 74,46 ms | 310,53 ms |
| PyTorch MPS FP16 | 0,239 s | 131,9 posts/s | 121,24 ms | 915,16 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en FP16 y 0,15 GB en INT8, dado el tamano de 149,6 M de parametros.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060 en adelante) e incluso en CPU para lotes moderados.
- GPU recomendadas: no requiere GPU de datacenter; funciona en Apple Silicon (M1 en adelante) con MLX y en cualquier GPU NVIDIA o AMD con PyTorch.
- Opciones de despliegue: MLX nativo (recomendado en Apple Silicon), PyTorch con transformers, exportacion a ONNX no documentada.
- Latencia y throughput: 581,8 posts/s en FP16 y 557,2 posts/s en INT8 sobre M5 Pro; 131,9 posts/s en PyTorch MPS FP16.
- Paridad numerica frente a PyTorch: diferencia maxima de probabilidad de 0,000246 en FP16 y 0,002647 en INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Heldout acc/F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Marauder-Sentiment-Decision-v1 | 149,6 M | 256 | 0,6863 / 0,6740 | Apache 2.0 | Hugging Face |
| ModernBERT-base sin refinar | ~149 M | 8192 | 0,6448 / 0,6423 | Apache 2.0 | Hugging Face |
| ettin-encoder-68m | 68 M | 8192 | 0,6258 / 0,6238 | Apache 2.0 | Hugging Face |
| ettin-encoder-32m | 32 M | 8192 | 0,5972 / 0,5964 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos reportados en la model card; no se dispone de datos de otros clasificadores de sentimiento financiero en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- Ventana de contexto de 256 tokens, insuficiente para posts o documentos largos.
- El modelo clasifica la postura del autor, no el impacto de mercado; un uso incorrecto de la etiqueta como senal de precio puede inducir a error.
- Riesgo de alucinacion de etiqueta en dominios alejados de los 12 sectores cubiertos o en jerga no vista durante el entrenamiento.
- El rendimiento en `live_xapi_anon` (0,6433) es notablemente inferior al de los conjuntos controlados, lo que sugiere degradacion en datos reales anonimos.
- La calibracion por temperatura se ajusto sobre un conjunto temporal concreto; puede requerir recalibracion en otros periodos.
- Dependencia de un modelo profesor propietario del mismo autor (`BSD-1.0-Flash`) para la generacion de etiquetas, lo que limita la reproducibilidad completa del pipeline.
- Sin descargas ni validacion externa en el momento de la consulta; el modelo es muy reciente y no ha sido auditado por terceros.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de exactitud en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/balllvin/Marauder-Sentiment-Decision-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Modelo profesor: https://huggingface.co/balllvin/BS-D-1.0-Flash
- Modelo comparado ettin-encoder-68m: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Modelo comparado ettin-encoder-32m: https://huggingface.co/jhu-clsp/ettin-encoder-32m
