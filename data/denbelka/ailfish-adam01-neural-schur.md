# denBelka/ailfish-adam01-neural-schur

## Resumen

`ailfish-adam01-neural-schur` es un modelo de aprendizaje de operadores (operator learning) publicado por el autor `denBelka` bajo el paraguas del proyecto AILFISH/ADAM01. Se trata de un Transformer complejo y equivariante bajo permutaciones que recibe como entrada matrices complejas $W(\omega)$ asociadas a puertos de un sistema fisico-relacional y predice propiedades estructurales como la existencia de un ancestro comun (bifurcacion de Schur), la quiralidad de una matriz, la presencia de un modo portador compartido o la estructura de una cascada de Schur en dos pasos.

El checkpoint principal, `UniversalSchurReceiver`, tiene 4.779.563 parametros en precision fp16 (9,57 MB) y se entrena sobre cuatro familias de tareas relacionales distintas, con puertos de dimension $p \in \{3, 4\}$, para luego evaluarse en zero-shot sobre puertos no vistos de dimension $p = 5$. La arquitectura combina un Transformer equivariante con caracteristicas espectrales invariantes bajo $S_p$ y un pseudoscalar quiral de 3-ciclos $\mathcal{C}_3(W)$ que rompe la degeneracion de espectros entre $W$ y $W^\top$.

Su relevancia reside en que demuestra generalizacion fuera de distribucion en dimension de puerto (de $p \in \{3,4\}$ a $p=5$) con un modelo muy pequeno (menos de 5 millones de parametros), entrenado en 1.400 pasos y 128,7 segundos en una Tesla T4. La licencia es Apache 2.0, lo que permite uso comercial y modificacion sin restricciones de atribucion mas alla de la propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer complejo y equivariante bajo $S_p$ (`UniversalSchurReceiver`, `d_model=128`, `n_heads=8`, `n_layers=4`, `n_families=4`) |
| Parametros totales | 4.779.563 (checkpoint principal); 3.327.371 (`NeuralSchurCascadeReceiver`); 19.238 (`ReefLiveSeamNet`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre matrices $W(\omega)$ de dimension $p$) |
| Tipos de cuantizacion | fp16 (checkpoint principal), fp32 (`ReefLiveSeamNet`); no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

`UniversalSchurReceiver` es un Transformer complejo con proyecciones `LayerNorm` separadas para modos dominantes (100 % portador) y subdominantes (20 % senal debil) sobre la variacion $\Delta W(\omega) = W(\omega) - W(0)$. El codificador (`UniversalSlotEncoder`) construye caracteristicas espectrales invariantes bajo permutaciones de puertos $S_p$ y las aumenta con un pseudoscalar quiral de 3-ciclos $\mathcal{C}_3(W) = \operatorname{Tr}(D A D^2 A^2) - \operatorname{Tr}(D A^\top D^2 (A^\top)^2)$, con $D = \operatorname{diag}(\operatorname{Re} W(0))$ y $A = \operatorname{Re} W(0) - D$. Esta caracteristica es invariante bajo $P W P^\top$ para cualquier permutacion $P$, cambia de signo bajo reflexion de orientacion ($W \mapsto W^\top$) y se anula cuando hay simetria de reflexion, lo que permite distinguir $W$ de $W^\top$ sin ambiguedad.

El entrenamiento cubre 4 familias simultaneas (537.600 tareas, 1.400 pasos, 128,7 s en Colab Pro con Tesla T4), usando exclusivamente puertos de dimension $p \in \{3, 4\}$. La evaluacion se realiza en distribucion y en zero-shot sobre puertos de dimension $p = 5$ no vistos. El checkpoint secundario `NeuralSchurCascadeReceiver` (3.327.371 parametros) se especializa en la familia 4 (cascada de Schur en dos pasos $A \to B \to C$ con un modo debil del 20 %). `ReefLiveSeamNet` (19.238 parametros, fp32) es una red auxiliar para deteccion de costuras en el dataset Reef. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, al no tratarse de un modelo de lenguaje.

## Capacidades

