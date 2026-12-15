# Eitanm/ddm-st-lans

## Resumen

`Eitanm/ddm-st-lans` es una red de aproximación de verosimilitud (LAN, *likelihood approximation network*) para el modelo de difusión a la deriva (DDM) con variabilidad uniforme en el tiempo de no decisión, es decir, con `t ~ Uniform(t - st, t + st)`. Lo desarrolla el usuario Eitanm y se publica como un archivo ONNX pensado para integrarse en HSSM (Hierarchical Sequential Sampling Models), el framework bayesiano de modelos de tiempo de reacción. El problema que resuelve es la sustitución de la verosimilitud exacta —que en este modelo requiere integrar numéricamente una densidad de primer paso— por una red neuronal entrenada para aproximar log-probabilidades, lo que hace viable el ajuste jerárquico con MCMC a gran escala.

La red tiene cinco capas ocultas de 100 unidades con activación tanh y salida lineal, y se entrenó sobre 1,47 millones de conjuntos de parámetros con etiquetas KDE derivadas de 200.000 simulaciones por conjunto. El repositorio incluye además una red `ddm_normal_st` marcada como obsoleta y conservada solo por reproducibilidad. Es relevante para investigadores en psicología matemática y neurociencia computacional que necesiten estimar el parámetro `st` de variabilidad del tiempo de no decisión sin recurrir a simulaciones dentro del bucle de muestreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (5 capas ocultas de 100 unidades, activación tanh, salida lineal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de verosimilitud, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`ddm_uniform_st.onnx`) |

## Arquitectura y entrenamiento

La red es un MLP de cinco capas ocultas de 100 unidades con activación tanh y salida lineal, entrenado para predecir log-probabilidades con pérdida Huber. La optimización usó Adam con un schedule de warm-up y coseno que alcanza un pico de 1e-3, durante 20 épocas, con tamaño de lote de 50.000, etiquetas truncadas por abajo en -16,118 y semilla 11. Los parámetros de entrada, en el orden que espera la red, son `v, a, z, t, st`.

Los datos de entrenamiento consisten en 293 archivos de 5.000 conjuntos de parámetros cada uno (1,47 millones de conjuntos en total), con 2.000 filas por conjunto y etiquetas KDE obtenidas de 200.000 simulaciones por conjunto con paso temporal dt = 0,001. Los conjuntos de parámetros se muestrearon sin reutilización entre archivos. La pérdida de validación final fue 0,00622. La caja de entrenamiento cubre `v` en [-3,0, 3,0], `a` en [0,3, 2,5], `z` en [0,3, 0,7], `t` en [0,25, 2,25] y `st` en [0,001, 0,35]; muestrear fuera de esos límites implica extrapolación.

## Capacidades

- Aproximación de la log-verosimilitud del DDM con tiempo de no decisión uniforme `Uniform(t - st, t + st)`, donde `st` es la semianchura del kernel (desviación típica `st / sqrt(3)`).
- Evaluación diferenciable y rápida de la verosimilitud, apta para muestreo MCMC jerárquico dentro de HSSM.
- Integración con HSSM mediante `loglik_kind="approx_differentiable"` y carga explícita del archivo ONNX desde Hugging Face.
- Soporte de los cinco parámetros del modelo (`v, a, z, t, st`) dentro de la caja de entrenamiento declarada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.

## Casos de uso

