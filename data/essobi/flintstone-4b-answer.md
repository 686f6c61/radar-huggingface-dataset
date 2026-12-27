# essobi/FlintStone-4B-Answer

## Resumen

FlintStone-4B-Answer es un adaptador LoRA (rango 32, unos 117 MB) sobre el modelo base Qwen/Qwen3.5-4B, publicado por el usuario essobi dentro de la suite FlintStone de generacion de datos sinteticos de preentrenamiento. Corresponde a la etapa 2B de un pipeline de cinco LoRA y su funcion es generar respuestas naturales y autonomAS a partir de un contexto de texto, una pregunta y un plan de instrucciones (`(<TEXT>, Q, I) -> A`), en 15 idiomas, sin fugas de contenedor meta como "en el texto proporcionado" o "segun el pasaje".

Resuelve un problema concreto de los datos sinteticos: los modelos de respuesta suelen arrastrar formulas de citacion del pasaje que contaminan la calidad del corpus generado. Este adaptador se entrena para producir respuestas limpias NS ("container-free"), abstenerse de forma calibrada ante consultas negativas o ambiguas y corregir premisas absurdas de manera directa. Es relevante ahora porque permite co-alojar los cinco adaptadores FlintStone sobre una misma copia congelada de Qwen3.5-4B en una sola GPU con vLLM, reduciendo el coste de sintetizar corpus multilingues verificados directamente en Parquet para Hugging Face Hub.

La arquitectura subyacente es la de Qwen3.5-4B (`Qwen3_5ForConditionalGeneration`), con atencion hibrida que combina proyecciones `self_attn` y `linear_attn` Gated DeltaNet, y el adaptador se distribuye en formato safetensors/PEFT. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con adaptador LoRA sobre `model.language_model.layers.*` (proyecciones `self_attn`, `linear_attn` Gated DeltaNet y `mlp`) |
| Parametros totales | Modelo base Qwen/Qwen3.5-4B (4B); adaptador LoRA de rango 32 de aproximadamente 117 MB. El numero exacto de parametros activos del adaptador no esta disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | No disponible de forma especifica para el adaptador; el despliegue documentado usa vLLM (el modelo base puede cuantizarse, aunque la informacion proporcionada no detalla metodos) |
| Idiomas soportados | 15: en, es, fr, it, de, pl, nl, la, pt, uk, ar, ru, hi, ja, el |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se monta sobre la arquitectura Qwen3.5, que emplea atencion hibrida con proyecciones de atencion lineal Gated DeltaNet ademas de self-attention clasica. Los pesos LoRA (rango 32) atacan todas las proyecciones de las capas del modelo de lenguaje (`model.language_model.layers.*`), incluyendo `self_attn`, `linear_attn` y `mlp`. Al ser un adaptador, no modifica el modelo base y puede convivir en VRAM con los otros cuatro adaptadores FlintStone (Query, Instruct, Reasoning y Verdict) bajo vLLM con `--enable-lora --max-loras 5 --max-lora-rank 64`.

El entrenamiento corresponde a la variante `lora-answer-v3-dpo`: una fase de SFT con 541 filas estrictamente limpias en 15 idiomas procedentes de Wikipedia mas 10 dominios tecnicos de OpenFrontier con 0 % de fuga de contenedor, seguida de una fase de RPO-DPO con grafos partidos sobre 169 pares mismo-consulta con eleccion/rechazo, tasa de aprendizaje 2.0e-6, beta 0.20 y nll_weight 0.35, alcanzando un 97.5 % de tasa de victoria en pares de holdout. El modelo base es Qwen/Qwen3.5-4B, desarrollado por el equipo Qwen (Alibaba), y el adaptador fue creado por essobi.

## Capacidades

