# cekylabs/touman-mini-151m-base

## Resumen
Touman-Mini-151M-Base es un modelo de lenguaje de tipo base, con 151.024.384 parámetros únicos, desarrollado por Eray Çiçek (Ceky Labs) y entrenado desde inicialización aleatoria en JAX puro. Está orientado al turco como idioma principal, con soporte secundario de inglés, y emplea la arquitectura Qwen3ForCausalLM (16 capas, dimensión oculta 768, GQA 3:1, ventana de contexto de 2.048 tokens). El entrenamiento se realizó sobre 3.850 millones de tokens, con datos procedentes de FineWeb-2, HPLT v2.0, Wikipedia-TR, FineWeb-Edu y código Python validado sintácticamente.

Su relevancia radica en que es un modelo pequeño, completamente reproducible y auditable: se publican dos checkpoints (main a 3,85B tokens y stage1-3.00b a 3,00B), la pipeline de entrenamiento y los scripts de evaluación. Además, incluye un tokenizador BPE turco de 65.536 entradas con una eficiencia de 6,116 caracteres por token en FLORES-200 y 163,5 tokens por cada 1.000 caracteres de texto turco, frente a los 500,2 tokens de SmolLM2-135M Base. No es un asistente conversacional: el autor lo describe explícitamente como un modelo base para continuación de texto e investigación sobre cómo aprende un modelo pequeño de turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA 3:1 y QK-Norm por cabeza) |
| Parametros totales | 151.024.384 (100,66M optimizados con Muon 2D y 50,36M con AdamW) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (rope_theta = 50.000, position_ids aislados por documento) |
| Tipos de cuantizacion | bfloat16 en safetensors; soporte de GGUF para llama.cpp (convertido por el flujo estándar, sin cuantizaciones prepublicadas) |
| Idiomas soportados | Turco (principal) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, ~302 MB en bfloat16; repositorio de 0,6 GB) |

Datos adicionales de arquitectura: vocabulario de 65.536 entradas (ids 0-15 reservados para tokens especiales ChatML y de etiquetas think), 6 cabezas de consulta y 2 de clave/valor con d_head = 128, tamaño intermedio d_ff = 2.048 con SwiGLU sin sesgo, embeddings de entrada y salida atados (embed_tokens ↔ lm_head), y tokens de parada [0, 2, 6] (|endoftext|, |im_end|, |doc_sep|) definidos en generation_config.json.

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3 de tipo causal LM: transformer decoder-only de 16 capas con atención de consultas agrupadas en proporción 3:1 (6 cabezas Q y 2 KV de 128 dimensiones), normalización de Q y K por cabeza, activación SwiGLU con d_ff = 2.048 y pesos de embeddings compartidos entre entrada y salida. La ventana de contexto es de 2.048 tokens con RoPE (theta = 50.000) y máscaras de position_ids aisladas por documento. El modelo no requiere trust_remote_code y es compatible de forma nativa con transformers, vLLM, llama.cpp (GGUF) y Ollama.

El entrenamiento se hizo en JAX puro desde inicialización aleatoria, en dos fases. La etapa 1 consumió 3.000 millones de tokens tras filtrar 10.799.552 documentos brutos y quedarse con 5.030.912: 45,48 % FineWeb-2 tur_Latn, 24,99 % HPLT v2.0 tur_Latn, 7,50 % Wikipedia-TR, 12,01 % FineWeb-Edu con puntuación ≥ 3,0 y 10,01 % Python validado con AST (codeparrot-clean). La etapa 2 añadió 850 millones de tokens mediante un planificador de déficit tipo Bresenham por micro-lote (35,298 % / 64,702 % real), con 299.991.040 posiciones de entrenamiento repartidas en 9.155 micro-lotes sobre slice_99 (100 % de cobertura más un envoltorio de 90.834 tokens, 0,030 %, epochs_completed = 1) y 549.879.808 posiciones de un Slice 03 disjunto (epochs_completed = 0). La composición de slice_99 es 37,26 % Wikipedia-TR, 26,65 % FineWeb-Edu ≥ 3,5, 21,33 % Python AST y 14,76 % prosa educativa turca disjunta. Aunque el vocabulario reserva tokens ChatML y de etiquetas think, la model card describe el resultado como un modelo base de continuación de texto, sin fase de ajuste conversacional ni de alineación RLHF/DPO documentada.

