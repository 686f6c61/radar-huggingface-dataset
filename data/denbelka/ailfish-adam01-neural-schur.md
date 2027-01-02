# denBelka/ailfish-adam01-neural-schur

## Resumen

`ailfish-adam01-neural-schur` es un conjunto de pesos publicado por el usuario denBelka en Hugging Face bajo el paraguas del proyecto AILFISH (ADAM01). El checkpoint principal, `UniversalSchurReceiver`, es un transformer complejo con invarianza a permutaciones del grupo simétrico S_p, orientado al aprendizaje de operadores (*operator learning*) sobre complementos de Schur en sistemas físicos relacionales. Cuenta con aproximadamente 4,78 millones de parámetros en precisión fp16 (9,57 MB) y no es un modelo de lenguaje general: no genera texto libre ni mantiene conversaciones.

El modelo se entrena sobre el dataset `denBelka/ailfish-adam01-reef` (537.600 tareas declaradas) en cuatro familias físicas relacionales y se evalúa en cero disparos sobre puertos de dimensión no vista (`p = 5`). Su relevancia radica en que demuestra generalización fuera de distribución en la dimensión del operador, con precisión declarada del 95,75% en el régimen OOD `Family-8`. Sus aplicaciones son de nicho: análisis espectral estructural, detección de quiralidad en matrices, cascadas de Schur o clasificación de señales en redes de reef.

