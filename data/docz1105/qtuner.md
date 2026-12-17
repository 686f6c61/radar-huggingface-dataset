# docz1105/QTuner

## Resumen

QTuner es un repositorio de Hugging Face publicado por el usuario docz1105 que contiene el conjunto de datos, los scripts y los modelos entrenados asociados al articulo "QTuner: A Feature-Guided Adaptive Framework for Quantum-Compiler Optimization Pass Tuning". No es un modelo de lenguaje generativo al uso, sino un framework de optimizacion de compiladores cuanticos que combina caracteristicas extraidas de circuitos cuanticos (representaciones DAG, embeddings, caracteristicas de passes) con modelos entrenados para seleccionar y ajustar secuencias de passes de optimizacion en Qiskit y PyTKET.

El repositorio ocupa aproximadamente 1,1 GB e incluye benchmarks (QASMBench en tamanos small, medium y large, y VeriQBench en variantes combinational y variational), datasets preprocesados (DAG_Feature, Embedding, OBF_Pairs, Pass_Feature, QCircuitBench), resultados experimentales frente a lineas base (Attrs, BO, GA, LLM, RL) y modelos guardados (OBF, Ranker, RL_MDP y sus variantes de ablacion). La licencia declarada es CC-BY-4.0.

Su relevancia radica en que aborda un problema practico de la computacion cuantica actual: la seleccion de secuencias de passes de optimizacion en compiladores como Qiskit y TKET, que tradicionalmente se realiza con heuristicas fijas o busqueda exhaustiva costosa. QTuner propone un enfoque guiado por caracteristicas del circuito y de los passes, evaluado sobre backends simulados de 65, 127 y 156 qubits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene varios modelos: OBF, Ranker y RL_MDP, sin especificar arquitectura en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (etiqueta `language: code` en los metadatos) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (el repositorio incluye la carpeta `Saved_Models` con subdirectorios OBF, OBF_Ablation, Ranker, Ranker_Ablation y RL_MDP, sin detallar el formato de los ficheros) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los modelos entrenados. El repositorio se organiza en torno a tres componentes principales: un modelo OBF (Optimization Behavior Feature) entrenado sobre pares de caracteristicas de comportamiento de optimizacion (`Dataset/OBF_Pairs`), un modelo Ranker que probablemente ordena o selecciona passes, y un componente RL_MDP que sugiere un formulacion de proceso de decision de Markov para el ajuste de passes. Tambien se incluyen variantes de ablacion de OBF y Ranker, lo que indica que el articulo evalua la contribucion de cada componente.

Los datos de entrenamiento provienen de representaciones DAG de circuitos cuanticos (`Dataset/DAG_Feature`), embeddings de circuitos y passes (`Dataset/Embedding`), caracteristicas estaticas de passes de Qiskit y TKET (`Dataset/Pass_Feature`) y del dataset QCircuitBench. No se especifica en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El uso de un componente RL_MDP sugiere entrenamiento por refuerzo para la politica de seleccion de passes, pero no se detallan los hiperparametros ni el algoritmo concreto.

## Capacidades

- Seleccion y ajuste de secuencias de passes de optimizacion para circuitos cuanticos en Qiskit y PyTKET.
- Extraccion de caracteristicas a nivel de DAG de circuitos cuanticos (caracteristicas de nodos y vocabularios de puertas).
- Generacion de embeddings de circuitos y de comportamiento de passes para recuperacion o coincidencia por similitud.
- Modelado del comportamiento de optimizacion mediante pares OBF (Optimization Behavior Feature).
- Ranking de passes o configuraciones de optimizacion.
- Formulacion de la seleccion de passes como un MDP resuelto mediante refuerzo (componente RL_MDP).
- Evaluacion sobre benchmarks QASMBench (small, medium, large) y VeriQBench (combinational y variational, incluyendo QAOA, QCNN, HFVQE y EfficientSU2).
- Soporte para backends simulados de 65, 127 y 156 qubits.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos especiales de inferencia, al no tratarse de un modelo de lenguaje generativo.

## Casos de uso

- Optimizacion automatica de circuitos en Qiskit: QTuner puede seleccionar y ordenar passes de optimizacion para un circuito dado, sustituyendo heuristicas fijas por una politica aprendida que tiene en cuenta las caracteristicas del DAG y de los passes disponibles.
- Optimizacion de circuitos en PyTKET: el repositorio incluye scripts y resultados especificos para TKET (`Script/TKET`, `Result/TKET`), lo que permite aplicar el framework en pipelines basados en PyTKET.
- Evaluacion comparativa de metodos de tuning de passes: los directorios `Result` con lineas base Attrs, BO (optimizacion bayesiana), GA (algoritmos geneticos), LLM y RL permiten reproducir comparativas frente a QTuner en QASMBench y VeriQBench.
- Investigacion en compiladores cuanticos: el dataset QCircuitBench y las representaciones DAG/Embedding sirven como base para entrenar y evaluar nuevos modelos de seleccion de passes.
- Simulacion en backends de gran escala: los resultados para configuraciones de 65, 127 y 156 qubits permiten estudiar el escalado del tuning de passes en topologias cercanas a hardware real (fake backends).
- Verificacion de circuitos: la inclusion de VeriQBench (circuitos combinationales de Clifford aleatorios y estructurados, y variacionales como QAOA, QCNN, HFVQE y EfficientSU2) permite evaluar el framework en cargas de trabajo de verificacion y de optimizacion variacional.
- Reproducibilidad de experimentos: los ficheros `qiskit.yml` y `tket.yml` permiten reconstruir los entornos Conda para reproducir el pipeline completo de Qiskit y PyTKET.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card hace referencia a figuras del articulo (Fig. 6 a Fig. 13) y a directorios de resultados por metodo (Attrs, BO, GA, LLM, RL y QTuner en configuraciones de 65, 127 y 156 qubits), pero no incluye los valores concretos de rendimiento en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,1 GB, pero no se detalla el tamano de los modelos individuales ni su huella en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible. El repositorio proporciona scripts de inferencia en `Script/Model/Inference` para Qiskit y TKET, pero no se especifica si se usa vLLM, llama.cpp, Ollama, TGI u otro runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (frameworks de tuning de passes de compiladores cuanticos) con datos de parametros, contexto, rendimiento o licencia. El propio repositorio incluye lineas base (BO, GA, LLM, RL) en la carpeta `Result`, pero no se aportan sus especificaciones en la model card.

## Limitaciones y advertencias

- La model card no describe la arquitectura, el tamano ni los datos de entrenamiento de los modelos, lo que dificulta evaluar su generalizacion fuera de los benchmarks incluidos.
- Los resultados se limitan a QASMBench y VeriQBench y a backends simulados (fake backends de 65, 127 y 156 qubits); no se aportan datos sobre hardware cuantico real.
- El framework esta acoplado a Qiskit y PyTKET; no se indica soporte para otros compiladores cuanticos.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no se detallan restricciones adicionales sobre los modelos entrenados ni sobre los datasets de terceros incluidos (QASMBench, VeriQBench, QCircuitBench).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma, al no ser un modelo de lenguaje generativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La fecha de creacion (2026-12-04) y actualizacion (2026-12-05) son posteriores a la fecha habitual de referencia, lo que conviene verificar antes de citar el recurso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/docz1105/QTuner
- No se han encontrado en la informacion disponible enlaces adicionales al articulo, al paper, al repositorio de codigo ni a demos.
