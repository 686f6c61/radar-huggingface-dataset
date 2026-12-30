# burrowdweller/triton-lie-former

## Resumen

`triton-lie-former` (también denominado Lie-Former v6) es un backbone de modelado de lenguaje desarrollado por el usuario `burrowdweller`. Propone una arquitectura híbrida que sustituye las actualizaciones escalares independientes de los modelos de estado diagonal (Mamba, GLA) por rotaciones en cuatro dimensiones representadas con cuaterniones unitarios, combinadas con memoria asociativa de pesos rápidos (fast-weight) y un mecanismo de retroalimentación cerrada en el paso recurrente (`ClosedLoopMultiRegimeDelta`).

El modelo aborda un problema concreto: la incapacidad de los modelos recurrentes de estado diagonal para rastrear cambios de estado sensibles al orden (intercambio de variables, permutaciones, ramas condicionales `if/else`) y el techo de profundidad de las capas fast-weight de lazo abierto (DeltaNet, MultiRegimeDelta), que según el autor se sitúa en torno a profundidad 5-6 en ejecución real de programas.

La versión 0.6.0 se distribuye con un kernel CUDA/PTX de medio warp ajustado a mano (paridad FP32 `<= 9.54e-7`) y un fallback puro de PyTorch para CPU sin avisos, junto con benchmarks de ejecución de Python tokenizado, `pure_addk` y `false-if`, y evaluaciones de perplejidad sobre WikiText-103 (~28M parámetros). El tamaño exacto, la longitud de contexto y los datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: capas de estado recurrente con rotaciones SO(4) representadas como cuaterniones unitarios (`BilinearPicardSO4Layer`), memoria asociativa fast-weight con regla Delta (`DeltaNet` / `MultiRegimeDelta` / `ClosedLoopMultiRegimeDelta`), capas de atención local con caché KV jerárquica (`LogTreeKVCache`) |
| Parametros totales | no disponible (el autor menciona evaluaciones sobre un modelo de ~28M en WikiText-103) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (soporta extrapolación de longitud mediante caché KV diádica O(log L)) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (librería `pytorch`) |

## Arquitectura y entrenamiento

El núcleo son capas de estado recurrente donde cada estado es una rotación 4D codificada con dos cuaterniones unitarios `(q_L, q_R)` que garantizan preservación exacta de norma sin almacenar matrices 4×4 completas (menor tráfico de memoria). Se añade una ruta de retroalimentación multiplicativa ligera que permite a la consulta actual inspeccionar el estado de memoria antes de elegir la siguiente rotación, necesaria para lógica condicional (`if/else`). Durante el entrenamiento el bucle de retroalimentación se resuelve en paralelo con iteración de Picard; en inferencia opera como recurrencia constante de un token a la vez.

Sobre esa base, la versión 0.2.0 incorpora memoria asociativa de pesos rápidos `M_t = Σ_j |v_j⟩⟨k_j|` con borrado mediante regla Delta; la versión 0.3.0-0.4.0 añade proyecciones ortogonales bilaterales (`‖A_t‖_op ≤ 1` sin decaimiento) para seguimiento 1-a-1, kernels CUDA/PTX y una caché KV diádica jerárquica sin reentrenamiento; la 0.5.0 introduce el optimizador Kronecker-precondicionado `MP-2S` (tipo Muon) con enfriamiento `WSD 1-sqrt(q)`. La versión 0.6.0 cierra el lazo dentro del paso recurrente (`ClosedLoopMultiRegimeDelta`), permitiendo que cada cabeza lea `M_{t-1}` antes de calcular su valor de escritura y su puerta. No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF/DPO.

## Capacidades

- Modelado de lenguaje autoregresivo con memoria recurrente de tamaño constante.
- Rastreo de estado sensible al orden: permutaciones, intercambios de variables y transiciones de mundo.
- Ejecución de programas Python tokenizados, incluida lógica condicional (`if/else`) y ramas anidadas.
- Extrapolación de longitud más allá de la longitud de entrenamiento (etiqueta `length-extrapolation`).
- Recuperación verbatim de agujas de largo alcance mediante caché KV diádica O(log L) en capas de atención local.
- Memoria asociativa con borrado (regla Delta con proyecciones ortogonales) para actualizaciones 1-a-1 de clave-valor.
- Backbone, no modelo instruct: no hay evidencia de soporte de tool calling, agentes, visión, audio ni modo de razonamiento dedicado.
- Multilingüe: no disponible.

## Casos de uso

