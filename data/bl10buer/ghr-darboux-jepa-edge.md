# bl10buer/ghr-darboux-jepa-edge

## Resumen

GHR-Darboux-JEPA es un modelo de arquitectura de embedding conjunto predictivo (JEPA) de muy bajo coste computacional, orientado a señales físicas, telemetría industrial y control embebido. Lo desarrolla Tuncay Akbudak (`bl10buer`) y se publica bajo licencia MIT en Hugging Face. No es un modelo de lenguaje: es un world model para series temporales con restricciones algebraicas explícitas.

El modelo combina un codificador espectral de Hilbert con phase-locking (amplitud analítica, fase en cuadratura, energía por bandas y Phase-Locking Value) y un predictor condicionado por acciones que vive estrictamente en el espacio de Lie simpléctico $\mathcal{L}_K$, lo que garantiza orden causal no conmutativo en las transiciones. Incluye certificadores algebraicos (colapso de Hankel LTI en dos pasos, rango exacto en $\mathbb{F}_{32749}$ mediante RREF modular) y un kernel C99 bare-metal sin asignación dinámica de memoria para el microcontrolador RP2350 (Raspberry Pi Pico 2 W).

Su relevancia radica en que demuestra que un world model con garantías algebraicas verificables puede ejecutarse en hardware de 5 dólares con un número de parámetros del orden de centenares (198 a 792 parámetros en los experimentos publicados), algo inusual frente a los modelos de series temporales basados en transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture) con codificador espectral de Hilbert y predictor en el espacio de Lie $\mathcal{L}_K$ (Darboux) |
| Parámetros totales | 198 (ETTh2, $d_v=16$, $r=2$); 792 (ETTh1, acción-condicionado, $d_v=16$, $r=2$); 272 (baseline estándar JEPA) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventanas de predicción de 1, 6, 12 y 24 pasos en los benchmarks) |
| Tipos de cuantización | no disponible (kernel C99 con aritmética entera y flotante; sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (código C99 y scripts Python; no se publican pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura se compone de tres bloques. El `GHRSpectralEncoder` extrae características de Hilbert (amplitud analítica, fase en cuadratura $(\cos\phi, \sin\phi)$, energía por bandas espectrales y PLV) y aplica un ordenamiento Darboux fibra-base: los modos macro lentos se colocan en el bloque $M_{22}$ y los modos oscilatorios rápidos en $M_{11}$, con una coordenada homogénea en el bloque complementario para que la acción afín permanezca cerrada en $\mathcal{L}_K$. El predictor condicionado por acciones (Teorema 6.1) restringe cada matriz de transición $T_a$ a $\mathcal{L}_K = \{M : (MK)^T = -MK\}$ con semilla canónica antisimétrica de rango $\operatorname{rank}(K) = 2r \ge 4$, lo que impone poda exacta del bloque muerto $M_{21}=0$ y una identidad exacta de inversión de palabras $(\Phi(P)K)^T = -\Phi(\rho(P))K$. El tercer bloque son certificadores algebraicos: monitor de colapso de Hankel LTI en dos pasos y certificador de rango RREF en $\mathbb{F}_{32749}$ con aritmética entera pura.

El entrenamiento se evalúa sobre el dataset público `ailuntz/ETT-small` (telemetría de transformadores industriales, 7 canales físicos prediciendo temperatura de aceite `OT` en °C, con partición train/test sin fuga de datos) y sobre señales caóticas sintéticas (Mackey-Glass, NoisySwitchOsc, NARMA-10, planta MYCA no conmutativa). No se detallan en la información disponible el número de tokens, la composición del dataset de entrenamiento ni si se empleó RLHF o DPO (no aplica a este tipo de modelo). La innovación técnica destacable es la poda estructural del bloque $M_{21}=0$ durante los rollouts latentes, que produce un ahorro del 22,2 % en operaciones MAC, junto con un latch de seguridad hardware determinista en el kernel RP2350.

## Capacidades

- Predicción de series temporales multivariadas a horizontes de 1, 6, 12 y 24 pasos.
- Modelado de mundo condicionado por acciones discretas (4 acciones reales de delta de carga en red eléctrica en ETTh1).
- Ordenamiento causal no conmutativo de acciones: $T_a T_b \neq T_b T_a$, con separación medible entre secuencias `0→3` y `3→0`.
- Codificación espectral de Hilbert con amplitud analítica, fase en cuadratura, energía por bandas y Phase-Locking Value.
- Certificación algebraica en tiempo de ejecución: monitor de colapso LTI de dos pasos y certificador de rango exacto en $\mathbb{F}_{32749}$.
- Ejecución bare-metal en microcontrolador RP2350A (Raspberry Pi Pico 2 W) con kernel C99 sin `malloc`.
- No dispone de generación de texto, razonamiento simbólico general, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Predicción de temperatura de aceite en transformadores industriales: el modelo predice `OT` en °C a horizontes de hasta 24 horas a partir de 7 canales físicos, con MAE de 2,688 °C a 1 hora y 4,537 °C a 24 horas en ETTh2, lo que permite planificar mantenimiento predictivo con antelación suficiente.
- Control de plantas industriales con acciones no conmutativas: el predictor en $\mathcal{L}_K$ distingue el orden de las acciones (`Boost→Valve` frente a `Valve→Boost`) con una separación de 0,487580, lo que evita planes de control inválidos por conmutatividad asumida.
- Monitorización embebida en microcontrolador: el kernel C99 sin asignación dinámica cabe en un RP2350A de 5 dólares con latch de seguridad hardware, adecuado para telemetría de campo sin conectividad a la nube.
- Detección de colapso de representación en modelos JEPA: el monitor de Hankel LTI de dos pasos ($m_0 = c^T B$, $m_1 = c^T A B$) permite auditar en producción si el codificador latente está degenerando.
- Predicción de señales caóticas y ruidosas: con NRMSE a 10 pasos de 0,1807 en Mackey-Glass y 0,2335 en NoisySwitchOsc (std=0,25), es adecuado para series con dinámica no lineal y ruido de medida.
- Verificación formal de rangos en pipelines de control: el certificador RREF en $\mathbb{F}_{32749}$ con aritmética entera pura evita la deriva de coma flotante al validar que la matriz de transición tiene rango completo (16/16 en ETTh1).
- Modelado de mundo para planificación de carga en red eléctrica: las 4 acciones reales de delta de carga permiten simular regímenes de carga y evaluar planes antes de ejecutarlos (`PlanSafe=True`).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `ailuntz/ETT-small`:

`ETTh2` (Station 2, horario, $d_v=16$, $r=2$):

| Modelo | H=1h MAE (°C) | H=6h MAE (°C) | H=12h MAE (°C) | H=24h MAE (°C) | EffRank | Params |
|---|---|---|---|---|---|---|
| NaiveLatentJEPA (NoEMA) | 2,948 | 4,514 | 4,769 | 5,309 | 11,87 | 272 |
| EMAStandardJEPA | 2,704 | 5,318 | 5,627 | 4,917 | 13,17 | 272 |
| GHRDarbouxJEPA ($r=2$, NoEMA) | 2,688 | 3,979 | 4,387 | 4,537 | 12,64 | 198 (-27,2 %) |

`ETTh1` acción-condicionado (4 acciones reales de delta de carga):

| Modelo | 1-Step MAE (°C) | 6-Step MAE (°C) | Causal Order Gap (`0→3` vs `3→0`) | EffRank | Params |
|---|---|---|---|---|---|
| NaiveLatentJEPA (NoEMA) | 1,793 | 3,144 | 0,018508 | 13,38 | 1.088 |
| EMAStandardJEPA | 1,947 | 2,573 | 0,040518 | 13,68 | 1.088 |
| AbelianRank2JEPA ($\operatorname{rank}(K)=2$) | 7,579 | 7,652 | 0,000000 | 14,08 | 4 |
| GHRDarbouxJEPA ($r=2$, NoEMA) | 1,896 | 2,864 | 3,765612 | 13,30 | 792 (-27,2 %) |

`ETTh1` rollout de acción única (limpio y con ruido +0,5 std):

| Benchmark | NaiveLatentJEPA (H=1 / H=24) | EMAStandardJEPA (H=1 / H=24) | GHRDarbouxJEPA (H=1 / H=24) |
|---|---|---|---|
| ETTh1 limpio | 1,817 / 4,930 °C | 2,183 / 3,320 °C | 2,526 / 4,606 °C |
| ETTh1 +0,5 std ruido | 2,345 / 5,077 °C | 2,404 / 4,336 °C | 2,871 / 5,584 °C |

Señales caóticas (NRMSE a 1, 5 y 10 pasos):

| Señal | Modelo | 1-Step | 5-Step | 10-Step | EffRank |
|---|---|---|---|---|---|
| Mackey-Glass | EMAStandardJEPA | 0,0879 | 0,2261 | 0,2363 | 4,23 |
| Mackey-Glass | GHRDarbouxJEPA ($r=2$) | 0,0142 | 0,0833 | 0,1807 | 6,50 |
| NoisySwitchOsc (std=0,25) | EMAStandardJEPA | 0,5491 | 0,3213 | 0,6020 | 7,62 |
| NoisySwitchOsc (std=0,25) | GHRDarbouxJEPA ($r=2$) | 0,2411 | 0,4635 | 0,2335 | 7,29 |
| NARMA-10 | EMAStandardJEPA | 0,1483 | 0,1945 | 0,2355 | 8,86 |
| NARMA-10 | GHRDarbouxJEPA ($r=2$) | 0,1445 | 0,1798 | 0,1896 | 7,89 |

Certificados algebraicos en ETTh1 real: error de inversión de palabras 5,55e-17, bloque muerto $\max|M_{21}| = 0,00\text{e+00}$, rango RREF exacto en $\mathbb{F}_{32749}$ 16/16. Prueba de resistencia al colapso sin EMA ($d_v=12$): NaiveLatentJEPA 3,87/12, EMAStandardJEPA 8,45/12, GHRDarbouxJEPA 10,15/12. Separación de orden causal en planta MYCA: AbelianRank2JEPA 0,000000 (`PlanSafe=False`) frente a GHRDarbouxJEPA 0,487580 (`PlanSafe=True`, 408 frente a 624).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en términos de GPU; el modelo está diseñado para ejecutarse en un RP2350A (Raspberry Pi Pico 2 W) con memoria muy limitada.
- GPU recomendadas: no aplica; el objetivo declarado es hardware embebido de 5 dólares. No se publican requisitos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, con margen amplio, dado el número de parámetros (198 a 792), aunque no es el escenario objetivo.
- Opciones de despliegue: kernel C99 bare-metal para RP2350; scripts Python (`hf_real_benchmark.py`, `benchmarks.py`) para evaluación en host. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponible; se reporta un ahorro del 22,2 % en operaciones MAC por la poda del bloque $M_{21}=0$, pero sin cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (ETTh2 H=24 MAE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GHRDarbouxJEPA ($r=2$) | 198 | no disponible | 4,537 °C | MIT | Hugging Face |
| EMAStandardJEPA | 272 | no disponible | 4,917 °C | MIT (mismo repo) | Hugging Face |
| NaiveLatentJEPA (NoEMA) | 272 | no disponible | 5,309 °C | MIT (mismo repo) | Hugging Face |
| AbelianRank2JEPA | 4 | no disponible | no disponible (evalúa orden causal) | MIT (mismo repo) | Hugging Face |

No se han identificado en la información disponible modelos externos comparables de la misma categoría (world models JEPA para series temporales en hardware embebido) con los que establecer una comparativa adicional.

## Limitaciones y advertencias

- En ETTh1 (Station 1, con deriva DC lenta no estacionaria), el baseline EMAStandardJEPA de 272 parámetros obtiene menor MAE multi-paso que el codificador de Hilbert con restricción Darboux de 198 parámetros; el autor lo reporta explícitamente como análisis honesto.
- En ETTh1 con ruido +0,5 std, GHRDarbouxJEPA empeora a 5,584 °C en H=24 frente a 4,336 °C de EMAStandardJEPA, lo que indica menor robustez al ruido en esa estación.
- Las restricciones algebraicas ($\operatorname{rank}(K) \ge 4$) imponen coste expresivo: el modelo no es universal y puede no representar dinámicas que no encajen en $\mathcal{L}_K$.
- El modelo no es un modelo de lenguaje: no soporta generación de texto, código, visión, audio ni tool calling; cualquier expectativa en ese sentido es incorrecta.
- No se publican pesos en formatos estándar (safetensors, GGUF); la reproducibilidad depende del código C99 y los scripts Python del repositorio.
- El número de descargas y likes en Hugging Face es 0, lo que indica ausencia de validación externa por parte de la comunidad.
- La licencia MIT permite uso comercial sin restricciones, pero no se detallan garantías de seguridad para aplicaciones de control crítico más allá del latch hardware mencionado.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de extrapolación incorrecta fuera de la distribución de entrenamiento (telemetría de transformadores y señales sintéticas específicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bl10buer/ghr-darboux-jepa-edge
- Dataset de evaluación: https://huggingface.co/datasets/ailuntz/ETT-small
- DOI matemático (Zenodo): https://doi.org/10.5281/zenodo.24543361
- Código fuente y teoremas: https://github.com/brienteth/Word-Reversal-Determinantal-Complexity