## Capacidades
- Generación de texto y continuación de documentos en turco, con cobertura secundaria de inglés.
- Codificación y generación básica de código Python, ya que el 10,01 % de los datos de la etapa 1 y el 21,33 % de slice_99 provienen de Python validado con AST.
- Tokenización muy eficiente en turco: 6,116 caracteres/token en FLORES-200 y 163,5 tokens por cada 1.000 caracteres de web turca; paridad de 6/6 identificadores de token con llama-tokenize de llama.cpp.
- Capacidad multilingüe limitada a turco e inglés.
- Reserva de tokens especiales ChatML y de etiquetas think en el vocabulario (ids 0-15), sin ajuste de chat documentado en el modelo base.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento activado.

## Casos de uso
- Investigación sobre aprendizaje de modelos pequeños de turco: el repositorio publica dos checkpoints (main de 3,85B tokens y stage1-3.00b de 3,00B), la pipeline de entrenamiento, los scripts de evaluación y un informe técnico, lo que permite estudiar la curva de aprendizaje y reproducir el proceso en JAX.
- Punto de partida para ajuste fino en turco: con 151M parámetros y pesos bfloat16 de ~302 MB, puede adaptarse con LoRA o ajuste completo a tareas como clasificación de texto, extracción de entidades o resumen en equipos con una sola GPU de consumo.
- Generación y autocompletado de texto turco: es su función principal como modelo base, útil para completar documentos, titulares o párrafos cortos dentro de la ventana de 2.048 tokens.
- Tokenización y preprocesado de corpus turcos: su tokenizador de 65.536 entradas reduce un 41,1 % los tokens frente a Qwen3-0.6B en texto web turco retenido, lo que abarata el almacenamiento y el coste de entrenamiento de otros modelos.
- Experimentos de destilación y decodificación especulativa: por su tamaño y licencia Apache 2.0 se puede usar como modelo borrador o como estudiante en pipelines de destilación hacia modelos mayores.
- Evaluación comparativa de infraestructura de inferencia: su compatibilidad nativa con transformers, vLLM, llama.cpp y Ollama, sin trust_remote_code, permite validar despliegues en una Raspberry Pi o un servidor con GPU antes de pasar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos de evaluación son de eficiencia del tokenizador en turco:

| Modelo / tokenizador | Vocabulario | Caracteres/token en turco | Bytes/token en turco | Tokens por 1.000 caracteres TR |
|---|---:|---:|---:|---:|
| Ufakzeka-1 Base | 40.960 | 6,146 | 6,749 | 162,7 |
| Touman-Mini-151M Base (3,85B) | 65.536 | 6,116 | 6,717 | 163,5 |
| Turkish-LLM-125M | 50.304 | 6,059 | 6,654 | 165,1 |
| Kardelen-v0.1 135M Base | 16.384 | 5,659 | 6,215 | 176,7 |
| SmolLM2-135M Base | 49.152 | 1,999 | 2,196 | 500,2 |

Nota de la model card: el tokenizador obtiene 5,154 caracteres/token en pasajes turcos de FLORES-200 (primer puesto entre los modelos evaluados) y 5,04 caracteres/token en texto web turco retenido; la tabla anterior usa una medición distinta (6,116 caracteres/token), por lo que conviene citar cada cifra con su conjunto de evaluación.

## Requisitos de hardware
- VRAM en bfloat16: ~302 MB de pesos, aproximadamente 0,4-0,6 GB de VRAM con caché KV para la ventana completa de 2.048 tokens (2 cabezas KV de 128 dimensiones en 16 capas).
- VRAM cuantizado a int8 o int4 (GGUF): ~0,15-0,2 GB, despreciable para cualquier GPU o CPU moderna.
- GPU recomendadas: cualquier GPU con soporte de bfloat16 es suficiente; resulta cómodo en una RTX 3060, RTX 4060, RTX 4090, T4, L4 o A100. También funciona en CPU, incluso en placas tipo Raspberry Pi.
- Cabe en GPU de consumo con margen amplio; el factor limitante no es la memoria, sino la latencia del sistema.
- Opciones de despliegue: transformers (uso indicado por el autor), vLLM, llama.cpp mediante GGUF, Ollama y text-generation-inference (etiqueta endpoints_compatible en el Hub).
- Latencia y throughput: no disponible (no se han publicado mediciones). Con 151M parámetros y bfloat16, en una GPU de consumo se esperaría un throughput alto, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento y notas |
|---|---|---|---|---|---|
| Touman-Mini-151M Base | 151.024.384 | 2.048 | turco, inglés | Apache 2.0 | 3,85B tokens en JAX puro; 163,5 tokens por 1.000 caracteres TR; compatible con transformers, vLLM, llama.cpp y Ollama |
| Ufakzeka-1 Base | no disponible | no disponible | no disponible | no disponible | 162,7 tokens por 1.000 caracteres TR (muy ligeramente mejor en tokens), vocabulario de 40.960 entradas |
| Turkish-LLM-125M | 125M (por nombre) | no disponible | turco presumiblemente | no disponible | 165,1 tokens por 1.000 caracteres TR, vocabulario de 50.304 entradas |
| Kardelen-v0.1 135M Base | 135M | no disponible | turco presumiblemente | no disponible | 176,7 tokens por 1.000 caracteres TR, vocabulario de 16.384 entradas |
| SmolLM2-135M Base | 135M | no disponible | multilingüe genérico | no disponible | 500,2 tokens por 1.000 caracteres TR; muy ineficiente en turco |

La comparativa se limita a la eficiencia del tokenizador; no hay datos de benchmarks de tareas en la información disponible. Touman-Mini destaca por ser el único de los comparados con licencia Apache 2.0 explícita y descargas públicas de checkpoints intermedios, pipeline y scripts.

## Limitaciones y advertencias
- Es un modelo base, no un asistente: no está ajustado para instrucciones ni chat; esperar completaciones, no respuestas a órdenes.
- Ventana de contexto corta (2.048 tokens), lo que limita tareas de resumen largo, recuperación de contexto o conversaciones extensas.
- Ventana de entrenamiento de 3,85B tokens: es un presupuesto muy reducido y probablemente subóptimo frente a modelos similares de 125-135M entrenados con decenas o cientos de miles de millones de tokens, aunque no hay evaluaciones de tareas publicadas para cuantificarlo.
- Riesgo de alucinación y de datos no actualizados: no se documentan métodos de mitigación ni fase de alineación RLHF/DPO.
- Sesgos conocidos: no se documentan análisis de sesgo ni de seguridad; el corpus procede de FineWeb, HPLT y Wikipedia, con sesgos propios de esas fuentes.
- Idiomas: solo turco e inglés; el rendimiento en otros idiomas no está documentado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar avisos y textos de licencia y no otorga garantías.
- Etiquetas think y tokens ChatML reservados en el vocabulario: no debe asumirse que el modelo razona ni que responde a plantillas de chat.
- Reputación inicial muy baja (0 descargas y 1 like en el momento de la consulta): la validación independiente del modelo es escasa.
- Detalle operativo: no se debe pasar eos_token_id = tokenizer.eos_token_id a generate(); hay que dejar que generation_config.json aplique los tokens de parada [0, 2, 6].
- Fecha de publicación declarada: 1 de enero de 2027 (00:01 TRT); las fechas de creación y actualización del repositorio son del 31 de diciembre de 2026.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cekylabs/touman-mini-151m-base
- Organización Ceky Labs: https://huggingface.co/cekylabs
- Código fuente e informe técnico en GitHub: https://github.com/cekYc/touman-mini
- Revisión intermedia: cargar con revision="stage1-3.00b" desde el mismo repositorio de Hugging Face (3,00B tokens, etapa 1 base)
