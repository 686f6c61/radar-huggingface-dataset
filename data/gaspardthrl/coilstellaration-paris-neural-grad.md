# gaspardthrl/coilstellaration-paris-neural-grad

## Resumen

PARIS-Neural-Grad (`coilstellaration-paris-neural-grad`) es un modelo de aprendizaje automatico para fisica de plasmas que resuelve el diseno inverso de bobinas (coils) de stellarators dentro del benchmark CoilStellaration, en sus variantes `fixed_shape` y `variable_shape`. Lo publica el usuario gaspardthrl como parte de la familia PARIS (*Propose And Refine for Inverse Stellarator design*), y se distribuye como un unico fichero ONNX Opset-20 de 36,71 MiB disenado para inferencia en CPU.

El modelo sustituye al solver exterior clasico por un combinador de pasos aprendido: dos pasos FP16 de un inicializador Fourier Transformer (`G_reflow`, 15,86 M de parametros) seguidos de un combinador neural en bucle cerrado de 1,11 M de parametros (hasta 64 pasos) con memoria primal-dual persistente de restricciones. Incorpora ademas fisica dentro del grafo (campo normal de Biot-Savart en una malla de medio periodo `(40, 48)`, comprobaciones de holgura y curvatura con `P = 256`) y una guarda de enlazado de Gauss en tres ranuras.

