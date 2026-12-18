# metazero/max-cq-lewm

## Resumen

Max-CQ-LeWM es una cabeza de planificacion cuasimetrica conservadora (head `q_ψ`, SN-IQE) que se acopla sobre backbones congelados de LeWorldModel (`lucas-maes/le-wm` / `quentinll/lewm`) para tareas de control predictivo por modelo (MPC) en robotica basada en pixeles. Lo desarrolla el autor `metazero` y anade solo 371.842 parametros (+2,06 %) al backbone, eliminando en tiempo de inferencia los bancos de soporte y los grafos k-NN que requieren alternativas como NGC.

El problema que resuelve es el coste de evaluacion de la funcion de coste en planificacion de horizonte largo: frente a NGC, que escala como O(M) en memoria y latencia (hasta 57,33 MB y 140,26 ms en frio con M = 65.536), Max-CQ-LeWM mantiene un coste constante O(1) de 0,654 ms y 1,42 MB, independiente del tamano del dataset. Sobre 7 splits de benchmark obtiene una media macro de 0,789 de exito frente a 0,615 de LeWM-L2 y 0,782 de NGC, y gana 4 de 4 en los splits duros de horizonte 50 y OOD.

Es relevante ahora porque demuestra que una cabeza ligera con normalizacion espectral y desigualdad triangular puede sustituir a metodos de planificacion basados en grafos en world models JEPA, con mejor escalado y sin perder precision en tareas de robotica como TwoRoom, Push-T y OGBench-Cube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza cuasimetrica SN-IQE (`q_ψ`) sobre backbone JEPA LeWorldModel congelado; planificacion MPC con CEM |
| Parametros totales | No disponible para el backbone; la cabeza anade 371.842 parametros (+2,06 %) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de world model, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica/vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (`q_head.safetensors`) con configuracion JSON (`config.json`) |

## Arquitectura y entrenamiento

Max-CQ-LeWM no es un modelo de lenguaje sino una cabeza de planificacion para world models JEPA basados en pixeles. La cabeza `IQEHead` (Interval Quasimetric Embeddings, Wang e Isola 2022) se normaliza espectralmente y se entrena sobre un backbone LeWorldModel congelado, de modo que el coste de planificacion se define como `max(L2, q)` para preservar la desigualdad triangular. El entrenamiento incorpora negativos duros, preservacion de bola local (`r_knn90`) y una regularizacion de monotonicidad fuera de variedad (`L_cons`).

Las ablaciones OFAT sobre Push-T h=50 (3 semillas) muestran que los factores causales dominantes son el despliegue metrico con normalizacion espectral (`max(L2, q)`), la preservacion de la bola local `r_knn90` y la regularizacion `L_cons`: al anular `w_cons` el ratio `d_min_ratio` cae de 0,912 a 0,539 y la fraccion de muestras por debajo de 0,95 sube de 0,010 a 0,823. La simetrizacion (`--symmetrize`) no aporta mejoria significativa (0,627 frente a 0,613, dentro del ruido). El dataset de entrenamiento referenciado es `quentinll/lewm`.

## Capacidades

- Planificacion de control predictivo por modelo (MPC) con CEM en entornos de robotica basados en pixeles.
- Evaluacion de coste cuasimetrica O(1) en latencia y memoria, independiente del tamano del dataset de soporte.
- Planificacion de horizonte largo (h = 25 y h = 50) en tareas TwoRoom, Push-T y OGBench-Cube.
- Generalizacion OOD en TwoRoom OOD (0,600 de exito frente a 0,573 de NGC y 0,307 de LeWM-L2).
- Preservacion de asimetria direccional (`asym_q` = 1,968 ± 0,029) para modelar distancias no simetricas en el espacio latente.
- Robustez fuera de variedad mediante regularizacion de monotonicidad (`L_cons`).
- No soporta generacion de texto, tool calling, agentes conversacionales ni capacidades multilingues: es un modulo de robotica.

## Casos de uso

- Planificacion de manipulacion robotica en Push-T: la cabeza evalua costes de trayectoria en 0,654 ms constantes, lo que permite ejecutar CEM de horizonte 50 en 180,1 s con 0,613 de exito, frente a 194,1 s y 0,593 de NGC.
- Navegacion en entornos de dos habitaciones (TwoRoom): con horizonte 50 alcanza 1,000 de exito en 116,1 s, eliminando el cuello de botella de grafos k-NN en despliegues con datasets de soporte grandes.
- Control de cubo en OGBench-Cube: obtiene 0,660 en h=50 y 0,760 en h=25, adecuado para pipelines de evaluacion de world models en robotica de precision.
- Despliegue en hardware de consumo: con 1,42 MB constantes de memoria de criterio y 0,654 ms por evaluacion cabe en una RTX 5060 Ti, lo que permite prototipado en estaciones de trabajo sin GPU de datacenter.
- Integracion en bucles de MPC en tiempo real: al ser O(1) frente a O(M), el coste de planificacion no crece al aumentar el banco de estados de soporte, util en sistemas embebidos con presupuesto de latencia fijo.
- Evaluacion comparativa de world models JEPA: sirve como cabeza de referencia para medir si un backbone concreto (LeWorldModel u otro) mejora en planificacion de horizonte largo y OOD.
- Investigacion en metricas cuasimetricas: la implementacion `IQEHead` con normalizacion espectral y ablaciones documentadas facilita reproducir y extender el metodo en nuevos entornos.

## Benchmarks y rendimiento

Resultados de planificacion (semillas 42, 43, 44; media ± desviacion):

