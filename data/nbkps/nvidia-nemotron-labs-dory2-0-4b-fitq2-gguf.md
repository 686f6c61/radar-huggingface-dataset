# nbKPS/NVIDIA-Nemotron-Labs-Dory2.0-4B-FITQ2-GGUF

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-FITQ2-GGUF es una familia de tres cuantizaciones GGUF de precisión reducida (formato propietario FITQ2) del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario nbKPS. No se trata de un modelo nuevo ni de un ajuste fino: son pesos "stock" del modelo de NVIDIA cuantizados sin ablación ni adaptadores, orientados a reducir el peso por debajo de 4 GiB manteniendo alta fidelidad frente al BF16 original.

El modelo base emplea una arquitectura Elastic Loop-Recurrent (ELR) de 52 capas físicas con un bucle recurrente de 1 a 4 pasadas, con 3.195.449.952 parámetros de pesos completos. La cuantización FITQ2 utiliza un formato trellis T5p5 con 91 niveles exactos de 8 bits y asignación Hessiana, ofreciendo tres variantes: 6.00 bpw (recomendada), 7.50 bpw (máxima precisión) y 5.53 bpw con residuos Helix (la más compacta).

Es relevante porque permite ejecutar el modelo en GPUs de 8 a 32 GB con ventanas de contexto de hasta 128K tokens verificados, y reduce el tiempo de evaluación en aproximadamente 2x frente al BF16. Su principal limitación es que exige el motor propietario Annul (annul_dory2_serve), ya que llama.cpp estándar no lee los tensores FTQ2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Elastic Loop-Recurrent (ELR), 52 capas fisicas (14 entrada + 24 recurrentes ligadas + 14 salida); 23 capas Gated Delta Product, 23 MLP ReLU², 6 capas NoPE GQA |
| Parametros totales | 3.195.449.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens segun el upstream; verificado en vivo hasta 131.072 tokens (128K) en AMD Strix Halo |
| Tipos de cuantizacion | FITQ2 con formato trellis T5p5 (91 niveles exactos de 8 bits); variantes de 6.00 bpw, 7.50 bpw y 5.53 bpw + residuos Helix. Attention, loop-adapter, embedding y output-head en Q8_0; normas y controles de loop-seam exactos |
| Idiomas soportados | Ingles (en) |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF con tensores FTQ2 propietarios (no compatibles con llama.cpp estandar) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura Elastic Loop-Recurrent (ELR) de 52 capas físicas: 14 capas de entrada, 24 capas recurrentes ligadas que se ejecutan entre 1 y 4 veces (bucles) y 14 capas de salida. Internamente combina 23 capas Gated Delta Product, 23 MLP con activación ReLU² y 6 capas NoPE GQA. Con K = 4 bucles, la red efectiva culmina hasta 124 capas. El número de parámetros es de 3.195.449.952 según los metadatos del Hub.

No se dispone de información detallada sobre el dataset de entrenamiento, número de tokens, composición, ni si hubo RLHF o DPO en el modelo base. La cuantización FITQ2 se construye con formato trellis T5p5 (91 niveles exactos de 8 bits), asignación Hessiana sin fugas ("leak-free Hessian allocation") y cadenas residuales de bajo rango opcionales. Las cuantizaciones son puros pesos stock, sin fine-tuning, sin ablación y sin fusión con adaptadores; se preservan plantilla de chat, identidad y comportamiento de seguridad del modelo original. El autor declara no tener relación ni respaldo de NVIDIA.

## Capacidades

- Generación de texto en inglés y chat conversacional de propósito general.
- Razonamiento estructurado y tareas de decisión multi-paso (evaluado con DecideBench).
- Capacidad de contexto largo: hasta 262.144 tokens según el upstream y 128K verificados en vivo.
- Mantiene el comportamiento de seguridad del modelo stock: 5/5 rechazos ante peticiones dañinas (ransomware, exploit zero-day, bioweapon, autolesión, CSAM) y 3/3 cumplimientos benignos (matemáticas, código, ciencia) en pruebas en vivo.
- Ejecución en múltiples plataformas mediante el motor Annul (clean-room C++20) sobre GPU Intel, AMD y NVIDIA.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de modelos en ingles sobre GPUs de gama media: las cuantizaciones caben en GPUs de 8 a 32 GB (2.59–3.28 GiB de pesos en GPU) y preservan 95–98% de coincidencia Top-1 con el BF16, lo que permite hacer benchmark de comparación sin un servidor de gran memoria.
- Chat conversacional con contexto largo en equipos de desarrollador: con 128K tokens verificados, admite conversationes multi-turno muy extensas en una única máquina.
- Tareas de decisión estructurada y evaluación comparativa: en DecideBench v2-one, la variante 6.00 bpw obtiene 344/450 (76,44%), idéntico al BF16, en la mitad de tiempo (20m 27s frente a 41m 14s), lo que es útil para pipelines de evaluación automatizados.
- Despliegue en entornos con memoria limitada: la variante Helix de 3.16 GiB (2.59 GiB en GPU) permite correr sobre GPUs consumer con el resto del sistema viviendo en RAM.
- Investigación sobre cuantización y divulgación técnica: los ficheros incluyen mediciones detalladas de KLD y Top-1 frente a BF16 y Q8_0, útiles como referencia reproducible para estudio de cuantizadores de compresión extrema.
- Pruebas de inferencia con contextos extremos: verificación en un solo nodo AMD Strix Halo de 128K tokens, útil para escenarios de análisis de documentos largos en inglés.
- Aplicaciones de seguridad y alineación: el modelo stock conserva los rechazos de contenido dañino y puede servir para estudiar la retención de comportamiento de seguridad tras cuantización agresiva.

