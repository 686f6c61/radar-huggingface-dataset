# bl10buer/ghr-darboux-jepa-edge

## Resumen

GHR-Darboux-JEPA (v2) es un modelo de mundo (world model) orientado a series temporales y diseñado para ejecutarse en microcontroladores, publicado por Tuncay Akbudak (`bl10buer`). Combina un codificador espectral y de fase de inspiración física (`GHRSpectralEncoder`, con amplitud de Hilbert, fase en cuadratura, coherencia PLV, bandas FFT y PCA ortogonal) con operadores lineales de transición en el espacio latente restringidos al subespacio Darboux de inversión de palabra, definido por la condición anticonmutativa sobre una matriz `K` de rango `2r`.

La aportación principal es un estudio de ablación controlado sobre 5 semillas aleatorias que aísla el efecto de la restricción algebraica manteniendo fijo el codificador y el solucionador Ridge en forma cerrada. Los resultados muestran que la mayor parte de la ganancia de precisión frente a líneas base JEPA con SGD proviene del codificador espectral y del solucionador Ridge, mientras que la restricción Darboux reduce el número de parámetros del predictor entre un 22,5 % y un 38,3 % y elimina estructuralmente el 22,2 % de las operaciones MAC durante la simulación mental de 256 trayectorias en un RP2350.

