# f1rediablo/minigolfo-alberti-v4-s101

## Resumen

alberti-v4 es un modelo de lenguaje causal de tipo Transformer con mezcla de expertos (MoE) desarrollado por el usuario f1rediablo bajo el paraguas del proyecto Minigolfo. Cuenta con 713,66 M de parametros totales y 64,60 M activos, una configuracion que lo situa en la categoria de modelos pequenos de alta eficiencia computacional. Su entrenamiento se ha realizado bajo reglas estrictas de reproducibilidad: 1,53 vueltas secuenciales exactas sobre las primeras 500.000 filas del shard 0 de un corpus no especificado, lo que supone 764,992 M de tokens procesados dentro de un presupuesto de 2,9651e17 FLOPs.

El modelo destaca por una arquitectura inusualmente densa en mecanismos de memoria y recuperacion para su tamano: 18 capas con atencion desacoplada GQA, 18/18 capas MoE con 64 expertos y top-3, embeddings lexicos multi-profundidad, tres modulos Engram independientes, recuperacion intra-documento con 11 ramas de enrutamiento y un router CopyAbstain. La evaluacion oficial reporta 0,9534 BPB ponderado en el benchmark spanislm_bpb_heldout v1.2.

Su relevancia radica en que constituye un experimento reproducible de escalado eficiente en lenguas ibericas (ES, CA, GL, EU) con un presupuesto de computo documentado y auditable, y publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE (18 capas, d=512, GQA 6/2, head_dim=64) |
| Parametros totales | 713,66 M |
| Parametros activos | 64,60 M |
| Longitud de contexto | No especificada en la model card (evaluacion con max_length=1000) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; entrenamiento con BF16 y evaluacion FP32) |
| Idiomas soportados | ES, CA, GL, EU (segun la evaluacion oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco consta de 18 capas con dimension 512 y atencion desacoplada Q=384 / KV=128 (GQA con 6 cabezas de consulta y 2 de clave-valor, head_dim=64), cabeza LM completa de 512 a 16.384, Soft-XSA, GatedAttn, ValueRes v0, dos Value Embeddings simetricas en las capas (0,17) y (1,16), U-Net skips por canal, Canon-A/C con k=8, ReadoutSkip y backout sobre h_5, h_8 y -h_12. Las 18 capas son MoE-64 con top-3 y un experto compartido de 576 con puerta aprendida, usando pesos 3D nativos (F.grouped_mm en BF16 durante el entrenamiento y dispatch FP32 determinista en evaluacion), Spline-KAN C1 de 7 nudos, router en FP32 real y balanceo dual wRouter ponderado por idioma desde el paso 0 (40/20/20/20 multiplicado por byte^0,70).

El entrenamiento consume 764,992 M de tokens (1,53 vueltas sobre 500.000 filas del shard 0, sin barajar, 264.992 filas repetidas) dentro de un presupuesto de 2,9651e17 FLOPs con margen del +1,16 %. La optimizacion combina NorMuon W7 (NS-5 en tronco 2D, NS-3 en MoE 3D con Cautious WD 0,025), Safe Dense-Only AdEMAMix (alpha=3,0, beta3=0,995) restringido a matrices densas 2D, AdamW con wd=0,03 en tablas hash, Domain Annealing en tres fases, dropout acoplado a epoca y WSD 1-sqrt al 40 % con floor=0,005 y EMA=0,0020. El coste de entrenamiento fue de 0,9987 horas en una B200 a 212,8k tok/s.

Los mecanismos de memoria incluyen lex_v6 (10 tablas coprimas de 262k x 96 en UTF-8 ByteLevel), PLE-48 en todas las capas con inyeccion media, tres EngramModule independientes en las capas 5, 12 y post-tronco (6 x 65k x 32 con signo count-sketch +-1 y conv k=4, con engram_dropout acoplado a epoca), MorphEmbed (48) y MoS-Morph (48). La recuperacion intra-documento utiliza longitudes de sufijo 1..16 mediante doubling O(4*T^2), ROSA a doble profundidad (L0 16g y L9 canonico), CausalDeltaReadoutV2 con dos cabezas y puerta W_write, puntero multi-capa de 4 cabezas (3 de copia y 1 de induccion j+1), cuatro ordenes Kneser-Ney con descuento exacto (1..4g), sufijos largos 5..16g con 1-skip y una rama canonica ByteLevel, todo gestionado por un router CopyAbstain de 11 ramas.

## Capacidades

- Generacion de texto causal en espanol, catalan, gallego y euskera.
- Modelado de lenguaje a nivel de byte con embeddings lexicos y morfologicos (lex_v6, PLE-48, MorphEmbed, MoS-Morph).
- Recuperacion de contexto intra-documento mediante 11 ramas de enrutamiento con CopyAbstain.
- Mecanismos de copia y abstraccion controlados (CausalDeltaReadoutV2, puntero multi-capa de 4 cabezas).
- Memoria de n-gramas explicitada via cuatro ordenes Kneser-Ney (1..4g).
- Capacidad de induccion de cabeceras (Head 3) para continuaciones tipo j+1.
- No consta soporte de tool calling, function calling ni modo agentico en la informacion disponible.
- No consta modo de razonamiento extendido ni capacidades de vision o audio.

## Casos de uso

- Modelado de lenguaje en lenguas ibericas de bajo recurso: su entrenamiento equilibrado (40/20/20/20 por idioma) y evaluacion en ES, CA, GL y EU lo hacen adecuado como base para investigacion en linguas minorizadas donde los modelos generalistas tienen menor cobertura.
- Investigacion en mecanismos de memoria y copia: la arquitectura incluye Engram, ROSA, Kneser-Ney y CausalDeltaReadoutV2 como modulos explicitos, lo que permite estudiar ablaciones controladas sobre recuperacion de contexto y memorizacion.
- Experimentos de escalado eficiente: con 64,60 M de parametros activos y un presupuesto de FLOPs auditado, sirve para reproducir estudios sobre eficiencia de MoE en modelos por debajo de 1 B de parametros.
- Generacion de texto en entornos con recursos limitados: al ser un modelo pequeno con MoE disperso, puede desplegarse en GPUs de consumo para tareas de completado y puntuacion de texto.
- Benchmarking de BPB en castellano y lenguas peninsulares: permite comparar arquitecturas bajo la metrica spanislm_bpb_heldout v1.2, que reporta resultados por idioma.
- Base para ajuste fino en dominios concretos: la licencia Apache 2.0 y el formato safetensors estandar facilitan la adaptacion a tareas especificas de generacion en ES, CA, GL y EU.

## Benchmarks y rendimiento

Resultados oficiales de `spanislm_bpb_heldout` v1.2 (lm-eval 0.4.13, FP32, prefix_token_id=1):

| Corte | ES | CA | GL | EU | BPB ponderado |
|---|---:|---:|---:|---:|---:|
| ck_010 | 1,0634 | 1,1870 | 1,2416 | 1,3559 | 1,1823 |
| ck_025 | 0,9563 | 1,0571 | 1,1143 | 1,2115 | 1,0591 |
| ck_050 | 0,9086 | 0,9963 | 1,0554 | 1,1405 | 1,0019 |
| ck_075 | 0,8843 | 0,9638 | 1,0223 | 1,1016 | 0,9713 |
| ck_100 | 0,8703 | 0,9437 | 1,0045 | 1,0784 | 0,9534 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 1,5 GB para los 713,66 M de parametros totales, mas overhead de activaciones y estructuras auxiliares (tablas lex_v6 de 262k x 96 y Engram de 6 x 65k x 32).
- VRAM estimada en FP32: aproximadamente 2,9 GB solo para pesos, mas estructuras auxiliares.
- GPU recomendadas: el autor entreno en una B200; para inferencia, una RTX 4090 o superior es sobrada. Cabe en GPUs de consumo con 8 GB o mas si se aplica cuantizacion.
- Opciones de despliegue: no disponible; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la arquitectura incluye mecanismos custom (Engram, ROSA, CopyAbstain) que requeriran codigo de inferencia especifico.
- Latencia y throughput: el autor reporta 212,8k tok/s durante entrenamiento en una B200, pero no se ofrecen cifras de inferencia.

## Comparativa con modelos similares

No se han identificado modelos directamente comparables en la informacion disponible. Los criterios de comparacion (mismo tamano de parametros activos, mismo conjunto de idiomas ibericos, misma metrica BPB oficial) no tienen referentes documentados en la model card ni en la informacion proporcionada.

| Modelo | Parametros totales | Parametros activos | Contexto | BPB ponderado | Licencia |
|---|---:|---:|---:|---:|---|
| f1rediablo/minigolfo-alberti-v4-s101 | 713,66 M | 64,60 M | No disponible | 0,9534 | Apache 2.0 |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no ha publicado evaluaciones en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que su rendimiento en tareas de razonamiento, codigo o matematicas no esta documentado.
- La model card no declara explicitamente sesgos conocidos ni riesgos de alucinacion, aunque al ser un modelo entrenado sobre un corpus acotado (shard 0, 500.000 filas) el dominio de conocimiento es limitado y el riesgo de alucinacion en temas fuera de ese dominio es alto.
- La ventana de contexto no esta documentada; la evaluacion usa max_length=1000, lo que sugiere que las prestaciones fuera de ese rango no estan garantizadas.
- El soporte idiomatico se limita a ES, CA, GL y EU segun la evaluacion; no hay evidencia de competencia multilingue amplia.
- La arquitectura incluye modulos custom (Engram, ROSA, CopyAbstain, Spline-KAN) que no son estandar en frameworks de inferencia habituales; para produccion habra que portar o reimplementar el forward pass.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de madurez o mantenimiento posterior.
- El entrenamiento se realizo con 264.992 filas repetidas sobre las 500.000 originales; las metricas reportadas corresponden a ese regimen de datos y no necesariamente se generalizan fuera del benchmark spanislm_bpb_heldout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/f1rediablo/minigolfo-alberti-v4-s101
