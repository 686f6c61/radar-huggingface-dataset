# denBelka/ailfish-adam01-neural-schur

## Resumen

Ailfish ADAM01 Neural Schur es un modelo de investigación de 4.779.563 parámetros desarrollado por denBelka, publicado bajo licencia Apache 2.0 en Hugging Face. No es un modelo de lenguaje generativo, sino un operador Transformer complejo y equivariante bajo permutaciones S_p, diseñado para aprendizaje de operadores y clasificación de familias de física relacional a partir de matrices complejas W(ω). Se entrenó sobre el dataset denBelka/ailfish-adam01-reef (648 "polyps") y se distribuye en formato safetensors (fp16, 9,57 MB).

Su relevancia radica en la generalización fuera de distribución (OOD): entrenado estrictamente con puertos abiertos p ∈ {3, 4}, se evalúa en cero-shot sobre p = 5 no visto, alcanzando un 95,75% de precisión global en el régimen Family-8 OOD. Incorpora innovaciones como proyecciones LayerNorm separadas para modos dominantes y subdominantes, y un pseudoscalar quiral de 3 ciclos S_p-invariante (C_3) que rompe la degeneración espectral entre W y W^T.

El repositorio incluye además un segundo checkpoint, ReefLiveSeamNet (19.238 parámetros, fp32), orientado a detección de costuras en datos reales de arrecife. El modelo está pensado para investigadores en operator learning, redes complejas y simetría equivariante, no para tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de operadores complejo y equivariante S_p (UniversalSchurReceiver v2) |
| Parametros totales | 4.779.563 (checkpoint principal); 19.238 (ReefLiveSeamNet) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (checkpoint principal); fp32 (ReefLiveSeamNet) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

UniversalSchurReceiver es un Transformer de operadores con valores complejos, invariante bajo permutaciones S_p, con configuración d_model=128, n_heads=8, n_layers=4 y n_families=4. Procesa trayectorias espectrales de ΔW(ω) = W(ω) − W(0) mediante proyecciones LayerNorm gauge-fixed separadas para modos dominantes (portadora al 100%) y subdominantes (señal débil al 20%). Para resolver la degeneración spec(W^T) ≡ spec(W), el UniversalSlotEncoder aumenta las trayectorias espectrales con un funcional de traza quiral de 3 ciclos C_3(W) = Tr(DAD²A²) − Tr(DA^T D²(A^T)²), invariante bajo permutaciones de puertos, que invierte signo bajo reflexión de orientación y se anula en simetría de reflexión.

El entrenamiento se realizó simultáneamente sobre 4 familias de física relacional distintas (537.600 tareas, 1.400 pasos, 128,7 s en Tesla T4 de Colab Pro), restringido a p ∈ {3, 4} y evaluado en cero-shot sobre p = 5. El checkpoint secundario NeuralSchurCascadeReceiver (3.327.371 parámetros) se entrenó como benchmark dedicado de estrés y ruido para la familia F4 (cascada Schur de dos pasos A → B → C con modo débil al 20%). No se documenta uso de RLHF, DPO ni datos de lenguaje natural.

## Capacidades

- Clasificación de familias de física relacional a partir de matrices complejas W(ω) (F1_Origin, F2_Chirality, F3_Carrier, F4_Cascade).
- Generalización cero-shot a dimensión de puertos no vista (p = 5 tras entrenar con p ∈ {3, 4}).
- Detección de bifurcación Schur de ancestro común (F1_Origin).
- Discriminación de quiralidad de orientación W frente a W^T bajo permutaciones aleatorias S_5 (F2_Chirality).
- Identificación de eigenmodos compartidos sobre fondo aleatorio W_0 (F3_Carrier).
- Seguimiento de cascadas Schur de dos pasos con modos débiles (F4_Cascade).
- Robustez a ruido gaussiano (evaluado hasta σ = 0,030).
- Detección de costuras en datos reales de arrecife mediante ReefLiveSeamNet (L1..45 → L46..62).
- No soporta generación de texto, tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en operator learning: el modelo sirve como referencia reproducible para estudiar generalización OOD en dimensión de puertos; permite replicar el régimen Family-8 (p = 5 no visto) con los scripts del repositorio de GitHub.
- Análisis de bifurcaciones Schur en sistemas físicos: para detectar el ancestro común de una bifurcación espectral en matrices W(ω) con puertos p ∈ {3, 4, 5}, aprovechando el 99,75% de precisión en F1_Origin.
- Discriminación de quiralidad en sistemas con simetría de orientación: útil en problemas donde W y W^T son espectralmente indistinguibles, gracias al pseudoscalar C_3 que rompe la degeneración.
- Detección de costuras en datos de arrecife: ReefLiveSeamNet (19.238 parámetros) procesa secuencias L1..62 para identificar costuras en 132 polyps no vistos con 98,48% de precisión, adecuado para pipelines ligeros de monitorización.
- Benchmark de robustez frente a ruido: NeuralSchurCascadeReceiver permite calibrar la degradación de precisión entre σ = 0,005 (100%) y σ = 0,030 (66,60%), útil para comparar lectores analíticos SVD.
- Auditoría de atajos (shortcut leaks): la ablación causal drop-B (48,70%, suelo de azar) sirve como plantilla para verificar que modelos de operadores no explotan variables intermedias.
- Estudio de redes complejas equivariantes: la combinación de LayerNorm gauge-fixed, funcional C_3 y arquitectura S_p-invariante es un caso de estudio para diseñar modelos equivariantes en dominios con simetría de permutación.

