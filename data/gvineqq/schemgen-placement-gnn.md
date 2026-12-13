# GvineQQ/schemgen-placement-gnn

## Resumen

schemgen-placement-gnn es un modelo de red neuronal sobre grafos (GNN) desarrollado por el usuario GvineQQ en el marco del proyecto de equipo EECE7398 team 5, cuyo objetivo es la generacion automatica de esquematicos de circuitos analogicos a partir de netlists SPICE. El modelo no procesa texto ni imagenes: recibe el grafo dispositivo-red de una celda de netlist y emite, para cada dispositivo y cada par de dispositivos, probabilidades de clase que un colocador (placer) posterior convierte en coordenadas sobre el lienzo del esquematico.

La arquitectura es un paso de mensajes bipartito de 4 capas con embeddings de rol de pin y contexto de grafo, con 985.116 parametros en PyTorch puro. Dispone de cinco cabezas de clasificacion: orientacion de dispositivo (16 clases), relacion horizontal y vertical entre pares, simetria de pares y dos cabezas auxiliares de tres clases para alineacion en columna y fila.

Es relevante porque ataca una etapa concreta y poco automatizada del flujo EDA analogico (la colocacion de dispositivos en el esquematico) con un modelo pequeno, entrenable en CPU y evaluado contra las metricas S_rel y S_orient del sistema AMSchem sobre el benchmark Core40. El repositorio es de 0,1 GB y contiene checkpoints para tres semillas de cada configuracion experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GNN de paso de mensajes bipartito, 4 capas, hidden 128, embeddings de rol de pin y contexto de grafo |
| Parametros totales | 985.116 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es un grafo de tamano variable) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `best.pt`, sin versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pt`, state dict con `config` y `state`) |

## Arquitectura y entrenamiento

El modelo implementa un esquema de paso de mensajes bipartito sobre el grafo dispositivo-red de una celda de netlist. Los nodos de dispositivo llevan su tipo, los nodos de red llevan flags de puerto, alimentacion y tierra, y cada pin genera una arista tipada por su rol. Cuatro capas de message passing con dimension oculta 128 producen representaciones que alimentan cinco cabezas: `orient` (16 clases por dispositivo, equivalentes a las del score S_orient de AMSchem), `rel` (izquierda, derecha, arriba, abajo por par de dispositivos, equivalente a S_rel), `h3` (izquierda, misma columna, derecha), `v3` (arriba, misma fila, abajo) y `sym` (par espejado o no). Un colocador externo, `schemgen.simple_layout`, transforma las probabilidades en coordenadas.

El entrenamiento se organiza en varias configuraciones comparadas en la model card: `supervised_plain` y `supervised_balanced` (supervision directa), `frozen_generated_plain`, `frozen_generated_balanced`, `frozen_inbatch_plain` y `frozen_random_plain` (encoders preentrenados congelados y distintas estrategias de negativos) y `finetune_generated_plain` (ajuste fino del encoder preentrenado). Cada configuracion se entrena con tres semillas (0 a 2) y se reportan media y desviacion tipica. Los datos provienen del dataset `GvineQQ/schemgen-gnn-data`. No se especifican en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se empleo RLHF o DPO (tecnicas no aplicables a este tipo de modelo).

## Capacidades

- Prediccion de orientacion de dispositivo en 16 clases (direccion y lado del pin de control), alineada con el score S_orient de AMSchem.
- Prediccion de relaciones espaciales relativas entre pares de dispositivos: izquierda, derecha, arriba, abajo.
- Prediccion de alineacion en columna (`h3`) y en fila (`v3`) para pares de dispositivos.
- Deteccion de pares espejados (`sym`), util para explotar simetrias en etapas diferenciales y espejos de corriente.
- Generacion de coordenadas de colocacion mediante el colocador `schemgen.simple_layout` a partir de las probabilidades.
- Inferencia sobre grafos de tamano variable sin ventana de contexto fija.
- Ejecucion en CPU: el modelo es de menos de un millon de parametros y se carga con `torch.load(..., map_location="cpu")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, de vision o de audio.

## Casos de uso

- Generacion automatica de esquematicos desde netlists SPICE: el modelo predice orientaciones y relaciones espaciales de los dispositivos y el colocador las convierte en coordenadas, reduciendo el trabajo manual de dibujo en flujos EDA analogicos.
- Asistencia a disenadores de circuitos integrados: integrado en una herramienta de captura esquematica, sugiere una colocacion inicial que el disenador revisa y ajusta, aprovechando las predicciones de simetria para etapas diferenciales.
- Preentrenamiento de encoders para tareas EDA relacionadas: los checkpoints `runs/pretrain_<negatives>_s<seed>/best.pt` sirven como inicializacion para modelos que operen sobre grafos de netlist (por ejemplo, agrupacion o enrutado).
- Evaluacion comparativa de heuristicas de colocacion: las probabilidades por cabeza permiten analizar por separado la calidad de las relaciones horizontales y verticales frente a baselines como la rejilla simple o AMSchem.
- Docencia e investigacion en GNN aplicadas a EDA: el modelo es reproducible en CPU, con tres semillas por configuracion y metricas registradas en `metrics.json` y `train.log`, lo que facilita experimentos controlados.
- Prototipado rapido en pipelines de CI: al ser PyTorch puro y ligero, puede ejecutarse en un runner estandar para validar que una nueva version del colocador o del enrutador mantiene dibujos validos sobre el conjunto Core40.
- Analisis de simetria en netlists: la cabeza `sym` puede usarse de forma aislada para detectar pares espejados en circuitos analogicos y verificar el emparejamiento antes de la etapa de layout.