El modelo es relevante ahora porque demuestra que un world model entrenado con álgebra estructurada puede ejecutarse en hardware embebido de bajo coste (RP2350, código C99 sin sistema operativo) con mejor regularización a largo plazo y en regímenes de pocas muestras, lo que abre la puerta a predicción de series temporales directamente en el dispositivo. El repositorio no incluye pesos publicados, pipeline ni idiomas definidos; es un artefacto de investigación reproducible con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador espectral/fase (Hilbert, PLV, FFT, PCA) + operadores lineales de transicion en latente restringidos al subespacio Darboux; solucionador Ridge en forma cerrada |
| Parametros totales | 1.712 a 1.804 (encoder PCA + predictor + readout, segun r; d_v=16) |
| Parametros activos | No aplica (no es MoE); predictor de 148 a 272 parametros segun r |
| Longitud de contexto | No disponible (series temporales con ventana y horizonte de rollout hasta 24 h) |
| Tipos de cuantizacion | No disponible (ejecucion en C99 embebido sobre RP2350) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | No disponible (libreria `generic`; no se publican ficheros safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo separa dos componentes. El primero, `GHRSpectralEncoder`, transforma cada ventana de series temporales en un vector latente de dimension `d_v=16` mediante amplitud de Hilbert, fase en cuadratura, coherencia PLV entre senales, bandas FFT y una PCA ortogonal. El segundo es un predictor lineal de transicion latente con parametros `T_a` condicionados por accion, cuya matriz `M` se restringe al subespacio `L_K` (con `rank(K)=2r`) mediante la condicion `(MK)^T = -MK`. En coordenadas Darboux canonicas la matriz toma forma triangular por bloques con `M_21 = 0` y `M_11` en el algebra simpléctica `so_{2r}`, lo que permite podar bloques muertos y reducir operaciones.

El entrenamiento no usa descenso de gradiente: el solucionador Ridge en forma cerrada se mantiene fijo en todas las variantes de la ablacion, y solo se varia el rango de la restriccion `r ∈ {0,1,2,4}`. El conjunto de datos de referencia es `ailuntz/ETT-small` (subconjuntos `ETTh1` y `ETTh2`), con `N_train=1200` en el caso limpio y `N_train=1400` en el caso condicionado por accion con cuatro regimenes de carga. La ablacion se ejecuta con 5 semillas aleatorias y se incluye una variante escalar `PureFiberScalarToy (4p)` para distinguir el colapso de fibra pura de la restriccion completa en `r=1`. La metodologia se apoya en teoremas determinantes publicados en Zenodo y en el repositorio `Word-Reversal-Determinantal-Complexity`.

## Capacidades

- Prediccion de series temporales multivariantes a horizontes de 1, 6, 12 y 24 horas.
- Simulacion mental por rollout de hasta 256 trayectorias latentes sobre hardware embebido (RP2350).
- Condicionamiento por accion (`T_a`) con cuatro regimenes de delta de carga en grid en el conjunto `ETTh1`.
- Control estructural de regularizacion y poda de bloques muertos mediante el rango de la restriccion Darboux (`r=1,2,4`).
- Ejecucion en C99 sin sistema operativo sobre microcontrolador Cortex-M33 (RP2350).
- Interoperabilidad para investigacion reproducible con scripts `hf_real_benchmark.py`.
- No incluye generacion de texto, codigo, vision, tool calling ni capacidades conversacionales.

## Casos de uso

- **Prediccion de temperatura en estaciones electricas**: el modelo proyecta horizontes de 12-24 horas sobre `ETTh2` con MAE de 4,39-4,45 °C en `r=1`/`r=2`, y puede desplegarse en el dispositivo mediante C99 sobre RP2350 para alertas locales sin conexion.
- **Gestion de carga en microredes**: la variante condicionada por accion sobre `ETTh1` permite simular cuatro regimenes de delta de carga; el `FullGap` de 3,88 °C confirma que el estado completo y no solo la fibra escalar transporta la dependencia de accion.
- **Monitorizacion industrial en borde**: el codificador FFT/Hilbert extrae bandas de frecuencia y coherencia PLV utiles para detectar cambios de regimen en sensores de planta, con un total de 1.712-1.804 parametros, factible en MCU.
- **Investigacion de world models lineales**: la ablacion sobre 5 semillas y el control `r=0` permiten comparar el efecto atribuible al algebra frente al atribuible al codificador, util en publicaciones academicas.
- **Prototipado de modelos de mundo en reglas de bajo coste**: con `N_train=120`, el `r=2` reduce el error de rollout 12h/24h en un 16,2 %/20,0 % frente a `r=0`, util para dominios donde no hay dataset grande.
- **Sistemas de control predictivo embebido**: el predictor corre 340x-1.024x por ciclo del codificador durante el rollout; la poda del 22,2 % de MACs reduce consumo energetico en el RP2350.
- **Generacion de conjuntos de sensores sinteticos para pruebas**: los rollouts latentes de 256 trayectorias sirven como entrada a bancos de pruebas de controladores sin hardware fisico.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al conjunto `ailuntz/ETT-small` con 5 semillas. En `ETTh2` (`d_v=16`, `N_train=1200`):

| Modelo | H=1h MAE (°C) | H=6h MAE (°C) | H=12h MAE (°C) | H=24h MAE (°C) | PredP | TotalP |
|---|---|---|---|---|---|---|
| NaiveLatentJEPA (SGD) | 2,786 ± 0,351 | 3,857 ± 0,491 | 4,361 ± 0,362 | 4,902 ± 0,408 | 272 | 3.313 |
| EMAStandardJEPA (SGD) | 2,728 ± 0,359 | 4,554 ± 0,496 | 5,041 ± 0,574 | 5,272 ± 0,263 | 272 | 3.313 |
| GHR+Unconstrained (r=0) | 2,576 ± 0,000 | 3,826 ± 0,000 | 4,517 ± 0,000 | 4,477 ± 0,000 | 240 | 1.804 |
| GHR+Darboux (r=1) | 2,656 ± 0,000 | 3,893 ± 0,000 | 4,423 ± 0,000 | 4,452 ± 0,000 | 211 | 1.775 |
| GHR+Darboux (r=2) | 2,688 ± 0,000 | 3,979 ± 0,000 | 4,387 ± 0,000 | 4,537 ± 0,000 | 186 (-22,5 %) | 1.750 |
| GHR+Darboux (r=4) | 2,728 ± 0,000 | 3,924 ± 0,000 | 4,494 ± 0,000 | 4,476 ± 0,000 | 148 (-38,3 %) | 1.712 |

En `ETTh1` condicionado por accion (4 regimenes de carga, 5 semillas), la informacion disponible indica 1-step MAE de 1,827 °C en `r=0` frente a 1,876 °C en `r=1` y 1,896 °C en `r=2`, con `FullGap = 3,8806` °C. El conmutador de fibra `||[M_11^(0), M_11^(3)]||_F` es 0,000000 en `r=1` y 0,0803 en `r=2`. En regimen de `N_train=120` y `alpha=1e-3`, el rollout 12h/24h pasa de 19,70/17,56 °C (`r=0`) a 16,51/14,05 °C (`r=2`). No se han publicado resultados MMLU, HumanEval, GSM8K ni benchmarks estandar de lenguaje, dado que el modelo no es de lenguaje natural.

## Requisitos de hardware

- **VRAM/hardware de inferencia**: no requiere GPU; el predictor y el codificador caben en ~1.804 parametros entrenables, ejecutables en RP2350 (Cortex-M33, 520 KB SRAM).
- **GPU recomendadas**: no aplica para inferencia; para el entrenamiento (Ridge en forma cerrada con 1.200-1.400 muestras) basta CPU.
- **Consumer GPU**: si cabe, aunque no es el entorno objetivo; no hay datos de despliegue en GPU.
- **Opciones de despliegue**: ejecucion nativa en C99 sobre RP2350; script Python `hf_real_benchmark.py` para reproducir la ablacion en host.
- **Latencia y throughput**: no disponibles numericamente; la model card indica 256 trayectorias y 340x-1.024x invocaciones del predictor por ciclo del codificador, con 22,2 % de MACs eliminadas en r>=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | 12h MAE (ETTh2, °C) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GHR-Darboux-JEPA (r=2) | 1.750 (TotalP) | 16 latentes, rollout 24h | 4,387 | MIT | Model card, sin pesos publicados |
| GHR+Unconstrained (r=0) | 1.804 | 16 latentes, rollout 24h | 4,517 | MIT | Variante interna del estudio |
| EMAStandardJEPA (SGD) | 3.313 | 16 latentes, rollout 24h | 5,041 | MIT | Linea base del estudio |
| NaiveLatentJEPA (SGD) | 3.313 | 16 latentes, rollout 24h | 4,361 | MIT | Linea base del estudio |

No se dispone de comparativas publicadas frente a modelos externos tipo TimeGPT, PatchTST ni Chronos en la informacion disponible.

## Limitaciones y advertencias

- El modelo no es de lenguaje: no soporta generacion de texto, codigo ni conversacion; su evaluacion se limita a series temporales.
- No se publican ficheros de pesos (safetensors, GGUF ni C bin); la disponibilidad real se limita a la model card y el repositorio de codigo.
- El predictor lineal Darboux penaliza en precision cuando hay datos abundantes: `r=2` empeora 1-step MAE en ~0,05-0,12 °C frente a `r=0` en `ETTh1` con `N_train=1400`.
- La atribucion de ganancias depende de la ablacion: la mejora principal frente a JEPA con SGD proviene del codificador espectral y del Ridge, no de la restriccion algebraica.
- El regimen de rollout largo (24h) no siempre supera a `r=0` en todos los horizontes (`r=2` en 24h de `ETTh2` es 4,537 °C frente a 4,477 °C).
- Los resultados son especificos del dataset `ETT-small`; no hay validacion en otros dominios (audio, climas, trafico).
- Licencia MIT permite uso comercial y modificacion, pero obliga a mantener aviso de copyright y no concede garantia.
- La ejecucion en RP2350 exige portar el codigo C99 y validar el modelo en el hardware concreto; no hay binarios oficiales publicados.
- Riesgo de sesgo y alucinacion no cuantificado: no aplica al tratarse de inferencia numerica, pero los rollouts de 256 trayectorias pueden amplificar errores a partir de horizonte 12h.

## Enlaces

- Hugging Face: https://huggingface.co/bl10buer/ghr-darboux-jepa-edge
- DOI (algebra y teoremas): https://doi.org/10.5281/zenodo.24543361
- Repositorio de codigo y teoremas: https://github.com/brienteth/Word-Reversal-Determinantal-Complexity
- Dataset utilizado: https://huggingface.co/datasets/ailuntz/ETT-small
