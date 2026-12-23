# denBelka/ailfish-adam01-neural-schur

## Resumen

`ailfish-adam01-neural-schur` es un conjunto de checkpoints publicados por denBelka (proyecto AILFISH / ADAM01) orientados al aprendizaje de operadores (operator learning) sobre estructuras matriciales complejas. El modelo principal, `UniversalSchurReceiver` (4.779.563 parametros), es un transformer complejo equivariante bajo permutaciones S_p que recibe representaciones espectrales de matrices complejas y clasifica fenomenos relacionales de fisica lineal (bifurcaciones de complemento de Schur, quiralidad bajo transposicion, modos portadores compartidos y cascadas de Schur de dos etapas). El repositorio incluye tambien `ReefLiveSeamNet` (19.238 parametros) y un checkpoint de la run previa `NeuralSchurCascadeReceiver` (3.327.371 parametros) descrito en la model card.

El problema que resuelve es la generalizacion fuera de distribucion (OOD) en dimensiones no vistas: el modelo se entrena solo con matrices de puertos abiertos `p ∈ {3, 4}` y se evalua a cero disparos sobre `p = 5`, alcanzando 95,75 % de precision media en el regimen `Family-8` OOD. Es relevante porque demuestra que una arquitectura invariante por permutacion con funciones quirales de 3-ciclos puede aprender reglas operacionales transferibles entre familias fisicas distintas sin reentrenamiento.

