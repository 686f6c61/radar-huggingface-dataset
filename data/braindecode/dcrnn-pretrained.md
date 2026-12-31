# braindecode/dcrnn-pretrained

## Resumen

`braindecode/dcrnn-pretrained` es un checkpoint preentrenado del modelo DCRNN (Distance-Graph Diffusion Convolutional Recurrent Neural Network), una red neuronal de grafos pensada para el analisis de senales EEG y, en particular, para la deteccion de crisis epilepticas. Lo publica la organizacion `braindecode` como espejo del checkpoint original de `tsy935/eeg-gnn-ssl`, integrado en la libreria Braindecode bajo la clave `braindecode.models.DCRNN` (PR `braindecode/braindecode#2007`).

El checkpoint contiene un encoder DCRNN de grafos de distancia entrenado de forma auto-supervisada con ventanas de 12 segundos (`pretrained_distance_graph_12s.pth.tar`, 1,60 MB). No es un modelo de lenguaje ni un modelo multimodal generativo: es un extractor de caracteristicas para electroencefalografia multicanal que se usa como inicializacion para tareas supervisadas como clasificacion de crisis o prediccion de eventos epilepticos.

Su relevancia es acotada pero concreta: ofrece pesos publicos bajo licencia MIT para un modelo de grafos aplicado a EEG dentro del ecosistema Braindecode, lo que facilita reproducir el trabajo de Tang et al. (ICLR 2022) sin reentrenar desde cero. El repositorio ocupa 0,0 GB y el checkpoint pesa 1,60 MB, es decir, es un modelo muy pequeno en terminos de almacenamiento. Los datos de arquitectura profunda (capas, dimensiones ocultas, numero de parametros) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DCRNN (Distance-Graph Diffusion Convolutional Recurrent Neural Network), red neuronal de grafos con capas de difusion sobre grafo de distancias y componente recurrente |
| Parametros totales | no disponible (checkpoint de 1,60 MB; numero exacto de parametros no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en sentido estricto; ventana de entrada de 12 segundos con `n_times=2400` y `sfreq=200` en el ejemplo de uso (2400 muestras a 200 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sobre senales EEG, no textual) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pretrained_distance_graph_12s.pth.tar`, archivo `.tar` con tensores `.pth`) |

## Arquitectura y entrenamiento

DCRNN combina operaciones de difusion sobre un grafo de distancia entre electrodos con capas recurrentes, de modo que la propagacion de informacion entre canales respeta la topologia del montaje EEG. En el ejemplo de uso se instancia con `n_chans=19` (19 canales), `n_outputs=2`, `n_times=2400` y `sfreq=200`, lo que corresponde a ventanas de 12 segundos a 200 Hz. El preentrenamiento es auto-supervisado, segun indica la model card, y se realizo sobre la version en grafo de distancia del modelo, no sobre una variante de grafo funcional.

El checkpoint contiene 26 claves, de las cuales 12 coinciden con las 17 claves esperadas del modelo DCRNN al convertirlo. Las claves ausentes son la matriz `laplacian`, los buffers `_feature_mean` y `_feature_std` y la cabeza de clasificacion (`final_layer.weight` y `final_layer.bias`), es decir, elementos no preentrenados o especificos de la tarea que deben inicializarse o entrenarse aparte. No hay claves inesperadas en la verificacion del convertidor `dcrnn` (herramienta `neuraltrain`). El trabajo original de Tang et al. (ICLR 2022) describe el preentrenamiento auto-supervisado para analisis de crisis epilepticas; en la informacion proporcionada no se detallan el numero de tokens ni la composicion exacta del dataset de preentrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Extraccion de caracteristicas sobre senales EEG multicanal estructuradas como grafo de distancia entre electrodos.
- Generacion de representaciones vectoriales por ventana temporal (en el ejemplo, ventanas de 12 segundos y 2400 muestras a 200 Hz).
- Punto de partida para clasificacion supervisada con `n_outputs=2` (por ejemplo, crisis frente a no crisis), aunque la cabeza final debe entrenarse o inicializarse.
- Modelado de dependencias espaciales entre canales mediante difusion sobre grafo de distancias.
- Modelado temporal mediante el componente recurrente de DCRNN.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de soporte multilingue ni de modo de razonamiento explicito.

## Casos de uso

- Deteccion de crisis epilepticas en registros EEG: usar el checkpoint como inicializacion del encoder, anadir una cabeza de clasificacion binaria (`n_outputs=2`) y entrenar sobre datos etiquetados de crisis. Es adecuado porque el encoder ya ha aprendido representaciones de EEG multicanal sobre grafo de distancia.
- Prediccion de eventos epilepticos en ventanas de 12 segundos: ajustar la entrada a 2400 muestras a 200 Hz y entrenar la cabeza para anticipar la aparicion de crisis en la ventana siguiente.
- Clasificacion de estados de sueno o artefactos en EEG: reutilizar el encoder congelado y entrenar una cabeza ligera para etiquetado de segmentos, aprovechando que los pesos son un punto de partida generico sobre EEG.
- Investigacion reproducible: cargar los pesos con `load_pretrained_with_converter` para replicar los experimentos de Tang et al. (ICLR 2022) dentro de Braindecode sin reentrenar desde cero.
- Prototipado en entornos con recursos limitados: al ser un checkpoint de 1,60 MB y un modelo de trayectoria academica, se puede ejecutar en CPU o en GPU consumer para experimentos de bajo volumen.
- Benchmarking interno de modelos EEG: comparar una red de grafos de distancia frente a CNN o transformers de EEG usando exactamente la misma cabeza de clasificacion y particion de datos.
- Integracion en pipelines de Braindecode: usar el modelo como `torch.nn.Module` dentro de los flujos de entrenamiento de la libreria, con carga directa desde el repositorio de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el checkpoint ocupa 1,60 MB, por lo que el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no hay requisitos especificos indicados; al tratarse de un modelo de 1,60 MB, tanto GPU consumer (RTX 3060, RTX 4090) como CPU son suficientes para inferencia.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; el dato exacto no esta disponible.
- Opciones de despliegue: biblioteca Braindecode (`braindecode.models.DCRNN`) y PyTorch; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo EEG).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `braindecode/dcrnn-pretrained` (DCRNN, grafo de distancia) | no disponible (checkpoint 1,60 MB) | 12 s (`n_times=2400`, `sfreq=200`) | EEG, crisis epileptica, preentrenamiento auto-supervisado | MIT | Hugging Face + `braindecode` |
| EEG-GNN SSL (repositorio original `tsy935/eeg-gnn-ssl`) | no disponible | 12 s para el checkpoint de grafo de distancia | EEG, crisis epileptica, preentrenamiento auto-supervisado | MIT | GitHub, checkpoint original |
| Otros modelos de Braindecode para EEG | no disponible | no disponible | Clasificacion de EEG | varia segun modelo | Libreria Braindecode |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Son sesgos o comportamientos no documentados en la informacion disponible; no hay evaluaciones de sesgo publicadas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion de crisis al anadir cabezas supervisadas sin validacion clinica.
- La cabeza de clasificacion (`final_layer`) no esta preentrenada; las claves `laplacian`, `_feature_mean` y `_feature_std` tampoco estan en el checkpoint, por lo que parte del modelo debe inicializarse o entrenarse.
- El modelo espera una configuracion concreta de entrada en el ejemplo (`n_chans=19`, `n_times=2400`, `sfreq=200`); usar otros montajes o frecuencias requiere adaptar o reentrenar.
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y no es multilingue.
- Licencia MIT: permite uso comercial, pero no hay garantia implicita ni validacion regulatoria para uso clinico; cualquier aplicacion medica requiere validacion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un espejo reciente sin adopcion publica documentada.
- El espejo se creo y actualizo el 2026-12-31; no hay historial de versiones ni de mantenimiento.
- No se han publicado resultados de benchmarks en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/dcrnn-pretrained
- Repositorio original: https://github.com/tsy935/eeg-gnn-ssl
- Checkpoint original: https://github.com/tsy935/eeg-gnn-ssl/raw/main/pretrained/pretrained_distance_graph_12s.pth.tar
- Pull request de Braindecode: `braindecode/braindecode#2007` (`braindecode.models.DCRNN`)
- Paper (ICLR 2022): https://openreview.net/forum?id=k9bx1EfHI_-
