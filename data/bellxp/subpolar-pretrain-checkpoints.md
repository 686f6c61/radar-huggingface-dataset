# BellXP/SubPolar-Pretrain-Checkpoints

## Resumen

SubPolar-Pretrain-Checkpoints es una coleccion de 39 checkpoints de preentrenamiento publicados por el autor BellXP en el repositorio de Hugging Face `BellXP/SubPolar-Pretrain-Checkpoints`. Los pesos corresponden a arquitecturas Qwen3 en tres escalas (150M, 400M y 1.3B de parametros) entrenadas sobre el dataset FineWeb-Edu en ingles, y estan disenados para reproducir y comparar el optimizador propuesto por el autor, SubPolar, frente a alternativas como Muon, AdamW, FIRA, GaLore2, APOLLO y SCALE.

El elemento diferencial no es la arquitectura del modelo, que es el transformer denso estandar de la familia Qwen3, sino el procedimiento de optimizacion: SubPolar actualiza matrices lineales de pesos sin modificar en estado `O(r(m + n))` y desacopla el rango instantaneo del paso `r` del rango acumulado a lo largo de `T` pasos mediante equivarianza de isometrias por la izquierda y transporte de proyeccion continuo `Q_t = P_t^T P_{t-1}`. El conjunto sirve como material experimental reproducible: cada subcarpeta contiene un modelo autonomo en `bfloat16 safetensors`, con configuracion, tokenizer y pesos, acompanado de registros de campana y checkpoints derivados de SFT y RLVR.

El repositorio ocupa 37.8 GB (273 archivos) y esta fechado en diciembre de 2026. Es relevante ahora porque permite auditar desde fuera las afirmaciones de un articulo de optimizacion de memoria y rango completo, comprobando metricas de perdida de validacion y evaluacion zero-shot en seis tareas para cada variante y rango. La ventana de contexto de entrenamiento es de 1024 tokens, lo que lo situa como un banco de experimentos de investigacion mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con embeddings atados en 150M y 400M y sin atar en 1.3B |
| Parametros totales | Tres escalas: Qwen3-150M (d=768), Qwen3-400M (d=1024) y Qwen3-1.3B (d=2048) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens de entrenamiento (secuencia `L=1024`) |
| Tipos de cuantizacion | Pesos publicados en `bfloat16`; no se distribuyen versiones cuantizadas (no disponible GGUF, int8, int4) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`model.safetensors`) junto con `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`, `vocab.json` y `merges.txt` |

Datos adicionales por escala, segun la model card:

| Escala | Dimension `d` | Pasos | Tokens de entrenamiento | Tamano por subcarpeta | Checkpoints |
|---|---:|---:|---:|---:|---:|
| Qwen3-150M | 768 | 6.000 | 3,15B | 395,9 MB | 23 |
| Qwen3-400M | 1024 | 16.000 | 8,39B | 863,9 MB | 10 |
| Qwen3-1.3B | 2048 | 40.000 | 20,97B | 3,42 GB | 6 |

Protocolo comun: secuencia `L=1024`, batch global de 512 (524.288 tokens por paso), tokenizer de Qwen3.

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer causal denso de la familia Qwen3 con normalizacion y mecanismos de atencion estandar del modelo de referencia, sin modificaciones estructurales. Las dimensiones de modelo empleadas son `d=768` con embeddings atados (150M), `d=1024` con embeddings atados (400M) y `d=2048` con embeddings sin atar (1.3B). El entrenamiento se realiza sobre FineWeb-Edu en ingles con el tokenizer de Qwen3 y una ventana fija de 1024 tokens, con 3,15B tokens vistos en 150M, 8,39B en 400M y 20,97B en 1.3B (entre 20 y 41 tokens por parametro segun la escala).

La innovacion tecnica esta en el optimizador, no en la red: SubPolar actualiza matrices lineales `m x n` sin modificar en estado `O(r(m + n))` y separa el rango ``r`` del paso del rango acumulado a lo largo del entrenamiento, permitiendo alcanzar el rango completo `min(m, n)` mediante equivarianza de isometrias por la izquierda y el operador de transporte de proyeccion `Q_t = P_t^T P_{t-1}`. Los checkpoints incluidos cubren variantes de rango (`r=192`, `r=384`, `r=1024`), tasas de aprendizaje (`3e-3`, `6e-3`), regularizacion de ortogonalidad (`res 0.5`, `res 1.0`), polar suave (`alpha=0.15`), reinicio periodico cada 200 pasos con y sin `Q_t`, y ablaciones como SubPolar-Vocab. La comparativa se cierra con Muon (bf16 y 8bit), AdamW (fp32 y 8bit, `beta2=0.999` y `0.95`), FIRA (`r=192`), GaLore2 (`r=192`), APOLLO (`r=192` con tasa de 3e-3 y 1e-2) y SCALE. No se menciona en la informacion disponible ninguna fase de RLHF o DPO para estos checkpoints de preentrenamiento; los repositorios separados de SFT (21 modelos) y RLVR (27 modelos) se anuncian como complementarios.

