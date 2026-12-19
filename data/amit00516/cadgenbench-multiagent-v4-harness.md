# amit00516/cadgenbench-multiagent-v4-harness

## Resumen

CADGenBench MultiAgent-v4 Harness es un repositorio de codigo publicado por Amit Mishra y Kinan Mahdi que contiene las herramientas de verificacion determinista basadas en OpenCASCADE y el pipeline de revision cruzada con dos criticos desarrollado para CADGenBench, un benchmark de 81 tareas que cubren generacion de piezas 2D-a-3D y edicion de geometria STEP. No es un modelo de pesos: el repositorio no contiene ficheros de pesos (tamano 0.0 GB), sino scripts en Python que ejecutan CadQuery 2.8.0 y OCCT 7.9.3 en local para validar geometria, mallado, diferencias entre ficheros STEP y renderizado de planos ortograficos.

El interes del proyecto radica en su enfoque de verificacion: toda la ejecucion geometrica, la validacion de malla, el diffing de STEP y el renderizado de planos se realizan localmente, de modo que el harness actua como capa de control de calidad sobre las salidas de modelos generadores de CAD. Segun la model card, el pipeline obtiene una puntuacion agregada de 0,7933 sobre las 81 tareas, con un 100 % de geometria valida (81/81 ficheros STEP), lo que situa al sistema por encima de las lineas base oficiales de Hugging Face en generacion 2D-a-3D (0,8314) y en edicion STEP (0,7348).

La relevancia actual del repositorio esta en su uso como arnes de evaluacion reproducible para tareas de CAD generativo con agentes: combina validacion AST previa a la ejecucion, comprobaciones de malla fina y manifold, diffing de caracteristicas STEP y revision ciega A/B entre familias de modelos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; harness de agentes y herramientas deterministas sobre CadQuery 2.8.0 / OCCT 7.9.3 |
| Parametros totales | No disponible (repositorio sin pesos, 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio contiene codigo Python y resultados JSON, no pesos) |

## Arquitectura y entrenamiento

El repositorio implementa un pipeline multiagente con verificacion determinista en cuatro etapas. La primera es una validacion AST previa a la ejecucion que rechaza llamadas invalidas a la API de CadQuery y selectores de topologia mal formados antes de invocar OCCT. La segunda realiza comprobaciones de malla fina y manifold: verifica que el solido sea unico y estanco con una deflexion de 0,015625 mm y comprobaciones de vertices soldados de 1e-5 mm para detectar carcasas abiertas, aristas no manifold y fragmentos desconectados. La tercera calcula un diffing de caracteristicas STEP (firmas de caras, caja envolvente y deltas de volumen frente al STEP de entrada) durante las tareas de edicion, con el fin de evitar modificaciones no intencionadas. La cuarta genera proyecciones ortograficas de cuatro vistas con eliminacion de lineas ocultas (HLR) y ejecuta una seleccion ciega A/B sin etiquetas entre familias de modelos independientes (GPT-6-Astra y Claude Opus/Fable) antes de aceptar un candidato.

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, tokens procesados ni fases de RLHF o DPO. La model card indica explicitamente que no se usaron tareas de CADGenBench en entrenamiento y que no hubo acceso a ground truth. El repositorio incluye scripts de bucle agentico multi-turno con reparacion de traceback (`run_agentic_loop_v2.py` a `run_agentic_loop_v4.py`), un ensamblador de top-10 (`run_top10_ensemble.py`) y modulos compartidos de metrologia geometrica, renderizado, puntuacion de recompensa y sandbox en `code/src/cad_train/`.

## Capacidades

- Generacion y edicion de geometria CAD en formato STEP mediante agentes que invocan CadQuery sobre OpenCASCADE.
- Validacion AST previa a la ejecucion para filtrar llamadas invalidas a la API de CadQuery y selectores de topologia erroneos.
- Comprobaciones de estanqueidad y manifold con deflexion de 0,015625 mm y soldadura de vertices de 1e-5 mm.
- Diffing de caracteristicas STEP: firmas de caras, caja envolvente y deltas de volumen frente al fichero de entrada.
- Renderizado de planos ortograficos de cuatro vistas con eliminacion de lineas ocultas (HLR).
- Revision cruzada ciega A/B entre familias de modelos independientes antes de aceptar un candidato.
- Reparacion de errores en bucle agentico multi-turno mediante traceback.
- Ejecucion local de toda la cadena geometrica, sin dependencia de servicios externos para la verificacion.
- No soporta generacion de texto, vision, audio ni tool calling generico fuera del dominio CAD.

## Casos de uso

- Evaluacion reproducible de agentes CAD: el harness permite puntuar salidas de modelos generadores sobre las 81 tareas de CADGenBench con validacion geometrica determinista, lo que facilita comparar checkpoints o prompts sin depender de juicios subjetivos.
- Control de calidad en pipelines de generacion de piezas: antes de aceptar un STEP generado por un agente, el pipeline ejecuta validacion AST, comprobaciones de manifold y diffing de caracteristicas para descartar solidos invalidos o modificaciones no intencionadas.
- Edicion segura de geometria STEP existente: en tareas de edicion, el diffing de firmas de caras, caja envolvente y volumen detecta cambios colaterales respecto al STEP de entrada, algo critico cuando se modifican piezas de produccion.
- Revision ciega entre modelos: la seleccion A/B sin etiquetas entre GPT-6-Astra y Claude Opus/Fable permite elegir el mejor candidato sin sesgo de marca, util en entornos donde conviven varios proveedores.
- Generacion de planos de inspeccion: el renderizado HLR de cuatro vistas produce proyecciones ortograficas que pueden usarse como documentacion tecnica o como entrada para revision humana.
- Integracion en CI/CD de diseno mecanico: los scripts CLI (`cad_tool.py`) y los modulos de sandbox permiten incorporar la validacion geometrica como paso de integracion continua en repositorios de piezas CAD.
- Investigacion en agentes con herramientas: el bucle agentico con reparacion de traceback sirve como referencia para disenar agentes que corrigen sus propios errores de ejecucion en dominios con verificador determinista.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 81 tareas de CADGenBench, evaluados en servidor por Hugging Face:

| Metrica | Puntuacion | Notas |
|---|---|---|
| Puntuacion agregada | 0,7933 | Equivalente a top-5 validado (#113 de 1.225 envios) |
| Geometria valida | 100,0 % (81/81) | Cero solidos STEP invalidos o ausentes |
| Generacion 2D-a-3D (n=49) | 0,8314 | Por encima de todas las lineas base oficiales de HF (GPT-6 Astra high: 0,7697) |
| Edicion STEP (n=32) | 0,7348 | Por encima de todas las lineas base oficiales de HF (GPT-6 Astra high: 0,7313) |

Comparacion con lineas base externas citadas en la model card:

| Sistema | Puntuacion |
|---|---|
| CADGenBench MultiAgent-v4 Harness | 0,7933 |
| GPT-6 Astra high | 0,7546 |
| Claude Opus 5 r6 (validado #5) | 0,6391 |
| Claude Fable 5 | 0,4514 |
| Claude Opus 4.7 | 0,3691 |
| Claude Opus 4.8 | 0,3451 |

El informe completo se encuentra en `results/HF_Official_Report_Top10_v4.json`.

## Requisitos de hardware

- VRAM: no aplica; el repositorio no contiene pesos y la ejecucion geometrica corre en CPU mediante CadQuery 2.8.0 / OCCT 7.9.3.
- GPU: no se requiere GPU para el harness. Los modelos generadores que se conecten al pipeline (por ejemplo, el adaptador LoRA relacionado) si necesitaran GPU segun su propio tamano.
- GPU de consumo: el harness es ejecutable en cualquier maquina con Python y las dependencias fijadas en `code/requirements-lock.txt`.
- Despliegue: instalacion via `pip install -r code/requirements-lock.txt` y ejecucion con `PYTHONPATH=code/src python3 code/scripts/cad_tool.py --help`. No se mencionan vLLM, llama.cpp, Ollama ni TGI porque no hay pesos que servir.
- Latencia y throughput: no disponibles. Las comprobaciones de malla a 0,015625 mm de deflexion y la soldadura de vertices a 1e-5 mm son costosas en CPU y su tiempo depende de la complejidad de cada pieza.

## Comparativa con modelos similares

| Sistema | Tipo | Contexto | Rendimiento CADGenBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CADGenBench MultiAgent-v4 Harness | Harness de agentes y verificacion | No disponible | 0,7933 agregado; 100 % geometria valida | Apache 2.0 | Repositorio HF publico (0 descargas, 2 likes) |
| GPT-6 Astra high | Modelo propietario | No disponible | 0,7546 agregado | Propietaria | API externa |
| Claude Opus 5 r6 | Modelo propietario | No disponible | 0,6391 agregado | Propietaria | API externa |
| qwen4-35b-a3b-cad-v19-lora | Adaptador LoRA CAD offline | No disponible | No disponible | No disponible | Repositorio HF relacionado |

La comparativa no es estrictamente homogenea: el harness no es un modelo generador, sino la capa de verificacion y orquestacion que puntua a los modelos. La comparacion con GPT-6 Astra high y Claude Opus 5 r6 refleja el resultado del sistema completo (modelo mas harness) frente a lineas base evaluadas en el mismo benchmark.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; no puede usarse por si solo para generar geometria CAD. Requiere conectar un modelo generador externo, como el adaptador LoRA relacionado.
- Los resultados de 0,7933 y 100 % de geometria valida provienen de la model card del autor y no han sido verificados de forma independiente en esta ficha.
- El benchmark CADGenBench tiene 81 tareas, un tamano reducido que limita la significacion estadistica de las diferencias frente a lineas base.
- La revision cruzada depende de familias de modelos propietarias (GPT-6-Astra y Claude Opus/Fable), lo que introduce dependencia de APIs externas y posibles costes.
- La ejecucion de comprobaciones de malla fina y manifold puede ser lenta en piezas complejas; no se publican tiempos de ejecucion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio CAD.
- La licencia Apache 2.0 permite uso comercial del codigo, pero las dependencias (CadQuery, OCCT) y los modelos conectados tienen sus propias licencias que deben revisarse.
- El repositorio registra 0 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- La fecha de creacion indicada (2026-12-11) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos de Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amit00516/cadgenbench-multiagent-v4-harness
- Adaptador LoRA relacionado: https://huggingface.co/amit00516/qwen4-35b-a3b-cad-v19-lora
- Informe de evaluacion: `results/HF_Official_Report_Top10_v4.json` (dentro del repositorio)
- Script CLI de geometria: `code/scripts/cad_tool.py` (dentro del repositorio)
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
