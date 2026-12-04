# NaturalScale/LoopTitan-MoE18-1.3B-A0.2B-AdamW

## Resumen

LoopTitan-MoE18-1.3B-A0.2B-AdamW es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NaturalScale (proyecto LoopTitan, vinculado a DataML Lab) y publicado como parte de la Fase 1 de su línea de investigación. Es un modelo base, no ajustado a instrucciones, entrenado desde cero sobre 5.000 millones de tokens del corpus DCLM. Su interés es fundamentalmente de investigación: sirve para estudiar qué aporta la revisión de parámetros (parameter revisit) en arquitecturas MoE, comparándolo con un MoE estándar bajo el mismo presupuesto de entrenamiento.

La arquitectura es un transformer MoE "más profundo y más estrecho": 18 capas con anchura 1056, 58 expertos por capa con tamaño oculto de 384 y enrutamiento top-8. Almacena 1.310 millones de parámetros sin contar embeddings (1.635 millones incluyendo embedding de entrada y cabeza de salida, la cifra que muestra Hugging Face) y activa aproximadamente 220 millones por token. En el paper se le denomina MoE-18.

Este checkpoint concreto es el diseño 3 de 8 de la release, entrenado con el optimizador AdamW (existe una variante equivalente entrenada con Muon). Su relevancia es metodológica: aísla el efecto de la disposición "deeper, narrower" frente a un MoE estándar, con una mejora declarada de -6,91 mBPB en test. No está pensado para uso conversacional directo ni para producción sin ajuste fino posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (18 capas, anchura 1056, 58 expertos/capa, experto de tamaño 384, top-8) |
| Parametros totales | 1.634.995.296 (incluye embeddings); 1,31B sin embeddings |
| Parametros activos | ~0,22B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokens de entrenamiento | 5.000 millones (DCLM) |
| Optimizador | AdamW |
| Tipo de modelo | Base, no ajustado a instrucciones |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos. La configuración apuesta por profundidad sobre anchura: 18 capas con dimensión de modelo de 1056, frente a un MoE estándar de referencia. Cada capa contiene 58 expertos con tamaño oculto de 384 y un enrutador que selecciona top-8 expertos por token, lo que resulta en unos 0,22B de parámetros activos sobre un total de 1,31B (sin embeddings). La nomenclatura "MoE18" refleja el número de capas y "A0.2B" los parámetros activos.

El entrenamiento se realizó desde cero sobre 5.000 millones de tokens del dataset DCLM (mlfoundations/dclm-baseline-1.0-parquet), con el optimizador AdamW. No se documentan fases de RLHF, DPO ni ajuste por instrucciones: es un modelo base de lenguaje. La innovación que motiva el trabajo es el estudio sistemático de variantes de diseño MoE (expertos más finos, disposición más profunda y estrecha, layout de expertos, unrolling, bucles y revisiones de parámetros) bajo un presupuesto de entrenamiento fijo, comparando cada una contra un MoE estándar y bajo dos optimizadores (AdamW y Muon). Este checkpoint corresponde a la variante "deeper, narrower" con AdamW.

## Capacidades

- Modelado de lenguaje y generación de texto en inglés (modelo base, sin ajuste a instrucciones).
- Predicción de siguiente token con calidad medida en bits por byte (BPB) sobre DCLM.
- Capacidad de continuación de texto y few-shot prompting básico propio de un modelo base.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Multilingüe: no; declarado únicamente en inglés.
- No se documentan capacidades de visión, audio, thinking mode ni decodificación especulativa.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo sirve como punto de comparación controlado para estudiar el efecto de la disposición "deeper, narrower" frente a un MoE estándar, reutilizando los resultados del paper y la infraestructura del repositorio.
- Experimentos de eficiencia de parámetros activos: con ~0,22B activos por token, es adecuado para medir el equilibrio entre coste de inferencia y calidad en entornos de investigación con recursos limitados.
- Baseline para ajuste fino posterior: al ser un modelo base con licencia MIT, puede servir como punto de partida para tareas downstream (clasificación, resumen) tras un ajuste supervisado.
- Estudio de optimizadores: la existencia de una variante idéntica entrenada con Muon permite comparar el impacto de AdamW frente a Muon sobre la misma arquitectura y datos.
- Reproducción de resultados: útil para replicar las curvas de BPB del paper y validar la metodología de evaluación sobre splits held-out de DCLM.
- Docencia y formación: modelo pequeño (repo de 6,6 GB) para ilustrar el funcionamiento interno de un MoE con enrutamiento top-8 en cursos o talleres.
- Evaluación de técnicas de cuantización: al ser un MoE pequeño, permite estudiar cómo afecta la cuantización a la selección de expertos, aunque el autor no publica recetas de cuantización.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre splits held-out de DCLM:

| Metrica | Valor |
|---|---|
| Test BPB | 0,992619 |
| Validation BPB | 0,994388 |
| Delta test vs MoE estandar (AdamW) | -6,91 mBPB |

En el conjunto de la release, las mejoras declaradas en test mBPB frente al MoE estándar (AdamW) son: expertos más finos -4,2; deeper narrower -6,9 (este modelo); layout de expertos -5,9; unrolled -8,9; the loop -9,0; one more visit -14,8; el doble de expertos -14,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 3,3 GB solo para pesos (1,63B parámetros); con overhead de activaciones y caché KV, prever 5-8 GB según longitud de secuencia.
- En cuantización de 8 bits: aproximadamente 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más para fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). Para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en fp16 y en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada, requiere `trust_remote_code=True` por el código custom `moeloop`). No se documenta soporte verificado de vLLM, llama.cpp, Ollama ni TGI; la naturaleza MoE con código custom puede requerir adaptaciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LoopTitan-MoE18-1.3B-A0.2B-AdamW | 1,63B | ~0,22B | no disponible | MIT | Base, 5B tokens DCLM, foco en investigación MoE |
| MoE estándar de referencia (mismo paper) | no disponible | no disponible | no disponible | no disponible | Baseline contra el que se mide (-6,91 mBPB) |
| Variante Muon (mismo diseño) | 1,63B | ~0,22B | no disponible | MIT | Misma arquitectura, optimizador Muon (-4,2 mBPB vs estándar) |

No se dispone de datos suficientes para comparar con modelos MoE de propósito general de tamaño similar (por ejemplo, familias tipo Qwen-MoE o Mixtral pequeños), ya que no se han publicado benchmarks estándar para este checkpoint.

## Limitaciones y advertencias

- Es un modelo base sin ajuste a instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones; requiere prompting few-shot o ajuste fino.
- Entrenado solo con 5.000 millones de tokens, muy por debajo de los modelos de producción; la calidad en tareas del mundo real será limitada.
- Solo inglés declarado; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada; no debe asumirse una ventana larga.
- Riesgo elevado de alucinación y de generar contenido sesgado o incorrecto, propio de un modelo base pequeño entrenado sobre DCLM (corpus web filtrado pero no alineado).
- Requiere `trust_remote_code=True` por el código custom (`moeloop`), lo que implica ejecutar código del autor; conviene revisarlo antes de usar en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Aunque la licencia MIT permite uso comercial, el modelo no está pensado para producción sin un ajuste y una evaluación adicionales.
- No se documentan recetas de cuantización ni soporte verificado en motores de inferencia populares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NaturalScale/LoopTitan-MoE18-1.3B-A0.2B-AdamW
- Paper: https://arxiv.org/abs/2611.34821
- Página del proyecto: https://datamllab.github.io/LoopTitan/
- Repositorio de código: https://github.com/datamllab/LoopTitan
- Documentación: https://datamllab.github.io/LoopTitan/docs/
- Resultados Fase 1: https://datamllab.github.io/LoopTitan/docs/results/phase1/
- Colección de modelos: https://huggingface.co/collections/NaturalScale/looptitan-phase-1-6afb1e0dbc400210b5b0a5eb
- Dataset: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet
