# krrish495/dual-axis-ood

## Resumen

Dual-axis OOD Detection for Molecular Graphs es un pipeline de deteccion de valores atipicos (out-of-distribution, OOD) para moleculas representadas como grafos moleculares, publicado por el usuario krrish495 en Hugging Face. En lugar de reducir el desplazamiento de distribucion a una unica puntuacion escalar, el sistema separa dos ejes independientes: la validez estructural (V), que detecta corrupciones sintacticas en la molecula, y la novedad de embedding (N), que mide la distancia respecto a la distribucion de entrenamiento.

El pipeline combina tres artefactos: un modelo GINE de toxicidad congelado que genera embeddings de 256 dimensiones a partir de moleculas y predice 12 tareas de Tox21, un encoder GINE especifico de validez con cabeza MLP, y un estimador de distancia de Mahalanobis regularizado con Ledoit-Wolf ajustado sobre el conjunto de entrenamiento in-distribution. Las dos puntuaciones se combinan mediante umbrales derivados del percentil 95 de validacion (t_V = 0.1068 y t_N = 23.7428) para enrutar cada molecula a una de cuatro categorias operativas: Normal, Corrupted, Novel o Both.

Es relevante ahora para equipos de descubrimiento de farmacos que despliegan modelos predictivos de toxicidad en produccion y necesitan distinguir entre moleculas quimicamente invalidas que deberian rechazarse y moleculas validas pero fuera de la distribucion conocida, que requieren revision humana o calibracion de incertidumbre. El repositorio incluye inferencia standalone y una demo local de Gradio, con dependencias de CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GINE (Graph Isomorphism Network with Edge features) de 4 capas con cabeza MLP; estimador de novedad basado en distancia de Mahalanobis con regularizacion Ledoit-Wolf |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos moleculares; 30 caracteristicas por atomo y 6 por enlace) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch de precision completa, ejecutables en CPU) |
| Idiomas soportados | no aplica (entrada: cadenas SMILES) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch, checkpoints de toxicidad y validez) y `.npz` (estimador de novedad) |

## Arquitectura y entrenamiento

El sistema consta de tres componentes. El eje de validez usa `GINEValidityDetector`, un encoder GINE de 4 capas con informacion de borde mas una cabeza MLP que produce `sigmoid(logit)` en [0, 1], donde valores mayores indican mayor probabilidad de corrupcion estructural. La entrada son 30 caracteristicas por atomo y 6 por enlace, solo atomos pesados, parseadas con `Chem.MolFromSmiles(sanitize=False)` y `UpdatePropertyCache(strict=False)` para poder puntuar grafos con valencias invalidas. El eje de novedad usa `MahalanobisNoveltyEstimator`, que calcula una distancia de Mahalanobis regularizada con Ledoit-Wolf sobre embeddings de 256 dimensiones extraidos del backbone GINE de toxicidad congelado (no del encoder de validez). Este backbone se entrena con 12 tareas de Tox21.

El detector de validez se entrena sobre el conjunto `id_train` de Tox21 frente a corrupciones sinteticas de dos familias: Family A (inflado de orden de enlace) y Family B (reubicacion de enlace). Los umbrales t_V = 0.1068 y t_N = 23.7428 corresponden al percentil 95 sobre `id_val`; una puntuacion estrictamente mayor que el umbral activa el eje correspondiente. El enrutamiento resultante clasifica cada molecula en Normal (V y N bajos), Corrupted (V alto, N bajo), Novel (V bajo, N alto) o Both (ambos altos). Los tres artefactos publicados provienen de una unica semilla de entrenamiento (seed = 42). No se informa del numero exacto de tokens ni de grafos de entrenamiento, ni de uso de RLHF o DPO.

## Capacidades

- Deteccion de corrupcion estructural en moleculas representadas como grafos: puntua grafos con valencias invalidas sin necesidad de que RDKit los sanitice correctamente.
- Deteccion de novedad de distribucion: calcula la distancia de Mahalanobis en el espacio de embeddings de 256 dimensiones del backbone de toxicidad.
- Clasificacion operativa en cuatro rutas (Normal, Corrupted, Novel, Both) mediante umbrales calibrados sobre el percentil 95 de validacion.
- Prediccion de 12 tareas de toxicidad (Tox21) mediante el backbone GINE congelado.
- Extraccion de embeddings de grafos moleculares (`get_embeddings`).
- Featurizacion standalone de SMILES (`featurize(smiles)` en `inference.py`) con caracteristicas de atomo de 30 dimensiones y de enlace de 6 dimensiones.
- Demo local en Gradio (`app.py`) con indicador complementario `rdkit_sanitize_passes`.
- Evaluacion de desplazamiento entre dominios en SIDER, en el marco del paper asociado.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo especializado en grafos moleculares.

## Casos de uso

