# Haverbex/Metatron-v1-P150

## Resumen

Metatron-v1-P150 es un artefacto de politica de control para robots humanoides generado por Haverbex a partir del modelo base `nvidia/Metatron-v1`. No es un modelo de lenguaje: se trata de una politica de aprendizaje por refuerzo exportada originalmente como grafo ONNX (`demo/model.onnx`) y convertida a un grafo ejecutable nativo de TTNN para el acelerador Tenstorrent Blackhole P150 con rejilla logica 12x10.

El modelo recibe 39 tensores de observacion, estado y objetivo, y devuelve las salidas `action`, `stiffness`, `damping` y `raw_action` para la interfaz de 29 grados de libertad del robot Unitree G1. Conserva los 100.735.712 parametros aprendidos del ONNX original en precision FP32, sin modificar pesos ni contratos de tensores, y reescribe el grafo (2.914 nodos ONNX a 2.594 nodos de runtime TTNN) para ejecucion de forma fija en dispositivo.

Su relevancia radica en que demuestra que una politica de control completa para humanoides puede bajar a un backend de aceleracion no-GPU (Tenstorrent) sin fallback en host. La verificacion se ha realizado exclusivamente en el simulador oficial `tenstorrent/ttsim`: no existen mediciones sobre silicio fisico P150.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de politica de aprendizaje por refuerzo (transformer con capas 0-5 y cabeza de tronco segun los checkpoints intermedios); inferencia base en ONNX convertida a TTNN |
| Parametros totales | 100.735.712 (inicializadores FP32 del ONNX original) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de 39 tensores de observacion/estado/objetivo) |
| Tipos de cuantizacion | FP32 sin cuantizar (constantes TTNN en FP32) |
| Idiomas soportados | en (etiqueta declarada; el artefacto no es un modelo de lenguaje) |
| Licencia | nvidia-open-model-license (licencia "other" en Hugging Face) |
| Formato de pesos | Grafo TTNN (`policy.ttnn.json`) + constantes (`policy.ttnn.npz`); origen ONNX; float32 |

## Arquitectura y entrenamiento

El artefacto deriva del export ONNX unificado de politica de escena y recuperacion para humanoides de `nvidia/Metatron-v1` (revision fijada `b19cb13f1953`). La conversion a TTNN conserva intactos los pesos aprendidos y los contratos de entrada/salida: 39 tensores de observacion, estado y objetivo como entrada, y `action`, `stiffness`, `damping` y `raw_action` como salida para los 29 grados de libertad del Unitree G1. El grafo tiene 2.914 nodos ONNX que se traducen a 2.594 nodos de runtime TTNN, sin fallback a host para las operaciones matematicas del modelo.

La compilacion introduce varias transformaciones para hacer viable la ejecucion en forma fija: fusiona 136 patrones `Add/Sub(Mul(...))` en `ttnn.addcmul`; sustituye 2 cadenas data-dependientes `NonZero`/`Shape`/`GatherND`/`ScatterND` de seleccion de candidatos por operaciones `MaskedSqrt` de forma estatica; baja 13 `ScatterND` estaticos a mascaras dispersas precalculadas con reducciones TTNN; e implementa directamente en el runtime TTNN `Gather/Scatter` estatico, `LayerNormalization`, `ReduceL2`, `GatherElements`, `Split`, `Pad` y `Tile`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o pasos, ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de acciones de control para robot humanoide Unitree G1 (29 DoF).
- Salidas de ganancia de control (`stiffness`, `damping`) y accion sin procesar (`raw_action`).
- Politica de escena y recuperacion: seleccion de candidatos enmascarada y operaciones de normalizacion de rotaciones en el grafo.
- Ejecucion de forma fija en dispositivo Blackhole P150 mediante runtime TTNN.
- Gestion de entradas basadas en mascaras validas y rotaciones normalizadas.
- Inferencia en precision FP32 con tolerancia numerica de clase TF32.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Control de humanoides en simulacion: ejecutar la politica completa sobre el simulador oficial `ttsim` para validar el grafo antes de portarlo a silicio fisico, usando la paridad frente a ONNX Runtime como criterio de aceptacion.
- Puerta de regresion numerica: comparar las salidas del grafo TTNN con goldens de ONNX Runtime 1.32.0 sobre fixtures deterministas (39 entradas, formas y dtypes correctos) con umbrales rel-L2 <= 5% y max_abs <= 0.10.
- Investigacion en backend no-GPU para RL: evaluar el coste y la precision de bajar una politica de control a Tenstorrent sin introducir fallback en host para la matematica del modelo.
- Desarrollo de toolchain de compilacion: reutilizar `code/onnx_to_ttnn.py` como referencia para fusionar patrones `addcmul`, convertir selecciones de forma dinamica a `MaskedSqrt` estatica y bajar `ScatterND` a mascaras dispersas.
- Prototipado de control de ganancias constantes: aprovechar que `stiffness` y `damping` son constantes estaticas verificadas con error 0 para validar el contrato de salida antes de depurar la parte dinamica.
- Plataformas de robotica con aceleradores dedicados: integrar el grafo TTNN en un stack de inferencia de bajo nivel sobre Blackhole cuando se precise ejecucion de forma fija y sin dependencias pesadas de ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea (exito de tarea, FPS en silicio, latencia real) en la informacion disponible. La unica evaluacion publicada es de paridad numerica frente a ONNX Runtime 1.32.0 en CPU sobre un fixture sintetico determinista (semilla 20261227):

