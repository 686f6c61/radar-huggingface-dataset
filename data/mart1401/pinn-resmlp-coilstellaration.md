# mart1401/pinn-resmlp-coilstellaration

## Resumen

PINN-ResMLP + Analytic Levenberg-Marquardt Stellarator Coil Solver (v4) es un modelo hibrido de fisica y aprendizaje automatico publicado por el usuario mart1401 en Hugging Face, disenado para la pista `fixed_shape` del reto CoilStellaration de Proxima Fusion. El modelo resuelve un problema de diseno inverso en fusion por confinamiento magnetico: dado un contorno de plasma (boundary) en un stellarator con periodicidad de campo NFP=3 y cinco bobinas unicas por semiperiodo, predice la geometria de las bobinas (coeficientes de Fourier de orden hasta 6) y sus corrientes para satisfacer restricciones fisicas como el error de campo normal, la holgura entre bobinas y la curvatura.

Tecnicamente es un grafo ONNX que combina una red neuronal residual (ResMLP) de 4 capas con un optimizador analitico de Gauss-Newton / Levenberg-Marquardt embebido y diferenciable, todo compilado con operadores `Loop` e `If` de ONNX Opset 17. El modelo ocupa 11,06 MiB y se distribuye bajo licencia MIT. Su relevancia radica en que demuestra que es posible integrar un optimizador fisico iterativo dentro de un artefacto ONNX portable, obteniendo un rendimiento competitivo (hasta 100% de factibilidad estricta en el estrato `tight`) sin necesidad de ejecutar un bucle de optimizacion externo en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResMLP pre-norm (4 capas, ancho oculto 512, LayerNorm, GELU) + optimizador analitico Levenberg-Marquardt embebido en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entradas tensoriales de forma fija) |
| Tipos de cuantizacion | no disponible (pesos en float32 dentro del grafo ONNX) |
| Idiomas soportados | no disponible (modelo numerico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (Opset 17), 11,06 MiB |

## Arquitectura y entrenamiento

El modelo es un hibrido en dos etapas. La etapa 1 es una red ResMLP pre-norm de 4 capas con anchura oculta 512, LayerNorm y activacion GELU, que predice coeficientes de Fourier de orden 4 para las bobinas (tensor `[5, 9]`) y las corrientes (`[5]`). Esta red se entreno estrictamente con el split `train` del dataset `proxima-fusion/coilstellaration`, manteniendo el split `eval` completamente reservado sin fuga de evaluacion.

La etapa 2a es un refinamiento analitico Levenberg-Marquardt embebido en el grafo ONNX que itera hasta 32 pasos sobre la geometria de las bobinas (hasta orden de Fourier n<=6, tensor `[5, 13]`) y las corrientes, minimizando el error de campo normal Biot-Savart suavizado con bisagra (`theta=0.70`), restricciones de holgura bobina-bobina y bobina-plasma (seleccion active-set con `top_k=16` por bobina, 80 restricciones activas), y regularizacion de curvatura y uniformidad de longitud de arco con Hessiano exacto de curvatura en bloque diagonal y amortiguacion diagonal n^4. Incluye una comprobacion densa de verificacion (`40 x 36` en superficie, 96 puntos de cuadratura, 200 puntos de distancia por segmento, 256 puntos de curvatura) condicionada mediante `jax.lax.cond`. La etapa 2b es un fallback de circulos de holgura planares que se ejecuta hasta 22 pasos LM solo si la etapa 2a falla la verificacion densa, devolviendo el candidato con menor violacion normalizada de restricciones.

## Capacidades

- Resolucion de diseno inverso de bobinas para stellarators en la pista `fixed_shape` (NFP=3, 5 bobinas por semiperiodo).
- Prediccion de coeficientes de Fourier de orden hasta 6 para la geometria de bobinas y de corrientes por bobina.
- Optimizacion fisica diferenciable embebida (Levenberg-Marquardt) con evaluacion de campo normal Biot-Savart, holguras bobina-bobina y bobina-plasma, curvatura y uniformidad de arclength.
- Verificacion densa interna con criterio de parada temprana y fallback planar condicionado.
- Ejecucion portable via ONNX Runtime sin dependencias de Python para el bucle de optimizacion.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues (es un modelo numerico de dominio especifico).

## Casos de uso

- Diseno de bobinas para stellarators en competiciones o retos de fusion: el modelo recibe el contorno de plasma y las metricas de requisitos y devuelve directamente la geometria y corrientes de las bobinas, integrandose en pipelines de evaluacion automatica como los del reto CoilStellaration.
- Optimizacion en produccion con presupuesto de latencia acotado: al estar compilado en ONNX con el optimizador embebido, la inferencia completa (warm-start + refinamiento LM) se ejecuta en un unico grafo, con tiempos medios de 1,6 a 3,7 s segun el estrato, evitando orquestar bucles de optimizacion externos.
- Despliegue en entornos con restricciones de dependencias: al ser un artefacto ONNX de 11,06 MiB, puede ejecutarse con `onnxruntime` en CPU o GPU sin necesidad de JAX ni de la pila completa de CoilStellaration en tiempo de inferencia.
- Generacion de candidatos iniciales para optimizadores de mayor fidelidad: la salida del modelo (coeficientes de Fourier y corrientes) sirve como warm-start para codigos de equilibrio como DESC, reduciendo el numero de iteraciones necesarias en la validacion oficial.
- Validacion y benchmarking de solvers fisicos: el modelo permite comparar rapidamente estrategias de warm-start neuronal frente a inicializaciones puramente analiticas en el mismo contrato de entrada/salida.
- Investigacion en PINNs hibridos: sirve como referencia reproducible de como embeber un optimizador Gauss-Newton/Levenberg-Marquardt diferenciable dentro de un grafo ONNX con operadores `Loop` e `If`, aplicable a otros problemas de diseno inverso con restricciones fisicas.

## Benchmarks y rendimiento

Resultados locales verificados por el autor con `OnnxModel` / `onnxruntime` y DESC oficial sobre instancias del split `eval` de `fixed_shape`:

| Estrato | n | mean_score | strict_feas | mean_time (ms) |
|---|---|---|---|---|
| tight | 10 | 1,0000 | 100,0% | 1848,0 |
| medium | 10 | 0,9945 | 70,0% | 3723,0 |
| loose | 10 | 0,9836 | 80,0% | 2394,7 |

| Prueba adicional | n | mean_score | strict_feas | mean_time (ms) |
|---|---|---|---|---|
| DESC `_evaluate_achieved` spot check (2 por estrato) | 6 | 1,0000 | 6/6 (100%) | no disponible |
| DESC `80x80` LinearGrid + cuadratura 200 pts (`loose`) | 50 | 0,9921 | 96,0% (48/50) | 1602,5 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto ONNX ocupa 11,06 MiB, por lo que el modelo cabe holgadamente en cualquier GPU consumer, aunque el coste dominante es computacional (evaluaciones Biot-Savart y optimizacion LM iterativa) mas que de memoria.
- GPU recomendadas: no disponible; por el perfil de computo (evaluaciones densas de campo y distancias en bucle), se beneficia de GPU con buen rendimiento en operaciones float32, pero no se especifican modelos concretos.
- Cabe en GPU consumer: si, dado el tamano del grafo (11,06 MiB); no se detallan cuales.
- Opciones de despliegue: ONNX Runtime (`onnxruntime`), con soporte de CPU y GPU; el autor menciona ejecucion via `OnnxModel` / `onnxruntime`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: tiempos medios de inferencia entre 1602,5 ms y 3723,0 ms segun el estrato y la configuracion de evaluacion (ver tabla de benchmarks). No se proporciona throughput.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El modelo pertenece a una categoria muy especifica (solvers hibridos PINN + optimizador analitico para diseno de bobinas de stellarators) y no se han encontrado alternativas con datos publicados en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mart1401/pinn-resmlp-coilstellaration | no disponible | no disponible | mean_score 0,9836-1,0000 segun estrato | MIT | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo soporta la pista `fixed_shape` con NFP=3 y 5 bobinas por semiperiodo; no es aplicable a otras configuraciones de stellarator ni a otros problemas.
- Entradas de forma fija: `boundary_r_cos` y `boundary_z_sin` deben ser `[5, 9]` float32, `requirement_metrics` `[4]` float32, y los escalares `n_field_periods` y `n_coils_per_half_period` int64; no admite variabilidad de forma sin reexportar el grafo.
- Factibilidad estricta no garantizada en todos los estratos: 70,0% en `medium` y 80,0% en `loose` en la evaluacion local con `n=10`; aunque la comprobacion con DESC `80x80` en `loose` (n=50) alcanza 96,0%, existe un porcentaje de casos que no cumplen estrictamente todas las restricciones.
- Dependencia de la verificacion densa y del fallback: el rendimiento depende de los umbrales internos (`theta=0.70`, `top_k=16`, 80 restricciones activas, 32 pasos LM en etapa 2a, 22 en etapa 2b); cambios en la distribucion de instancias fuera del dataset de entrenamiento pueden degradar la factibilidad.
- Sin datos de sesgo ni de alucinacion en el sentido habitual (no es un modelo de lenguaje); el riesgo principal es de error numerico o de convergencia a minimos locales en el optimizador LM.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveat para produccion: los tiempos de inferencia (1,6-3,7 s) y la ausencia de garantia de factibilidad estricta en todos los casos requieren validacion con DESC u otro codigo de equilibrio antes de usar las geometrias en un contexto de diseno real.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion independiente por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/mart1401/pinn-resmlp-coilstellaration
- Repositorio CoilStellaration: https://github.com/proximafusion/coilstellaration
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Script de exportacion mencionado: `scripts/export_resmlp_lm_onnx.py` (referenciado en la model card; no se proporciona URL directa)
- Script de benchmark mencionado: `bench_lm_onnx.py` (referenciado en la model card; no se proporciona URL directa)
