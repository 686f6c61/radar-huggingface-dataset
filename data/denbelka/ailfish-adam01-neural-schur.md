# denBelka/ailfish-adam01-neural-schur

## Resumen

AILFISH ADAM01 Neural Schur es un modelo de investigación de 4.779.563 parámetros desarrollado por denBelka, empaquetado en formato safetensors para PyTorch. Implementa un Transformer de operadores complejos con equivarianza bajo permutaciones S_p (`UniversalSchurReceiver`), diseñado para inferir propiedades estructurales de sistemas matriciales complejos mediante cálculo de complementos de Schur. No es un modelo de lenguaje: es un operador neural orientado a aprendizaje de operadores y generalización fuera de distribución.

El modelo se entrena sobre cuatro familias de física relacional distintas (`F1_Origin`, `F2_Chirality`, `F3_Carrier`, `F4_Cascade`) con puertos limitados a `p ∈ {3, 4}` y se evalúa en zero-shot sobre puertos no vistos `p = 5`. Incorpora una característica pseudoscalar quiral invariante bajo permutaciones (`C_3`) que permite distinguir orientaciones `W` frente a `W^T` cuando los espectros son idénticos.

Su relevancia actual radica en demostrar generalización dimensional out-of-distribution con un modelo de menos de 5 millones de parámetros: alcanza 95,75% en el split OOD `Family-8` y 99,75% en la familia de bifurcación de Schur, con ablaciones causales (`drop-B`) que descartan atajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de operadores complejos, equivariante S_p, con codificador de slots y módulo de complemento de Schur (`UniversalSchurReceiver`) |
| Parametros totales | 4.779.563 (checkpoint principal); 3.327.371 (variante `NeuralSchurCascadeReceiver`); 19.238 (`ReefLiveSeamNet`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; se procesan matrices y trayectorias espectrales) |
| Tipos de cuantizacion | no disponible (checkpoints en fp16 y fp32; sin GGUF ni quantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; librería pytorch |
| Fecha de creacion | 2026-12-14 |
| Ultima actualizacion | 2026-12-29 |
| Descargas | 432 |
| Tamano del repo | 0.0 GB (checkpoint principal ~9,57 MB en fp16) |

## Arquitectura y entrenamiento

`UniversalSchurReceiver` es un Transformer complejo de 4 capas con `d_model=128` y 8 cabezas de atención, parametrizado según el quickstart de la model card. Separa las proyecciones `LayerNorm` para modos complejos dominantes (portadora al 100%) y subdominantes (señal débil al 20%) sobre ΔW(ω) = W(ω) − W(0). Añade una característica pseudoscalar quiral de 3 ciclos, `C_3(W) = Tr(D A D^2 A^2) − Tr(D A^T D^2 (A^T)^2)` con `D = diag(Re W(0))` y `A = Re W(0) − D`, invariante bajo permutaciones arbitrarias de puertos `P W P^T`, que invierte signo bajo reflexión de orientación (`W ↦ W^T`) y se anula en simetría de reflexión (caso `cannot_tell`). Esto resuelve el problema de que los espectros estándar cumplen `spec(W^T) ≡ spec(W)` y no distinguen quiralidad.

El entrenamiento de Run 02 se realizó de forma simultánea sobre cuatro familias (`F1..F4`), con 537.600 tareas, 1.400 pasos y 128,7 s en una Tesla T4 de Colab Pro, restringido a `p ∈ {3, 4}`. La evaluación es zero-shot sobre `p = 5`. El dataset asociado es `denBelka/ailfish-adam01-reef` (760 polyps). La variante `NeuralSchurCascadeReceiver` (3.327.371 parámetros) se especializa en una cascada de Schur de dos pasos `A → B → C` con modo débil al 20%. No se documenta RLHF, DPO ni datos de texto.

## Capacidades

- Inferencia de propiedades estructurales de matrices complejas (bifurcación de Schur, portadora compartida, cascada de Schur).
- Clasificación quiral de orientación `W` frente a `W^T` bajo permutaciones aleatorias `S_p`.
- Generalización dimensional zero-shot de `p ∈ {3, 4}` a `p = 5` no visto.
- Robustez a ruido: mantiene 99,20% con `σ = 0.010` y decae a 66,60% con `σ = 0.030`.
- Detección de costuras en datos reales de arrecife (`ReefLiveSeamNet`, `L1..45 → L46..62`).
- Invari ancia a permutaciones de puertos mediante codificador de slots `S_p`-invariante.
- No soporta tool calling, agentes, visión, audio ni generación de texto.

## Casos de uso

- Análisis de sistemas eléctricos multifásicos: el Transformer procesa matrices de admitancia con `p` puertos y predice modos dominantes y subdominantes mediante el complemento de Schur, generalizando a redes con un puerto adicional no visto en entrenamiento.
- Detección de asimetría en redes de interconexión: la característica pseudoscalar `C_3` permite distinguir topologías orientadas (`W` frente a `W^T`) que comparten espectro, útil en verificación de integridad de matrices de acoplamiento.
- Monitorización de infraestructura con datos ruidosos: la variante `NeuralSchurCascadeReceiver` mantiene 99,20% con ruido moderado (`σ = 0.010`) y permite seguir funcionando en régimen de estrés (`σ = 0.030`, 66,60%), adecuado para sensores con deriva.
- Detección de anomalías en series de arrecife: `ReefLiveSeamNet` clasifica costuras en registros reales (`L46..L62`, 132 polyps, 13 vivos) con 98,48%, aplicable a pipelines de vigilancia ecológica con particiones no vistas.
- Investigación en aprendizaje de operadores: sirve como banco de pruebas reproducible para estudiar equivarianza `S_p` y generalización dimensional con menos de 5 millones de parámetros.
- Validación de modelos de física relacional: el protocolo de ablación causal (`drop-B` → 48,70%, suelo de azar) permite auditar que un modelo no depende de atajos antes de desplegarlo en simulación científica.
- Enseñanza e investigación académica: el checkpoint fp16 de 9,57 MB se ejecuta en una GPU modesta, lo que facilita reproducir los experimentos en docencia o laboratorios con recursos limitados.

## Benchmarks y rendimiento

Resultados de `UniversalSchurReceiver` (4.779.563 parámetros):

| Split / Familia | Puertos vistos en entrenamiento | Puertos de evaluacion | Precision |
|---|---|---|---|
| Multi-Family Held-Out In-Distribution (global) | `p ∈ {3, 4}` | `p ∈ {3, 4}`, `σ = 0.005` | 96,94% (pico 97,31%) |
| Zero-Shot Family-8 OOD (global) | `p ∈ {3, 4}` | `p = 5` no visto, `σ = 0.008` | 95,75% |
| `F1_Origin` (bifurcacion de Schur) | `p ∈ {3, 4}` | `p = 5` no visto | 99,75% |
| `F2_Chirality` (orientacion bajo `S_5`) | `p ∈ {3, 4}` | `p = 5` no visto | 83,25% (control exacto `S_5` = 90,36%) |
| `F3_Carrier` (modo compartido bajo fondo `W_0`) | `p ∈ {3, 4}` | `p = 5` no visto | 100,00% |
| `F4_Cascade` (cascada `A → B → C`, modo debil 20%) | `p ∈ {3, 4}` | `p = 5` no visto | 100,00% |

Resultados de `NeuralSchurCascadeReceiver` (3.327.371 parámetros):

| Split / Prueba | Puertos vistos en entrenamiento | Puertos de evaluacion y ruido | Precision |
|---|---|---|---|
| Held-Out In-Distribution | `p ∈ {3, 4}` | `p ∈ {3, 4}`, `σ = 0.005` | 100,00% (1000/1000) |
| Zero-Shot OOD (generalizacion dimensional) | `p ∈ {3, 4}` | `p = 5` no visto, `σ = 0.010` | 99,20% |
| Estres de ruido fuerte (`σ = 0.030`) | `p ∈ {3, 4}` | `p = 5`, `σ = 0.030` | 66,60% (control SVD = 66,20% ± 1,5 pp) |
| Ablacion causal (`drop-B`) | `p ∈ {3, 4}` | Enmascarar `stage_B` | 48,70% (suelo de 50%) |
| `ReefLiveSeamNet` arrecife real OOD (`L46..L62`) | `L1..L45` (423 polyps) | `L46..L62` no visto (132 polyps, 13 vivos) | 98,48% (+ 8/8 en `L55 batch33`) |

No se han publicado resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de propósito general textual.

## Requisitos de hardware

- Checkpoint principal: 4.779.563 parámetros en fp16, ~9,57 MB; inferencia trivial en CPU y GPU.
- GPU recomendada: cualquier GPU con PyTorch; el autor entrenó en Tesla T4 de Colab Pro durante 128,7 s para 1.400 pasos.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, incluso integradas) por su tamaño inferior a 10 MB.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` (según quickstart); no hay formato GGUF, no es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo (537.600 tareas, 1.400 pasos) tardó 128,7 s en T4, lo que indica coste de inferencia por muestra insignificante.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados con la misma arquitectura (Transformer de operadores complejos equivariante `S_p` para complementos de Schur). Los modelos de aprendizaje de operadores más cercanos (FNO, DeepONet) no aparecen en la información proporcionada, y no se facilitan sus datos. Por tanto:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `UniversalSchurReceiver` | 4.779.563 | no aplica | Apache 2.0 | Hugging Face |
| Comparativa con FNO, DeepONet u otros | no disponible | no disponible | no disponible | no disponible |

No disponible.

## Limitaciones y advertencias

- Sesgo de dominio: entrenado exclusivamente en `p ∈ {3, 4}` con cuatro familias sintéticas; la generalización a `p ≥ 6` o a física distinta no está verificada.
- `F2_Chirality` alcanza 83,25%, notablemente por debajo del techo Bayes exacto de `S_5` (90,36%), por lo que la clasificación quiral es el eslabón más débil.
- En ruido fuerte (`σ = 0.030`), la precisión cae al 66,60%, equiparable al lector analítico SVD; no es adecuado para entornos de señal degradada.
- La ablation `drop-B` muestra 48,70% (suelo de azar), lo que indica que el modelo no usa atajos, pero también que depende críticamente del módulo intermedio `stage_B` para su rendimiento.
- No es un modelo de lenguaje; no soporta generación de texto, tool calling ni idiomas, por lo que no debe evaluarse con benchmarks NLP.
- Licencia Apache 2.0 permite uso comercial y modificación, pero se recomienda atribución y verificación independiente antes de desplegar en producción.
- Documentación dependiente del autor (model card y repositorio de GitHub); sin revisión de terceros publicada en la información disponible.
- Tamaño del repo en el Hub marcado como 0.0 GB pese al safetensors de 9,57 MB; conviene verificar integridad con el SHA-256 documentado.

## Enlaces

- Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset Reef: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Código y verificadores: https://github.com/dennis972544999450-prog/ailfish-adam01
- Showcase del proyecto: https://ailfish.org/adam01/
- Referencia del módulo de entrenamiento/evaluación en la model card: `train_and_eval_universal_schur` (no se ha facilitado URL directa)
