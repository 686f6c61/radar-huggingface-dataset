# duj626/neurogolf-dsl-flips

## Resumen

`duj626/neurogolf-dsl-flips` no es un modelo de lenguaje en el sentido habitual: es un repositorio de siete programas ONNX compactos y deterministas que implementan cuatro operadores de transformacion de rejillas (volteo horizontal, volteo vertical, transposicion y rotacion de 180 grados), extraidos del banco de trabajo NeuroGolf de Jiayi Du para la competicion OpenKaggle. Cada grafo opera sobre tensores float32 de forma `[1, 10, 30, 30]` que codifican una rejilla rectangular mediante canales one-hot de color 0-9 en la esquina superior izquierda, con relleno de ceros fuera de la extension activa.

El valor del repositorio es de curaduria y trazabilidad: conserva los bytes exactos de los grafos originales, contratos de entrada explicitos, referencias fijadas a una revision concreta del codigo fuente (`38e070c`) y registros historicos de coste por variante. Los siete grafos suman 11.036 bytes y emplean operadores ONNX estandar con constantes de forma e indice, sin tensores aprendidos.

Es relevante para desarrolladores interesados en sintesis de programas, verificacion reproducible de artefactos ONNX y pipelines de transformacion de rejillas en entornos deterministas, no para tareas de generacion de texto ni razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafos ONNX deterministas (operadores estandar, sin tensores aprendidos) |
| Parametros totales | 0 (no hay pesos aprendidos; constantes de forma e indice) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija `[1, 10, 30, 30]` float32 |
| Tipos de cuantizacion | No aplica (grafos ONNX, no pesos cuantizables) |
| Idiomas soportados | Ingles (documentacion); los operadores son independientes del idioma |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (IR 10, opset 11 en dominio por defecto) |
| Tamano del repositorio | 0,0 GB (siete grafos, 11.036 bytes en total) |
| Entrada / salida | `input` y `output` float32, forma `[1, 10, 30, 30]` |

## Arquitectura y entrenamiento

No hay entrenamiento: los siete grafos son programas compilados de forma determinista mediante el compilador DSL del proyecto `neurogolf-2026-onnx-research` (revision `38e070c`). Las variantes "Phase 4" y "DSL v2" se diferencian en el contexto de construccion (`v4_plus3` frente a `v4_plus4`) y en el contrato de forma. Los programas dinamicos derivan la extension activa de la rejilla; la rotacion fija de 3x3 recorta una region 3x3, invierte ambos ejes y rellena el resultado. La transposicion intercambia los ejes de altura y anchura en un unico nodo.

Detalle por programa:

| Operacion | Variante | Rejilla activa | Nodos | Bytes | Coste local historico |
|---|---|---|---:|---:|---:|
| Volteo horizontal | Phase 4 | Hasta 30 x 30 | 10 | 1.657 | 832 |
| Volteo vertical | Phase 4 | Hasta 30 x 30 | 10 | 1.657 | 832 |
| Volteo horizontal | DSL v2 | Hasta 30 x 30 | 9 | 1.540 | 948 |
| Volteo vertical | DSL v2 | Hasta 30 x 30 | 9 | 1.540 | 948 |
| Rotacion 180 | Phase 4 | Hasta 30 x 30 | 20 | 3.384 | 37.664 |
| Rotacion 180 | DSL v2, forma fija | Exactamente 3 x 3 | 4 | 1.112 | 1.110 |
| Transposicion | Compartida | Hasta 30 x 30 | 1 | 146 | 0 |

El autor advierte que tamano de fichero, numero de nodos y coste del scorer miden cosas distintas, y que las variantes de rotacion tienen contratos de forma diferentes, por lo que sus cifras no establecen una aceleracion comparable.

## Capacidades