## Capacidades

- Generacion de texto causal en ingles a partir de modelos preentrenados de 150M, 400M y 1.3B parametros.
- Modelado de lenguaje base: continuacion de texto, perplejidad y evaluacion zero-shot en seis tareas (metrica ZS-6 reportada en la model card).
- Capacidad de razonamiento y codigo limitada por el preentrenamiento exclusivamente en FineWeb-Edu y por el entrenamiento sin instrucciones ni ajuste por preferencias.
- Soporte de tool calling / function calling: no disponible (no hay SFT de instrucciones en este repositorio).
- Soporte de agentes y razonamiento multi-paso: no disponible sin los checkpoints SFT/RLVR complements.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna de vision, audio o modo de pensamiento; el interes es comparativo de optimizacion (perdida de validacion, ZS-6 y estado del optimizador en MiB).
- Integracion directa con la libreria `transformers` y compatibilidad anunciada con endpoints; cargable en `torch.bfloat16`.
- Uso con vLLM mediante descarga local de una subcarpeta concreta, ya que el repositorio multi-checkpoint no tiene `config.json` en la raiz.

## Casos de uso

- Reproduccion de experimentos de optimizacion: cargar cada subcarpeta (`qwen3-150m/subpolar/r384`, `qwen3-150m/muon/bf16`, `qwen3-150m/adamw/fp32`, entre otras) y comparar perdida de validacion y ZS-6 para verificar las cifras publicadas, por ejemplo 3,0897 frente a 3,0458 en 150M.
- Auditoria del coste de estado del optimizador: los datos de la model card permiten contrastar el estado total en memoria (114,10 MiB en SubPolar `r=384` frente a 1.034,41 MiB en Muon o 1.466,41 MiB en AdamW fp32) antes de extrapolar a modelos mayores.
- Investigacion de metodos de bajo rango: comparar SubPolar con FIRA, GaLore2 y APOLLO bajo el mismo protocolo (`r=192`, FineWeb-Edu, 6.000 pasos) en el caso 150M para estudiar el efecto del rango instantaneo frente al rango acumulado.
- Estudio de inicializacion y transferencia de subespacios: analizar si el transporte de proyeccion `Q_t` mejora el reinicio periodico comparando `periodic200-transport` con `periodic200-notransport`.
- Base para ajuste fino de bajo coste: partir de los checkpoints 400M o 1.3B como inicializacion de investigaciones de SFT en ingles y comprobar si los modelos enlazados de SFT y RLVR derivan de estas bases.
- Evaluacion en entorno consumer: desplegar el checkpoint de 150M (395,9 MB en bf16) en una GPU de gama media para pruebas de generacion y perplejidad sobre texto tecnico ingles.
- Referencia docente: usar las 23 variantes de 150M para ilustrar empiricamente el compromiso entre rango de optimizacion, tasa de aprendizaje y calidad final en un modelo entrenable en horas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos facilitados son perdida de validacion y ZS-6 para la escala de 150M (semilla 1337), que se reproducen a continuacion por su valor comparativo:

| Subcarpeta | Optimizador | Rango | LR | Perdida val. | ZS-6 (%) | Estado total (MiB) |
|---|---|---|---:|---:|---:|---:|
| `qwen3-150m/muon/bf16` | Muon | Completo | 3e-3 | 3,0458 | 48,02 | 1.034,41 |
| `qwen3-150m/muon/8bit` | Muon-8bit | Completo | 3e-3 | 3,0495 | 48,00 | 962,72 |
| `qwen3-150m/subpolar/r384-lr6e-3-no-ns1` | SubPolar | 384 | 6e-3 | 3,0896 | 47,32 | 114,10 |
| `qwen3-150m/subpolar/r384-lr6e-3` | SubPolar | 384 | 6e-3 | 3,0897 | 46,99 | 114,10 |
| `qwen3-150m/adamw/8bit` | AdamW-8bit | Completo | 3e-3 | 3,0919 | 47,66 | 372,33 |
| `qwen3-150m/subpolar/r384-lr6e-3-alpha0.15` | SubPolar suave | 384 | 6e-3 | 3,0953 | 47,82 | 114,10 |
| `qwen3-150m/subpolar/r384` | SubPolar | 384 | 3e-3 | 3,1013 | 48,17 | 114,10 |
| `qwen3-150m/adamw/fp32` | AdamW | Completo | 3e-3 | 3,1078 | 46,93 | 1.466,41 |
| `qwen3-150m/subpolar/r384-lr6e-3-periodic200-transport` | SubPolar | 384 | 6e-3 | 3,1085 | 47,42 | 114,10 |
| `qwen3-150m/subpolar/r384-lr6e-3-periodic200-notransport` | SubPolar | 384 | 6e-3 | 3,1096 | 47,28 | 114,10 |
| `qwen3-150m/subpolar/r384-res1.0` | SubPolar | 384 | 3e-3 | 3,1110 | 47,11 | 114,10 |
| `qwen3-150m/fira/r192` | FIRA | 192 | 1e-2 | 3,1860 | 46,28 | 1.090,66 |
| `qwen3-150m/subpolar/r192` | SubPolar | 192 | 6e-3 | 3,2036 | 45,89 | 60,43 |
| `qwen3-150m/subpolar/r192-res1.0` | SubPolar | 192 | 6e-3 | 3,2052 | 46,19 | 60,43 |
| `qwen3-150m/subpolar/r192-res0.5` | SubPolar | 192 | 6e-3 | 3,2072 | 46,13 | 60,43 |
| `qwen3-150m/galore2/r192` | GaLore2 | 192 | 1e-2 | 3,2865 | 46,06 | 1.090,66 |
| `qwen3-150m/apollo/r192-lr3e-3` | APOLLO | 192 | 3e-3 | 3,3020 | 45,57 | 1.090,66 |
| `qwen3-150m/scale` | SCALE | Completo | 3e-3 | 3,3430 | 44,38 | 890,41 |
| `qwen3-150m/subpolar/r384-spvocab` | SubPolar-Vocab | 384 | 3e-3 | 3,3490 | 43,71 | 132,16 |

Nota de la model card sobre consistencia estadistica: para comparaciones en 150M debe usarse su Tabla B con media de 3 semillas y desviacion tipica muestral; la media de 3 semillas para SubPolar `r384-lr6e-3` es 3,0889 +/- 0,0023, frente a 3,0897 de la subcarpeta de semilla unica 1337. La fila de `qwen3-150m/apollo/r192` con tasa de 1e-2 aparece truncada en el material disponible (perdida de validacion 3,3579 y ZS-6 45,16 parcialmente visibles).

## Requisitos de hardware

- VRAM estimada en inferencia, por escala y en `bfloat16`: aproximadamente 0,4 GB de pesos para 150M, 0,9 GB para 400M y 3,4 GB para 1.3B, a los que anadir la cache KV para contexto de 1024 tokens (unos pocos cientos de MB en las escalas mayores segun batch).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente para 150M y 400M. Para 1.3B en bf16 con batch moderado bastan 6-8 GB de VRAM, por lo que caben en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores. Para entrenamiento o evaluacion de decenas de subcarpetas en paralelo se recomienda A100, H100 o varias RTX 4090.
- Cabe en GPU consumer: si, en las tres escalas; el relevante es 1.3B, que con 3,42 GB de pesos en bf16 se ajusta a tarjetas de 8 GB o mas.
- Opciones de despliegue: `transformers` con `torch.bfloat16` y `device_map="auto"`; vLLM cargando una subcarpeta descargada con `snapshot_download(..., allow_patterns=f"{subfolder}/*")` porque no existe `config.json` en la raiz del repositorio. No se distribuyen pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion previa; no se documenta integracion con TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: 37,8 GB completos para el repositorio; 395,9 MB, 863,9 MB y 3,42 GB por subcarpeta segun escala.
- Memoria del optimizador (solo relevante si se reentrena): los datos de la model card indican estado oculto 2D de 113,36 MiB y estado total de 114,10 MiB para SubPolar `r=384` en 150M, frente a 144,00 / 1.034,41 MiB en Muon bf16 y 576,00 / 1.466,41 MiB en AdamW fp32.

## Comparativa con modelos similares

