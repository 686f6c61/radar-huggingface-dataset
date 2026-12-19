# M31-Labs/eos-nedo

## Resumen

`eos-nedo` es una familia de modelos neuronales ligeros desarrollados por M31-Labs que actúan como precondicionadores cuasi-Newton para simulaciones físicas de cuerpos deformables. No es un modelo de lenguaje: se trata de un solver neuronal de mallas triangulares (superficies tipo tela) y mallas tetraédricas 3D, capaz de resolver problemas de elasticidad no lineal con leyes constitutivas de St. Venant-Kirchhoff y Neo-Hookean.

La familia incluye tres generaciones (`v2`, `v3` y `v4`) y tres dimensiones latentes (32, 96 y 128), con tamaños que van desde los 71.462 parámetros del modelo más pequeño hasta los 1.109.126 parámetros del mayor. Los pesos se empaquetan en el formato propietario `.mll` de Eos y se ejecutan en múltiples backends (CPU, CUDA PTX, Metal y WebGPU WGSL), lo que permite inferencia portable en hardware muy diverso.

Su relevancia radica en que sustituye o acelera el paso de resolución de sistemas lineales dentro de simuladores FEM, manteniendo residuales relativos muy bajos incluso en regímenes de rigidez extrema (hasta 10.000x), anisotropía elevada y pasos temporales grandes, con modelos de menos de 2 MB en cuantización Q8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal sobre grafo (edge-weighted graph aggregation, 4 capas) con skip damped-Jacobi simétrico y acondicionamiento por curvatura diagonal |
| Parametros totales | 71.462 (v4-32), 626.022 (v4-96), 1.109.126 (v4-128), 462.150 (v3-96) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre mallas y grafos de vértices/aristas) |
| Tipos de cuantizacion | FP16 y Q8 |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mll` (formato propietario de Eos) |

## Arquitectura y entrenamiento

`nedo_v4` es una red neuronal definida sobre el grafo de la malla (vértices y aristas) que agrega información con pesos por arista en 4 capas (`agg_layers = 4`, `edge_weight_agg = true`), combinada con un módulo `GlobalContext` y acondicionamiento por la diagonal del Hessiano (`diag(H)`). La salida principal incluye un escalado global del paso y una contracción damped-Jacobi desacoplada por vértice, `alpha_i = 0.5 * sigmoid(r4)`, acotada estrictamente en `(0, 0.5)`. Este diseño produce reinicios de entrenamiento casi nulos (`0.07%–0.28%` en 8k–18k pasos multi-horizonte) y buena generalización a rigideces extremas.

El currículo de entrenamiento se ejecutó en CUDA sobre GPU T4 y cubre ratios de rigidez hasta 10.000x, gradientes de masa de 100x, anisotropía de 50x, escalado de `dt` de 4x, un 40% de mallas tetraédricas y truncamiento de auto-contacto, con horizontes crecientes hasta 64–128 pasos. La paridad entre backends está verificada: `v4` CUDA frente a CPU con `abs_diff = 1.479e-09` en un smoke test con `H=16`, y verificación golden de `.mll` en FP16 y Q8 con tolerancias `< 2e-3` y `< 2e-2` respectivamente.

## Capacidades

- Resolución de sistemas de elasticidad no lineal para shells triangulares (St. Venant-Kirchhoff / Neo-Hookean) y mallas tetraédricas 3D.
- Actúa como precondicionador dentro de un solver iterativo cuasi-Newton, acelerando la convergencia en lugar de sustituir al solver.
- Robusto frente a rigidez extrema (hasta 10.000x), anisotropía (hasta 100x), gradientes de masa (100x) y pasos temporales grandes (30 Hz).
- Soporte de auto-contacto con truncamiento durante el entrenamiento.
- Ejecución portable en backends CPU, CUDA PTX, Metal y WebGPU WGSL mediante el formato `.mll`.
- Cuantización FP16 y Q8 con verificación golden y residuales comparables.
- No dispone de capacidades de generación de texto, visión, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Simulación de telas en tiempo real: el modelo precondiciona el solver de una malla triangular de tela, permitiendo pasos temporales grandes (30 Hz) con residuales del orden de `1e-5` en el caso `v4-96-fp16`, adecuado para videojuegos o simuladores interactivos.
- Simulación de tejidos blandos en robótica: mallas tetraédricas con rigidez variable se resuelven con `v4-96-fp16`, que alcanza `3.253e-09` de residual en el benchmark `3D Tet Twist`, útil para gemelos digitales de manipuladores.
- Aceleración de pipelines FEM en ingeniería: integración como precondicionador en un solver cuasi-Newton para análisis estructural con ratios de rigidez de 100x–1000x, donde `v4-96-q8` mantiene residuales en torno a `0.009–0.012`.
- Despliegue en navegador o dispositivos sin GPU dedicada: el backend WebGPU WGSL y los modelos Q8 (desde 93 KB para `v4-32-q8`) permiten ejecutar simulaciones de deformables en clientes web.
- Prototipado en CPU: el backend CPU con paridad CUDA verificada (`abs_diff = 1.479e-09`) permite desarrollar y depurar sin GPU antes de escalar a CUDA o Metal.
- Simulación con anisotropía marcada (materiales compuestos, músculos): `v4-128-fp16` obtiene `7.254e-04` en anisotropía 20x y `0.012586` en anisotropía 100x, siendo la variante más precisa de la familia.
- Validación de modelos físicos en investigación: la familia `v2`/`v3`/`v4` con tres dimensiones latentes permite estudiar el compromiso precisión/tamaño en un mismo solver.

## Benchmarks y rendimiento

Residuales relativos tras 30 iteraciones en CUDA:

| Modelo | Hanging Sheet | Stiffness 100x | Stiffness 1000x | Stiffness 10000x | Anisotropic 20x | Anisotropic 100x | Mass 100x | Large dt 30Hz | 3D Tet Twist |
|---|---|---|---|---|---|---|---|---|---|
| v3-96-fp16 | 4.666e-06 | 0.032458 | 0.102848 | — | 9.570e-04 | — | 6.819e-06 | 3.904e-05 | 3.114e-08 |
| v3-96-q8 | 5.991e-05 | 0.256784 | 1.436344 | — | 0.001036 | — | 2.535e-06 | 4.400e-05 | 1.129e-07 |
| v4-32-fp16 | 1.446e-06 | 0.038114 | 0.026166 | 0.026775 | 0.001315 | 0.016549 | 1.267e-06 | 6.690e-05 | 1.192e-07 |
| v4-32-q8 | 1.036e-06 | 0.032613 | 0.020348 | 0.026969 | 0.001113 | 0.013266 | 2.270e-06 | 3.334e-05 | 2.767e-07 |
| v4-96-fp16 | 2.970e-06 | 0.008620 | 0.013532 | 0.015155 | 9.198e-04 | 0.013547 | 1.564e-06 | 1.090e-05 | 3.253e-09 |
| v4-96-q8 | 2.563e-06 | 0.012509 | 0.009374 | 0.010351 | 7.937e-04 | 0.018151 | 1.586e-06 | 1.315e-05 | 8.170e-09 |
| v4-128-fp16 | 1.687e-07 | 0.025559 | 0.028964 | 0.028262 | 7.254e-04 | 0.012586 | 3.187e-07 | 1.460e-05 | 9.628e-08 |
| v4-128-q8 | 6.237e-07 | 0.020065 | 0.019477 | 0.020173 | 9.065e-04 | 0.016660 | 4.023e-07 | 2.023e-05 | 8.780e-08 |

No se han publicado resultados de benchmarks frente a modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los modelos más grandes (`v4-128-fp16`, 1,1 M parámetros, ~2,2 MB) caben en cualquier GPU con más de unos pocos MB libres; el consumo de VRAM vendrá dominado por las mallas y el estado del solver, no por los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA (el entrenamiento se realizó en T4), Apple Silicon vía Metal, o GPUs con WebGPU.
- Cabe en GPU consumer: sí, con enorme margen; también en CPU y en navegador.
- Opciones de despliegue: CLI `eos-nedo` con subcomandos `verify`, `eval` y `simulate`; backends CPU, CUDA PTX, Metal y WebGPU WGSL.
- Latencia y throughput: no disponibles en la información proporcionada; los benchmarks reportan residuales por iteración, no tiempos.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de precondicionadores neuronales para simulaciones de deformables con los mismos datos de parámetros, contexto y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de propósito general: solo resuelve problemas de elasticidad en mallas triangulares y tetraédricas.
- Los residuales con `v3-96-q8` en rigidez 1000x (`1.436344`) son notablemente peores que en `v4`, por lo que en regímenes de rigidez extrema conviene usar la generación `v4`.
- El formato `.mll` es propietario de Eos; la portabilidad depende del runtime Eos y sus backends.
- La cuantización Q8 introduce degradación medible en algunos benchmarks (por ejemplo, `v3-96-q8` frente a `v3-96-fp16` en rigidez 100x: `0.256784` frente a `0.032458`).
- No hay información sobre sesgos, idiomas ni comportamiento fuera del dominio de simulación física.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y tamaño de repo 0.0 GB, lo que sugiere que los artefactos podrían no estar publicados o ser de reciente creación.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso del runtime Eos para despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/eos-nedo
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
