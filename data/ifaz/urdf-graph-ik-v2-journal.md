# iFaz/urdf-graph-ik-v2-journal

## Resumen
URDF-conditioned Graph IK es un modelo de cinemática inversa (IK) aprendida que toma el URDF de un brazo robótico como grafo cinemático y resuelve el problema de cinemática inversa sin necesitar el estado articular previo. Lo desarrolla el usuario iFaz y se publica en Hugging Face bajo el identificador `iFaz/urdf-graph-ik-v2-journal`, con la librería PyTorch y etiquetas de robótica, grafos neuronales y URDF.

El modelo aborda dos limitaciones clásicas de la IK en robótica: la dependencia de una semilla o estado articular anterior (que provoca fallos en configuraciones singulares) y la necesidad de reentrenar o calibrar por robot. Al condicionar la red sobre la estructura del grafo cinemático extraída del URDF, el sistema generaliza a brazos no vistos durante el entrenamiento, con una tasa de éxito estricta del 97,11 % en robots no vistos según los resultados publicados por el autor.

El repositorio ocupa 0,5 GB e incluye múltiples experimentos (`main_s0` a `main_s2`, `main_sf_s0` a `main_sf_s2`, ablaciones y experimentos leave-one-robot-out sobre IRB2400, IRB5400, IRB6640 y KR16-2), cada uno con `model.pt`, `config.json`, `metrics.json`, tablas CSV/Markdown/LaTeX y vídeos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network condicionada por URDF (grafo cinemático) con refiner |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), acompañado de `config.json` |

## Arquitectura y entrenamiento
El modelo es una red neuronal sobre grafos que consume el URDF del robot como grafo cinemático: los enlaces y articulaciones se codifican como nodos y aristas, y la red produce una propuesta de configuración articular que después pasa por un módulo refiner. El pipeline completo (`full`) combina propuestas y refinamiento, y se evalúa por separado frente a `net_only`, `proposals_only` y `refiner_only` en la tabla de baselines del autor.

El entrenamiento emplea datos sintéticos, según se deduce de las ablaciones `abl_no_synthetic_sf_s0` y `abl_no_text_sf_s0`, que desactivan respectivamente el uso de datos sintéticos y de información textual. También se realizan experimentos leave-one-robot-out (`loro_irb2400_sf_s0`, `loro_irb5400_sf_s0`, `loro_irb6640_sf_s0`, `loro_kr16_2_sf_s0`) para medir la generalización a robots no vistos. El número de tokens, la composición exacta del dataset y la existencia de RLHF/DPO no están disponibles (no aplica en un modelo de robótica).

## Capacidades
- Cinemática inversa aprendida a partir del URDF como grafo cinemático.
- Generalización a brazos robóticos no vistos durante el entrenamiento (tasa de éxito estricta publicada del 97,11 % en `unseen robots`).
- Resolución de IK sin requerir estado articular previo (sin semilla).
- Combinación de propuestas y refinamiento en un pipeline de dos etapas.
- Evaluación por lotes con métricas de posición (mm) y rotación (grados).
- Soporte multilingüe, tool calling, agentes y visión: no aplica / no disponible (modelo no lingüístico).

## Casos de uso
- Planificación de movimiento en brazos colaborativos: el modelo resuelve IK para configuraciones objetivo sin depender de una semilla previa, lo que simplifica la integración en planificadores que no mantienen estado articular.
- Despliegue en celdas con brazos industriales heterogéneos: al generalizar a robots no vistos (IRB2400, IRB5400, IRB6640, KR16-2 en los experimentos LORO), permite reutilizar el mismo modelo en flotas con distintos fabricantes.
- Control en lazo cerrado de bajo coste: la latencia publicada de 0,91 ms por consulta en el pipeline completo lo hace apto para control a frecuencias de kHz en comparación con pybullet_ik (25-31 ms) o ikpy (43-57 ms).
- Sustitución de solvers numéricos en entornos embebidos: el pipeline `ours_full` reduce el tiempo de consulta frente a trac_ik manteniendo una tasa de éxito estricta comparable (97,83 % frente a 99,08 % en robots no vistos).
- Investigación en generalización de IK: las ablaciones y experimentos LORO permiten reproducir estudios sobre el efecto de datos sintéticos y representación textual del URDF.
- Prototipado de robots nuevos: dado un URDF nuevo, el modelo puede resolver IK sin reentrenamiento, acelerando la puesta en marcha de prototipos en laboratorio.

## Benchmarks y rendimiento
Resultados publicados por el autor, en conjuntos vistos y no vistos (pipeline completo `ours_full` frente a baselines).

