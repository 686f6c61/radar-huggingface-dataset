# BellXP/SubPolar-Pretrain-Checkpoints

## Resumen

SubPolar Pretrain Checkpoints es una coleccion de 34 checkpoints de preentrenamiento en precision BF16 (238 archivos, 36,29 GB) sobre arquitecturas derivadas de Qwen3 en tres escalas: Qwen3-150M, Qwen3-400M y Qwen3-1.3B. La publica el autor BellXP como material reproducible del preprint *SubPolar: Subspace Polar Optimization for Memory-Efficient Full-Parameter LLM Pretraining and Post-Training*.

El objetivo del repositorio no es ofrecer un modelo listo para produccion, sino servir de evidencia experimental de un optimizador de entrenamiento completo con memoria reducida: SubPolar mantiene en BF16 los pesos del modelo y comprime el estado del optimizador mediante optimizacion en subespacios de rango bajo y descomposicion polar. Cada subcarpeta corresponde a un checkpoint independiente entrenado desde cero sobre FineWeb-Edu con el tokenizador de Qwen3.

Los checkpoints permiten comparar SubPolar frente a AdamW FP32, AdamW de 8 bits, Muon, Muon de 8 bits, GaLore2, FIRA, APOLLO y SCALE bajo el mismo protocolo de datos (secuencia de 1024 tokens, batch global de 512, semilla 1337). El modelo de 1.3B acumula 40.000 pasos y 20,97 mil millones de tokens vistos; el de 400M, 16.000 pasos y 8,39 mil millones; el de 150M, 6.000 pasos y 3,15 mil millones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3; embeddings atados en 150M y 400M, no atados en 1.3B; dimension oculta d=768 (150M), d=1024 (400M) y d=2048 (1.3B) |
| Parametros totales | Tres escalas: Qwen3-150M, Qwen3-400M y Qwen3-1.3B |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | 1024 tokens durante el preentrenamiento; longitud maxima de inferencia no disponible |
| Tipos de cuantizacion | No disponible en el repositorio; todos los checkpoints se distribuyen en BF16 (no se publican conversiones GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors; cada subcarpeta incluye config.json, generation_config.json, model.safetensors, tokenizer.json, tokenizer_config.json, vocab.json y merges.txt |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3 decoder-only aplicada a tres configuraciones de preentrenamiento: 150M con `d=768` y embeddings atados, 400M con `d=1024` y embeddings atados, y 1.3B con `d=2048` y embeddings no atados. Todos los modelos se entrenan sobre FineWeb-Edu tokenizado con el tokenizador de Qwen3, con longitud de secuencia `L=1024` y batch global de 512, lo que equivale a 524.288 tokens por paso. El modelo de 150M se entrena 6.000 pasos (3,15 mil millones de tokens), el de 400M 16.000 pasos (8,39 mil millones) y el de 1.3B 40.000 pasos (20,97 mil millones).

La innovacion tecnica es el propio optimizador SubPolar: se mantienen los pesos parametrizados en BF16 y se restringe la actualizacion a un subespacio de rango `r` (`d/2` o `d/4` segun el checkpoint), eliminando la componente ortogonal mediante descomposicion polar. En la version "pure" se elimina ademas el estado de Adam restante, con lo que el estado total del optimizador cae a 114,10 MiB en el 150M con `r=384` frente a 1.466,41 MiB de AdamW FP32, y a 397,27 MiB en el 400M con `r=512` frente a 3.251,41 MiB de AdamW FP32, manteniendose el numero de parametros entrenados completo. Se publican tambien variantes con reescalado de la componente ortogonal (0,5 y 1,0) y la ablacion SubPolar-Vocab. No hay RLHF ni DPO: son checkpoints de preentrenamiento; existen repositorios separados de SFT (18 modelos) y RLVR (16 modelos).

## Capacidades

- Generacion de texto en ingles a partir de modelos preentrenados de 150M, 400M y 1.3B parametros.
- Reproduccion de experimentos de optimizacion: cada subcarpeta es un checkpoint final aislado comparado bajo el mismo protocolo y la misma semilla.
- Evaluacion de perdida de validacion en FineWeb-Edu y de una metrica ZS-6 (%) de tareas zero-shot de seis tareas, reportadas en la tabla del autor.
- Servido como modelo causal estandar de Hugging Face, con compatibilidad declarada de endpoints (`endpoints_compatible`) mediante el pipeline text-generation.
- Uso con vLLM y Transformers descargando una sola subcarpeta mediante `snapshot_download` y `allow_patterns`, al no existir un config.json raiz en el repositorio multi-checkpoint.
- No se documentan capacidades de tool calling, razonamiento multi-paso, vision, audio, modo thinking ni otros idiomas distintos del ingles.

## Casos de uso

- Investigacion sobre optimizadores de memoria reducida: comparar, para un mismo presupuesto de datos, el val loss y las metricas zero-shot de SubPolar frente a AdamW, Muon, GaLore2, FIRA, APOLLO y SCALE usando los checkpoints ya publicados sin reentrenar.
- Reproducibilidad de experimentos a pequena escala: el Qwen3-150M con 6.000 pasos y 3,15 mil millones de tokens permite iterar protocolos de preentrenamiento en un coste de computo reducido, y los pesos finales quedan congelados para verificar resultados.
- Ajuste fino ligero (SFT/LoRA) sobre un modelo base de 150M o 400M: los checkpoints sirven como inicializacion para experimentos de post-entrenamiento en tareas especificas de ingles con presupuesto de GPU limitado.
- Estudio de taxonomias de estado del optimizador: las metricas de "Hidden-2D (MiB)" y "Total State (MiB)" de cada checkpoint permiten cuantificar el ahorro de memoria real del metodo frente a baseline concretos en la misma escala.
- Pruebas de integracion de despliegue: con los siete archivos autocontenidos de cada subcarpeta se puede validar el pipeline de carga en Transformers y vLLM, comprobar el template de chat del tokenizador y medir throughput en modelos pequenos antes de escalar.
- Demostraciones academicas y docencia: modelos de 150M y 400M entrenados desde cero con semilla fija y conjunto de datos publico permiten ilustrar el efecto de la tasa de aprendizaje, el rango `r` y la retencion ortogonal en graficas reproducibles.
- Analisis de calidad del texto generado en dominios educativos: al estar entrenados exclusivamente sobre FineWeb-Edu, sirven para estudiar sesgos y estilos de ese corpus en un modelo causal de juguete antes de trasladar conclusiones a escalas mayores.

## Benchmarks y rendimiento

Los datos publicados por el autor son de perdida de validacion y de la metrica agregada ZS-6 (%), en semilla unica 1337 (Tabla A). El autor advierte que para comparaciones estadisticas en Qwen3-150M debe usarse la media de 3 semillas (Tabla B), que no aparece completa en la informacion disponible.

### Qwen3-150M (6.000 pasos, 3,15B tokens, L=1024)

| Subcarpeta | Optimizador | Rango | LR | Val loss | ZS-6 (%) | Estado total (MiB) |
|---|---|---|---:|---:|---:|---:|
| `muon/bf16` | Muon (BF16) | Full | 3e-3 | 3,0458 | 48,02 | 1.034,41 |
| `muon/8bit` | Muon-8bit (FP8) | Full | 3e-3 | 3,0495 | 48,00 | 962,72 |
| `subpolar/r384-lr6e-3` | SubPolar (r=384, pure) | 384 (d/2) | 6e-3 | 3,0897 | 46,99 | 114,10 |
| `adamw/8bit` | AdamW-8bit | Full | 3e-3 | 3,0919 | 47,66 | 372,33 |
| `subpolar/r384` | SubPolar (r=384, pure) | 384 (d/2) | 3e-3 | 3,1013 | 48,17 | 114,10 |
| `adamw/fp32` | AdamW (FP32) | Full | 3e-3 | 3,1078 | 46,93 | 1.466,41 |
| `subpolar/r384-res1.0` | SubPolar (r=384, ortho-res 1.0) | 384 (d/2) | 3e-3 | 3,1110 | 47,11 | 114,10 |
| `fira/r192` | FIRA | 192 (d/4) | 1e-2 | 3,1860 | 46,28 | 1.090,66 |
| `subpolar/r192` | SubPolar (r=192, pure) | 192 (d/4) | 6e-3 | 3,2036 | 45,89 | 60,43 |
| `subpolar/r192-res1.0` | SubPolar (r=192, ortho-res 1.0) | 192 (d/4) | 6e-3 | 3,2052 | 46,19 | 60,43 |
| `subpolar/r192-res0.5` | SubPolar (r=192, ortho-res 0.5) | 192 (d/4) | 6e-3 | 3,2072 | 46,13 | 60,43 |
| `galore2/r192` | GaLore2 | 192 (d/4) | 1e-2 | 3,2865 | 46,06 | 1.090,66 |
| `apollo/r192-lr3e-3` | APOLLO (LR ajustada) | 192 (d/4) | 3e-3 | 3,3020 | 45,57 | 1.090,66 |
| `scale` | SCALE | Full | 3e-3 | 3,3430 | 44,38 | 890,41 |
| `subpolar/r384-spvocab` | SubPolar-Vocab (ablacion) | 384 (d/2) | 3e-3 | 3,3490 | 43,71 | 132,16 |
| `apollo/r192` | APOLLO (LR del paper) | 192 (d/4) | 1e-2 | 3,3579 | 45,16 | 1.090,66 |
| `apollo/mini` | APOLLO-Mini | 1 | 1e-2 | 3,4250 | 43,80 | 891,45 |
| `subpolar/r192-spvocab` | SubPolar-Vocab (ablacion) | 192 (d/4) | 3e-3 | 3,6150 | 40,60 | 69,17 |

### Qwen3-400M (16.000 pasos, 8,39B tokens, L=1024)

| Subcarpeta | Optimizador | Rango | LR | Val loss | ZS-6 (%) | Estado total (MiB) |
|---|---|---|---:|---:|---:|---:|
| `muon/bf16` | Muon (BF16) | Full | 2e-3 | 2,7316 | 53,29 | 1.703,41 |
| `muon/8bit` | Muon-8bit (FP8) | Full | 2e-3 | 2,7340 | 53,34 | 1.446,25 |
| `adamw/8bit` | AdamW-8bit | Full | 2e-3 | 2,7617 | 52,66 | 825,55 |
| `adamw/fp32` | AdamW (FP32) | Full | 2e-3 | 2,7629 | 52,63 | 3.251,41 |
| `subpolar/r512` | SubPolar (r=512) | 512 (d/2) | 2e-3 | 2,7847 | 52,49 | 397,27 |
| `scale` | SCALE | Full | 2e-3 | 2,8656 | 49,67 | 1.187,41 |
| `fira/r256` | FIRA | 256 (d/4) | 1e-2 | 2,8699 | 51,02 | 1.907,41 |
| `subpolar/r256` | SubPolar (r=256) | 256 (d/4) | 4e-3 | 2,8760 | 50,72 | 214,15 |

Los datos de Qwen3-1.3B y la Tabla B multi-semilla no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia en BF16: aproximadamente 0,8 GB de pesos por checkpoint de 150M (395,9 MB por subcarpeta), 1,7 GB por checkpoint de 400M (863,9 MB) y 6,8 GB por checkpoint de 1.3B (3,42 GB), mas la cache KV.
- Cache KV estimada para 1024 tokens en BF16: en el orden de decenas de MB en el 150M y 400M, y algunos cientos de MB en el 1.3B; no se publican medidas exactas.
- Cualquier GPU consumer reciente puede ejecutar los checkpoints de 150M y 400M; el de 1.3B cabe en tarjetas de 8-12 GB como RTX 3060, RTX 4060 Ti o RTX 4070, y con holgura en RTX 4090.
- No se documenta despliegue en GGUF ni en llama.cpp/Ollama; las rutas soportadas son Transformers y vLLM, con descarga por subcarpeta.
- Throughput y latencia no disponibles en la informacion proporcionada.
- Para entrenar con el protocolo publicado (batch 512 de longitud 1024) se necesita capacidad de computo muy superior a la de una GPU consumer; el repositorio no publica requisitos de entrenamiento.

## Comparativa con modelos similares

La comparativa natural es contra las propias familias de checkpoints publicadas por el autor bajo el mismo protocolo. No hay modelos externos comparables con estas metricas publicadas en la informacion disponible.

| Modelo | Parametros | Contexto | Val loss (150M) | ZS-6 (%) | Estado optimizador (150M) | Licencia |
|---|---|---:|---:|---:|---:|---|
| SubPolar (r=384, pure) | Qwen3-150M | 1024 | 3,1013 | 48,17 | 114,10 MiB | Apache-2.0 |
| Muon (BF16) | Qwen3-150M | 1024 | 3,0458 | 48,02 | 1.034,41 MiB | Apache-2.0 |
| AdamW (FP32) | Qwen3-150M | 1024 | 3,1078 | 46,93 | 1.466,41 MiB | Apache-2.0 |
| AdamW-8bit | Qwen3-150M | 1024 | 3,0919 | 47,66 | 372,33 MiB | Apache-2.0 |
| GaLore2 (r=192) | Qwen3-150M | 1024 | 3,2865 | 46,06 | 1.090,66 MiB | Apache-2.0 |

| Modelo | Parametros | Contexto | Val loss (400M) | ZS-6 (%) | Estado optimizador (400M) | Licencia |
|---|---|---:|---:|---:|---:|---|
| SubPolar (r=512) | Qwen3-400M | 1024 | 2,7847 | 52,49 | 397,27 MiB | Apache-2.0 |
| Muon (BF16) | Qwen3-400M | 1024 | 2,7316 | 53,29 | 1.703,41 MiB | Apache-2.0 |
| AdamW (FP32) | Qwen3-400M | 1024 | 2,7629 | 52,63 | 3.251,41 MiB | Apache-2.0 |
| FIRA (r=256) | Qwen3-400M | 1024 | 2,8699 | 51,02 | 1.907,41 MiB | Apache-2.0 |

## Limitaciones y advertencias

- Los repositorios son artefactos de investigacion: 0 descargas y 0 likes en el momento de la consulta, creados el 23 de diciembre de 2026 y actualizados el 24 de diciembre de 2026; no hay validacion independiente publicada.
- No son modelos instructivos ni alineados: no hay RLHF ni DPO, por lo que no siguen instrucciones de forma fiable. Para uso conversacional hay que usar los repositorios SFT o RLVR del autor.
- Idioma limitado a ingles: FineWeb-Edu es practicamente monolingue en ingles, y el tokenizador de Qwen3 puede mostrar comportamientos degradados en castellano.
- Ventana de contexto entrenada de solo 1024 tokens; tareas que requieran contextos largos no estan soportadas por el preentrenamiento publicado.
- Metrica ZS-6 agregada y con semilla unica: el propio autor advierte de que la semilla 1337 no debe usarse para inferencia estadistica en el 150M y remite a la Tabla B multi-semilla, no incluida en la informacion disponible.
- Riesgo de alucinacion alto por tratarse de modelos muy pequenos preentrenados sin ajuste: no deben usarse como fuente factual.
- Los checkpoints de 150M y 400M usan embeddings atados; las diferencias de calidad pueden estar dominadas por esa restriccion arquitectonica y no generalizar a escalas mayores.
- El repositorio no contiene config.json en la raiz: cargar `from_pretrained` sobre el repo completo falla y es obligatorio indicar `subfolder` o descargar la subcarpeta. Para vLLM hay que descargar con `snapshot_download` y `allow_patterns` y apuntar a la ruta local.
- Licencia Apache-2.0, sin restricciones adicionales declaradas para uso comercial de los pesos, aunque las condiciones de uso derivadas de la arquitectura Qwen3 y del dataset FineWeb-Edu deben revisarse en sus fuentes originales.
- El tamano del repositorio (35,9 GB) obliga a descargar por subcarpeta; descargar todo el repo no es necesario para evaluar un unico checkpoint.
- No se han publicado conversiones cuantizadas; el despliegue en entornos con VRAM reducida exige cuantizacion propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BellXP/SubPolar-Pretrain-Checkpoints
- Coleccion SubPolar en Hugging Face: https://huggingface.co/collections/BellXP/subpolar-6b2bb6cbe50f7c173a4e6f15
- Preprint (PDF): https://github.com/BellXP/subpolar/blob/main/docs/assets/SubPolar_preprint.pdf
- Repositorio GitHub: https://github.com/BellXP/subpolar
- Registros de la campana de entrenamiento: https://huggingface.co/datasets/BellXP/SubPolar-Logs
- Checkpoints SFT (18 modelos): https://huggingface.co/BellXP/SubPolar-SFT-Checkpoints
- Checkpoints RLVR (16 modelos): https://huggingface.co/BellXP/SubPolar-RLVR-Checkpoints
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
