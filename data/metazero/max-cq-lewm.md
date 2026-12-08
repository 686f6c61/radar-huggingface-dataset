# metazero/max-cq-lewm

## Resumen

Max-CQ-LeWM es una cabeza de planificación cuasimétrica conservadora y libre de grafos, denominada q_psi SN-IQE, que se acopla sobre un backbone LeWorldModel congelado (lucas-maes/le-wm / quentinll/lewm). Lo desarrolla metazero (metazero-dev) dentro del proyecto jepa-forge, y su objetivo es sustituir los bancos de soporte y los grafos k-NN que los métodos de planificación en el espacio latente necesitan en tiempo de inferencia por un criterio de coste paramétrico de coste constante. La cabeza añade únicamente 371.842 parámetros (+2,06 %) al modelo base y mantiene las ventanas de contexto y la arquitectura del backbone intactas.

El modelo resuelve un problema concreto de los world models basados en JEPA para robótica: planificar con control predictivo por modelo (MPC) sobre representaciones latentes requiere una métrica de distancia fiable, y los enfoques previos (LeWM-L2 ambiente o NGC con Dijkstra sobre el grafo latente) escalan mal con el tamaño del dataset y sufren en horizontes largos y en distribución fuera de entrenamiento (OOD). Max-CQ-LeWM aprende una cuasi-métrica asimétrica con normalización espectral y regularización de monotonicidad, de modo que el coste de evaluar el criterio es O(1) en memoria y latencia.

Es relevante ahora porque los resultados reportados por el autor superan tanto a LeWM-L2 como a NGC en los cuatro splits duros (TwoRoom h=50, TwoRoom OOD, Push-T h=50, OGBench-Cube h=50) con tres semillas, y porque reduce el coste del criterio de planificación de 4,22 ms / 57,33 MB (NGC con M=65.536) a 0,654 ms / 1,42 MB constantes. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de planificación cuasimétrica (SN-IQE) sobre backbone LeWorldModel congelado (JEPA) |
| Parametros totales | 371.842 parámetros adicionales de la cabeza; total del backbone no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del backbone LeWorldModel) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (q_head.safetensors) + config.json |
| Dimension latente (iqe_latent_dim) | configurable, valor concreto no disponible |
| Dimension oculta (iqe_hidden_dim) | configurable, valor concreto no disponible |
| Numero de componentes (iqe_num_components) | configurable, valor concreto no disponible |
| Group size (iqe_group_size) | configurable, valor concreto no disponible |
| Normalizacion espectral | sí (use_spectral_norm) |
| Dataset de entrenamiento | quentinll/lewm |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La cabeza q_psi SN-IQE es una red de embedding cuasimétrico por intervalos (Interval Quasimetric Embeddings, Wang e Isola 2022) con normalización espectral, entrenada sobre representaciones latentes de un LeWorldModel congelado. La distancia aprendida es asimétrica por diseño (ratio reverso/directo de 1,968 ± 0,029 en el modelo completo) y se combina con la distancia L2 ambiente mediante un operador max(L2, q), lo que el autor describe como "despliegue métrico de la desigualdad triangular" con normalización espectral. El entrenamiento usa negativos duros y una regularización de consistencia L_cons sobre puntos fuera de la variedad, además de una preservación de bola local basada en r_knn90.

Según las ablaciones OFAT del autor sobre Push-T h=50 con tres semillas, los factores causales dominantes son el despliegue métrico max(L2, q) con normalización espectral, la preservación de bola local r_knn90 y la regularización de monotonicidad L_cons; la simetrización explícita (ablat_sym) rinde dentro del ruido (0,627 frente a 0,613 del modelo completo). El número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada. El modelo se entrena por semilla (el quickstart referencia el checkpoint max-cq-lewm-pusht-s42).

## Capacidades

- Planificación en espacio latente para control predictivo por modelo (MPC) en tareas de robótica basadas en píxeles.
- Evaluación de un criterio de coste cuasimétrico con coste O(1) en latencia y memoria, independiente del tamaño del dataset.
- Planificación en horizontes largos (h=25 y h=50) y en distribución fuera de entrenamiento (OOD) sobre los entornos TwoRoom, Push-T y OGBench-Cube.
- Eliminación de bancos de soporte y grafos k-NN en tiempo de inferencia, lo que evita la construcción de estructuras auxiliares.
- Integración con el bucle de planificación CEM de horizonte de recurrencia de 5 pasos (5-step receding-horizon CEM) según las ablaciones del autor.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento textual: es un componente de planificación para robótica, no un modelo de lenguaje.

## Casos de uso

- Planificación de manipulación robótica con Push-T: la cabeza evalúa el coste cuasimétrico entre el estado latente actual y el objetivo en cada iteración de CEM, sustituyendo el cálculo de distancias L2 ambiente que rinde 0,447 ± 0,074 en h=50 frente a 0,613 ± 0,068 del modelo propuesto.
- Navegación en entornos de dos habitaciones (TwoRoom): con h=50 y OOD, el criterio O(1) permite planificar sin reconstruir el grafo k-NN en cada episodio, lo que reduce el tiempo de 197,2 s (LeWM-L2) a 116,1 s.
- Despliegue en robots con recursos limitados: al requerir 0,654 ms y 1,42 MB constantes en una RTX 5060 Ti, el criterio cabe en hardware de consumo y no crece con el dataset, a diferencia de NGC (57,33 MB y 140,26 ms en frío con M=65.536).
- Benchmarking de world models: sirve como criterio de planificación de referencia para comparar backbones JEPA sobre los splits TwoRoom, Push-T y OGBench-Cube con semillas 42, 43 y 44.
- Investigación en métricas latentes: la cabeza es un módulo aislado (IQEHead) que se puede cargar por separado y acoplar a otros backbones LeWorldModel congelados para estudiar el efecto de la cuasi-métrica en la planificación.
- Control predictivo en producción con requisitos de latencia estables: al ser O(1) en memoria, el criterio evita picos de RAM asociados a la caché del grafo y facilita el despliegue en bucles de control de tiempo real.
- Evaluación de robustez OOD: el modelo permite medir la degradación del criterio bajo cambios de textura o dominio visual, aunque en ese escenario el encoder congelado colapsa antes de evaluar el coste (ver limitaciones).