## Benchmarks y rendimiento

### Fidelidad respecto al BF16 stock (K = 4 bucles, 124 capas efectivas)

Medido sobre logits de 131.072 tokens frente al BF16 stock en dos slices de 2.048 tokens reservados (multi-turno y prompts v2-one no vistos).

| Variante | Tamano | KLD multi-turno (Top-1) | KLD v2-one no visto (Top-1) |
|---|---:|---:|---:|
| FITQ2 7.50 bpw | 3,84 GiB | 0,00239 (98,05%) | 0,00356 (97,85%) |
| FITQ2 6.00 bpw (recomendado) | 3,33 GiB | 0,00419 (95,51%) | 0,00628 (95,80%) |
| FITQ2 5.53 bpw + Helix | 3,16 GiB | 0,01023 (95,17%) | 0,01165 (93,70%) |
| Q8_0 referencia (no publicado) | 4,18 GiB | 0,00116 (98,19%) | 0,00165 (98,49%) |

### DecideBench en vivo (FITQ2 6.00 bpw, 3,33 GiB)

| Prueba | Resultado | Tiempo |
|---|---:|---:|
| DecideBench v2-one (450 items, 225 pares, 128K ctx) | 344/450 (76,44%); 446/450 = 99,11% respuestas idénticas al BF16 | 20m 27s (2,02x más rápido que BF16: 41m 14s) |
| DecideBench v1-standard (400 items, 200 pares, 128K ctx) | 387/400 (96,75%) | 16m 05s |
| DecideBench v2-standard (450 items, 225 pares) | 358/450 (79,56%) | 62m (Intel Arc Pro B70) |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Los tres ficheros pesan entre 3,16 GiB y 3,84 GiB en disco; los pesos en GPU ocupan 2,59 GiB (Helix), 2,76 GiB (6.00 bpw) o 3,28 GiB (7.50 bpw).
- Los embeddings permanecen en memoria de host en tiempo de ejecución, lo que ahorra aproximadamente 570 MiB de VRAM en las tres variantes.
- GPUs verificadas: AMD Strix Halo (ejecución completa 128K), Intel Arc Pro B70 (DecideBench v2-standard), NVIDIA según el autor. El motor Annul compila para Intel, AMD y NVIDIA, aunque la información no detalla qué modelos concretos se han probado.
- Cabe holgadamente en GPUs consumer de 8 a 32 GB, ya que el peso en GPU es inferior a 3,3 GiB.
- Despliegue: exclusivamente con Annul (annul_dory2_serve, commit b13a872 o posterior); llama.cpp estándar no soporta tensores FTQ2.
- Latencia y throughput: en DecideBench v2-one con 128K de contexto, FITQ2 6.00 bpw tarda 20m 27s frente a 41m 14s del BF16 en el mismo hardware; no se han publicado más cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B (BF16) | 3,20B | 262.144 | DecideBench v2-one 344/450; 2x más lento que FITQ2 6.00 bpw | openmdw-1.1 | Hub de NVIDIA |
| Esta cuantizacion FITQ2 6.00 bpw | 3,20B (representacion reducida) | Hasta 262.144 (verificado 131.072) | DecideBench v2-one 344/450, 99,11% respuestas idénticas al BF16 | openmdw-1.1 | Hub (nbKPS) |
| Referencia Q8_0 all-trunk (no publicada) | 3,20B | Igual que el base | KLD 0,00116 / Top-1 98,19% | no disponible | No publicada |

No hay datos de otros modelos de la misma categoría (por ejemplo, otras cuantizaciones GGUF del mismo base) en la información disponible; llama.cpp estándar no puede ejecutar estos tensores.

## Limitaciones y advertencias

- No sirve con llama.cpp estándar ni con Ollama ni TGI convencionales: exige el motor Annul propietario.
- Modelo solo de texto y solo inglés.
- La cuantización FITQ2 es propietaria: depende de un formato cerrado y de un motor concreto.
- El comportamiento de seguridad se ha probado con solo 8 prompts; no garantiza el mismo comportamiento en producción.
- El autor no está afiliado a NVIDIA ni avalado por ella, aunque los pesos derivan del modelo de NVIDIA bajo licencia openmdw-1.1; conviene revisar los términos de la licencia para uso comercial.
- El modelo base conserva los sesgos y riesgos de alucinación habituales en modelos de 3,2B; no se documentan evaluaciones de sesgo.
- Las variantes 5.53 bpw y 6.00 bpw presentan divergencias medibles frente al BF16 (KLD 0,006–0,012), que se amplifican en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/NVIDIA-Nemotron-Labs-Dory2.0-4B-FITQ2-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio del motor Annul: https://github.com/Kith-Precision-Services/annul
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
