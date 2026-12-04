# cooler8/Gemma-4-yejintuning7

## Resumen

Gemma-4-yejintuning7 es un modelo multimodal de tipo image-text-to-text publicado por el usuario cooler8 en Hugging Face, construido mediante una receta de "cria quirurgica" (surgical breeding) de capas sobre la familia Gemma 4. El modelo parte de VIDraft/JGOS-31B-Think, FINAL-Bench/JGOS-31B-Citizen-R, VIDraft/JGOS-31B-VID y google/gemma-4-31B-it, y su objetivo declarado es superar el umbral de 0,660 en el indice kai5 (Common-5) manteniendose por debajo de los 30.000 millones de parametros. El recuento exacto de parametros es 29.901.352.796, es decir, 29,9014B, justo por debajo de la frontera de 30B.

La relevancia del modelo reside en su enfoque de optimizacion agresiva: injerta un 25% de las capas superiores de JGOS-31B-Citizen-R en las capas L34-L59 de JGOS-31B-Think, aplica una compresion FP8 dinamica mediante Cholesky-Wanda en float64 y anade adaptadores de mezcla por capas con rampa coseno. El resultado es un modelo de menos de 30B con licencia Apache 2.0 que compite en benchmarks coreanos (KMMLU-Pro, CLIcK, Ko-MuSR, Com2, KoBALT) con modelos de mayor tamano.