## Benchmarks y rendimiento

Resultados reportados por el autor con semillas 42, 43 y 44 (media ± desviación típica). Éxito (tiempo en segundos):

| Split | LeWM-L2 | NGC | Max-CQ-LeWM |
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

| Método | Latencia | Memoria |
|---|---|---|
| LeWM-L2 | 0,024 ms | 0,000 MB |
| Max-CQ-LeWM | 0,654 ms constante | 1,42 MB constante |
| NGC (M=65.536) | 4,22 ms en caché; 140,26 ms en frío (Dijkstra) | 57,33 MB |

Ablaciones OFAT en Push-T h=50 (3 semillas):

| Variante | Éxito | asym_q (rev/fwd) | d_min_ratio σ=0,5 (frac<0,95) |
|---|---|---|---|
| Max-CQ-LeWM completo | 0,613 ± 0,068 | 1,968 ± 0,029 | 0,912 (0,010) |
| ablat_sym | 0,627 ± 0,050 | 1,000 | 0,828 (0,157) |
| ablat_nohn | 0,613 ± 0,034 | 1,475 | 0,935 (0,007) |
| ablat_nolb | 0,600 ± 0,043 | — | — |
| ablat_nocons | 0,593 ± 0,052 | 2,071 | 0,539 (0,823) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; la cabeza añade 371.842 parámetros y 1,42 MB de memoria constante en el criterio, por lo que el grueso del coste corresponde al backbone LeWorldModel congelado.
- GPU recomendadas: el autor reporta mediciones en una RTX 5060 Ti; no especifica requisitos mínimos para el backbone.
- Cabe en GPU de consumo: sí, según las mediciones del autor en RTX 5060 Ti para el criterio de planificación.
- Opciones de despliegue: carga mediante huggingface_hub y safetensors.torch con la clase IQEHead de jepa_forge.models.q_lewm. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: 0,654 ms por evaluación del criterio con B=1, S=300, T=5; el throughput agregado no está disponible.
- Almacenamiento: repositorio de 0,0 GB según Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (4 splits duros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Max-CQ-LeWM | Cabeza cuasimétrica sobre LeWM | +371.842 (cabeza) | no disponible | 0,718 | MIT | Hugging Face |
| LeWM-L2 | Backbone LeWM con distancia L2 | no disponible | no disponible | 0,468 | no disponible | lucas-maes/le-wm, quentinll/lewm |
| NGC | Planificación con distancias sobre la variedad latente (arXiv:2610.25013) | no disponible | no disponible | 0,702 | no disponible | no disponible |

## Limitaciones y advertencias

- La varianza multi-semilla en Push-T h=50 (±0,068) y OGBench-Cube h=50 (±0,082) solapa con diferencias de +1,3 a +2,0 pp frente a NGC, por lo que la ventaja en esos splits no es concluyente.
- Cambios severos de dominio visual o textura (Push-T OOD) colapsan el encoder de píxeles congelado antes de evaluar el coste de planificación; el autor reporta 0,00 para LeWM-L2 y NGC en ese escenario.
- El modelo depende del backbone LeWorldModel congelado: no mejora la representación latente ni corrige fallos del encoder.
- No es un modelo de lenguaje: no dispone de capacidades multilingües, de generación de texto ni de tool calling.
- Riesgo de alucinación no aplicable en el sentido lingüístico; el riesgo equivalente es una estimación de distancia errónea fuera de la variedad de entrenamiento, mitigada parcialmente por L_cons.
- Licencia MIT, que permite uso comercial con atribución; conviene revisar las licencias de los backbones LeWM y de las dependencias (jepa-forge).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado y sin evidencia de uso independiente.
- Los checkpoints están organizados por semilla (por ejemplo, max-cq-lewm-pusht-s42); no se documenta un checkpoint único multi-tarea.

## Enlaces

- Hugging Face: https://huggingface.co/metazero/max-cq-lewm
- Repositorio de código: https://github.com/metazero-dev/jepa-forge
- Dataset de evaluación: https://huggingface.co/datasets/metazero/max-cq-lewm-eval
- Space interactivo: https://huggingface.co/spaces/metazero/max-cq-lewm-demo
- Paper técnico: paper/q_lewm.md (en el repositorio de código)
- Backbone LeWorldModel: https://huggingface.co/lucas-maes/le-wm y https://huggingface.co/quentinll/lewm
- Dataset de entrenamiento: https://huggingface.co/datasets/quentinll/lewm
- Paper LeWorldModel: arXiv:2603.19312
- Paper NGC: arXiv:2610.25013
- Paper IQE (Wang e Isola, 2022): Improved Representation of Asymmetrical Distances with Interval Quasimetric Embeddings