- Volteo horizontal de una rejilla rectangular codificada en one-hot (variantes Phase 4 y DSL v2).
- Volteo vertical de una rejilla rectangular codificada en one-hot (variantes Phase 4 y DSL v2).
- Rotacion de 180 grados con extension dinamica (Phase 4) y con forma fija 3x3 (DSL v2).
- Transposicion (intercambio de ejes altura y anchura) en un unico nodo ONNX.
- Ejecucion determinista en CPU mediante ONNX Runtime (`CPUExecutionProvider`).
- Inferencia sin dependencias de GPU ni de pesos aprendidos.
- CLI de ejemplo (`examples/run_grid_operator.py`) que soporta las cuatro operaciones y rechaza rejillas no 3x3 para la rotacion fija.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Preprocesamiento de rejillas en pipelines de vision por computador: los operadores de volteo y transposicion pueden aplicarse como aumento de datos determinista sobre representaciones one-hot antes de alimentar un modelo aguas abajo, con la ventaja de que el grafo ONNX es portable y reproducible byte a byte.
- Verificacion de artefactos ONNX en CI/CD: al conservar los bytes originales y un manifiesto de alias (`artifact-manifest.json`), el repositorio sirve como fixture de regresion para comprobar que un pipeline de compilacion o serializacion ONNX produce grafos identicos.
- Evaluacion de motores de inferencia: los siete grafos, con 1 a 20 nodos y contratos de forma conocidos, permiten medir latencia y compatibilidad de opset 11 en ONNX Runtime, TensorRT u otros backends sin la variabilidad de un modelo entrenado.
- Ensenanza de sintesis de programas: el par de variantes Phase 4 y DSL v2 para la misma operacion ilustra como distintos contextos de busqueda producen grafos con distinto numero de nodos y coste, util en cursos de program synthesis.
- Normalizacion de entradas en tareas tipo ARC: la transposicion y los volteos permiten canonizar rejillas antes de compararlas o de aplicar heuristicas de simetria, con coste de ejecucion minimo (146 bytes para la transposicion).
- Prototipado de operadores de rejilla en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y NumPy, los grafos pueden integrarse en notebooks o scripts de analisis sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card esta vacio y el autor indica explicitamente que la curaduria no anade ninguna puntuacion de benchmark nueva ni ejecuto los programas durante la revision.

## Requisitos de hardware

- VRAM estimada: 0 GB; los grafos se ejecutan en CPU con ONNX Runtime (`CPUExecutionProvider`).
- GPU recomendadas: no aplica; no hay requisito de GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, dado que el mayor grafo ocupa 3.384 bytes y 20 nodos.
- Opciones de despliegue: ONNX Runtime (verificado en el ejemplo de la model card), y en principio cualquier runtime compatible con ONNX IR 10 y opset 11; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a grafos ONNX sin pesos.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tiempo de ejecucion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (operadores de rejilla ONNX deterministas para NeuroGolf/ARC). Como referencia conceptual, los operadores equivalentes en NumPy (`np.flip`, `np.transpose`, `np.rot90`) cumplen la misma funcion, pero no son artefactos ONNX ni comparten los contratos de forma descritos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no resuelve tareas generales de ARC; el autor declara explicitamente que el lanzamiento no hace ninguna afirmacion de resolucion general de ARC.
- Los ejemplos de inferencia incluidos no fueron ejecutados durante la curaduria; el autor no regenero ni valido los programas con ONNX validation ni realizo una evaluacion semantica nueva.
- La rotacion fija de DSL v2 exige exactamente una rejilla de entrada 3x3; el CLI rechaza otras formas.
- Los costes historicos de la tabla no son comparables entre variantes porque proceden de contextos distintos (`v4_plus3` frente a `v4_plus4`) y de contratos de forma distintos.
- Los informes historicos no vinculan metricas a digests de grafo, por lo que la trazabilidad metrica es parcial.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales, pero conviene verificar la atribucion a Jiayi Du y al proyecto OpenKaggle.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Solo se documenta en ingles; no hay version en castellano de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/duj626/neurogolf-dsl-flips
- Registros de validacion del proyecto: https://huggingface.co/datasets/duj626/neurogolf-program-validation-records
- Archivo de artefactos de Kaggle (version 1): https://www.kaggle.com/datasets/jahyee/openkaggle-neurogolf-2026-onnx-artifacts/versions/1
- Repositorio de investigacion (revision fijada `38e070c`): https://github.com/OpenKaggle/neurogolf-2026-onnx-research/tree/38e070cb3378e3413280a5cf453b6af860ef6f62
- Compilador DSL: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/compiler.py
- Primitivas DSL: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/primitives.py
- Runner Phase 4: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/run_phase4.py
- Runner v2: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/tools/dsl/run_v2_search.py
- Informe Phase 4: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/reports/dsl_phase4_results.csv
- Informe v2: https://github.com/OpenKaggle/neurogolf-2026-onnx-research/blob/38e070cb3378e3413280a5cf453b6af860ef6f62/reports/dsl_v2_search_results.csv