El alcance es de investigacion: no es un modelo de lenguaje generalista ni tiene pipeline declarado en el Hub. Los pesos estan en fp16 (9,57 MB) y fp32 (77,5 KB para el detector de costuras) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer complejo equivariante bajo S_p (`UniversalSchurReceiver`, v2); `ReefLiveSeamNet` para deteccion de costuras |
| Parametros totales | 4.779.563 (modelo principal); 19.238 (`ReefLiveSeamNet`); 3.327.371 (`NeuralSchurCascadeReceiver`, run 01) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de operadores, no de secuencias de texto) |
| Tipos de cuantizacion | Solo fp16 y fp32 publicados; no se documentan cuantizaciones GGUF/INT8 |
| Idiomas soportados | no disponibles (modelo numerico, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

`UniversalSchurReceiver` es un transformer de valores complejos con `d_model=128`, 8 cabezas de atencion y 4 capas, disenado para procesar trayectorias espectrales de matrices complejas `W(ω)` mediante proyecciones LayerNorm separadas para el modo dominante (portador al 100 %) y el subdominante (senal debil al 20 %) sobre `ΔW(ω) = W(ω) - W(0)`. Para romper la invariancia `spec(Wᵀ) ≡ spec(W)` que impide distinguir orientacion, `UniversalSlotEncoder` anade un pseudoscalar quiral de 3-ciclos `C₃(W) = Tr(D A D² A²) - Tr(D Aᵀ D² (Aᵀ)²)`, con `D = diag(Re W(0))` y `A = Re W(0) - D`, invariante bajo permutaciones de puertos `P W Pᵀ`, que cambia de signo bajo reflexion `W ↦ Wᵀ` y se anula en simetria de reflexion.

El entrenamiento de la run 02 cubre 537.600 tareas simultaneas sobre 4 familias fisicas relacionales (`F1_Origin`, `F2_Chirality`, `F3_Carrier`, `F4_Cascade`), con p ∈ {3, 4} y 1.400 pasos ejecutados en 128,7 s sobre una Tesla T4 de Colab Pro. La run 01 (`NeuralSchurCascadeReceiver`) se dedica a la familia 4 (cascada de Schur `A → B → C` con modo debil al 20 %) y sirve como banco de estres de ruido y ablacion causal. No se menciona en la informacion disponible el uso de RLHF, DPO ni datos de texto.

## Capacidades

- Clasificacion de fenomenos de algebra lineal compleja: bifurcacion de complemento de Schur con antecesor comun, deteccion de quiralidad entre `W` y `Wᵀ`, identificacion de modos portadores compartidos entre fondos `W₀` aleatorios y cascadas de Schur de dos etapas.
- Invariancia exacta bajo permutaciones arbitrarias de puertos (`P W Pᵀ`) y sensibilidad a la orientacion (`W` frente a `Wᵀ`) gracias al termino `C₃`.
- Generalizacion OOD a dimensiones no vistas: entrenado en `p ∈ {3, 4}`, evaluado a cero disparos en `p = 5`.
- Robustez al ruido: se reportan resultados hasta `σ = 0,030` en la run 01.
- `ReefLiveSeamNet` detecta costuras en la serie real del arrecife (`L1..L45 → L46..L62`).
- No dispone de generacion de texto, tool calling, capacidades de agente, vision, audio ni multilingues.

## Casos de uso

- Analisis de propiedades espectrales de operadores de red electrica o de transporte: dado un operador matricial complejo por frecuencia, el modelo clasifica si existe un modo portador comun y donde se bifurca el complemento de Schur, sin necesidad de invertir la matriz explicitamente.
- Deteccion de artefactos de orientacion en matrices de interferencia o sensores de array: el termino quiral `C₃` permite distinguir `W` de `Wᵀ` bajo permutaciones arbitrarias de canales, util para auditar el cableado o las bases de sensores.
- Aprendizaje de operadores para simulacion fisica a escala reducida: la generalizacion `p=3,4 → p=5` lo hace util como sustituto rapido de calculos de Schur en modelos de mayor dimension antes de reformular el sistema.
- Verificacion de pipelines inversos en radiacion o astrofisica: clasificacion de bifurcaciones de antecesor comun en familias de operadores de scattering con ruido de medida.
- Monitorizacion en serie temporal de sensores (arrecife real o industrial): `ReefLiveSeamNet` detecta cambios de regimen entre `L1..L45` y `L46..L62` con 98,48 % de precision en los conjuntos reportados.
- Componente de investigacion en aprendizaje de operadores: modelo base para estudios de invariancia por simetria, ablacion causal y comparacion frente a lectores analiticos de SVD.

## Benchmarks y rendimiento

`UniversalSchurReceiver` (run 02), `p ∈ {3, 4}` en entrenamiento:

| Split / Familia | Puertos train | Puertos eval | Accuracy |
|---|---|---|---|
| Multi-Family in-distribution (overall) | `p ∈ {3, 4}` | `p ∈ {3, 4}`, `σ = 0,005` | 96,94 % (pico 97,31 %) |
| Family-8 OOD overall | `p ∈ {3, 4}` | `p = 5`, `σ = 0,008` | 95,75 % |
| F1_Origin (bifurcacion de Schur de antecesor comun) | `p ∈ {3, 4}` | `p = 5` | 99,75 % |
| F2_Chirality (orientacion `W` frente a `Wᵀ` con permutacion aleatoria de S₅) | `p ∈ {3, 4}` | `p = 5` | 83,25 % (control Bayes `f2_chirality_control_v1.py`: 90,36 %) |
| F3_Carrier (modo compartido sobre fondo `W₀` aleatorio) | `p ∈ {3, 4}` | `p = 5` | 100,00 % |
| F4_Cascade (cascada `A → B → C`, modo debil al 20 %) | `p ∈ {3, 4}` | `p = 5` | 100,00 % |

`NeuralSchurCascadeReceiver` (run 01):

| Test | Puertos train | Eval | Accuracy |
|---|---|---|---|
| Held-out in-distribution | `p ∈ {3, 4}` | `p ∈ {3, 4}`, `σ = 0,005` | 100,00 % (1000/1000) |
| OOD dimension (`p = 5`) | `p ∈ {3, 4}` | `p = 5`, `σ = 0,010` | 99,20 % |
| Estres de ruido (`σ = 0,030`) | `p ∈ {3, 4}` | `p = 5`, `σ = 0,030` | 66,60 % (control SVD `svd_pole_reader_control_v1.py`: 66,20 % ± 1,5 pp) |
| Ablacion causal `drop-B` | `p ∈ {3, 4}` | mascara `stage_B` | 48,70 % (suelo de azar 50 %) |
| `ReefLiveSeamNet` OOD real | `L1..L45` (423 polipos) | `L46..L62` (132 polipos, 13 vivos) | 98,48 % |

## Requisitos de hardware

- VRAM estimada: el checkpoint principal en fp16 ocupa 9,57 MB de pesos; en inferencia con `d_model=128`, 4 capas y lotes pequenos, el uso de VRAM es inferior a 1 GB, pero no se ha publicado una medicion directa.
- GPU recomendadas: la model card cita entrenamiento de 1.400 pasos en 128,7 s sobre Tesla T4 (Colab Pro). Cualquier GPU con al menos unos pocos GB de memoria, incluida una RTX 3060 o superior, deberia ejecutar el modelo.
- Cabe en GPU de consumo: si, en virtualmente todas las GPU con soporte CUDA y mas de 4 GB de VRAM.
- Opciones de despliegue: PyTorch con `safetensors.torch.load_file` y el codigo del repositorio `dennis972544999450-prog/ailfish-adam01`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que el modelo no es de lenguaje.
- Latencia y throughput: no disponible (solo se reporta tiempo de entrenamiento de 128,7 s para 1.400 pasos con 537.600 tareas en T4).

## Comparativa con modelos similares

No se han identificado modelos comparables en la informacion disponible. Como controles analiticos internos, la model card cita `f2_chirality_control_v1.py` (techo Bayes exacto de 90,36 % en F2 frente al 83,25 % del modelo) y `svd_pole_reader_control_v1.py` (66,20 % ± 1,5 pp bajo ruido `σ = 0,030`, equivalente al 66,60 % de la run 01). No hay comparativa publica frente a otros transformers de operadores ni frente a modelos como FNO, DeepONet o Neural Operator.

## Limitaciones y advertencias

- Relevancia limitada fuera del dominio: es un modelo de investigacion para operadores matriciales complejos; no genera texto ni mantiene conversaciones.
- Techo en quiralidad: F2_Chirality alcanza 83,25 % OOD, por debajo del techo Bayes exacto de 90,36 %; el termino `C₃` se anula en simetria de reflexion, que se etiqueta como `cannot_tell`.
- Degradacion con ruido: a `σ = 0,030` la precision cae al 66,60 %, en la misma familia que un lector analitico de SVD.
- Sesgo del regimen de dimension: el modelo solo ha visto `p ∈ {3, 4}`; su generalizacion fuera de ese rango y de `p = 5` no esta documentada.
- No se proporcionan datos de sesgo, sino de rendimiento; no hay garantias de comportamiento fuera de la distribucion descrita.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ha sido auditado en produccion y no hay pipeline ni ejemplo de inferencia de extremo a extremo fuera del fragmento de la model card.
- El texto del autor incluye terminos como `schur complement`, `operator learning` y `equivariant transformer`, pero no hay publicacion revisada por pares en la informacion disponible.
- Los repositorios del autor (`ailfish.org`, GitHub del proyecto) se citan en la model card, pero su mantenimiento y reproducibilidad no se han verificado aqui.

## Enlaces

- Hugging Face: https://huggingface.co/denBelka/ailfish-adam01-neural-schur
- Dataset `denBelka/ailfish-adam01-reef`: https://huggingface.co/datasets/denBelka/ailfish-adam01-reef
- Sitio del proyecto: https://ailfish.org/adam01/
- Repositorio de codigo y verificadores: https://github.com/dennis972544999450-prog/ailfish-adam01
