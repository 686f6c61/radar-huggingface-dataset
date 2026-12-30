# luisagreda-aidev/pwtp-prot-35m-uniref50-0bp

## Resumen

PWTP-Prot-35M es un modelo de lenguaje para proteinas (protein masked language model) de tipo ESM-2 a escala 35M, con 36.222.497 parametros, desarrollado por Luis Eduardo Agreda Gonzalez (investigador independiente, Caracas, Venezuela). Su caracteristica diferencial es que se ha entrenado y ejecutado con el algoritmo PWTP (Polar-Woodbury Target Propagation) en su version 0.10.0, un metodo de credit assignment sin retropropagacion: todos los parametros tienen `requires_grad=False` y nunca se invoca `loss.backward()` durante el preentrenamiento ni en inferencia.

El modelo resuelve la tarea de modelado de lenguaje enmascarado bidireccional (MLM) sobre secuencias de proteinas de UniRef50 y genera representaciones de 512 dimensiones utiles downstream (estructura secundaria, localizacion subcelular, quimica de sustituciones) sin ajuste fino. Es relevante ahora porque demuestra que un entrenamiento completamente libre de backpropagation puede igualar o superar a lineas base de retropropagacion (AdamW, Muon) en el mismo presupuesto de tiempo de pared (600 s sobre 2x NVIDIA Tesla T4, 39,91 millones de residuos vistos) y con mayor throughput.