- Clasificacion de propiedades estructurales de matrices complejas $W(\omega)$ en cuatro familias relacionales: origen/bifurcacion de Schur, quiralidad ($W$ vs $W^\top$), modo portador compartido y cascada de Schur en dos pasos.
- Generalizacion zero-shot a dimension de puerto no vista ($p = 5$ a partir de entrenamiento con $p \in \{3, 4\}$).
- Invariancia exacta bajo permutaciones arbitrarias de puertos ($S_p$-equivarianza/ invariancia).
- Deteccion de orientacion (quiralidad) mediante el pseudoscalar $\mathcal{C}_3$, que rompe la degeneracion $\operatorname{spec}(W^\top) \equiv \operatorname{spec}(W)$.
- Robustez al ruido: mantiene precision util con $\sigma$ hasta 0,010 y degrada de forma controlada a $\sigma = 0,030$.
- Capacidad de red-team causal: al enmascarar el estado intermedio `stage_B` la precision cae al 48,70 % (suelo de azar), lo que indica ausencia de atajos.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Analisis de redes fisicas con topologia variable: el modelo puede predecir si dos subredes comparten un ancestro comun de Schur a partir de sus matrices $W(\omega)$, util en estudios de redes electricas o mecanicas donde los puertos cambian de numero entre escenarios.
- Deteccion de quiralidad en sistemas de acoplamiento: en problemas donde $W$ y $W^\top$ son fisicamente distinguibles (por ejemplo, circulacion de flujo en redes dirigidas), el pseudoscalar $\mathcal{C}_3$ permite clasificar la orientacion sin reconstruir la matriz completa.
- Identificacion de modos portadores debiles: con senales subdominantes del 20 %, el modelo separa el modo dominante del debil, aplicable a analisis modal en estructuras con acoplamientos asimetricos.
- Prediccion de cascadas de Schur en dos etapas: `NeuralSchurCascadeReceiver` sirve para predecir la estructura $A \to B \to C$ en sistemas jerarquicos, como descomposiciones de bloques en matrices de impedancia o admitancia de gran dimension.
- Deteccion de costuras en datos de arrecife (Reef): `ReefLiveSeamNet` clasifica transiciones entre segmentos `L1..L45` y `L46..L62` con precision del 98,48 %, aplicable a monitorizacion de series temporales de sensores.
- Filtrado previo en pipelines de simulacion: al ser un modelo de 9,57 MB, puede ejecutarse en CPU o GPU consumer para descartar rapidamente configuraciones sin interes antes de lanzar simulaciones caras de elementos finitos o de analisis espectral completo.
- Validacion de generalizacion dimensional en investigacion: util como banco de pruebas para estudiar si un Transformer equivariante pequeno generaliza a dimensiones de puerto no vistas ($p=5$ desde $p \in \{3,4\}$).

## Benchmarks y rendimiento

Resultados publicados en la model card para `UniversalSchurReceiver` (checkpoint principal):

| Split / Familia | Puertos vistos en entrenamiento | Puertos de evaluacion | Precision |
|---|---|---|---|
| Multi-Family Held-Out In-Distribution (global) | $p \in \{3, 4\}$ | $p \in \{3, 4\}$, $\sigma = 0,005$ | 96,94 % (pico 97,31 %) |
| Zero-Shot Family-8 OOD (global, F1..F4 unificadas) | $p \in \{3, 4\}$ | $p = 5$ no visto, $\sigma = 0,008$ | 95,75 % |
| F1_Origin (bifurcacion de Schur con ancestro comun) | $p \in \{3, 4\}$ | $p = 5$ no visto | 99,75 % |
| F2_Chirality ($W$ vs $W^\top$ bajo permutacion aleatoria $S_5$) | $p \in \{3, 4\}$ | $p = 5$ no visto | 83,25 % (techo Bayes $S_5$ = 90,36 %) |
| F3_Carrier (modo propio compartido con fondo aleatorio $W_0$) | $p \in \{3, 4\}$ | $p = 5$ no visto | 100,00 % |
| F4_Cascade (cascada de Schur $A \to B \to C$, modo debil 20 %) | $p \in \{3, 4\}$ | $p = 5$ no visto | 100,00 % |