| Conjunto | Metodo | succ_std | pos_mm_med | ms/query |
|---|---|---|---|---|
| seen robots | ours_full | 0,9917 | 1,49e-05 | 0,9079 |
| seen robots | dls_multistart_9 | 0,9625 | 2,985e-05 | 0,2572 |
| seen robots | pybullet_ik | 0,975 | 0,0001686 | 25,34 |
| seen robots | ikpy | 0,86 | 8,429e-05 | 42,95 |
| seen robots | trac_ik | 0,9983 | 0,0003282 | 0,8173 |
| seen-robot variants | ours_full | 0,9842 | 1,923e-05 | 0,9094 |
| seen-robot variants | trac_ik | 0,9958 | 0,0003032 | 0,8176 |
| unseen robots | ours_full | 0,9783 | 2,98e-05 | 0,9098 |
| unseen robots | dls_multistart_9 | 0,9575 | 4,47e-05 | 0,2575 |
| unseen robots | pybullet_ik | 0,98 | 0,0001788 | 28,01 |
| unseen robots | ikpy | 0,8925 | 8,677e-05 | 47,3 |
| unseen robots | trac_ik | 0,9908 | 0,0004934 | 1,032 |
| unseen-robot variants | ours_full | 0,9733 | 2,807e-05 | 0,9102 |
| unseen-robot variants | trac_ik | 0,9875 | 0,0003734 | 1,031 |

En la tabla de resultados principales, el pipeline `full` alcanza `pos_mm_med = 2,98e-05 ± 0 mm` y `succ_std = 0,9711 ± 0,0027` en robots no vistos, mientras que `net` aislado baja a 0,257. La combinación de red y refiner es, por tanto, la que sostiene el rendimiento en generalización.

## Requisitos de hardware
- VRAM estimada: no disponible (el tamaño del repo es 0,5 GB, pero no se publica el desglose entre pesos y vídeos/tablas).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se especifica el tamaño del modelo ni el uso de CUDA.
- Opciones de despliegue: inferencia PyTorch nativa (`.pt` + `config.json`); no se documenta exportación a ONNX, TensorRT, GGUF ni motor de serving dedicado.
- Latencia publicada: 0,9079 ms por consulta en `ours_full` (seen robots), frente a 25,34 ms de pybullet_ik y 42,95 ms de ikpy.

## Comparativa con modelos similares

| Modelo | Tipo | succ_std (seen) | succ_std (unseen) | ms/query (seen) | Licencia |
|---|---|---|---|---|---|
| URDF-conditioned Graph IK (ours_full) | GNN sobre URDF + refiner | 0,9917 | 0,9783 | 0,908 | no disponible |
| trac_ik | Solver numérico C++ | 0,9983 | 0,9908 | 0,817 | no disponible en la información |
| dls_multistart_9 | Solver numérico multistart | 0,9625 | 0,9575 | 0,257 | no disponible en la información |
| pybullet_ik | Solver numérico | 0,975 | 0,98 | 25,34 | no disponible en la información |
| ikpy | Librería Python IK | 0,86 | 0,8925 | 42,95 | no disponible en la información |

La ventaja diferencial frente a los solvers numéricos es la generalización sin semilla previa y a robots no vistos; trac_ik mantiene un `succ_std` ligeramente superior en ambos conjuntos, pero requiere inicialización y calibración por robot.

## Limitaciones y advertencias
- El modelo no incluye estado articular previo; en tareas que requieren continuidad de movimiento (evitar saltos entre configuraciones), esto puede ser una limitación, ya que no se documenta control de continuidad temporal.
- La tasa de éxito estricta en robots no vistos (97,11 %) es inferior a la de robots vistos (99,02 %), y el error de posición mediano en no vistos es 2,98e-05 mm frente a 1,607e-05 mm en vistos.
- No se publica licencia, por lo que el uso comercial queda sin cobertura legal clara hasta que el autor la especifique.
- No se han documentado sesgos ni riesgos de alucinación en el sentido de modelos generativos, pero los datos sintéticos de entrenamiento pueden introducir sesgos hacia ciertas morfologías (los robots evaluados son IRB y KUKA, fundamentalmente brazos industriales).
- No se dispone de información sobre el tamaño de parámetros, requisitos de VRAM ni compatibilidad con aceleradores específicos (TensorRT, ONNX), lo que limita la planificación de despliegue en producción.
- El repo ocupa 0,5 GB principalmente por vídeos y tablas de los experimentos, no necesariamente por el tamaño de los pesos; conviene inspeccionar cada `experiments/<name>/model.pt` antes de desplegar.
- Las métricas se publican con múltiples semillas (±), pero no se describe el número exacto de episodios de evaluación ni los criterios de éxito (`succ_strict`, `succ_std`, `succ_loose`).

## Enlaces
- Hugging Face: https://huggingface.co/iFaz/urdf-graph-ik-v2-journal