- Ajuste jerárquico de datos de tiempo de reacción en experimentos de psicología cognitiva: la red sustituye la verosimilitud exacta por una aproximación diferenciable, permitiendo estimar parámetros por sujeto y de grupo con MCMC en tiempos prácticos.
- Estimación de la variabilidad del tiempo de no decisión (`st`) en tareas de decisión binaria: el modelo cubre el rango completo de entrenamiento (0,001 a 0,35) y las cadenas mezclan con facilidad cerca del límite inferior.
- Modelado de datos de precisión y tiempo de reacción con drift, umbral y sesgo inicial: los parámetros `v`, `a` y `z` se recuperan de forma fiable en 15 de 16 escenarios de validación, lo que lo hace adecuado para estudios con múltiples condiciones.
- Integración en pipelines de HSSM existentes: basta con descargar `ddm_uniform_st.onnx` y pasarlo como `loglik`, sin reentrenar ni simular dentro del bucle de muestreo.
- Validación de recuperación de parámetros en estudios simulados: el propio autor lo emplea para comprobar recuperación con 12 sujetos y 300 ensayos por sujeto en configuraciones jerárquicas.
- Análisis de sensibilidad de `st` en condiciones de drift cercano a cero o separación alta: útil para identificar qué condiciones aportan poca información sobre la variabilidad del tiempo de no decisión y deben interpretarse con cautela.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato cuantitativo de rendimiento es la pérdida de validación final de 0,00622 durante el entrenamiento, y la recuperación de parámetros de grupo en 15 de 16 configuraciones del tutorial `ddm_st` (12 sujetos × 300 ensayos, con `st` verdadero en 0,05, 0,13, 0,20, 0,25 y 0,30 y cada uno de `v`, `a`, `z`, `t` desplazado hacia sus bordes).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la red tiene cinco capas de 100 unidades, por lo que la huella es mínima y cabe en cualquier CPU.
- GPU recomendadas: no se requieren GPU; la inferencia ONNX puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobrada si se quiere acelerar el bucle de muestreo.
- Cabe en consumer GPU: sí, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ONNX Runtime a través de HSSM; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eitanm/ddm-st-lans | LAN (MLP ONNX) para DDM con `st` uniforme | no disponible (5 capas × 100) | no aplica | MIT | Hugging Face, ONNX |
| Eitanm/ddm_normal_st (obsoleta) | LAN para DDM con `st` normal | no disponible | no aplica | MIT | Hugging Face, ONNX |
| Verosimilitud exacta del DDM en HSSM | Integración numérica | no aplica | no aplica | según HSSM | HSSM |

No se dispone de datos públicos de comparación con otras LAN para el DDM con `st` uniforme en la información proporcionada.

## Limitaciones y advertencias

- `st` pequeño (alrededor de 0,05 o menos): la posterior se concentra cerca de 0,01 y solo alcanza el valor verdadero por su cola superior (media 0,023, intervalo del 94 % de 0,002 a 0,058). El intervalo es honesto, pero la moda y la media no estiman `st`; no debe leerse "cerca de cero" como "sin variabilidad".
- Separación alta (`a` cerca de 1,9): `st` y `t` intercambian papel y la posterior de ambos puede ser bimodal. Conviene revisar el trace plot de `st` y la media de grupo de `t` antes de reportar cualquiera de los dos.
- Drift cercano a cero (`v` alrededor de 0): `st` se subestima (0,09 frente a 0,13 verdadero) y el intervalo no cubre el valor real. Las condiciones con precisión a nivel de azar informan poco sobre `st`.
- Un posterior predictive check que encaje no confirma `st`: cuando `st` está mal estimado, `t` y `a` absorben la diferencia y las distribuciones de TR predichas siguen coincidiendo. Solo la recuperación de parámetros sobre datos simulados verifica `st`.
- Extrapolación fuera de la caja de entrenamiento: muestrear `v`, `a`, `z`, `t` o `st` fuera de los límites declarados no está validado.
- Requiere una versión de HSSM que registre `ddm_uniform_st` y cuyo guardián de admisibilidad entienda `st`; contra una versión estándar de HSSM el guardián trunca la banda `[t - st, t]` y el ajuste sesga `t` sin dar error.
- Licencia MIT: permite uso comercial, pero el modelo es una aproximación numérica y no debe usarse como sustituto de la verosimilitud exacta en contextos donde se requiera precisión analítica.
- No hay datos publicados sobre sesgos, idiomas ni cuantizaciones, porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Eitanm/ddm-st-lans
- Archivo ONNX principal: https://huggingface.co/Eitanm/ddm-st-lans/blob/main/ddm_uniform_st.onnx
- README de la red obsoleta `ddm_normal_st`: https://huggingface.co/Eitanm/ddm-st-lans/blob/main/lan/ddm_normal_st/README.md
- HSSM (framework de integración): no se proporciona enlace en la información disponible