Resultados para `NeuralSchurCascadeReceiver`:

| Split / Test | Puertos vistos | Puertos y ruido | Precision |
|---|---|---|---|
| Held-Out In-Distribution | $p \in \{3, 4\}$ | $p \in \{3, 4\}$, $\sigma = 0,005$ | 100,00 % (1000/1000) |
| Zero-Shot OOD Dimension Generalization | $p \in \{3, 4\}$ | $p = 5$, $\sigma = 0,010$ | 99,20 % |
| Heavy Noise Stress | $p \in \{3, 4\}$ | $p = 5$, $\sigma = 0,030$ | 66,60 % (control SVD 66,20 % ± 1,5 pp) |
| Causal Red-Team Ablation (drop-B) | $p \in \{3, 4\}$ | enmascarar `stage_B` | 48,70 % (suelo de azar 50 %) |
| ReefLiveSeamNet Real Reef OOD ($L1..45 \to L46..62$) | $L1..L45$ (423 polyps) | $L46..L62$ no visto (132 polyps, 13 live) | 98,48 % |

No hay resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp16 para el checkpoint principal (9,57 MB de pesos mas activaciones de un Transformer de 4 capas con `d_model=128`); `ReefLiveSeamNet` ocupa 77,5 KB en fp32.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el autor entreno en una Tesla T4 de Colab Pro. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650, incluso integradas) y en Raspberry Pi con PyTorch.
- Opciones de despliegue: PyTorch nativo con `safetensors.torch.load_file`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de operadores).
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento completo (1.400 pasos) tardo 128,7 s en Tesla T4, lo que sugiere inferencia en el orden de milisegundos por muestra en GPU consumer.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos de aprendizaje de operadores o Transformers equivariantes en la informacion proporcionada. Como referencia de categoria, el modelo es comparable en espiritu a Neural Operator Networks (FNO, DeepONet) y a Transformers equivariantes bajo $S_n$ (por ejemplo, variantes de Set Transformer), pero no hay datos de rendimiento cruzado disponibles para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ailfish-adam01-neural-schur` (`UniversalSchurReceiver`) | 4.779.563 | matrices $W(\omega)$ de dimension $p$ | Apache 2.0 | Hugging Face |
| `NeuralSchurCascadeReceiver` (mismo repo) | 3.327.371 | matrices $W(\omega)$ de dimension $p$ | Apache 2.0 | Hugging Face |
| `ReefLiveSeamNet` (mismo repo) | 19.238 | series de arrecife $L1..L62$ | Apache 2.0 | Hugging Face |
| FNO / DeepONet (referencia de categoria) | no disponible | funciones / operadores | variable | literatura |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso en lenguaje natural. Cualquier uso fuera de clasificacion de propiedades de matrices complejas requiere adaptacion.
- La familia F2 (quiralidad) es la mas debil: 83,25 % en $p=5$ frente a un techo Bayes de 90,36 %, lo que indica margen de mejora y riesgo de confusion en casos cercanos a la simetria de reflexion.
- El rendimiento cae a 66,60 % con ruido alto ($\sigma = 0,030$), insuficiente para aplicaciones que exijan alta fiabilidad en regimen ruidoso.
- La generalizacion solo se ha verificado hasta $p = 5$; no hay datos para $p \ge 6$, por lo que extrapolar a dimensiones mayores no esta justificado.
- El modelo se entrena sobre un dataset propio (`denBelka/ailfish-adam01-reef`, 620 polyps) y cuatro familias sinteticas; el sesgo de distribucion hacia esas familias puede limitar su uso en dominios fisicos distintos.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas confiadas: el modelo no calibra incertidumbre de forma explicita en la documentacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no incluye garantias ni soporte; el autor no documenta mantenimiento ni actualizaciones tras diciembre de 2026.
- El repo tiene 68 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion externa ni validacion independiente de los resultados reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset Reef: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Showcase del proyecto: https://ailfish.org/adam01/
- Codigo y verificadores en GitHub: https://github.com/dennis972544999450-prog/ailfish-adam01
