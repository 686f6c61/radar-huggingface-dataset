# maarcoscuesta18/parametro-golfo-minigolfo-cauce-moe16-v5-bal-s101

## Resumen

Cauce-MoE con NorMuon V5 es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por el usuario maarcoscuesta18 para el proyecto Minigolfo de Cervantes Labs, una iniciativa de modelos abiertos en lenguas ibericas. El modelo cuenta con 232.771.456 parametros totales y 84.135.808 activos por token, y cubre castellano, catalan, gallego y euskera. Su interes radica en que combina una arquitectura MoE con innovaciones como una tabla de pares de tokens y un puntero de copia causal, y ha sido entrenado con el optimizador propio NorMuon V5.

El checkpoint final obtiene un BPB ponderado de 1,0130 en el examen v1.2 del proyecto, la mejor marca de su serie de cortes de entrenamiento. Se trata de un modelo puramente de prediccion del siguiente token, sin ajuste de instrucciones, por lo que su uso directo es limitado fuera de tareas de modelado de lenguaje o investigacion. Es relevante para quienes exploran arquitecturas MoE de bajo coste computacional y optimizadores alternativos en el marco del ecosistema Minigolfo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 12 capas, ancho 768, atencion agrupada (GQA) con 12 cabezas de consulta y 4 de clave/valor, MoE con experto compartido y router de 2 entre 16 expertos, mas tabla de pares de tokens y puntero de copia causal |
| Parametros totales | 232.771.456 |
| Parametros activos | 84.135.808 |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, ca, gl, eu |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas con 5 checkpoints: ck_010, ck_025, ck_050, ck_075, ck_100) |

## Arquitectura y entrenamiento

El modelo sigue un diseno transformer de 12 capas con ancho 768. Cada capa emplea atencion agrupada con 12 cabezas de consulta y 4 de clave y valor, y un contexto de 1.000 tokens. La capa MoE tiene un bloque basado en 16 expertos, de los que el router selecciona dos por token. sobre ese bloque se anaden mecanismos de Cauce Lexico: una tabla de 65.536 entradas que representa pares de tokens consecutivos, y un puntero de cuatro cabezas que copia tokens del contexto anterior del mismo documento. El codigo incluye mezcla con el token anterior, residuos de valor y conexiones U-Net.

El entrenamiento utilizo las primeras 500.000 filas del dataset `rubenfb23/parametro-golfo-train` con el tokenizador oficial, aportando 1.000 predicciones por fila. Se entreno en BF16 en una A100 de 40 GB durante 12.500 pasos de 40 filas con dos microlotes de 20, con un computo estimado de 266,54 PF. El optimizador NorMuon V5 aplica cinco iteraciones de Newton-Schulz en el tronco y tres en los expertos, mientras que AdamW actualiza el router y los parametros auxiliares.

## Capacidades

- Prediccion del siguiente token en cuatro lenguas ibericas (castellano, catalan, gallego y euskera).
- Modelado de lenguaje dentro de un contexto de 1.000 tokens.
- Copia contextual de tokens previos del mismo documento mediante el puntero de cuatro cabezas.
- Mezcla de expertos con routing dinamico (2 expertos de seleccion entre 16, mas uno compartido).
- Aprendizaje de dependencias entre pares de tokens consecutivos mediante la tabla de 65.536 entradas.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Investigacion de arquitecturas MoE: el modelo permite evaluar el efecto de un router con 2 expertos activos de 16 sobre un tronco transformer de 12 capas y comparar con baselines densos.
- Estudio de mecanismos de copia causal: el puntero de cuatro cabezas y la tabla de pares de tokens sirven para analizar fenomenos de copia de contexto en lenguas ibericas.
- Evaluacion de optimizadores alternativos: el uso de NorMuon V5 con Newton-Schulz en tronco y expertos permite comparar su estabilidad frente a AdamW estandar.
- Experimentos de modelado de lenguaje en lenguas de bajo recurso: los resultados de BPB por lengua (castellano, catalan, gallego y euskera) ofrecen una referencia para medir el impacto de un modelo de ~233 M parametros en estas lenguas.
- Fine-tuning de tareas concretas: dado que el modelo no esta ajustado a instrucciones, puede servir como base para experimentos de fine-tuning supervisado en clasificacion de texto, traduccion o generacion en alguna de las cuatro lenguas.
- Benchmarking de servicios de inferencia: el tamano compacto (84 M parametros activos) permite probar pipelines de despliegue con código personalizado (trust_remote_code) en entornos controlados.