- Ejecución simbólica de programas: el modelo puede simular paso a paso un fragmento de Python con variables y ramas condicionales; los experimentos del autor reportan 99.6% de exact match a 1× y 48.0% a 8× de extrapolación, adecuado para verificación de semántica de código.
- Seguimiento de estado en agentes de larga duración: mantener qué recursos posee cada entidad (inventarios, reservas, asignaciones) usando memoria recurrente de tamaño fijo sin crecimiento de caché.
- Procesado de documentos con agujas de largo alcance: la caché KV diádica permite recuperar fragmentos verbatim sin el colapso de RoPE descrito por el autor, útil en búsqueda dentro de documentos extensos.
- Simulación de máquinas de estado y protocolos: las rotaciones SO(4) modelan transiciones no conmutativas, aplicable a protocolos de red o autómatas finitos.
- Investigación en arquitecturas recurrentes: reproducción de experimentos de extrapolación de longitud y comparativas frente a Mamba/GLA/DeltaNet con el código disponible.
- Prototipado en CPU: el fallback puro de PyTorch sin avisos permite validar el modelo en entornos sin GPU antes de desplegar los kernels CUDA/PTX.
- Evaluación de optimizadores: `MP-2S` y el enfriamiento `WSD 1-sqrt(q)` permiten estudiar el efecto de precondicionamiento Kronecker en modelos pequeños (~28M).

## Benchmarks y rendimiento

Resultados reportados por el autor en ejecución de Python tokenizado (exact match), comparando la versión anterior (lazo abierto) con `ClosedLoopMultiRegimeDelta` (v0.6.0):

| Tarea | Antes (v0.5.x) | v0.6.0 |
|---|---|---|
| Python execution 1× | 74.2% | 99.6% |
| Python execution 2× | 15.6% | 92.2% |
| Python execution 4× | 9.0% | 78.5% |
| Python execution 8× | 7.0% | 48.0% |
| `pure_addk D=20` | 14.8% | 97.7% |
| `false-if 96L` | 34.8% | 94.1% |

| Modelo (~28M) | WikiText-103 PPL |
|---|---|
| Variante A | 9.31 |
| Variante B | 9.07 |
| Variante C | 8.97 |
| Variante D | 8.73 |

Paridad numérica del kernel CUDA/PTX: `<= 9.54e-7` en FP32. No se proporcionan resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible; con ~28M parámetros en FP32 serían ~112 MB de pesos más estados recurrentes y caché, pero el dato no está confirmado por el autor.
- GPU: el autor menciona kernels CUDA/PTX ajustados a mano para GPU; no especifica modelos concretos (A100, H100, RTX 4090) ni requisitos de compute capability.
- Consumer GPU: no disponible.
- Despliegue: fallback puro de PyTorch en CPU; kernels CUDA/PTX en GPU; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (el autor describe el overhead de `MP-2S` como "despreciable", sin cifras).

## Comparativa con modelos similares

| Modelo | Familia | Memoria | Orden-sensibilidad | Longitud | Licencia |
|---|---|---|---|---|---|
| `triton-lie-former` | SSM + fast-weight híbrido | Tamaño constante + caché KV diádica | Sí (rotaciones SO(4) + borrado) | Extrapolación, no disponible cifra | MIT |
| Mamba | SSM diagonal | Tamaño constante | No (actualizaciones independientes) | Fija | Apache 2.0 |
| GLA | SSM con compuertas | Tamaño constante | Parcial | Fija | Apache 2.0 |
| DeltaNet | Fast-weight lineal | Tamaño constante | Parcial (regla Delta) | Fija | MIT |

La comparativa se base en las afirmaciones del autor; no hay benchmarks comunes publicados frente a estos modelos en la información disponible.

## Limitaciones y advertencias

- Repositorio sin descargas ni likes (0/0): no hay validación externa de los resultados reportados.
- Todos los benchmarks provienen del propio autor; no hay replicaciones independientes.
- Tamaño de modelo evaluado pequeño (~28M); la escalabilidad a modelos grandes no está demostrada.
- Idiomas soportados no disponibles; no hay evaluación multilingüe.
- Licencia MIT permite uso comercial, pero no hay declaración sobre patents ni sobre datos de entrenamiento.
- Paridad FP32 del kernel CUDA/PTX es `<= 9.54e-7`, no exacta; riesgo de deriva numérica en secuencias muy largas.
- Sin información de sesgos, alucinación ni seguridad; modelo backbone, no instruct.
- Dependencia de kernels CUDA/PTX ajustados a mano: portabilidad limitada fuera de las GPU objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/triton-lie-former
- No se encontraron otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