- Generacion de respuestas fundamentadas en un contexto de texto (`<TEXT>`), con una pregunta `Q` y un plan de instrucciones `I`, en modo libre de contenedor.
- Abstención calibrada en primera persona ante consultas `negative` y `ambiguous`, y correccion directa de premisas en consultas `absurd`.
- Soporte de 15 idiomas: ingles, spanish, frances, italiano, aleman, polaco, neerlandes, latin, portugues, ucraniano, arabe, ruso, hindi, japones y griego.
- Capacidad de razonamiento estenografico: la suite describe etiquetas think de razonamiento compacto en el adaptador hermano Reasoning, y este adaptador consume su salida.
- Ejecucion de planes de instrucciones generados por FlintStone-4B-Instruct (blueprints en ingles) para emitir respuestas autonomas.
- No se documentan capacidades de vision, audio ni tool calling nativas en el adaptador; el tag `vllm` indica soporte de despliegue en vLLM.
- Integracion con un filtro de calidad de 1 token (`FlintStone-4B-Verdict`) para seleccion best-of-N de candidatos.

## Casos de uso

- Sintesis de corpus de preentrenamiento multilingue: el adaptador convierte documentos y preguntas en respuestas naturales limpias de formulas de citacion, directamente aptas para Parquet de entrenamiento.
- Generacion de datos fundamentados en dominio tecnico: a partir de documentos tecnicos y planes de instrucciones, produce respuestas sin alucinaciones de contenedor, con una tasa de fuga 5 veces menor que el baseline.
- Evaluacion de sistemas de RAG: como generador de respuestas finales de un pipeline de recuperacion, manteniendo la trazabilidad en el contexto sin explicitar el pasaje.
- Creacion de conjuntos de datos de abstención calibrada: genera ejemplos etiquetados de `negative`, `ambiguous`, `absurd` y `positive` en 15 idiomas para entrenar modelos de rechazo o verificacion.
- Localizacion de respuestas: al aceptar planes de instrucciones y contextos multiidioma, permite adaptar respuestas a cada lengua sin reentrenar el modelo base.
- Filtrado de calidad en pipelines vLLM: combinado con el adaptador Verdict, permite elegir la mejor de N respuestas y descartar el resto con una sola pasada en GPU.
- Generacion de datos de entrenamiento para modelos pequenos: crear millones de pares consulta-respuesta verificados a coste marginal bajo, co-alojando los cinco LoRA con Qwen3.5-4B.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| Holdout Wikipedia de 120 filas en 15 idiomas, `hard_ok` con filtro | 95.83 % | Con filtro Verdict |
| Mismo holdout, `hard_ok` sin filtro | 89.17 % | Agregado de las secciones `positive`, `negative`, `absurd` y `ambiguous` |
| Holdout tecnico fundamentado no visto, fuga de frases de contenedor | 25.0 % -> 5.0 % | Reduccion de 5x |
| Holdout tecnico fundamentado no visto, rubrica estricta `hard_ok` | 85.7 % | Preservada tras reduccion de fugas |
| Tasa de victoria en pares de holdout (RPO-DPO) | 97.5 % | Pares elegidos/rechazados |

