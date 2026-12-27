# denBelka/ailfish-adam01-neural-schur

## Resumen
`ailfish-adam01-neural-schur` es un paquete de pesos publicado por denBelka que reúne dos checkpoints de aprendizaje de operadores en PyTorch: `UniversalSchurReceiver` (4.779.563 parámetros, fp16) y `ReefLiveSeamNet` (19.238 parámetros, fp32), este último incluido en el mismo repositorio. El primero es un Transformer complejo equivariante bajo permutaciones de puertos (`S_p`), entrenado para clasificar trayectorias espectrales ligadas al complemento de Schur de sistemas de puertos abiertos (`p`). El segundo es un detector de "seam" aplicado a un conjunto de datos propio y a un dominio real de arrecife (`L1..L45 → L46..L62`).

Su relevancia técnica está en la generalización fuera de distribución respecto al número de puertos: el modelo se entrena solo con `p ∈ {3, 4}` y se evalúa sin reentrenamiento en `p = 5` (`Family-8` OOD), con exactitudes reportadas del 99,75 % (F1_Origin), 83,25 % (F2_Chirality), 100,00 % (F3_Carrier) y 100,00 % (F4_Cascade) bajo el split OOD. Incorpora invarianza de permutación mediante un pseudoscalar quiral de 3 ciclos (`C_3`) para desambiguar orientación (`W` frente a `W^T`), algo que los espectros de autovalores y valores singulares no pueden resolver. Es un artefacto de investigación de nicho, no un modelo de lenguaje general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer complejo equivariante bajo permisos (`UniversalSchurReceiver`, `d_model=128`, `n_heads=8`, `n_layers=4`, `n_families=4`); `ReefLiveSeamNet` para deteccion de costuras en el reef |
| Parametros totales | 4.779.563 (`model.safetensors` fp16); 19.238 (`reef_live_seam_detector_v1.safetensors` fp32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; pesos publicados en fp16 y fp32 |
| Idiomas soportados | No disponible (modelo de operadores, no entrenado para lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento
`UniversalSchurReceiver` es un Transformer complejo que procesa trayectorias espectrales de matrices asociadas a puertos `W(ω)`, entrenado de forma simultánea sobre 4 familias de física relacional (`F1..F4`) con 537.600 tareas, 1.400 pasos de entrenamiento y 128,7 s en una Tesla T4 de Colab Pro, restringido a `p ∈ {3, 4}` puertos abiertos y evaluado en zero-shot en `p = 5`. Cada modo espectral (dominante al 100 % de portadora y subdominante al 20 % de señal débil) sobre `ΔW(ω) = W(ω) - W(0)` se proyecta con `LayerNorm` separados con gauge fijado. Para romper la simetría `spec(W^T) ≡ spec(W)`, `UniversalSlotEncoder` añade el funcional traza de 3 ciclos `C_3(W) = Tr(D A D^2 A^2) - Tr(D A^T D^2 (A^T)^2)`, con `D = diag(Re W(0))` y `A = Re W(0) - D`, invariante bajo permutaciones `P W P^T`, que cambia de signo ante reflexión de orientación y se anula en simetría de reflexión.

`NeuralSchurCascadeReceiver` (3.327.371 parámetros, checkpoint no listado en la tabla de safetensors del README) se entrena para la familia 4 de cascada `A → B → C` con modo débil del 20 %, y `ReefLiveSeamNet` se entrena sobre `L1..L45` (423 "polyps") y se evalúa en `L46..L62` (132 polyps, 13 activos). No se documenta RLHF, DPO ni ajuste por preferencias; el paradigma es entrenamiento supervisado de aprendizaje de operadores.

## Capacidades
- Clasificación zero-shot de régimen físico (`F1_Origin`, `F2_Chirality`, `F3_Carrier`, `F4_Cascade`) en operadores de complemento de Schur con número de puertos no visto en entrenamiento (`p = 5`).
- Invarianza exacta a permutaciones `S_p` de puertos vía el pseudoscalar de 3 ciclos `C_3` y proyecciones espectrales gauge-fijadas.
- Distinción de orientación (`W` frente a `W^T`), con rendimiento OOD de 83,25 % en `F2_Chirality` (frente a 90,36 % del techo bayesiano `S_5` del control antisimétrico).
- Detección de "costuras" (seams) en el dominio del reef, con 98,48 % en `L46..L62` real OOD.
- Robustez al ruido: 99,20 % OOD con `σ = 0,010` en `NeuralSchurCascadeReceiver`, 66,60 % bajo estrés `σ = 0,030`.
- Verificación causal mediante ablación `drop-B` en la cascada (48,70 %, coincidente con el suelo de 50 % de moneda al aire), lo que indica ausencia de atajos.
- No soporta tool calling, agentes, generación de lenguaje, visión, audio ni capacidades multilingües de texto; no se documentan tales funciones.

## Casos de uso
- Clasificación zero-shot de redes de puertos de dimensión no vista: en un pipeline de diseño de componentes fotónicos o electrónicos modelados como matrices de scattering con `p` puertos, el modelo predice la familia operativa sin reentrenar al cambiar `p`, gracias a la generalización OOD de `p ∈ {3,4}` a `p = 5`.
- Identificación de chiralidad en sistemas abiertos: distinguir si un operador corresponde a `W` o `W^T` cuando solo se dispone de espectro de autovalores, usando la característica `C_3`; es útil en interferometría o caracterización de componentes no recíprocos.
- Detección de modo portador en presencia de fondo ruidoso: `F3_Carrier` (100,00 % OOD) permite localizar el modo compartido sobre una matriz de fondo `W_0` aleatoria, aplicable a calibración de canales MIMO.
- Análisis de cascadas de dos etapas (`A → B → C`): `F4_Cascade` (100,00 %) y el modelo `NeuralSchurCascadeReceiver` (99,20 % OOD) permiten diagnosticar la etapa responsable cuando la señal débil (20 %) se atenúa.
- Monitorización en producción con estrés de ruido controlado: con `σ = 0,030` el modelo degrada a 66,60 %, comparable a un lector SVD analítico (66,20 % ± 1,5 pp), de modo que puede usarse como filtro rápido de primera etapa antes de recurrir a una verificación analítica.
- Clasificación sobre dominios reales tipo "reef": `ReefLiveSeamNet` alcanza 98,48 % en el tramo `L46..L62` (132 polyps, 13 activos), adecuado para cribar eventos de costura en flujos de sensores con truncado `L1..L45` como datos de calibración.
- Control de integridad y verificación causal: la verificación pública en GitHub incluye la ablación `drop-B`, que puede integrarse en un CI/CD de investigación para garantizar que no haya fugas de atajos en las predicciones.

## Benchmarks y rendimiento

`UniversalSchurReceiver` (4.779.563 parámetros), evaluación zero-shot `p = 5`:

| Split | Puertos de entrenamiento | Puertos de evaluación | Exactitud |
|---|---|---|---|
| Multi-Family held-out ID (global) | `p ∈ {3, 4}` | `p ∈ {3, 4}`, `σ = 0,005` | 96,94 % (pico 97,31 %) |
| Family-8 OOD global (`F1..F4`) | `p ∈ {3, 4}` | `p = 5` no visto, `σ = 0,008` | 95,75 % |
| `F1_Origin` (bifurcación Schur de ancestro común) | `p ∈ {3, 4}` | `p = 5` no visto | 99,75 % |
| `F2_Chirality` (`W` vs `W^T` bajo permutación aleatoria `S_5`) | `p ∈ {3, 4}` | `p = 5` no visto | 83,25 % |
| `F3_Carrier` (modo compartido sobre fondo `W_0`) | `p ∈ {3, 4}` | `p = 5` no visto | 100,00 % |
| `F4_Cascade` (cascada `A → B → C`, 20 % modo débil) | `p ∈ {3, 4}` | `p = 5` no visto | 100,00 % |

`NeuralSchurCascadeReceiver` (3.327.371 parámetros) y `ReefLiveSeamNet`:

| Split | Detalles | Exactitud |
|---|---|---|
| Held-out ID | `p ∈ {3,4}`, `σ = 0,005` | 100,00 % (1000/1000) |
| OOD de dimensión | `p = 5`, `σ = 0,010` | 99,20 % |
| Estrés de ruido | `p = 5`, `σ = 0,030` | 66,60 % (control analítico SVD: 66,20 % ± 1,5 pp) |
| Ablación `drop-B` | enmascarar `stage_B` | 48,70 % (suelo 50 %) |
| `ReefLiveSeamNet` OOD | `L46..L62` (132 polyps, 13 activos) | 98,48 % (+ `8/8` en `L55` `batch33`) |

## Requisitos de hardware
- VRAM estimada: `UniversalSchurReceiver` ocupa 9,57 MB en fp16; inferencia completa por debajo de 1 GB de VRAM. `ReefLiveSeamNet` ocupa 77,5 KB en fp32; cabe en CPU.
- GPU recomendadas: no se publican por GPU objetivo; se entrenó en una Tesla T4 (128,7 s para 1.400 pasos y 537.600 tareas). El tamaño de pesos permite ejecución en CPU en tiempo razonable.
- GPU de consumo: cabe en cualquier GPU de consumo desde muy antiguo; también en CPU sin cuantización.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` (ejemplo en la model card); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de operadores y no de un LLM.
- Latencia y throughput: no disponibles de forma explícita; el coste de entrenamiento (128,7 s en T4) da una cota superior del orden de milisegundos por lote en inferencia en hardware similar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OOD (`p = 5`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ailfish-adam01-neural-schur` (`UniversalSchurReceiver`) | 4.779.563 | No disponible | 95,75 % global; 99,75/83,25/100/100 % por familia | Apache 2.0 | Hugging Face |
| `NeuralSchurCascadeReceiver` | 3.327.371 | No disponible | 99,20 % OOD de dimensión (fam. 4) | Apache 2.0 | Mismo repo, checkpoint no listado en la tabla de safetensors |
| `ReefLiveSeamNet` | 19.238 | No disponible | 98,48 % en `L46..L62` | Apache 2.0 | Mismo repo |
| Modelos comparables de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de comparativas con modelos de aprendizaje de operadores o de generalización OOD en complemento de Schur fuera de este repositorio; los propios controles analíticos referidos en la model card (lector SVD de polo, `chiral_inv`) son las únicas referencias cuantitativas.

## Limitaciones y advertencias
- Sesgos: la model card no reporta análisis de sesgos; el dominio es físico, no humano, pero la procedencia del dataset (`denBelka/ailfish-adam01-reef`, 736 polyps) está controlada por el propio autor y no se describe la composición demográfica ni el equilibrio de familias.
- Alucinación: aunque no hay generación de lenguaje, la definición de "predicción" en clasificación puede fallar con confianza alta fuera del rango de `p` o `σ` entrenados; el control `drop-B` sugiere que no hay atajos, pero no se garantiza el comportamiento en regímenes no muestreados.
- Contexto/dominio: el modelo no tiene ventana de contexto ni capacidad multilingüe; no se ha entrenado con lenguaje natural y su salida es una etiqueta de familia.
- Licencia: Apache 2.0 permite uso comercial con atribución; sin embargo, la "public university & open research" apunta a un trabajo de investigación sin revisión externa verificable, por lo que el uso en producción debería supeditarse a validación propia.
- Caveat de producción: `UniversalSchurReceiver` solo está entrenado en `p ∈ {3, 4}`; cualquier aplicación fuera de ese rango (incluido `p = 5` real) es extrapolación con las exactitudes de la tabla, no garantías; `F2_Chirality` (83,25 %) está por debajo del techo bayesiano (90,36 %), por lo que la orientación es el punto más débil.
- `NeuralSchurCascadeReceiver` no aparece en la tabla de safetensors listada; hay que verificar en el repo de GitHub qué checkpoint corresponde a esos 3.327.371 parámetros antes de integrarlo.
- No se documenta `pipeline` en metadatos, por lo que las herramientas estándar de `transformers` no reconocerán este modelo; hay que cargarlo con PyTorch y `safetensors`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset asociado: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Demo del proyecto: https://ailfish.org/adam01/
- Código y verificadores: https://github.com/dennis972544999450-prog/ailfish-adam01