| Salida | Umbral de aceptacion | Error maximo absoluto | Rel-L2 | Resultado |
|---|---|---:|---:|---|
| `action` | rel_l2 <= 5%, max_abs <= 0.10 | 8.003e-03 | 1.542e-02 | PASS |
| `stiffness` | max_abs <= 1e-6 (constante estatica) | 0.000e+00 | 0.000e+00 | PASS |
| `damping` | max_abs <= 1e-6 (constante estatica) | 0.000e+00 | 0.000e+00 | PASS |
| `raw_action` | rel_l2 <= 5%, max_abs <= 0.10 | 5.028e-02 | 3.551e-02 | PASS |

Paridad en checkpoints intermedios: 17/17 aprobados, con rel-L2 maximo 3.551e-02 y error absoluto maximo 1.316e-01. Tiempo de pared de la ejecucion completa del grafo en `ttsim`: 44,41 s (tiempo de simulador; no es latencia ni FPS de silicio). La puerta global es `true` y ejecuciones repetidas del mismo fixture producen metricas identicas.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole P150 con rejilla logica 12x10 y `ttnn 0.85.0`.
- VRAM estimada: no disponible. El tamano del repositorio es de 0,4 GB y las constantes se almacenan en FP32 (100.735.712 parametros), por lo que el espacio de pesos ronda las decenas de GB en memoria del dispositivo; no hay medicion publicada de ocupacion.
- GPU recomendadas: no aplica al artefacto principal; la ejecucion de referencia (golden) se realiza en CPU con ONNX Runtime 1.32.0.
- Cabe en GPU consumer: no disponible (el artefacto esta compilado para TTNN/Blackhole, no para CUDA).
- Opciones de despliegue: runtime TTNN incluido (`code/ttnn_graph_runtime.py`) y el wrapper de contenedor de solo lectura `scripts/ttsim_run.sh` para el simulador oficial. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los 44,41 s medidos corresponden al simulador `ttsim`, no a silicio fisico, y el autor indica explicitamente que no deben citarse como FPS o latencia de P150.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Metatron-v1-P150 | Politica de control humanoide (grafo TTNN) | 100.735.712 | no disponible | Paridad numerica en ttsim; sin benchmark de tarea | nvidia-open-model-license | Hugging Face, verificacion solo en simulador |
| nvidia/Metatron-v1 | Politica de control humanoide (ONNX) | no disponible | no disponible | Golden de referencia en ONNX Runtime CPU | nvidia-open-model-license | Hugging Face (origen) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Verificacion exclusivamente en simulador: `real_silicon_verified=false`. No hay mediciones en silicio fisico P150; los 44,41 s de pared son tiempo de `ttsim` y no pueden presentarse como FPS o latencia real.
- El fixture de verificacion es una observacion sintetica determinista de esquema valido; no constituye un benchmark de exito de tarea, de seguridad ni de control sobre robot real.
- La conversion no es bit-identica a la evaluacion en CPU FP64/FP32: `ttnn.matmul` en Blackhole redondea internamente las entradas de matriz FP32, por lo que la tolerancia es de clase TF32 (rel-L2 <= 5%, max_abs <= 0.10).
- Alcance limitado: no se incluyen bundles de aplicacion de navegador, assets del robot, datasets de clips de movimiento ni logica de control. El paquete es solo el grafo y el runtime.
- Licencia NVIDIA Open Model License: revisar el PDF `LICENSE.pdf` antes de cualquier uso comercial o redistribucion; incluye obligaciones de atribucion y aviso de modificacion (`NOTICE`).
- Idioma declarado: solo ingles.
- Sin informacion publicada sobre sesgos, tasas de alucinacion, limites de contexto o robustez fuera del fixture. Al tratarse de una politica de control, el riesgo principal no es la alucinacion textual sino el fallo de control o la divergencia numerica en entradas fuera de distribucion.
- El modelo base no ha sido evaluado con datos de entrenamiento publicados, por lo que no se puede auditar su composicion ni su proceso de ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haverbex/Metatron-v1-P150
- Modelo base upstream: https://huggingface.co/nvidia/Metatron-v1
- Licencia NVIDIA Open Model License (PDF): https://huggingface.co/Haverbex/Metatron-v1-P150/blob/main/LICENSE.pdf
- Simulador oficial Tenstorrent: `tenstorrent/ttsim` (referencia al repositorio oficial del simulador; URL completa no disponible en la informacion proporcionada)
- Stack TTNN / tt-metal: no disponible en la informacion proporcionada como enlace directo
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