## Benchmarks y rendimiento

Resultados reportados en la model card (media ± desviacion tipica sobre semillas 0 a 2). El clasificador se mide con macro-F1 medio de las cinco cabezas; los dibujos con los scores AMSchem sobre los 40 casos de Core40, con el colocador y enrutador simples de `schemgen.simple_layout` (todos los dibujos validos).

| Configuracion | val macro-F1 | Core40 macro-F1 | Core40 s_rel | Core40 s_orient |
|---|---|---|---|---|
| supervised_plain | 0.727 ± 0.000 | 0.599 ± 0.011 | 0.508 ± 0.012 | 0.665 ± 0.008 |
| supervised_balanced | 0.729 ± 0.002 | 0.592 ± 0.004 | 0.522 ± 0.012 | 0.657 ± 0.022 |
| frozen_generated_plain | 0.599 ± 0.005 | 0.541 ± 0.008 | 0.423 ± 0.016 | 0.695 ± 0.012 |
| frozen_generated_balanced | 0.609 ± 0.002 | 0.535 ± 0.009 | 0.412 ± 0.002 | 0.676 ± 0.028 |
| frozen_inbatch_plain | 0.603 ± 0.003 | 0.545 ± 0.007 | 0.430 ± 0.016 | 0.689 ± 0.007 |
| frozen_random_plain | 0.582 ± 0.003 | 0.542 ± 0.010 | 0.460 ± 0.016 | 0.689 ± 0.003 |
| finetune_generated_plain | 0.718 ± 0.002 | 0.575 ± 0.015 | 0.483 ± 0.021 | 0.661 ± 0.008 |

Baselines con el mismo colocador y enrutador: sin modelo (rejilla) s_rel 0,271 y s_orient 0,675; etiquetas de referencia (oraculo) 0,861 y 0,998. AMSchem, evaluado con el mismo codigo, 0,752 y 0,795. Los ficheros CSV por caso y los resumenes de cada ejecucion estan en `results/` (`results/gnn` y `results/gnn_gate`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 985.116 parametros en float32 el state dict ocupa unos 4 MB, y el grafo de activaciones de una celda tipica es minimo.
- GPU recomendadas: no se requiere GPU. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) acelera la inferencia, pero el modelo esta pensado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en CPU sin problemas de memoria.
- Opciones de despliegue: PyTorch nativo (carga con `torch.load` y `PlacementGNN(**saved["config"])`), script `scripts/train_gnn.py predict --ckpt <best.pt>` para generar probabilidades sobre un fichero de dataset. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera del orden de milisegundos por celda en CPU, pero no se ha publicado una medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Core40) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| schemgen-placement-gnn (supervised_balanced) | 985.116 | grafo de tamano variable | s_rel 0,522; s_orient 0,657 | MIT | Hugging Face |
| AMSchem (referencia del benchmark) | no disponible | no aplica | s_rel 0,752; s_orient 0,795 | no disponible | no disponible |
| Baseline rejilla (sin modelo) | no aplica | no aplica | s_rel 0,271; s_orient 0,675 | no aplica | no aplica |
| Etiquetas de referencia (oraculo) | no aplica | no aplica | s_rel 0,861; s_orient 0,998 | no aplica | no aplica |

No se dispone de otros modelos GNN publicos comparables en la informacion proporcionada; la comparativa se limita a los baselines y al sistema de referencia evaluados en la propia model card.

## Limitaciones y advertencias

- El modelo no supera a AMSchem en los scores de dibujo (s_rel 0,522 frente a 0,752; s_orient 0,657 frente a 0,795 en la mejor configuracion supervisada), por lo que su uso en produccion requeriria un colocador y enrutador mas potentes que los de `schemgen.simple_layout`.
- El codigo y la documentacion completa (`docs/GNN.md`, `docs/GNN_REPORT.md`) residen en un repositorio privado de GitHub (`qianyich/AutoSchematic_gen_from_SPICE`, rama `gnn-placement`), de modo que la reproducibilidad completa no esta garantizada con lo publicado en Hugging Face.
- Las predicciones de Core40 no se incluyen en el repositorio porque el benchmark no declara licencia, lo que limita la verificacion externa de los resultados.
- El modelo solo maneja grafos de netlist de una celda; no procesa lenguaje natural, imagenes ni audio, y no tiene capacidades de tool calling ni de agentes.
- No se documentan sesgos, pero el rendimiento depende de la distribucion de netlists del dataset `GvineQQ/schemgen-gnn-data`; celdas con topologias fuera de esa distribucion pueden degradar las predicciones.
- Riesgo de colocaciones invalidas si se sustituye el colocador por uno que no valide restricciones geometricas; la model card solo garantiza dibujos validos con el colocador simple incluido.
- La licencia MIT permite uso comercial, pero al depender de un colocador y un enrutador cuyo codigo no es publico, la viabilidad practica en produccion queda condicionada a obtener acceso al repositorio.
- El modelo se creo y actualizo en noviembre de 2026 segun los metadatos; con 0 descargas y 0 likes no hay evidencia de uso externo ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GvineQQ/schemgen-placement-gnn
- Dataset: https://huggingface.co/datasets/GvineQQ/schemgen-gnn-data
- Repositorio de codigo (privado): `qianyich/AutoSchematic_gen_from_SPICE`, rama `gnn-placement`, ficheros `docs/GNN.md` y `docs/GNN_REPORT.md`