El repositorio incluye además un checkpoint auxiliar pequeño, `ReefLiveSeamNet` (19.238 parámetros, fp32), diseñado para detectar cortes o transiciones en datos reales de *reef* con particiones L46-L62 fuera de distribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer complejo equivariante a permutaciones S_p (operator learning con complemento de Schur) |
| Parametros totales | 4.779.563 (checkpoint principal `model.safetensors`); 19.238 (checkpoint auxiliar `ReefLiveSeamNet`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no procesa secuencias de texto) |
| Tipos de cuantizacion | no disponible; pesos publicados en fp16 (principal) y fp32 (auxiliar) |
| Idiomas soportados | no disponibles (el modelo no es de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

`UniversalSchurReceiver` es un transformer sobre datos complejos con invarianza estricta a permutaciones arbitrarias de puertos (`P W P^T`). Emplea proyecciones `LayerNorm` separadas para modos dominantes (100% portadora) y subdominantes (20% de señal débil) sobre diferencias de operador ΔW(ω) = W(ω) − W(0). Como los espectros de valores propios y singulares son insensibles a la transposición (`spec(W^T) ≡ spec(W)`), el modelo aumenta las trayectorias espectrales con un pseudoscalar quiral de 3-ciclos definido en la model card como C_3(W) = Tr(D A D² A²) − Tr(D A^T D² (A^T)²), con D = diag(Re W(0)) y A = Re W(0) − D. Este funcional es invariante bajo permutaciones de puertos, cambia de signo bajo reflexión de orientación y se anula en simetría de reflexión.

El entrenamiento se realizó sobre 537.600 tareas de 4 familias distintas restringidas a `p ∈ {3, 4}` con 1.400 pasos y 128,7 segundos en una Tesla T4 de Colab Pro. La evaluación se lleva a cabo en cero disparos sobre `p = 5` no visto. No se menciona en la información disponible el uso de RLHF, DPO ni ajuste fino de instrucciones. El modelo se configura en código como `UniversalSchurReceiver(d_model=128, n_heads=8, n_layers=4, n_families=4)`.

## Capacidades

- Clasificación y lectura de operadores de Schur complejos en sistemas relacionales con puertos permutados.
- Inferencia de familia causal (origen de bifurcación, quiralidad, portadora compartida u cascada) en cero disparos para dimensión de puerto no vista (`p = 5`).
- Detección de quiralidad de orientación (W frente a W^T) bajo permutaciones aleatorias S_p.
- Seguimiento de señales débiles (modo al 20%) dentro de cascadas de Schur de dos pasos (A → B → C).
- Clasificación binaria de cortes en datos reales tipo reef (checkpoint auxiliar `ReefLiveSeamNet`, particiones L46-L62).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidad multilingüe (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (*thinking*) ni capacidades de visión o audio.

## Casos de uso

- Análisis espectral de redes de sensores distribuidas: el modelo puede recibir matrices de acoplamiento entre puertos y clasificar la familia física subyacente incluso con un número de puertos mayor que el visto en entrenamiento (`p = 5` frente a `p ∈ {3, 4}`), gracias a la invarianza S_p.
- Detección de quiralidad en grafos dirigidos: útil para identificar la orientación de un acoplamiento en redes donde solo se observan espectros simétricos; el pseudoscalar `C_3` y el modo de 3-ciclos permiten penalizar casos indistinguibles.
- Monitorización de degradación en cascadas acopladas: el modo cascada (A → B → C) y el detector de modo débil permiten clasificar estados de una cadena de transformadores eléctricos o mecánicos cuando una señal cae al 20% de su amplitud nominal.
- Validación de simuladores físicos: usar `UniversalSchurReceiver` como clasificador de referencia antes de lanzar un solver numérico más costoso, descartando configuraciones cuya familia se identifica a partir de características espectrales.
- Investigación sobre generalización OOD en operator learning: útil como banco de pruebas reproducible (dataset `ailfish-adam01-reef`) para comparar arquitecturas equivariantes frente a baselines no equivariantes.
- Clasificación de anomalías en datos de arrecifes o redes submarinas: el checkpoint `ReefLiveSeamNet` permite etiquetar particiones L46-L62 con 98,48% de precisión declarada en el subconjunto evaluado, después de entrenar con L1-L45.
- Evaluación de robustez al ruido: la precisión cae del 99,20% (σ = 0,010) al 66,60% (σ = 0,030) en `p = 5`, lo que permite usar el modelo como sonda para cuantificar el umbral de ruido tolerable en un pipeline de adquisición.

## Benchmarks y rendimiento

| Evaluacion | Puertos entrenamiento | Puertos evaluacion | Precision |
|---|---|---|---|
| Multi-familia en distribucion (held-out) | p ∈ {3,4} | p ∈ {3,4}, σ = 0,005 | 96,94% (pico 97,31%) |
| Family-8 OOD overall (F1..F4 unificado) | p ∈ {3,4} | p = 5 (no visto), σ = 0,008 | 95,75% |
| F1_Origin (bifurcacion Schur de ancestro comun) | p ∈ {3,4} | p = 5 | 99,75% |
| F2_Chirality (W frente a W^T, permutacion S_5) | p ∈ {3,4} | p = 5 | 83,25% (techo de Bayes S_5: 90,36%) |
| F3_Carrier (modo propio compartido) | p ∈ {3,4} | p = 5 | 100,00% |
| F4_Cascade (cascada de dos pasos, 20% señal debil) | p ∈ {3,4} | p = 5 | 100,00% |
| `ReefLiveSeamNet` OOD real (L1..45 → L46..62) | L1..L45 (423 polipos) | L46..L62 (132 polipos) | 98,48% |
| `NeuralSchurCascadeReceiver` held-out en distribucion | p ∈ {3,4} | p ∈ {3,4}, σ = 0,005 | 100,00% (1000/1000) |
| `NeuralSchurCascadeReceiver` OOD dimension | p ∈ {3,4} | p = 5, σ = 0,010 | 99,20% |
| `NeuralSchurCascadeReceiver` ruido intenso | p ∈ {3,4} | p = 5, σ = 0,030 | 66,60% |
| Ablacion red-team `drop-B` (mascara `stage_B`) | p ∈ {3,4} | mascara intermedia | 48,70% (suelo 50%, sin atajos) |

No hay benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje natural. Las cifras anteriores son las declaradas por el autor en la model card y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia del checkpoint principal fp16: ~10 MB de pesos; con activaciones y overhead de PyTorch, cabe con holgura por debajo de 1 GB en cualquier GPU consumer.
- Checkpoint auxiliar `ReefLiveSeamNet` (fp32, 77,5 KB): cabe en CPU sin GPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3050, RTX 4090, A100, H100, Tesla T4). El entrenamiento declarado se realizó en una Tesla T4 de Colab Pro.
- Cabe en GPU consumer sin problemas: sí, en RTX 3060 y superiores; en CPU también es viable por su tamaño.
- Opciones de despliegue: el checkpoint se distribuye solo como safetensors para PyTorch. No se ha publicado integración con vLLM, llama.cpp, Ollama ni TGI; el autor indica cargar con `safetensors.torch.load_file` y la clase `UniversalSchurReceiver` del repositorio GitHub.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica 128,7 s para 1.400 pasos de entrenamiento en T4, sin datos de inferencia.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de operator learning con invarianza S_p o de clasificación sobre complementos de Schur.

## Limitaciones y advertencias

- Modelo de nicho, no es un modelo de lenguaje: no responde a prompts, no genera texto y no debe evaluarse con benchmarks de LLM.
- La generalización fuera de distribución se ha demostrado solo para la dimensión de puerto `p = 5`; el comportamiento para `p ≥ 6` no está caracterizado en la información disponible.
- El rendimiento en la familia de quiralidad (F2) es del 83,25% frente a un techo de Bayes estimado del 90,36%, por lo que existe un margen de error considerable en tareas de orientación.
- Robustez al ruido limitada: con σ = 0,030 la precisión cae al 66,60%, cerca de un clasificador trivial en las condiciones evaluadas.
- Sesgos conocidos: no se documentan sesgos sociodemográficos porque el modelo no procesa texto ni datos humanos; sí puede heredar sesgos de la composición del dataset `ailfish-adam01-reef`, dominada por familias F1-F4 y particiones L1-L45.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de clasificaciones incorrectas cuando la señal de entrada cae por debajo del umbral de ruido documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no impone restricciones de campo de uso.
- Repositorio de tamaño 0,0 GB declarado en metadatos del Hub: comprobar el tamaño real de los archivos antes de descargar.
- El autor indica que la clase `UniversalSchurReceiver` debe importarse de un módulo externo (`train_and_eval_universal_schur`) del repositorio GitHub; la model card no incluye el código completo en el Hub, lo que introduce dependencia de un tercero para reproducir la inferencia.
- La cifra de precisión `ReefLiveSeamNet` (98,48%) parte de solo 13 muestras positivas en el conjunto de evaluación L46-L62, por lo que la incertidumbre estadística es alta.

## Enlaces

- Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset canónico `ailfish-adam01-reef`: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Repositorio GitHub del proyecto: https://github.com/dennis972544999450-prog/ailfish-adam01
- Página de proyecto del autor: https://ailfish.org/adam01/