Es relevante porque demuestra que se puede obtener un 81,7% de cumplimiento estricto (`1e-3`) en el conjunto `dev_val` de DESC con inferencia exclusivamente ONNX en CPU a 341 ms por muestra, sin solver exterior clasico y con un artefacto de menos de 50 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ONNX Opset-20: Fourier Transformer toroidal-chain (`G_reflow`, 15,86 M) + combinador neural en bucle cerrado (1,11 M) con actualizaciones Broyden de rango 1 |
| Parametros totales | No disponible de forma agregada; componentes declarados: 15,86 M (`G_reflow`) + 1,11 M (combinador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre representaciones de frontera de plasma y bobinas) |
| Tipos de cuantizacion | FP16 para los 2 pasos de `G_reflow`; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles (modelo de fisica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (Opset-20, fichero unico de 36,71 MiB) |

## Arquitectura y entrenamiento

El backbone comun de la familia PARIS es un Fourier Transformer de cadena toroidal inicializado a partir de una superficie de devanado conforme analitica (`X_wind`), con modos de frontera superiores a `(5, 9)` truncados. Sobre el se anade un inicializador rectificado (`G_reflow`) y, dentro del propio grafo, un campo normal de Biot-Savart evaluado en una malla de medio periodo `(40, 48)`, comprobaciones de holgura y curvatura con `P = 256` (incluyendo comprobacion de holgura de plasma con stride 2 en `slot0`, factor 4) y parada temprana consciente del objetivo. Una guarda de enlazado de Gauss de tres ranuras se ejecuta en grafo y tambien tras el refinamiento.

PARIS-Neural-Grad prescinde del solver exterior clasico: aplica 2 pasos FP16 de `G_reflow` y luego un combinador neural de 1,11 M de parametros (`R8`, hasta 64 pasos) con memoria primal-dual persistente de restricciones. Para la direccion de descenso combina gradientes analiticos de geometria con direcciones de descenso magnetico Krylov-3/minimax obtenidas de jacobianos de Biot-Savart vectorizados (3,9x contratados, refrescados cada 4 pasos con actualizaciones Rank-1 de Broyden) y actualizaciones de corriente por proyeccion variable / Newton. El entrenamiento utilizo 6.578 fronteras del split `train`, sin solapamiento con fronteras de evaluacion oficial ni con familias `tight`; se comparten 29 familias de evaluacion `loose`/`medium`. `dev_val` tambien se empleo para ajuste. No se documenta RLHF ni DPO (no es un modelo de lenguaje).

## Capacidades

- Resolucion del problema inverso de bobinas de stellarator en las pistas `fixed_shape` y `variable_shape` de CoilStellaration.
- Inferencia autocontenida en un unico fichero ONNX Opset-20, solo CPU, con ONNX Runtime.
- Evaluacion de fisica en grafo: campo normal de Biot-Savart en malla `(40, 48)` y comprobaciones de holgura/curvatura con `P = 256`.
- Parada temprana consciente del objetivo y guarda de enlazado de Gauss (en grafo y tras refinamiento).
- Descenso magnetico hibrido: gradientes analiticos de geometria, Krylov-3/minimax con jacobianos de Biot-Savart y actualizaciones de corriente por proyeccion variable / Newton.
- No dispone de generacion de texto, codigo, vision, tool calling ni capacidades de agente; las etiquetas y campos de idioma no aplican.

## Casos de uso

- Diseno inverso de bobinas en pipelines de investigacion: usar el ONNX como solver de un solo fichero para proponer configuraciones de bobina en las pistas `fixed_shape` y `variable_shape` sin desplegar el solver exterior clasico.
- Exploracion masiva en CPU: con 341 ms por muestra en ONNX Runtime sobre 8 vCPU, se pueden barrer cientos de fronteras de plasma en una sola maquina sin GPU, util para estudios de sensibilidad.
- Integracion en CI de codigo de fisica: al ser un artefacto ONNX de 36,71 MiB con licencia MIT, se puede versionar y ejecutar como paso de regresion en tests de pipelines de CoilStellaration.
- Filtrado previo a evaluacion DESC: emplear la salida del modelo para descartar candidatos que no cumplen holgura o curvatura antes de gastar presupuesto en el scorer DESC (la proyeccion de 341 ms excluye el scoring DESC).
- Prototipado de inicializadores: reutilizar `G_reflow` (15,86 M) como inicializador rectificado para otros solvers o para construir variantes propias de la familia PARIS.
- Investigacion sobre combinadores neuronales de pasos: el combinador de 1,11 M con memoria primal-dual y actualizaciones Broyden es un objeto de estudio reproducible para comparar contra solvers clasicos.
- Validacion de enlazado topologico: la guarda de Gauss en grafo permite comprobar en inferencia si las bobinas generadas mantienen el enlazado esperado (en `dev_val` solo 2 de 300 copias resultaron enlazadas, lo que convierte la guarda en un filtro critico).

## Benchmarks y rendimiento

Resultados declarados en `dev_val` con equilibrio almacenado de DESC, `n = 300`, en 8 vCPU con ONNX Runtime:

| Metrica | Valor |
|---|---|
| Cumplimiento estricto `1e-3` [IC 95%] | 81,7% [76,8; 85,9] |
| DESC medio [IC 95%] | 0,9559 [0,9401; 0,9695] |
| `L50` | 786 |
| Enlazadas (todas las copias) | 2/300 |
| Inferencia CPU solo ONNX (`ms` / 10,8k) | 341 ms (1,03 h) |
| Tamano del artefacto | 36,71 MiB |
| Pistas | `fixed_shape`, `variable_shape` |

No se han publicado resultados comparativos frente a otros modelos o solvers en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en CPU: el artefacto es un ONNX Opset-20 de 36,71 MiB que corre en ONNX Runtime sin GPU; los 341 ms por muestra y 1,03 h para 10,8k se midieron en 8 vCPU.
- VRAM estimada: 0 GB en el modo documentado (CPU). No se documenta requisito de GPU ni de VRAM.
- GPU recomendadas: no disponibles; no se han publicado mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no hay dato especifico, pero al ser un grafo ONNX de 36,71 MiB con pasos FP16 es viable en cualquier GPU consumer con soporte de ONNX Runtime; no se aportan cifras.
- Opciones de despliegue: ONNX Runtime (unico runtime documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 341 ms por muestra en 8 vCPU (proyeccion solo de inferencia ONNX, excluyendo el scoring DESC).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PARIS-Neural-Grad | 15,86 M + 1,11 M declarados | No aplica | 81,7% estricto `1e-3`, DESC medio 0,9559 (`dev_val`, n=300) | MIT | ONNX, 36,71 MiB |
| Otras variantes de la familia PARIS | No disponibles en la informacion | No aplica | No disponibles | No disponible | No disponible |
| Solvers clasicos de CoilStellaration | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la unica referencia cuantitativa es la propia ficha del modelo.

## Limitaciones y advertencias

- Los modos de frontera superiores a `(5, 9)` se truncan, lo que acota la representacion geometrica utilizable.
- El entrenamiento se hizo con 6.578 fronteras del split `train` y se comparten 29 familias de evaluacion `loose`/`medium`; existe riesgo de sobreajuste a las familias vistas y de menor generalizacion en familias `tight` no vistas.
- `dev_val` se uso tambien para ajuste, por lo que las cifras de 81,7% estricto y 0,9559 de DESC medio pueden estar optimistas como estimacion de generalizacion.
- Solo 2 de 300 configuraciones resultaron enlazadas topologicamente (todas las copias), lo que limita la aplicabilidad directa de las salidas sin la guarda de Gauss o sin post-procesado.
- La proyeccion de 341 ms cubre unicamente inferencia ONNX y excluye el scoring DESC; el coste real de evaluacion es mayor.
- El modelo es especifico de fisica de stellarators: no sirve para tareas de lenguaje, vision ni agentes.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero no se documenta ningun tipo de garantia ni soporte.
- No se documentan sesgos ni comportamientos de alucinacion en el sentido linguistico; el riesgo analogo es proponer configuraciones fisicamente invalidas, mitigado parcialmente por las comprobaciones en grafo.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de actualizacion 2026-12-25: no hay evidencia de validacion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gaspardthrl/coilstellaration-paris-neural-grad
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
