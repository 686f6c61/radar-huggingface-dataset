# burrowdweller/triton-lie-former

## Resumen

`triton-lie-former` es un backbone de modelado de lenguaje desarrollado por el usuario de Hugging Face `burrowdweller` (sin afiliación institucional indicada) que sustituye las actualizaciones escalares independientes de los modelos de estado diagonal (Mamba, GLA) por rotaciones en 4 dimensiones representadas mediante cuaterniones unitarios. Un par de cuaterniones $(q_L, q_R)$ codifica cada rotación $\mathrm{SO}(4)$, conservando memoria de la no conmutatividad de los cambios de estado y garantizando por construcción la preservación de la norma.

Desde la versión `v0.6.0` (publicada el 24 de diciembre de 2026), el modelo incorpora `ClosedLoopMultiRegimeDelta` (`Lie-Former v6`), que cierra el bucle de realimentación del estado dentro del paso recurrente: cada cabeza lee la memoria $M_{t-1}$ antes de calcular su propio valor de escritura y su compuerta. Según la model card, ello elimina el techo de profundidad del ciclo lectura-modificación-escritura en bucle abierto, elevando el exact match en ejecución de Python tokenizado de `74,2 / 15,6 / 9,0 / 7,0 %` a `99,6 / 92,2 / 78,5 / 48,0 %` en extrapolación de longitud `1×→8×`.