## Benchmarks y rendimiento

Los resultados publicados corresponden al examen v1.2 evaluado con lm-eval 0.4.13, Transformers 4.57.6, FP32 y `prefix_token_id=1`, con 600 documentos y una ponderacion del 40 % para castellano y un 20 % para cada una de las otras tres lenguas. La metrica es BPB (bits por byte), donde valores mas bajos indican mejor rendimiento.

| Tokens | ES | CA | GL | EU | BPB ponderado |
|---:|---:|---:|---:|---:|---:|
| 50 M | 1,1189 | 1,2495 | 1,3090 | 1,4480 | 1,2488 |
| 125 M | 1,0236 | 1,1452 | 1,2020 | 1,3317 | 1,1452 |
| 250 M | 0,9781 | 1,0873 | 1,1454 | 1,2644 | 1,0907 |
| 375 M | 0,9446 | 1,0476 | 1,1072 | 1,2188 | 1,0526 |
| 500 M | 0,9122 | 1,0078 | 1,0657 | 1,1669 | 1,0130 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos en BF16 de 232.771.456 parametros ocupan aproximadamente 465 MB, mas la tabla de pares de tokens, cache KV para 1.000 tokens y overhead del runtime.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A100 de 40 GB; para inferencia cabe con holgura en cualquier GPU consumer moderna (RTX 3090, RTX 4090) e incluso en GPU de 8 GB.
- Cabe en una GPU consumer: si, el tamano del repositorio (4,7 GB) corresponde a los cinco checkpoints; el checkpoint individual en BF16 es inferior a 1 GB.
- Opciones de despliegue: el modelo requiere `trust_remote_code=True` y codigo propio (modeling_cauce_moe.py), por lo que no es compatible sin adaptacion con vLLM, llama.cpp, Ollama o TGI. Las opciones disponibles son Transformers con codigo remoto o un script propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Cauce-MoE (este modelo) | 232,7 M totales / 84,1 M activos | 1.000 tokens | es, ca, gl, eu | no disponible | BPB ponderado 1,0130 |
| Modelos de la serie Minigolfo | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM4-MoE de AlejandroLavandeira | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos publicados en la informacion disponible para construir una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contexto muy corto (1.000 tokens): limita su uso en tareas con documentos largos o conversaciones multi-turno.
- No esta ajustado para seguir instrucciones: es un modelo base de prediccion del siguiente token; cualquier uso conversacional requerira fine-tuning.
- Resultados de una sola semilla: los BPB publicados provienen del entrenamiento con semilla 101, sin intervalos de confianza ni replicaciones.
- Licencia no disponible: no se indica licencia, lo que impide confirmar condiciones de uso comercial o redistribucion.
- Codigo personalizado: requiere `trust_remote_code=True` y revision manual de `modeling_cauce_moe.py` antes de ejecutarlo, con el riesgo asociado de ejecutar codigo no auditado.
- Riesgo de alucinacion: inherente a un modelo de 233 M parametros; no se dispone de evaluaciones de factualidad.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Cobertura linguistica limitada a cuatro lenguas ibericas; el rendimiento en euskera es significativamente peor (BPB 1,1669 frente a 0,9122 en castellano).
- Repositorio sin descargas ni likes: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/maarcoscuesta18/parametro-golfo-minigolfo-cauce-moe16-v5-bal-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Proyecto Parametro Golfo (Minigolfo): https://github.com/cervanteslabs/parametro-golfo
- Pull request de Cauce Lexico: https://github.com/cervanteslabs/parametro-golfo/pull/48
- Pull request de NorMuon: https://github.com/cervanteslabs/parametro-golfo/pull/67
- Pull request de GLM4-MoE (AlejandroLavandeira): https://github.com/cervanteslabs/parametro-golfo/pull/96
- Codigo y atribuciones de Cauce-MoE: https://github.com/maarcoscuesta18/parametro-golfo/tree/00bd59735920bd9d43cd40ffd802cd1a82ab56c0/cauce_moe
- Implementacion del modelo: https://github.com/maarcoscuesta18/parametro-golfo/blob/00bd59735920bd9d43cd40ffd802cd1a82ab56c0/cauce_moe/modeling_cauce_moe.py