No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 4B en precision completa (fp16/bf16) requiere aproximadamente 8-9 GB de VRAM; el adaptador LoRA anade cerca de 117 MB. Con cuantizacion de 4 bits el modelo base podria ocupar del orden de 3 GB, aunque la informacion proporcionada no detalla cuantizaciones del adaptador.
- GPU recomendadas: una unica GPU con al menos 16 GB de VRAM es suficiente para el modelo base en bf16; una RTX 4090 (24 GB) o una A100/H100 permiten ademas co-alojar los cinco adaptadores FlintStone.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas como RTX 4090, RTX 4080 o RTX 3090, y con cuantizacion tambien en tarjetas de 8-12 GB.
- Opciones de despliegue: vLLM, con soporte nativo de multiples LoRA (`--enable-lora --max-loras 5 --max-lora-rank 64`); la CLI `flintstone serve` arranca un servidor en el puerto 8000. Tambien carga en PyTorch con `transformers` y `peft` usando `Qwen3_5ForConditionalGeneration`. No se documenta soporte especifico para llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible; no se publican cifras de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlintStone-4B-Answer | Base 4B + LoRA r=32 (117 MB) | No disponible | 95.83 % `hard_ok` con filtro (holdout Wikipedia 15 idiomas) | Apache-2.0 | Hugging Face (`essobi/FlintStone-4B-Answer`), CLI GitHub |
| FlintStone-4B-Reasoning | Base 4B + LoRA r=64 (233 MB) | No disponible | 97.73 % QAG OpenFrontier-10K; 93.10 % GSM8K | Apache-2.0 | Hugging Face (`essobi/FlintStone-4B-Reasoning`) |
| FlintStone-4B-Instruct | Base 4B + LoRA r=64 (233 MB) | No disponible | 94.16 % GSM8K con k-DPP k=3 | Apache-2.0 | Hugging Face (`essobi/FlintStone-4B-Instruct`) |
| Qwen3.5-4B | 4B | No disponible | No disponible | Apache-2.0 | Hugging Face (`Qwen/Qwen3.5-4B`) |

La comparativa se limita a los adaptadores de la propia suite FlintStone y al modelo base; no se dispone de modelos externos del mismo tipo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador especifico para tareas de respuesta fundamentada en texto; no es un modelo de proposito general y su uso fuera de ese patron (`<TEXT>`, `Q`, `I`) no esta documentado.
- El contexto de entrada se podria ver afectado por tasas de fuga residual de formulas de contenedor, aun cuando se redujeron al 5 % en el holdout tecnico.
- Riesgo de alucinacion inherente a un modelo de 4B: aunque se mitiga con el filtro Verdict y la calibracion Platt, las respuestas autoregresivas siguen pudiendo contener afirmaciones no respaldadas por el contexto.
- La tasa de `hard_ok` sin filtro es del 89.17 %, lo que supone mas de un 10 % de respuestas no validas si se usa directamente sin el adaptador Verdict.
- Los datos de entrenamiento (541 filas SFT y 169 pares DPO) son escasos; es probable que exista sobreajuste a los dominios cubiertos (Wikipedia y 10 dominios tecnicos de OpenFrontier).
- Idiomas con mayoria de habla no representada en los 15 idiomas del adaptador pueden degradarse.
- Licencia Apache-2.0: permite uso comercial, pero los modelos derivados del corpus sintetico generado con la CLI pueden estar sujetos a condiciones de atribucion si se publican (el corpus de muestra se distribuye con CC-BY-4.0).
- Es necesario cargar el modelo base con `Qwen3_5ForConditionalGeneration` o con `vLLM` en modo `language_model_only=True`; no cargarlo asi puede provocar incompatibilidades del adaptador.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/essobi/FlintStone-4B-Answer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador hermano Query: https://huggingface.co/essobi/FlintStone-4B-Query
- Adaptador hermano Instruct: https://huggingface.co/essobi/FlintStone-4B-Instruct
- Adaptador hermano Reasoning: https://huggingface.co/essobi/FlintStone-4B-Reasoning
- Adaptador hermano Verdict: https://huggingface.co/essobi/FlintStone-4B-Verdict
- Coleccion en Hugging Face: https://huggingface.co/collections/essobi/flintstone-5-lora-synthetic-pre-training-data-forge-6b30812b3195a1105bd601c2
- Repositorio GitHub y CLI: https://github.com/data2json/FlintStone
- Entrada de blog de lanzamiento: https://logprobs.top/2026/12/introducing-flintstone-4b-synthetic-pretraining-forge/
- Corpus de muestra: https://huggingface.co/datasets/essobi/FlintStone-Sample-Corpus
- Referencia arXiv: arxiv:2609.37891 (segun las etiquetas del modelo)