| Split | LeWM-L2 exito (tiempo) | NGC exito (tiempo) | Max-CQ-LeWM exito (tiempo) |
|---|---|---|---|
| TwoRoom h=25 | 0,853 ± 0,009 (116,2 s) | 1,000 ± 0,000 (102,1 s) | 1,000 ± 0,000 (101,8 s) |
| TwoRoom h=50* | 0,573 ± 0,068 (197,2 s) | 0,993 ± 0,009 (120,3 s) | 1,000 ± 0,000 (116,1 s) |
| TwoRoom OOD* | 0,307 ± 0,025 (145,8 s) | 0,573 ± 0,025 (140,5 s) | 0,600 ± 0,000 (137,6 s) |
| Push-T h=25 | 0,900 ± 0,033 (113,0 s) | 0,900 ± 0,059 (111,9 s) | 0,887 ± 0,057 (111,3 s) |
| Push-T h=50* | 0,447 ± 0,074 (206,8 s) | 0,593 ± 0,074 (194,1 s) | 0,613 ± 0,068 (180,1 s) |
| OGBench-Cube h=25 | 0,680 ± 0,082 (160,5 s) | 0,767 ± 0,025 (155,6 s) | 0,760 ± 0,075 (154,2 s) |
| OGBench-Cube h=50* | 0,547 ± 0,111 (219,9 s) | 0,647 ± 0,041 (204,1 s) | 0,660 ± 0,082 (198,8 s) |
| Media macro 7 splits | 0,615 | 0,782 | 0,789 (+17,3 pp vs L2) |
| Media 4 splits duros* | 0,468 | 0,702 | 0,718 (gana 4/4) |

Escalado del criterio (RTX 5060 Ti, B=1, S=300, T=5):

| Metodo | Latencia | Memoria |
|---|---|---|
| LeWM-L2 | 0,024 ms | 0,000 MB |
| Max-CQ-LeWM | 0,654 ms constante | 1,42 MB constante |
| NGC (M = 65.536, cacheado) | 4,22 ms (6,5x mas lento) | 57,33 MB (40,4x RAM) |
| NGC (M = 65.536, Dijkstra en frio) | 140,26 ms (214x mas lento) | 57,33 MB |

Ablaciones OFAT en Push-T h=50 (3 semillas): Full 0,613 ± 0,068; `ablat_sym` 0,627 ± 0,050; `ablat_nohn` 0,613 ± 0,034; `ablat_nolb` 0,600 ± 0,043; `ablat_nocons` 0,593 ± 0,052.

## Requisitos de hardware

- VRAM estimada para inferencia: la cabeza anade 371.842 parametros y 1,42 MB constantes de memoria de criterio; el backbone LeWorldModel congelado no publica requisitos en la informacion disponible.
- GPU recomendadas: los benchmarks se ejecutaron en una RTX 5060 Ti, por lo que una GPU de consumo de gama media es suficiente para el criterio de planificacion.
- Cabe en GPU de consumo: si, segun los datos de la RTX 5060 Ti.
- Opciones de despliegue: carga directa con `huggingface_hub` + `safetensors.torch.load_file` y la clase `IQEHead` de `jepa_forge.models.q_lewm`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a world models de robotica).
- Latencia y throughput: 0,654 ms por evaluacion de criterio con B=1, S=300, T=5 en RTX 5060 Ti; tiempos totales de planificacion entre 101,8 s y 198,8 s segun split.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exito medio (7 splits) | Exito 4 splits duros | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Max-CQ-LeWM | +371.842 sobre backbone congelado | No disponible | 0,789 | 0,718 | MIT | Hugging Face `metazero/max-cq-lewm` |
| LeWM-L2 | Backbone LeWorldModel | No disponible | 0,615 | 0,468 | No disponible | `lucas-maes/le-wm` / `quentinll/lewm` |
| NGC | No disponible | No disponible | 0,782 | 0,702 | No disponible | Paper arXiv:2610.25013 |

Max-CQ-LeWM iguala o supera a NGC en exito con un coste de criterio O(1) frente a O(M), y supera ampliamente a LeWM-L2 en horizonte largo y OOD.

## Limitaciones y advertencias

- En Push-T h=50 (±0,068) y OGBench-Cube h=50 (±0,082) la varianza multi-semilla se solapa con diferencias de +1,3 a +2,0 pp frente a NGC, por lo que la ventaja en esos splits no es concluyente.
- Desplazamientos severos de dominio visual o de textura (Push-T OOD) colapsan el encoder de pixeles congelado antes de evaluar el coste de planificacion (0,00 de exito para LeWM-L2 y NGC).
- La cabeza depende de un backbone LeWorldModel congelado; no es un modelo autonomo ni genera texto, codigo o conversacion.
- La simetrizacion de la cabeza no aporta mejoria medible; el rendimiento depende de `max(L2, q)`, `r_knn90` y `L_cons`.
- Licencia MIT: uso comercial permitido, pero el backbone subyacente tiene su propia licencia no detallada en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez de produccion no demostrada.
- No se dispone de datos de sesgo, alucinacion o cobertura idiomatica porque el modelo no es linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/metazero/max-cq-lewm
- GitHub: https://github.com/metazero-dev/jepa-forge
- Perfil del autor en Hugging Face: https://huggingface.co/metazero
- Dataset de evaluacion: https://huggingface.co/datasets/metazero/max-cq-lewm-eval
- Paper tecnico (Markdown): https://github.com/metazero-dev/jepa-forge/blob/main/paper/max_cq_lewm.md
- Paper LeWorldModel: arXiv:2603.19312
- Paper NGC: arXiv:2610.25013
- Paper IQE (Wang e Isola, 2022): NeurIPS NeurReps Workshop Proceedings Track
- Dataset de entrenamiento: https://huggingface.co/datasets/quentinll/lewm