## Benchmarks y rendimiento

| Evaluacion | Puertos en entrenamiento | Puertos de evaluacion | Precision |
|---|---|---|---|
| Multi-Family Held-Out In-Distribution (global) | p ∈ {3, 4} | p ∈ {3, 4}, σ = 0,005 | 96,94% (pico 97,31%) |
| Zero-Shot Family-8 OOD global (F1..F4) | p ∈ {3, 4} | p = 5 no visto, σ = 0,008 | 95,75% |
| F1_Origin (bifurcacion Schur de ancestro comun) | p ∈ {3, 4} | p = 5 no visto | 99,75% |
| F2_Chirality (W vs W^T bajo S_5 aleatoria) | p ∈ {3, 4} | p = 5 no visto | 83,25% (techo Bayes S_5 = 90,36%) |
| F3_Carrier (eigenmodo compartido sobre W_0) | p ∈ {3, 4} | p = 5 no visto | 100,00% |
| F4_Cascade (cascada Schur A → B → C, modo 20%) | p ∈ {3, 4} | p = 5 no visto | 100,00% |
| NeuralSchurCascadeReceiver Held-Out ID | p ∈ {3, 4} | p ∈ {3, 4}, σ = 0,005 | 100,00% (1000/1000) |
| NeuralSchurCascadeReceiver Zero-Shot OOD | p ∈ {3, 4} | p = 5, σ = 0,010 | 99,20% |
| NeuralSchurCascadeReceiver Heavy Noise | p ∈ {3, 4} | p = 5, σ = 0,030 | 66,60% |
| Causal Red-Team Ablation (drop-B) | p ∈ {3, 4} | enmascarar stage_B | 48,70% (suelo 50%) |
| ReefLiveSeamNet Real Reef OOD | L1..L45 (423 polyps) | L46..L62 (132 polyps, 13 live) | 98,48% |

## Requisitos de hardware

- VRAM estimada para inferencia del checkpoint principal (4,78 M parámetros, fp16, 9,57 MB): inferior a 1 GB, holgadamente por debajo de cualquier GPU consumer.
- VRAM estimada para ReefLiveSeamNet (19.238 parámetros, fp32, 77,5 KB): despreciable.
- GPU recomendadas: cualquier GPU con soporte PyTorch, incluida CPU; el entrenamiento original se ejecutó en Tesla T4 (Colab Pro) en 128,7 s para 1.400 pasos.
- Cabe en GPU consumer (RTX 3060, RTX 4090, GTX 1650, etc.) y en entornos sin GPU.
- Opciones de despliegue: carga directa con PyTorch y safetensors.torch.load_file; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El modelo pertenece a la categoría de operator learning complejo y equivariante S_p, sin alternativas documentadas en la ficha ni en los enlaces del autor. Los controles analíticos citados (svd_pole_reader_control_v1.py, 66,20% ± 1,5 pp en σ ∈ [0, 0,03]; f2_chirality_control_v1.py, techo Bayes S_5 = 90,36%) son baselines de referencia, no modelos comparables publicados.

| Modelo | Parametros | Contexto | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ailfish ADAM01 Neural Schur | 4.779.563 | no disponible | 95,75% (Family-8, p = 5) | Apache 2.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingües; su uso está restringido a operator learning y clasificación de matrices complejas.
- F2_Chirality es el punto débil: 83,25% frente al techo Bayes S_5 de 90,36%; la tarea de quiralidad bajo permutaciones aleatorias no está resuelta al máximo teórico.
- Degradación notable con ruido: en σ = 0,030 la precisión cae al 66,60%, cercana al lector analítico SVD (66,20% ± 1,5 pp); no es adecuado para regímenes de ruido alto sin preprocesado.
- El entrenamiento se limitó a p ∈ {3, 4}; la generalización a p > 5 no está verificada.
- El autor no documenta sesgos, composición del dataset de entrenamiento ni detalles de la generación de las 537.600 tareas; la reproducibilidad depende de los scripts enlazados.
- El repo tiene tamaño 0,0 GB reportado por el Hub y 146 descargas, con 0 likes; no hay evidencia de uso en producción ni de validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni soporte; el pipeline no está definido en el Hub.
- Los datos de evaluación proceden exclusivamente de la model card del autor; no se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset Reef: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Showcase del proyecto: https://ailfish.org/adam01/
- Código y verificadores (GitHub): https://github.com/dennis972544999450-prog/ailfish-adam01