La publicación en Hugging Face tiene 0 descargas y 0 likes en la fecha consultada, y el repositorio no declara pipeline, idiomas ni número de parámetros. Se distribuye con una licencia MIT y se presenta como investigación algorítmica y de eficiencia (kernels Triton/CUDA, optimizador Muon, cachés KV), no como un modelo conversacional listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas recurrentes de estado con rotaciones $\mathrm{SO}(4)$ (`BilinearPicardSO4Layer`, feedback de Picard para entrenamiento paralelo) + memoria asociativa fast-weight (`MultiRegimeDelta` / `ClosedLoopMultiRegimeDelta`, regla gated delta con proyecciones ortogonales de dos lados) + capas de atención local con `LogTreeKVCache` dyádica |
| Parametros totales | no disponible (los experimentos citados usan un modelo de ~28M en WikiText-103) |
| Parametros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible (se reporta extrapolación de longitud `1×→8×` en tareas algorítmicas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de PyTorch con kernels Triton/CUDA; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El componente central es `BilinearPicardSO4Layer`: cada estado se representa como dos cuaterniones unitarios que definen una rotación 4D, lo que reduce el tráfico de memoria respecto a matrices $4\times4$ explícitas y evita deriva de norma. La capa añade una ruta multiplicativa de realimentación que permite a la entrada consultar el estado actual antes de elegir la siguiente rotación (necesario para lógica condicional tipo `if/else` sobre el contenido de la memoria). Durante el entrenamiento, el bucle de realimentación se resuelve de forma paralela mediante iteración de Picard; en inferencia opera como recurrencia exacta token a token en memoria constante.

Sobre esa base, `v0.2.0` incorporó memoria asociativa fast-weight $M_t = \sum_j |v_j\rangle\langle k_j|$ con regla Gated Delta (borrado explícito) para evitar la acumulación de pares clave-valor obsoletos; `v0.3.0–v0.4.0` añadió proyecciones ortogonales de dos lados ($\|A_t\|_{\text{op}} \le 1$ sin decaimiento) para seguimiento 1-a-1, kernels CUDA/PTX escritos a mano (medio warp, paridad FP32 `<= 9,54e-7` frente a PyTorch) y una caché KV jerárquica dyádica de coste $O(\log L)$ sin reentrenamiento para recuperación literal de agujas en contexto largo. `v0.5.0` introdujo el optimizador `MP-2S`, un Muon precondicionado con Kronecker en GPU, junto con un esquema de enfriamiento `WSD 1-sqrt(q)`. `v0.6.0` introduce `ClosedLoopMultiRegimeDelta`. No se documentan el número de tokens de entrenamiento, la composición del corpus ni fases de RLHF o DPO.

## Capacidades

- Ejecución de programas tokenizados en Python con extrapolación de longitud (`1×→8×`), con exact match de hasta el 48 % en el tramo `8×` según la model card.
- Tareas algorítmicas sintéticas de estado: `pure_addk D=20` (97,7 % exact match según la model card) y control de flujo condicional `false-if 96L` (94,1 %).
- Seguimiento de estado sensible al orden: permutaciones, intercambios e instrucciones condicionales del tipo "si `a` es impar, intercambia `b` y `c`".
- Memoria asociativa clave-valor con borrado y sobrescritura, mediante `MultiRegimeDelta`.
- Modelado de lenguaje: se reportan valores de perplejidad en WikiText-103 (`9,31 / 9,07 / 8,97 / 8,73`) con un modelo de ~28 M de parámetros.
- Recuperación literal de información a distancia en capas de atención local mediante `LogTreeKVCache` (sin RoPE collapse, según la model card).
- Evaluación en Python 3.12 stdlib en régimen held-out.
- No se mencionan soporte de tool calling, vision, audio, modo thinking ni capacidades multilingües.

## Casos de uso

- Emulación de ejecución de código sobre secuencias más largas que las vistas en entrenamiento: usar el modelo como evaluador interno para trazar asignaciones y ramas condicionales de Python tokenizado, aprovechando la extrapolación de longitud y la no conmutatividad de las rotaciones para estados dependientes de orden.
- Recuperación de agujas en documentos largos: combinar las capas recurrentes de memoria constante con la caché KV dyádica `LogTreeKVCache` para recuperación literal de pasajes sin el crecimiento de coste cuadrático de la atención completa.
- Investigación en estado recurrente y fast weights: servir como banco de pruebas reproducible para comparar `DeltaNet`/`MultiRegimeDelta` en bucle abierto frente a `ClosedLoopMultiRegimeDelta` en profundidad de ciclos lectura-modificación-escritura.
- Desarrollo de kernels de bajo nivel: los kernels Triton/CUDA con paridad FP32 (`<= 9,54e-7`) permiten integrar las capas recurrentes en pipelines propios de entrenamiento e inferencia en GPU, y el fallback en PyTorch para CPU facilita la validación numérica.
- Optimización de entrenamiento: aplicar `MP-2S` (Muon con precondicionamiento Kronecker) y el enfriamiento `WSD 1-sqrt(q)` en proyectos de hasta decenas de millones de parámetros que busquen alternativas al AdamW estándar.
- Seguimiento de mundos cambiantes en agentes simbólicos: modelar inventarios, permisos o asignaciones de recursos donde cada acción muta el estado de forma no conmutativa, con memoria de tamaño fijo.

## Benchmarks y rendimiento

| Tarea | Configuracion previa (bucle abierto) | `Lie-Former v6` (bucle cerrado) |
|---|---|---|
| Python tokenizado, exact match `1×` | 74,2 % | 99,6 % |
| Python tokenizado, exact match `2×` | 15,6 % | 92,2 % |
| Python tokenizado, exact match `4×` | 9,0 % | 78,5 % |
| Python tokenizado, exact match `8×` | 7,0 % | 48,0 % |
| `pure_addk D=20` | 14,8 % | 97,7 % |
| `false-if 96L` | 34,8 % | 94,1 % |

| Benchmark de lenguaje | Perplejidad reportada |
|---|---|
| WikiText-103 (~28M, configuración 1) | 9,31 |
| WikiText-103 (~28M, configuración 2) | 9,07 |
| WikiText-103 (~28M, configuración 3) | 8,97 |
| WikiText-103 (~28M, configuración 4) | 8,73 |
| Python 3.12 stdlib | Resultados "held-out" mencionados sin cifras |

No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card no atribuye las cuatro perplejidades a configuraciones concretas más allá de describirlas como resultados del modelo de ~28 M.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se especifica el número de parámetros total del modelo publicado.
- Los experimentos citados usan un modelo de ~28 M de parámetros, que en pesos FP32 (~112 MB) caben holgadamente en cualquier GPU de consumo; en FP16/BF16 ocuparían ~56 MB.
- GPU recomendadas: no disponibles. Los kernels CUDA/PTX de medio warp y el optimizador en GPU sugieren GPU NVIDIA con soporte de Triton (la model card no enumera modelos).
- Cabe en GPU de consumo: presumiblemente sí para la variante de ~28 M, si bien la model card no lo afirma explícitamente ni publica requisitos de VRAM.
- Opciones de despliegue: PyTorch con kernels Triton/CUDA y fallback puro en PyTorch para CPU con cero avisos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Mecanismo de estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `triton-lie-former` | Rotaciones $\mathrm{SO}(4)$ + fast-weight + atención local | no disponible (~28M en experimentos) | no disponible | Cuaterniones + `ClosedLoopMultiRegimeDelta` | MIT | Hugging Face (0 descargas) |
| DeltaNet | Fast-weight / delta rule | no disponible | no disponible | Regla delta en bucle abierto | MIT | Literatura académica |
| Mamba | SSM diagonal selectivo | no disponible | no disponible | Actualizaciones escalares independientes | Apache 2.0 | Hugging Face |
| GLA (Gated Linear Attention) | Estado recurrente lineal con compuertas | no disponible | no disponible | Decaimiento multiplicativo por ranura | Apache 2.0 | Hugging Face |

La comparación se limita a categorías descritas en la propia model card (DeltaNet, Mamba, GLA); no se dispone de cifras de parámetros, contexto ni benchmarks de dichos modelos en la información proporcionada, por lo que no se incluyen resultados numéricos comparativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo ni composición del corpus de entrenamiento.
- Riesgo de alucinación: el modelo está orientado a modelado de lenguaje y ejecución de programas sintéticos; no hay evaluaciones de veracidad ni de factibilidad en dominio abierto, y los datos de perplejidad (`8,73–9,31`) corresponden a un modelo de ~28 M de parámetros, con la calidad asociada a ese tamaño.
- Idiomas: no declarados. No hay evidencia de capacidades multilingües.
- Contexto: no se publica la ventana de entrenamiento; los porcentajes de extrapolación caen al 48 % en `8×`, por lo que el uso fiable a longitudes largas está acotado.
- Repositorio sin uso: 0 descargas y 0 likes en la fecha de consulta; se trata de un artefacto de investigación recién publicado (24 de diciembre de 2026) sin endurecimiento para producción ni revisiones independientes.
- Licencia MIT permite uso comercial y modificación; no obstante, no se detallan obligaciones adicionales ni avisos de patentes.
- No se documentan cuantizaciones ni formatos de pesos, de modo que el despliegue eficiente fuera del ecosistema PyTorch/Triton no está soportado de serie.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/burrowdweller/triton-lie-former)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
