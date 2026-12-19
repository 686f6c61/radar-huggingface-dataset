# aadityabuilds/nanochat-d20-nove-dclm-s42

## Resumen

nanochat-d20-nove-dclm-s42 es un modelo base de la familia nanochat, desarrollado por el usuario aadityabuilds, que forma parte de un estudio de ablación sobre el uso de *value embeddings* en el preentrenamiento. Se trata de un transformer de 20 capas con una anchura de 1280, 10 cabezas de atención y una longitud de secuencia de 2048 tokens, entrenado desde cero sobre el corpus DCLM (DataComp-LM) con la semilla 42. La variante "nove" indica que el modelo se entrenó **sin** value embeddings, funcionando como control frente a las variantes con dicha técnica.

El modelo está pensado para investigación en interpretabilidad y en el efecto de los datos de preentrenamiento sobre el comportamiento de la red, no como un asistente de propósito general. Su relevancia radica en que permite comparar resultados de interpretabilidad entre distintos corpus (ClimbMix, DCLM y Atlantic-CC) manteniendo arquitectura y receta idénticas. Con 4,57 mil millones de tokens de entrenamiento y una relación parámetros-datos de 10,5, es un modelo pequeño orientado a experimentación controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (nanochat), 20 capas, d_model 1280, 10 cabezas, patron de ventana SSSL |
| Parametros totales | no disponible (no se indica cifra explicita; la relacion 10,5 con 4,57B tokens sugiere del orden de 435M, dato no confirmado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / dataset-terms (pesos liberados para investigacion; datos de entrenamiento CC BY 4.0) |
| Formato de pesos | no disponible (checkpoints de nanochat; el repo pesa 34,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 20 capas con anchura 1280 y 10 cabezas de atención, con un patrón de ventana de atención denominado SSSL y una longitud de secuencia de 2048 tokens. Emplea un tokenizador BPE de 32.768 tokens de nanochat (photonmz/nanochat-ve), incluido en el repositorio bajo `tokenizer/`. La innovación diferencial de esta variante es precisamente la ausencia de value embeddings, que actúa como control experimental dentro de la ablación.

El entrenamiento se realizó desde cero durante 4357 pasos con un tamaño de lote de 1.048.576 tokens por paso, totalizando 4,57 mil millones de tokens sobre una sola H100 de 80 GB. Los datos provienen del dataset mlfoundations/dclm-baseline-1.0-parquet en un commit concreto, con los documentos mezclados en shards parquet fijos y el último shard reservado para validación. Se guardaron checkpoints cada 250 pasos más el final (18 en total), con estado del optimizador solo para el paso final. El entrenador fue una build de nanochat para el estudio de VE, con torch.compile desactivado y empaquetado best-fit alineado a BOS.

## Capacidades

- Generación de texto autoregresiva en el dominio del corpus de preentrenamiento (DCLM).
- Modelo base sin ajuste por instrucciones: no está optimizado para seguir órdenes ni para diálogo.
- Capacidad de continuación de texto y modelado de lenguaje puro.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no se especifican idiomas).
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Investigación en interpretabilidad: el modelo sirve como control sin value embeddings para comparar activaciones y representaciones frente a variantes con VE, permitiendo aislar el efecto de esa técnica.
- Ablación de datos de preentrenamiento: al compartir arquitectura y receta con las variantes ClimbMix y Atlantic-CC, permite estudiar cómo cambia el comportamiento del modelo según el corpus de entrenamiento.
- Análisis de curvas de aprendizaje: los 18 checkpoints intermedios permiten trazar la evolución de la pérdida (bits per byte) a lo largo del entrenamiento y estudiar dinámicas de convergencia.
- Validación de recetas de entrenamiento: con 4,57B tokens y una relación parámetros-datos de 10,5, es útil para probar configuraciones de empaquetado (best-fit alineado a BOS) y de tokenización BPE de 32.768 tokens.
- Reproducibilidad experimental: los hashes en `SHA256SUMS` y la procedencia del job (Sherlock 56074064) permiten reproducir el entrenamiento y verificar la integridad de los artefactos.
- Estudio de atención con ventana SSSL: el patrón de ventana concreto permite analizar el impacto de la atención local/deslizante en modelos pequeños con contexto de 2048 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento proporcionado es la evolución de bits por byte en validación:

| Paso | Val bpb |
|---|---|
| 250 | 1.2492 |
| 500 | 1.1266 |
| 750 | 1.0826 |
| 1000 | 1.0599 |
| 1250 | 1.0458 |
| 1500 | 1.0348 |
| 1750 | 1.0223 |
| 2000 | 1.0102 |
| 2250 | 0.9994 |
| 2500 | 0.9894 |
| 2750 | 0.9794 |
| 3000 | 0.9701 |
| 3250 | 0.9610 |
| 3500 | 0.9526 |
| 3750 | 0.9447 |
| 4000 | 0.9375 |
| 4250 | 0.9315 |
| 4357 | 0.9294 |

## Requisitos de hardware

- Entrenamiento: se realizó en una única GPU H100 de 80 GB HBM3.
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 34,9 GB, lo que incluye 18 checkpoints y el tokenizador, no el peso de un único checkpoint.
- GPU recomendadas: no disponible; por el tamaño del modelo (relación 10,5 con 4,57B tokens) es plausible que quepa en GPUs de consumo, pero no se confirma en la información.
- Opciones de despliegue: carga mediante la build de nanochat del estudio de VE (`checkpoint_manager.load_model`), con la etiqueta de modelo `abl_dclm_d20_nove_s42`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría ni resultados de benchmarks que permitan una comparación cuantitativa. Las variantes hermanas del estudio (con value embeddings, o entrenadas sobre ClimbMix y Atlantic-CC) son los comparadores naturales, pero no se aportan sus métricas en esta ficha.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no debe usarse como asistente conversacional ni para seguir órdenes complejas.
- Sesgos conocidos: no disponibles, aunque al entrenarse sobre DCLM hereda los sesgos del corpus web filtrado.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; al ser un modelo pequeño y base, la generación puede ser incoherente fuera de distribución.
- Limitación de contexto: ventana de solo 2048 tokens, insuficiente para tareas de contexto largo.
- Idiomas: no se especifican; el tokenizador BPE de 32.768 tokens de nanochat no garantiza cobertura multilingüe amplia.
- Licencia: los pesos se liberan para investigación; los términos de los datos de entrenamiento son CC BY 4.0 y deben revisarse antes de cualquier redistribución. El uso comercial no está garantizado por la licencia `other`/`dataset-terms`.
- Caveat de producción: el modelo depende de una build específica de nanochat (VE-study) para cargarse; no es un artefacto estándar de transformers y requiere el código del entrenador.
- El estado del optimizador solo está disponible para el paso final, lo que limita la reanudación del entrenamiento desde checkpoints intermedios.

## Enlaces

- Hugging Face: https://huggingface.co/aadityabuilds/nanochat-d20-nove-dclm-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
- Tokenizador: photonmz/nanochat-ve (referenciado en la model card, sin URL directa proporcionada)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