La ficha refleja la informacion publicada en la model card en el momento de la consulta (creada el 30 de diciembre de 2026, 0 descargas, 0 likes); algunos valores no aparecen en la fuente y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional tipo ESM-2: L=12 capas, D=512, H=8 cabezas, D_ff=1280, V=33 (tokenizador ESM-2 estandar), RoPE 1D, Pre-RMSNorm, FFN SwiGLU con clamp seguro |
| Parametros totales | 36.222.497 (36,22M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como limite declarado; las ejecuciones de entrenamiento y evaluacion usan T=256 residuos con atencion bidireccional y mascara de padding |
| Tipos de cuantizacion | No disponible (solo se describe entrenamiento e inferencia en FP16 con escalado de credito) |
| Idiomas soportados | No disponible; el dominio es secuencias de proteinas (alfabeto de 33 tokens incluyendo tokens especiales) |
| Licencia | MIT |
| Formato de pesos | Checkpoint `.pt` de PyTorch (`pwtp_prot_35m_uniref50_0bp.pt`, 144,9 MB) con SHA-256 `8953C5884198E22252DE2F81B23AEC7D6093ACF6DE82233609162353B5601812`; el repositorio declara `library_name: pwtp` |

Metadatos adicionales: autor Luis Eduardo Agreda Gonzalez (ORCID 0009-0005-0761-9337), framework PWTP v0.10.0, repositorio de Hugging Face `luisagreda-aidev/pwtp-prot-35m-uniref50-0bp`, tamano del repo 0,1 GB, creado y actualizado el 30 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo es un Transformer bidireccional de 12 capas con atencion bidireccional enmascarada por padding y codificacion posicional RoPE 1D, con inversa ortogonal exacta R(-theta) implementada en Triton. La normalizacion es Pre-RMSNorm fusionada en Triton y el bloque feed-forward usa SwiGLU con clamp de seguridad en [-60000, 60000]. Los kernels criticos estan escritos en Triton: Softmax-Credit y Flash-Credit con coste O(T) para la atencion. El objetivo de preentrenamiento es MLM bidireccional con enmascaramiento dinamico estilo ESM-2/BERT al 15 % sobre el dataset `ConvergeBio/uniref50`, y la cabeza LM es ancha (33x512). Se evaluan tareas derivadas con los datasets `lamm-mit/protein-secondary-structure-netsurfp` y `proteinea/deeploc`.

El entrenamiento emplea PWTP v0.10.0 (Polar-Woodbury Target Propagation): Adaptive-lambda Group-GN, Woodbury 3D, minimax `pe_4ns`, AdamW fusionado en Triton y un escalador dinamico de credito FP16. Todos los parametros tienen `requires_grad=False` y no se llama a `loss.backward()` en ningun punto. La separacion de credito sin backpropagation se mantiene en los 12 bloques y en la cabeza LM, con un coseno maximo de credito `cos(W, G) = 0.9407 <= 0.975`, sin transporte de pesos `W^T` y con 0 pasos descartados por desbordamiento FP16. El presupuesto de entrenamiento fue de 600 s (10 minutos) sobre 2x NVIDIA Tesla T4 de 15,64 GB, con 2.436 pasos, batch global 64 y T=256, lo que supone 39,91 millones de residuos vistos. No se mencionan RLHF, DPO ni ajuste posterior en la informacion disponible.

## Capacidades

- Rellenado de residuos por MLM bidireccional en secuencias de proteinas, con enmascaramiento al 15 %.
- Generacion de representaciones de proteina de 512 dimensiones a partir de las capas ocultas, utilizadas en tareas downstream sin ajuste fino.
- Inferencia de estructura secundaria de proteinas (clases Q3) mediante sondas sobre las representaciones congeladas, evaluada en CB513, TS115 y CASP12.
- Clasificacion de localizacion subcelular (membrana versus soluble, y 10 clases) con sondas sobre representaciones congeladas, evaluada en DeepLoc.
- Captura no supervisada de quimica de sustitucion de aminoacidos (matrices BLOSUM62) a partir de similitudes de embedding.
- Inferencia y entrenamiento sin retropropagacion (0-BP), con credit assignment explicito basado en Woodbury y normalizacion de grupo.
- Atencion bidireccional con mascara de padding, RoPE 1D y kernels Triton optimizados para longitud fija corta (T=256).
- Soporte de tool calling, function calling, agentes, multimodalidad, modo de razonamiento extendido, vision o audio: no disponibles o no aplicables a este modelo.

## Casos de uso

- Anotacion funcional de proteinas desconocidas: dado un conjunto de secuencias de UniRef50 sin etiqueta, se extraen embeddings de 512 dimensiones y se entrena una sonda ligera para predecir funcion o familia; la evaluacion de estructura secundaria Q3 sobre CB513 (60,76 %) y TS115 (63,77 %) muestra que las representaciones son utiles sin ajuste fino del modelo base.
- Prediccion de estructura secundaria en pipelines de anotacion estructural: congelando el backbone y entrenando una sonda Q3 sobre las representaciones, el modelo sirve como extractor de caracteristicas rapido dado su tamano de 36,22M parametros y su coste de inferencia reducido en T4.
- Clasificacion de localizacion subcelular para seleccion de dianas: sobre DeepLoc, las representaciones congeladas alcanzan 72,49 % de exactitud en membrana versus soluble y 45,44 % en las 10 clases, suficiente para priorizar proteinas secretadas o de membrana en cribados iniciales.
- Filtrado de calidad de secuencias en curaduria de bases de datos: el score de MLM y la perplejidad (13,344 en validacion) permiten detectar residuos o regiones improbables y marcar secuencias mal anotadas o fragmentos.
- Investigacion en entrenamiento sin backpropagation: el modelo sirve como referencia reproducible para comparar PWTP frente a AdamW o Muon en el mismo presupuesto de 600 s en 2x T4, con throughput de 60.560 residuos/s y escalado 2,03x.
- Prototipado de descubrimiento de sustituciones quimicas: la alineacion con BLOSUM62 (Spearman rho +0,202, p=0,0052; Pearson +0,221) permite estudiar agrupaciones de residuos aromaticos, hidrofobicos y polares sin supervision biologica.
- Despliegue en entornos con recursos muy limitados: el modelo ocupa 4.319 MB de VRAM en GPU0 en entrenamiento y 3.217 MB en inferencia (B=32, T=256 en una T4), por lo que cabe en GPUs de consumo y en nodos de investigacion de bajo presupuesto.

## Benchmarks y rendimiento

Comparativa de preentrenamiento igualado en tiempo de pared (600 s, 2x NVIDIA Tesla T4, misma inicializacion seed=42, mismo flujo de batches de UniRef50 con batch global 64 y T=256; evaluacion sobre 2.048 proteinas de validacion no vistas):

| Metodo | Pasos (600 s) | Residuos vistos | Throughput 2x T4 | VRAM GPU0/GPU1 | PPL val MLM | Acc enmascarada | max cos(W,G) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0-BP PWTP-Prot-35M v0.10.0 | 2.436 | 39,91M | 60.560 res/s (2,03x) | 4.319 / 3.044 MB | 13,344 | 22,02 % | 0,9407 |
| Backprop Muon-5NS (Batched+SDPA)+LA | 1.661 | 27,21M | 43.530 res/s (1,95x) | 3.590 / 2.993 MB | 13,300 | 22,22 % | 1,000 (W^T) |
| Backprop AdamW (Fused+SDPA)+LA | 1.843 | 30,20M | 50.857 res/s (1,82x) | 3.730 / 2.993 MB | 13,529 | 21,80 % | 1,000 (W^T) |

Resultados estadisticos declarados con bootstrap pareado por bloques:

| Comparacion | Diferencia PPL | Intervalo | Diferencia acc enmascarada |
|---|---|---|---|
| PWTP vs Backprop AdamW | -0,1849 (mejor) | CI95 [-0,2191, -0,1526], UCB95 -0,1573 < 0 | +0,22 pp (LCB95 +0,056 pp > 0) |
| PWTP vs Backprop Muon-5NS | +0,044 (peor) | CI95 [+0,0250, +0,0617] | No disponible |

Comparativa en tiempo real de rendimiento de PWTP: 1,19x mas throughput que Backprop AdamW y 1,39x mas que Backprop Muon-5NS en 2x T4. Micro-perfil de una GPU (1x T4, B=32, T=256): 280,55 ms/paso (29.200 res/s, 3.217 MB VRAM), frente a 283,42 ms/paso y 3.415 MB de Backprop AdamW (Fused+SDPA) y 332,38 ms/paso y 3.281 MB de Backprop Muon-5NS (Batched+SDPA).

Tareas downstream con representaciones congeladas de 512 dimensiones y sin ajuste fino:

| Tarea | Init aleatoria | 0-BP PWTP-Prot-35M | Backprop AdamW | Backprop Muon-5NS |
|---|---:|---:|---:|---:|
| BLOSUM62 quimica (Spearman rho, p-val) | -0,020 (p=0,78) | +0,202 (p=0,0052) | +0,011 (p=0,885) | +0,098 (p=0,18) |
| BLOSUM62 quimica (Pearson r) | -0,043 | +0,221 | +0,020 | +0,093 |
| Estructura secundaria Q3, CB513 | 51,72 % | 60,76 % | 60,65 % | 62,25 % |
| Estructura secundaria Q3, TS115 | 55,21 % | 63,77 % | 63,75 % | 65,70 % |
| Estructura secundaria Q3, CASP12 | 55,49 % | 63,71 % | 64,48 % | 65,14 % |
| DeepLoc membrana vs soluble (Acc) | 68,08 % | 72,49 % | 73,14 % | 72,22 % |
| DeepLoc 10 clases (Acc) | 43,76 % | 45,44 % | 45,60 % | 46,69 % |

Resumen del autor: PWTP es el unico modelo en el presupuesto de 10 minutos con alineacion estadisticamente significativa con la quimica BLOSUM62 (2,1x mas que Muon-5NS y 19x mas que AdamW). En CB513 y TS115 supera a Backprop AdamW, pero queda por detras de Muon-5NS en las tres tareas de estructura secundaria y en las dos de DeepLoc; en CASP12, Muon-5NS queda por delante y el texto de la fuente esta truncado, por lo que no se dispone de comentario adicional del autor sobre esa fila.

## Requisitos de hardware

- Inferencia en 1x NVIDIA Tesla T4 (15,64 GB): 3.217 MB de VRAM con B=32 y T=256, segun el micro-perfil del autor; el checkpoint `.pt` pesa 144,9 MB en disco (FP16), por lo que cabe holgadamente en cualquier GPU de consumo con 4-6 GB o mas.
- GPU recomendadas: T4 para el escenario medido; el perfil es compatible con cualquier GPU Ampere o posterior con soporte de FP16. Para entrenamiento completo con este presupuesto se usan 2x T4 a 4.319 y 3.044 MB; no se han publicado mediciones en A100, H100 o RTX 4090.
- Despliegue: la libreria `pwtp` (v0.10.0) y los kernels en Triton son el stack declarado. No hay informacion sobre vLLM, llama.cpp, Ollama, TGI ni conversiones a GGUF.
- Latencia y throughput: 280,55 ms por paso en 1x T4 con B=32 y T=256 (29.200 residuos/s); en entrenamiento, 60.560 residuos/s con 2x T4 y B_global=64, escalado de 2,03x.
- Requisitos de software: Triton para los kernels de atencion y RMSNorm; no se detallan versiones de Python, CUDA o PyTorch en la fuente.
- Entrenamiento reproducible: 600 s totales en 2x T4 a 15,64 GB, 2.436 pasos, 39,91M residuos vistos.

## Comparativa con modelos similares

Se compara con las dos lineas base de retropropagacion entrenadas en el mismo experimento y con el modelo de referencia de la misma escala y tokenizador (ESM-2-35M), aunque no hay benchmarks publicados en la fuente para este ultimo.

| Modelo | Parametros | Contexto / longitud | Entrenamiento | Licencia | PPL val MLM | Acc enmascarada | Throughput 2x T4 | Disponibilidad |
|---|---:|---|---|---|---:|---:|---:|---|
| PWTP-Prot-35M (este) | 36,22M | T=256 en los experimentos | 0-BP PWTP v0.10.0, 600 s, 2x T4 | MIT | 13,344 | 22,02 % | 60.560 res/s | Checkpoint `.pt` en Hugging Face |
| Backprop AdamW (baseline del mismo experimento) | Misma arquitectura | T=256 | AdamW fusionado + SDPA, 600 s | No aplica | 13,529 | 21,80 % | 50.857 res/s | No publicado como checkpoint |
| Backprop Muon-5NS (baseline del mismo experimento) | Misma arquitectura | T=256 | Muon-5NS + SDPA, 600 s | No aplica | 13,300 | 22,22 % | 43.530 res/s | No publicado como checkpoint |
| ESM-2-35M | 35M (escala) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible en la fuente |

En resumen, frente a AdamW gana en PPL (-0,1849 con CI95 significativo) y accuracy (+0,22 pp) con 1,19x mas throughput; frente a Muon-5NS pierde 0,044 de PPL y 0,20 pp de accuracy, pero es 1,39x mas rapido, con un suro de 0,03 PPL frente al maximo. No hay comparacion contra ESM-2-35M preentrenado completo en la informacion disponible.

## Limitaciones y advertencias

- Contexto corto y fijo: todas las mediciones son con T=256 residuos; no se declara soporte para secuencias largas ni ventanas extendidas.
- Presupuesto de entrenamiento minimo (600 s, 39,91M residuos): las metricas son validas solo para la comparacion isocrona; no representan el rendimiento de un modelo entrenado con mucho mas computo.
- Perdida frente a Muon-5NS en estructura secundaria y localizacion: CB513 60,76 % frente a 62,25 %; TS115 63,77 % frente a 65,70 %; CASP12 63,71 % frente a 65,14 %; DeepLoc 10 clases 45,44 % frente a 46,69 %. Si el objetivo es maxima calidad en esas tareas, PWTP no es la opcion frontal.
- Accuracy enmascarada baja en terminos absolutos (22,02 % sobre 33 tokens posibles), propia de un modelo de 35M entrenado 10 minutos; no debe usarse como generador fiable de secuencias completas.
- Riesgo de alucinacion: al ser un MLM de dominio proteinas, puede rellenar posiciones con residuos improbables; no esta calibrado para output biotecnologico sensible.
- Sesgos y cobertura del dataset: preentrenado solo sobre `ConvergeBio/uniref50`, por lo que hereda los sesgos taxonimicos y de anotacion de UniRef50; no se declara filtrado de secuencias ni cobertura de alfabetos no estandar.
- Idioma y tokens: no es un modelo de lenguaje natural; el tokenizador ESM-2 de V=33 cubre aminoacidos estandar y especiales, no secuencias nucleicas ni PTMs.
- Soporte limitado en herramientas: stack `pwtp` con Triton propio, sin integraciones publicadas con ecosistemas estandar (llama.cpp, vLLM, TGI, Ollama); el checkpoint es `.pt`, no safetensors ni GGUF, y no hay cuantizaciones publicadas.
- Licencia MIT sin restricciones comerciales declaradas, pero sin garantia ni avalan legal explicito; los datasets de origen (`uniref50`, `netsurfp`, `deeploc`) pueden tener sus propios terminos.
- Modelo con 0 descargas y 0 likes en el momento de la ficha, creado el 30 de diciembre de 2026; no hay revision independiente ni replicacion externa de lo publicado.
- El texto de la model card se corta en la seccion de evaluacion downstream; algunos detalles del autor pueden no estar disponibles en la fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/luisagreda-aidev/pwtp-prot-35m-uniref50-0bp
- Framework PWTP (repositorio GitHub, v0.10.0): https://github.com/luisagreda-aidev/pwtp
- Preprint conceptual (DOI Zenodo): https://doi.org/10.5281/zenodo.25641480
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Dataset de preentrenamiento: https://huggingface.co/datasets/ConvergeBio/uniref50
- Dataset de estructura secundaria: https://huggingface.co/datasets/lamm-mit/protein-secondary-structure-netsurfp
- Dataset de localizacion subcelular: https://huggingface.co/datasets/proteinea/deeploc
