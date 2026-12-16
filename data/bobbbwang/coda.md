# BobbbWang/CODA

## Resumen

CODA es un conjunto de checkpoints preentrenados publicados por BobbbWang (Bohan Wang y colaboradores) que acompañan al articulo "CODA: Score-based Conditional Out-of-Distribution Augmentation for Graph Covariate Shift", aceptado en KDD 2027. No es un modelo de lenguaje, sino un generador de grafos basado en difusion score-based, guiado por un clasificador, disenado para aumentar el conjunto de entrenamiento de clasificadores de grafos con grafos sinteticos que cubren cambios de covariable (covariate shift).

El repositorio contiene, para cada uno de los seis splits del benchmark GOOD (Motif basis, Motif size, CMNIST color, SST2 length, HIV scaffold y HIV size), tres ficheros: la red de score s_θ (un graph transformer de entre 7,13 y 8,15 millones de parametros), el clasificador dependiente del tiempo φ_t usado para la guia y el filtro de confianza (entre 1,06 y 5,38 millones de parametros), y las mascaras de nodos del conjunto de entrenamiento (train_node_flags.pt).

Su relevancia radica en que aborda un problema practico de aprendizaje automatico en grafos: la degradacion del rendimiento cuando los datos de test difieren de los de entrenamiento por cambios en la distribucion de las covariables. CODA mitiga este problema mediante un parametro de exploracion λ que modera la guia del clasificador en la difusion, permitiendo generar muestras fuera de la distribucion de forma controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph transformer (red de score) + clasificador dependiente del tiempo; difusion score-based guiada por clasificador |
| Parametros totales | Red de score: entre 7,13 M y 8,15 M segun split. Clasificador: entre 1,06 M y 5,38 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de grafos, no de texto) |
| Tipos de cuantizacion | No disponible (checkpoints en punto flotante PyTorch) |
| Idiomas soportados | No disponible (modelo de grafos; el split SST2 procesa texto en ingles) |
| Licencia | GPL-3.0 |
| Formato de pesos | Ficheros .pth / .pt de PyTorch (diccionarios de tensores cargables con `torch.load(path, weights_only=True)`) |

## Arquitectura y entrenamiento

CODA combina un modelo de difusion score-based para grafos con un clasificador guiado dependiente del tiempo. La red de score s_θ es un graph transformer de 8 capas (7,13 M de parametros) en los splits de Motif y CMNIST, y de 9 capas (8,15 M) en los splits de HIV. La red se entrena durante entre 500 y 28.000 epocas segun el split. El clasificador φ_t se entrena con las etiquetas del split correspondiente y se selecciona el checkpoint de mejor validacion (epoca 236 en HIV size, 1.265 en CMNIST color, 353 en Motif basis, 637 en Motif size, 547 en SST2 length, 346 en HIV scaffold).

La innovacion principal es el mecanismo de aumento condicional: durante el muestreo de la difusion, el score se modula con una fuerza de exploracion λ que controla cuanto se desvia la generacion de la distribucion de entrenamiento. El clasificador guia la generacion hacia regiones relevantes para la tarea y actua como filtro de confianza. Ademas, el repositorio incluye las mascaras de nodos del entrenamiento (train_node_flags.pt) para replicar la distribucion empirica del numero de nodos sin necesitar los ficheros originales del generador. Los ajustes de muestreo (SDE, solver, peso de guia y rejilla de exploracion) estan documentados en `generation/configs/` y en `REPRODUCE.md` del repositorio de codigo.

## Capacidades

- Generacion de grafos sinteticos mediante difusion score-based condicionada por un clasificador.
- Aumento de datos para clasificadores de grafos bajo covariate shift, con control fino mediante el parametro λ.
- Filtrado de confianza de las muestras generadas usando el clasificador dependiente del tiempo.
- Reproduccion del prior empirico del numero de nodos por grafo mediante las mascaras incluidas.
- Cobertura de seis escenarios de distribucion: grafos sinteticos (Motif), imagenes convertidas a grafos (CMNIST), grafos de texto (SST2) y moleculas (HIV).
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades agenticas.

## Casos de uso

- Aumento de datos para clasificacion de grafos bajo cambio de distribucion: en un pipeline de entrenamiento de un GNN sobre GOOD-Motif o GOOD-HIV, se generan grafos sinteticos con λ calibrado y se anaden al conjunto de entrenamiento para mejorar la generalizacion en el split de test desplazado.
- Investigacion en generalizacion out-of-distribution: como referencia reproducible para comparar metodos de aumento condicional en grafos, usando los checkpoints y las configuraciones de muestreo publicadas.
- Clasificacion de moleculas con cambio de scaffold: en el split GOOD-HIV scaffold, el modelo permite generar moleculas sinteticas que cubren scaffolds no vistos y evaluar su impacto en el clasificador.
- Analisis de sensibilidad al parametro de exploracion: barrido de λ para estudiar el compromiso entre fidelidad a la distribucion de entrenamiento y cobertura de regiones fuera de distribucion.
- Validacion de pipelines de difusion para grafos: los checkpoints sirven como punto de partida para probar solvers SDE, pesos de guia y estrategias de filtrado en entornos controlados.
- Reproduccion de experimentos de investigacion: el repositorio incluye SHA-256 de cada fichero y un script de descarga, lo que facilita la replicacion exacta de los resultados del articulo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de metricas comparativas; los datos de rendimiento del metodo se encuentran en el articulo KDD 2027 y en el repositorio de codigo asociado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Los modelos son pequenos (red de score de 7,13-8,15 M de parametros y clasificador de 1,06-5,38 M), por lo que en la practica caben con holgura en cualquier GPU consumer; el tamano del repositorio es de 0,6 GB.
- GPU recomendadas: no se especifican en la informacion disponible. Dado el tamano de los modelos, cualquier GPU con al menos unos pocos GB de VRAM es suficiente para inferencia.
- Cabe en GPU consumer: si, por el reducido numero de parametros.
- Opciones de despliegue: el codigo de referencia se ejecuta con PyTorch (`python main.py sample --config ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de aumento de datos para grafos bajo covariate shift.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y distribucion de obras derivadas; revisar compatibilidad antes de integrar en productos propietarios.
- Los checkpoints estan ligados a splits concretos del benchmark GOOD; no son modelos generales de generacion de grafos para dominios arbitrarios.
- El muestreo requiere el codigo de CODA y las configuraciones especificas por split; no hay pipeline estandar de Hugging Face disponible.
- Riesgo de generar grafos poco realistas si λ se ajusta de forma inadecuada; el filtro de confianza del clasificador mitiga parcialmente este riesgo.
- No se documentan sesgos, limitaciones de idioma ni tasas de alucinacion en la informacion disponible.
- El modelo no es un modelo de lenguaje ni soporta tareas de texto, codigo o vision.

## Enlaces

- Hugging Face: https://huggingface.co/BobbbWang/CODA
- Repositorio de codigo: https://github.com/Bohan7/CODA
- Benchmark GOOD: https://github.com/divelab/GOOD
- Articulo: Wang, Bohan; Chang, Yurui; Jin, Wei; Lin, Lu. "Score-based Conditional Out-of-Distribution Augmentation for Graph Covariate Shift". Proceedings of the ACM SIGKDD Conference on Knowledge Discovery and Data Mining (KDD), 2027.