El modelo esta orientado principalmente al coreano y al ingles, con soporte multimodal imagen-texto declarado en el pipeline, aunque la model card indica que el uso recomendado es solo texto (limit_mm_per_prompt con image, video y audio a 0). Se distribuye en formato safetensors cuantizado FP8 en 7 shards, con un tamano de repositorio de 31,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4) con 60 capas de texto y 2 capas de vision |
| Parametros totales | 29.901.352.796 (29,9014B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso configura max_model_len=8192) |
| Tipos de cuantizacion | FP8_DYNAMIC (compressed-tensors); pesos en safetensors |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (7 shards, 31,39 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Gemma 4, con 60 capas de transformer de texto preservadas integramente (sin eliminacion de capas) y 2 capas en el modulo de vision. La receta de entrenamiento combina varias tecnicas propietarias: un injerto selectivo de capas (surgical layer breed) en el que las capas L0-L33 se mantienen 100% de JGOS-31B-Think, las capas L34-L41 aplican una rampa coseno y las capas L42-L59 mezclan un 75% de Think con un 25% de Citizen-R. Posteriormente se aplica una compresion Multi-Ridge Cholesky-Wanda en float64 que ajusta el intermediate_size a 20608 sobre 86.302 tokens coreanos balanceados por licencia.

Sobre esa base se anaden adaptadores de rampa coseno por capas (Cosine Layer-Selective Ramp): L0-L31 reciben 1,05x de v4R2B (coreano nativo al 100%), L32-L39 una mezcla coseno y L40-L59 una combinacion 0,50x v4A + 0,35x v4B (v4C_soup_5050). La model card declara verificacion de contaminacion cero contra un indice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks de evaluacion. No se especifica el volumen total de tokens de entrenamiento ni si se aplico RLHF o DPO mas alla de la mencion a "anchored-DPO" en las etiquetas.

## Capacidades

- Generacion de texto y razonamiento en coreano e ingles, con enfasis en conocimiento coreano (KMMLU-Pro, CLIcK).
- Razonamiento multietapa (multi-step reasoning) evaluado mediante Ko-MuSR y Multi-Marker-600.
- Capacidades matematicas y STEM, evaluadas en Hard-STEM-500.
- Seguimiento de instrucciones (IFEval-Ko) y formato de respuesta estricto.
- Procesamiento de imagen-texto declarado por el pipeline (image-text-to-text), aunque el ejemplo de uso desactiva explicitamente image, video y audio.
- Modo thinking configurable mediante etiquetas think: la plantilla de chat fija enable_thinking=false por defecto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Multilingue limitado a coreano e ingles.

## Casos de uso

- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 8192 tokens (segun el ejemplo de configuracion) y un rendimiento alto en KoBALT-700 (0,6400 estricto), lo que lo hace adecuado para dialogos de soporte en dominio coreano.
- Asistencia juridica y administrativa coreana: su buen resultado en KMMLU-Pro (0,7091) y en preguntas sobre la Constitucion coreana (ejemplo de la model card) lo hacen util para resumen de normativa y consultas administrativas.
- Generacion de codigo y tareas STEM: con 0,7860 en Hard-STEM-500, puede emplearse en asistentes de programacion y resolucion de problemas matematicos en entornos educativos.
- Evaluacion de conocimiento cultural coreano: su 0,9835 en CLIcK lo posiciona para tareas de comprension cultural y linguistica coreana, como clasificacion de textos o generacion de contenido divulgativo.
- Razonamiento multietapa en produccion: con 0,7667 en Ko-MuSR y 0,8167 en Multi-Marker-600, es adecuado para pipelines que requieren descomposicion de problemas y verificacion intermedia.
- Seguimiento estricto de instrucciones: su 0,8246 en IFEval-Ko (prompt_strict) permite usarlo en generacion controlada de informes o respuestas con formato fijo.
- Despliegue en infraestructura con FP8: al estar cuantizado en FP8 dinamico, puede servirse en GPUs con soporte FP8 (H100, L40S) mediante vLLM, reduciendo coste de memoria frente a un modelo de 30B en BF16.

## Benchmarks y rendimiento

Evaluacion local oficial-proxy de 8 ejes (eval8, 8.209 items) reportada por el autor:

| Benchmark | Items | Puntuacion |
|---|---|---|
| KMMLU-Pro | 2.822 | 0,7091 |
| CLIcK | 1.995 | 0,9835 |
| Ko-MuSR | 750 | 0,7667 |
| Com2-main(ko) | 500 | 0,7860 |
| KoBALT-700 (strict / relaxed) | 700 | 0,6400 / 0,6414 |
| IFEval-Ko (prompt_strict / mean4) | 342 | 0,8246 / 0,8544 |
| Hard-STEM-500 | 500 | 0,7860 |
| Multi-Marker-600 | 600 | 0,8167 |
| Common-5 kai5 / mean4 | 6.067 | 0,6611 / 0,8113 |
| Composite 7-Subject kai7_strict / kai7_mean4 | 8.209 | 0,6811 / 0,6854 |

No se han publicado resultados de benchmarks estandar internacionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en FP8, los pesos ocupan aproximadamente 31,4 GB; se recomienda al menos 40 GB de VRAM para margen de activaciones y cache KV con contexto de 8192 tokens.
- GPU recomendadas: H100 (80 GB), L40S (48 GB) o A100 (80 GB) para FP8 nativo; en GPUs sin soporte FP8 la cuantizacion puede requerir de-cuantizacion a BF16 (unos 60 GB).
- Cabe en GPU de consumo: no de forma comoda; una RTX 4090 (24 GB) no puede alojar los pesos FP8 completos. Seria necesario un proceso de cuantizacion adicional a 4 bits (no documentado por el autor).
- Opciones de despliegue: vLLM es el unico motor documentado en la model card (con max_model_len=8192 y gpu_memory_utilization=0.90). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Gemma-4-yejintuning7 | 29,9B | No disponible (ejemplo 8192) | Apache 2.0 | kai5 0,6611; Ko-MuSR 0,7667 |
| google/gemma-4-31B-it | ~31B (no confirmado) | No disponible | Gemma (no confirmada) | Modelo base oficial de Google |
| VIDraft/JGOS-31B-Think | ~31B (no confirmado) | No disponible | No disponible | Padre del bloque L0-L33 |
| FINAL-Bench/JGOS-31B-Citizen-R | ~31B (no confirmado) | No disponible | No disponible | Aporta el 25% de capas superiores |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- El modelo es una mezcla quirurgica de pesos de varios modelos; no se documenta el proceso completo de validacion fuera de los benchmarks coreanos del autor.
- El soporte multimodal imagen-texto esta declarado en el pipeline, pero la model card recomienda desactivar image, video y audio en el ejemplo de uso, lo que sugiere que la via multimodal no esta validada en produccion.
- El alcance linguistico se limita a coreano e ingles; el rendimiento en castellano no esta evaluado ni garantizado.
- El contexto maximo no esta documentado; el ejemplo usa 8192 tokens, por lo que contextos mayores no estan verificados.
- No se han publicado evaluaciones independientes: todas las metricas proceden del autor y usan un conjunto propio (eval8) y un indice propietario (kai5, kai7).
- La licencia Apache 2.0 permite uso comercial, pero al derivar de google/gemma-4-31B-it conviene verificar las condiciones de la licencia Gemma original para usos comerciales.
- Riesgo de alucinacion no cuantificado; no hay datos de calibracion ni de tasas de error en dominios abiertos.
- Sesgos conocidos: no documentados por el autor; al estar entrenado con datos coreanos, puede presentar sesgos culturales especificos de ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning7
- Modelo base Think: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo base Citizen-R: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo base VID: https://huggingface.co/VIDraft/JGOS-31B-VID
- Modelo base Google: https://huggingface.co/google/gemma-4-31B-it
