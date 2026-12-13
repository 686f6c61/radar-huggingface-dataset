# M31-Labs/eos-nedo

## Resumen

`eos-nedo` v2 (Neural Elastic Deformable Optimization Models) es una familia de precondicionadores neuronales cuasi-Newton con estructura de grafo, desarrollada por M31-Labs, para acelerar la resolución de sistemas lineales en simulaciones de sólidos deformables. Concretamente, actúa sobre mallas de triángulos (shells) con materiales St. Venant-Kirchhoff y Neo-Hookean, y sobre mallas tetraédricas 3D. No es un modelo de lenguaje: es un solver neuronal empaquetado en el formato propietario `.mll` de Eos, con arquitectura declarada `nedo_v2`.

El modelo resuelve un problema muy concreto de la simulación física en tiempo real: la convergencia lenta de los solvers iterativos cuando el material presenta rigideces heterogéneas (hasta 1000x), anisotropía (20x) o ratios de masa dispares. En lugar de iterar un Jacobi-PCG clásico, `eos-nedo` aprende un precondicionador que reduce el residuo relativo en 30 iteraciones en varios órdenes de magnitud respecto a las líneas base. La familia incluye tres tamaños (dimensión latente 32, 96 y 128) con entre 29.509 y 449.797 parámetros, lo que los hace extremadamente ligeros.

La relevancia actual reside en su portabilidad: los artefactos corren de forma bit-idéntica en backends CPU, CUDA y WebGPU (WGSL), con paridad verificada CUDA-CPU de `abs_diff = 3.70e-09` y verificación golden FP16 de `max_abs_diff_dx = 8.19e-12`. Esto permite desplegar el mismo solver en estaciones de trabajo, servidores con GPU y navegadores, algo poco habitual en modelos neuronales de simulación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Precondicionador neuronal cuasi-Newton sobre grafo (`arch: "nedo_v2"`), con agregación multi-capa de Laplaciano de grafo (`agg_layers = 2`) y modulación de escala local por vértice |
| Parametros totales | 29.509 (latente 32), 254.405 (latente 96), 449.797 (latente 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre mallas; el tamaño lo determina el número de vértices, p. ej. 1024v en benchmarks) |
| Tipos de cuantizacion | FP16 y Q8 (ambos publicados por tamaño) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mll` (formato Eos), variantes `f16` y `q8` |

## Arquitectura y entrenamiento

`eos-nedo` v2 es un precondicionador neuronal que opera sobre la estructura de grafo de la malla. Cada vértice agrega tanto la media de features de sus vecinos como las diferencias de features por arista (`[mean(h_N), h_i - mean(h_N)]`), con dos capas de agregación (`agg_layers = 2`). Sobre esa representación, un módulo `LocalScale` predice una modulación logarítmica de escala por vértice, `exp(clamp(a, -2, 2))`, que se combina con un dimensionado global de paso por RMS. Esto le permite adaptarse a rigideces espacialmente variables (hasta 1000x), anisotropía (20x) y masas heterogéneas.

El solver mantiene un historial cuasi-Newton extendido de `k_his = 4` con pesos EMA (`ema_decay = 0.999`), lo que proporciona memoria secante más profunda. El entrenamiento emplea currículos multi-física con los parámetros `--stiffness-scale-max 100`, `--mass-gradient-max 100`, `--tet-fraction 0.15` y `--self-contact`. Los artefactos se empaquetan en formato `.mll` y se validan con verificación golden FP16 (`max_abs_diff_dx = 8.19e-12`) y paridad CUDA-CPU (`abs_diff = 3.70e-09`). No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica en el sentido habitual).

## Capacidades

- Resolución de sistemas lineales en simulación de sólidos deformables: precondiciona iteraciones cuasi-Newton para shells de triángulos y mallas tetraédricas 3D.
- Materiales soportados: St. Venant-Kirchhoff y Neo-Hookean.
- Manejo de rigidez heterogénea hasta 1000x, anisotropía hasta 20x y ratios de masa variables.
- Soporte de auto-contacto (`--self-contact`) y pasos de tiempo grandes (benchmark a 30 Hz).
- Ejecución bit-idéntica en CPU, CUDA y WebGPU (WGSL).
- Cuantización FP16 y Q8 con degradación de precisión mínima (comparar `v2-96-fp16` y `v2-96-q8` en la tabla de benchmarks).
- No dispone de tool calling, agentes, capacidades multilingües ni modos de razonamiento: es un componente numérico, no un modelo generativo.

## Casos de uso

- Simulación de tela en tiempo real: el modelo precondiciona el solver de shells de triángulos en escenas de ropa o banderas; con `v2-96-fp16` el residuo relativo en el benchmark Hanging Sheet baja a `3.693e-08`, tres órdenes de magnitud mejor que Jacobi-PCG (`2.099e-04`).
- Simulación de tejidos blandos en 3D: sobre mallas tetraédricas (benchmark 3D Tet Twist), `v2-128-fp16` alcanza `4.429e-08` de residuo, adecuado para entrenamiento quirúrgico o animación de personajes.
- Materiales con rigidez extrema: en escenarios de rigidez 1000x, `v2-96-fp16` logra `0.059000` frente a `0.171107` de `v1-96`, lo que permite simular goma, metal o materiales compuestos sin explosión del número de iteraciones.
- Simulación en navegador: al ejecutarse en WebGPU WGSL con paridad bit-idéntica, se puede desplegar un solver de deformables en demos web o editores 3D sin backend nativo.
- Integración en pipelines de animación con pasos grandes: el benchmark Large dt 30Hz con `v2-128-q8` da `5.638e-06`, útil para previsualización a 30 fps con estabilidad numérica.
- Despliegue en hardware modesto: con 29.509 parámetros y 64.680 bytes en FP16, `v2-32-fp16` cabe en cualquier GPU consumer y resuelve un paso de 1024 vértices en CUDA en `2.30 ms`, apto para integración en motores de juego.
- Validación de solvers en CI: los comandos `eos-nedo verify` con tolerancia `2e-3` y verificación golden permiten tests de regresión numérica en pipelines automatizados.

## Benchmarks y rendimiento

Residuos relativos a 30 iteraciones en CUDA (menor es mejor). Datos de la model card:

| Modelo | Hanging Sheet | Stiffness 10x | Stiffness 100x | Stiffness 1000x | Anisotropic 20x | Large dt 30Hz | 3D Tet Twist | TetBar192 |
|---|---|---|---|---|---|---|---|---|
| GD | 0.084730 | — | — | — | — | — | — | — |
| Jacobi-PCG | 2.099e-04 | — | — | — | — | — | — | — |
| v1-32 | 1.525e-06 | 0.035842 | 0.184461 | 0.105712 | 0.015711 | 0.001346 | 1.513e-07 | 2.176e-07 |
| v1-96 | 4.977e-06 | 0.010180 | 0.143918 | 0.171107 | 0.008285 | 0.001041 | 1.678e-07 | 2.641e-07 |
| v2-32-fp16 | 1.882e-07 | 0.001226 | 0.042670 | 0.074989 | 0.001803 | 4.968e-05 | 5.981e-07 | 9.636e-08 |
| v2-32-q8 | 3.511e-07 | 0.001157 | 0.050483 | 0.077276 | 0.002163 | 5.024e-05 | 8.038e-07 | 1.977e-07 |
| v2-96-fp16 | 3.693e-08 | 2.465e-04 | 0.031246 | 0.059000 | 0.001322 | 1.922e-05 | 1.162e-07 | 8.887e-08 |
| v2-96-q8 | 3.217e-08 | 8.241e-04 | 0.035479 | 0.059263 | 0.001290 | 1.950e-05 | 1.222e-07 | 7.814e-08 |
| v2-128-fp16 | 6.581e-08 | 4.061e-04 | 0.045293 | 0.076953 | 0.002534 | 1.779e-05 | 4.429e-08 | 6.880e-08 |
| v2-128-q8 | 7.679e-08 | 4.071e-04 | 0.045647 | 0.093293 | 0.002288 | 5.638e-06 | 8.838e-08 | 7.368e-08 |

Tiempos de paso en CUDA para malla de 1024 vértices: `v2-32-fp16` 2.30 ms, `v2-32-q8` 2.47 ms, `v2-96-fp16` 4.60 ms, `v2-96-q8` 4.73 ms, `v2-128-fp16` 7.43 ms, `v2-128-q8` 6.75 ms.

## Requisitos de hardware

- VRAM estimada: despreciable. El artefacto mayor (`v2-128-fp16`) ocupa 905.257 bytes (~0,86 MB); el menor, 64.680 bytes (~63 KB). La memoria dominante la determina el tamaño de la malla, no los pesos.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU. Los benchmarks se publican en CUDA; no se especifican modelos concretos de GPU.
- Cabe en cualquier GPU consumer: con menos de 1 MB de pesos, incluso iGPUs y navegadores con WebGPU pueden ejecutarlo.
- Opciones de despliegue: CLI `eos-nedo` con subcomandos `verify`, `eval` y `simulate`; backends CPU, CUDA y WebGPU WGSL del runtime Eos.
- Latencia: pasos de 2.30 a 7.43 ms en CUDA para 1024 vértices según tamaño y cuantización. Throughput no publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Residuo Hanging Sheet | Paso 1024v CUDA |
|---|---|---|---|---|---|
| eos-nedo v2-32-fp16 | 29.509 | `.mll` f16 | Apache 2.0 | 1.882e-07 | 2.30 ms |
| eos-nedo v2-96-fp16 | 254.405 | `.mll` f16 | Apache 2.0 | 3.693e-08 | 4.60 ms |
| eos-nedo v2-128-fp16 | 449.797 | `.mll` f16 | Apache 2.0 | 6.581e-08 | 7.43 ms |
| eos-nedo v1-96 (versión previa) | No disponible | `.mll` | Apache 2.0 | 4.977e-06 | No disponible |
| Jacobi-PCG (línea base clásica) | 0 (sin aprendizaje) | — | — | 2.099e-04 | No disponible |

No se dispone de información sobre otros solvers neuronales comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje ni un modelo generativo; no admite prompts, tool calling ni conversación. Cualquier uso fuera de simulación de deformables es inadecuado.
- Formato propietario `.mll` y dependencia del runtime Eos: no se puede cargar con llama.cpp, vLLM, Ollama ni TGI. La portabilidad se limita a los backends que Eos soporte.
- Cobertura de materiales limitada a St. Venant-Kirchhoff y Neo-Hookean; no se documentan otros modelos constitutivos (plasticidad, viscoelasticidad, fractura).
- Los benchmarks publicados son del propio autor; no hay evaluación independiente disponible.
- Con 0 descargas y 0 likes en Hugging Face, no hay evidencia de uso en producción ni comunidad que reporte incidencias.
- La cuantización Q8 degrada ligeramente la precisión en algunos escenarios (p. ej. Stiffness 10x: `8.241e-04` en `v2-96-q8` frente a `2.465e-04` en `v2-96-fp16`); conviene validar con `eos-nedo verify` antes de desplegar en Q8.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan patentes ni garantías asociadas al formato `.mll`.
- No se especifican sesgos (no aplica en el sentido de sesgos sociales), pero sí existe riesgo de fallo numérico en configuraciones fuera de la distribución de entrenamiento (rigideces, masas o topologías no cubiertas por el currículo).

## Enlaces

- Hugging Face: https://huggingface.co/M31-Labs/eos-nedo
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