| Modelo / variante | Parametros | Contexto | Metrica comparable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SubPolar (Qwen3-150M, `r=384`, LR 6e-3) | 150M | 1024 | 3,0897 de perdida val.; 46,99% ZS-6 | Apache-2.0 | HF, `BellXP/SubPolar-Pretrain-Checkpoints` |
| Muon (Qwen3-150M, bf16) | 150M | 1024 | 3,0458 de perdida val.; 48,02% ZS-6 | Apache-2.0 | Misma coleccion, subcarpeta `qwen3-150m/muon/bf16` |
| AdamW-8bit (Qwen3-150M) | 150M | 1024 | 3,0919 de perdida val.; 47,66% ZS-6 | Apache-2.0 | Misma coleccion, `qwen3-150m/adamw/8bit` |
| GaLore2 (Qwen3-150M, `r=192`) | 150M | 1024 | 3,2865 de perdida val.; 46,06% ZS-6 | Apache-2.0 | Misma coleccion, `qwen3-150m/galore2/r192` |
| APOLLO (Qwen3-150M, `r=192`, LR 3e-3) | 150M | 1024 | 3,3020 de perdida val.; 45,57% ZS-6 | Apache-2.0 | Misma coleccion, `qwen3-150m/apollo/r192-lr3e-3` |
| SCALE (Qwen3-150M) | 150M | 1024 | 3,3430 de perdida val.; 44,38% ZS-6 | Apache-2.0 | Misma coleccion, `qwen3-150m/scale` |
| Qwen3 oficial (150M / 400M / 1.3B) | 150M-1.3B | mayor que 1024 (no especificado aqui) | No comparable: distinto presupuesto de entrenamiento y datos | Apache-2.0 (segun tag del repo) | Repositorio oficial de Qwen |

La comparacion realmente informativa es interna: SubPolar `r=384` con LR 6e-3 iguala Practicamente a AdamW-8bit en perdida de validacion (3,0897 frente a 3,0919) con el 30% del estado total (114,10 frente a 372,33 MiB), mientras que queda por detras de Muon bf16 (3,0458) pero con el 11% de su estado (114,10 frente a 1.034,41 MiB). Frente a FIRA, GaLore2 y APOLLO, SubPolar en rango 192 obtiene mejor perdida de validacion con menos de la decima parte del estado.

## Limitaciones y advertencias

- Solo ingles: el entrenamiento se restringe a FineWeb-Edu en ingles; el uso en castellano producira resultados degradados.
- Ventana de contexto de 1024 tokens: insuficiente para tareas que requieran documentos largos, multi-turno extenso o razonamiento sobre codigo de repositorio.
- Modelos de preentrenamiento sin alineacion: no han pasado por SFT ni RLHF/DPO en este repositorio, por lo que no siguen instrucciones de forma fiable ni son seguros para atencion al cliente o agentes en produccion.
- Riesgo de alucinacion alto en generacion abierta, propio de un modelo base de 150M a 1.3B entrenado en un corpus educativo filtrado.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible; cabe esperar los sesgos heredados de FineWeb-Edu y de los textos web en ingles.
- Advertencia metodologica del propio autor: las cifras de la Tabla A corresponden a una unica semilla (1337); para comparaciones estadisticas en 150M debe usarse la Tabla B con media de 3 semillas y desviacion tipica muestral (3,0889 +/- 0,0023 para SubPolar `r384-lr6e-3`). No extender conclusiones de una semilla a afirmaciones significativas.
- Variabilidad no explicada entre ejecuciones con la misma configuracion: la subcarpeta `qwen3-150m/subpolar/r384-lr6e-3` registra 3,0897 y 46,99% ZS-6, mientras que la repeticion equivalente con seguimiento por transporte registra 3,0893 y 47,74%; hay que asumir ruido de ejecucion.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantia ni soporte; los pesos se publican como material de investigacion.
- No hay pesos cuantizados ni GGUF: el despliegue en entornos con poca memoria exige conversion propia.
- Estructura multi-checkpoint: al no existir `config.json` en la raiz, las herramientas que esperan un repositorio plano (vLLM, pipelines estandar) fallan si no se apunta a la subcarpeta concreta.
- Cero descargas y cero likes en el momento de la consulta: los resultados no estan replicados por terceros en la informacion disponible.
- Autor unico (BellXP) y preprint no revisado por pares: tratar las mejoras anunciadas como hipotesis verificable, no como resultado consolidado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Preprint (PDF): https://github.com/BellXP/subpolar/releases/download/v1.0/SubPolar_preprint.pdf
- Repositorio GitHub del proyecto: https://github.com/BellXP/subpolar
- Coleccion en Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Registros de campana (dataset): https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints SFT: https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Checkpoints RLVR: https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