- Filtrado previo en pipelines de generacion molecular: antes de evaluar una molecula generada por un modelo generativo (VAE, diffusion, LLM de SMILES), el eje V rechaza grafos estructuralmente invalidos y el eje N marca los quimicamente validos pero fuera de la distribucion de Tox21, evitando pasar candidatos no calibrados a las etapas de docking o sintesis.
- Gestion de incertidumbre en modelos de prediccion de toxicidad: cuando el backbone GINE predice las 12 tareas de Tox21, el score N actua como indicador de extraneidad; las moleculas con N > t_N se enrutarian a revision experta o a modelos secundarios en lugar de confiar en la prediccion.
- Revision manual asistida en descubrimiento de farmacos: la ruta Novel identifica moleculas con esqueleto nuevo (andamiaje no visto durante el entrenamiento) para que el quimico las inspeccione antes de invertir recursos.
- Control de calidad de bases de datos quimicas: al ingresar lotes de SMILES externos, el pipeline detecta registros corruptos (valencia invalida, enlaces mal codificados) y los separa de los registros validos pero novedosos.
- Deteccion de desplazamiento de dominio en datasets cruzados: el modelo puede usarse para cuantificar cuan lejos esta un lote de moleculas de la distribucion de Tox21, como se hace en la evaluacion con SIDER, orientando la decision de reentrenar o recalibrar.
- Prototipado y demo interactiva: la aplicacion Gradio local permite a investigadores pegar SMILES y ver el desglose de V, N, ruta y explicacion textual, util para validar hipotesis sobre moleculas concretas antes de integrar el scoring en un servicio.
- Integracion ligera en entornos de CPU: el pipeline corre con `torch`, `numpy`, `scipy`, `scikit-learn`, `rdkit` y `gradio`, sin necesidad de GPU, lo que permite incrustarlo en scripts de preprocesamiento o servicios de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta datos internos de evaluacion: el AUC del eje de novedad de Mahalanobis sobre novedad de esqueleto en evaluacion emparejada por tamano es aproximadamente 0.509 frente a Control B, con correlacion r ≈ 0.695 con el numero de atomos pesados en `id_val`. Tambien se indica que las huellas circulares ECFP4 superan sustancialmente al metodo Mahalanobis sobre GNN para novedad de esqueleto en el paper asociado. Como ejemplo de fallo, el carbono pentavalente `C(C)(C)(C)(C)C` obtiene V ≈ 0.0061 y N ≈ 23.95, por lo que se enruta a Novel en lugar de Corrupted, porque los atomos con grado 5 o superior no aparecieron en los grafos de corrupcion de entrenamiento (0 de 1,086 en `corrupt_train`, 2 de 5,432 en `id_train`).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica el numero de parametros, pero el pipeline esta disenado para ejecucion en CPU y los checkpoints pueden cargarse en memoria RAM convencional.
- GPU recomendadas: no hay recomendaciones publicadas; al ser modelos GINE de 4 capas, cualquier GPU consumer (por ejemplo RTX 3060 o superior) deberia ser suficiente si se requiere aceleracion.
- Cabe en GPU consumer: si, previsiblemente, aunque no se aportan medidas de memoria.
- Opciones de despliegue: inferencia nativa con PyTorch (`inference.py`), demo con Gradio (`app.py`); compatible con entornos `torch`, `numpy`, `scipy`, `scikit-learn` y `rdkit`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado modelos comparables directos en la informacion proporcionada. El autor cita como alternativas internas para el eje de novedad las huellas circulares ECFP4, que segun el paper asociado superan al GNN Mahalanobis en novedad de esqueleto. No hay datos publicados de otros modelos de deteccion OOD en grafos moleculares que permitan una comparacion numerica.

| Modelo | Parametros | Contexto | Rendimiento OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dual-axis-ood | no disponible | no aplica (grafos) | AUC ≈ 0.509 en novedad de esqueleto (vs Control B) | MIT | Hugging Face |
| ECFP4 (referencia del paper) | no aplica | no aplica | superior al GNN en novedad de esqueleto segun el paper | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: los modelos se entrenaron solo sobre Tox21 y se evaluaron para desplazamiento cruzado sobre SIDER. Las puntuaciones en otros dominios quimicos (complejos inorganicos, polimeros, peptidos grandes) no estan calibradas.
- Corrupciones sinteticas limitadas: el detector de validez solo se entreno frente a Family A (inflado de orden de enlace) y Family B (reubicacion de enlace); no detecta toda invalidez quimica. En el ejemplo del carbono pentavalente, el modelo lo enruta a Novel en lugar de Corrupted.
- Novedad de esqueleto debil: el score de Mahalanobis del GINE congelado obtiene AUC ≈ 0.509 en evaluacion de novedad de esqueleto emparejada por tamano y correlaciona con el numero de atomos pesados (r ≈ 0.695), por lo que parte de la senal puede deberse al tamano molecular.
- Modelo de una sola semilla: los tres artefactos corresponden a seed = 42; no se informa de varianza entre semillas.
- Riesgo de alucinacion no aplica (no es un modelo generativo de texto), pero el score de novedad puede producir falsos negativos en moleculas novedosas de tamano similar a la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial, con la obligacion de mantener aviso de copyright y licencia; los autores originales y contribuyentes de los datasets conservan sus derechos.
- Caveat para produccion: no integrar el scoring sin recalibrar umbrales si el dominio de moleculas objetivo difiere de Tox21 o SIDER.

## Enlaces

- Hugging Face: https://huggingface.co/krrish495/dual-axis-ood
- Repositorio de referencia: https://github.com/Amrendra21/Dual-Axis-OOD-Detection
- Repositorio de referencia: https://github.com/Aryansingh-ai/Dual-Axis-OOD-Detection-for-Molecular-Graphs
