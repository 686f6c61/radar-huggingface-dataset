# argonne/LUMINA

## Resumen

LUMINA es una red neuronal de grafos heterogénea (EHGT, *Enhanced Heterogeneous Graph Transformer*) de 3,8 millones de parámetros desarrollada por Argonne para la predicción rápida y de alta fidelidad de soluciones de flujo de potencia óptimo en corriente alterna (ACOPF). El modelo sustituye al solucionador de optimización tradicional por un *surrogate* que aproxima variables como tensiones, inyecciones de potencia y flujos de línea a partir de la topología y los parámetros de la red eléctrica.

La innovación principal es el tratamiento de la heterogeneidad estructural del sistema eléctrico: buses, generadores, cargas, shunts y líneas de transmisión se codifican como tipos de nodo y arista distintos, con atributos específicos para cada tipo (7 características para buses, 11 para generadores, 9 para líneas AC, 11 para transformadores). Esto permite al modelo generalizar entre topologías de red muy distintas, desde el caso IEEE de 14 buses hasta redes sintéticas de 13.659 buses.

El modelo se entrenó sobre el conjunto de datos OPFData de Google DeepMind, cubriendo 20 configuraciones (casos `opf_ft` y `opf_n1` de 14, 30, 57, 118, 500, 2000, 4661, 6470, 10000 y 13659 buses) con 279.300 muestras por caso. Es relevante porque ofrece una alternativa escalable a los solvers de optimización no lineal, que son computacionalmente costosos en estudios de contingencia N-1 y planificación de red. La licencia Apache 2.0 facilita su uso comercial e integración en herramientas de operación de sistemas de potencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EHGT (Enhanced Heterogeneous Graph Transformer) |
| Parametros totales | 3.817.082 (3,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de grafos, no de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (recomendado), PyTorch checkpoint (`model.pt`) |

## Arquitectura y entrenamiento

LUMINA es una red de grafos heterogénea basada en EHGT que modela el sistema eléctrico como un grafo con múltiples tipos de nodo (bus, generador, carga, shunt, grid) y de arista (`bus→ac_line→bus`, `bus→transformer→bus` y sus versiones reversas). Cada tipo de nodo y arista tiene su propio conjunto de características de entrada y su propio mecanismo de atención, lo que captura la heterogeneidad física de la red. Los atributos de arista se normalizan con escala logarítmica (`edge_attr_scale=0.001`).

El entrenamiento se realizó durante 103 épocas sobre 279.300 muestras por caso, cubriendo 20 configuraciones de red (casos `opf_ft` y `opf_n1` de 14 a 13.659 buses) a partir del dataset OPFData de Google DeepMind. La función de pérdida es un lagrangiano aumentado que incorpora penalizaciones por violación de restricciones y términos lagrangianos, lo que permite equilibrar precisión y factibilidad física. La pérdida de validación final fue 0,012497. El modelo se publica en la versión v0.1.7 con fecha de entrenamiento 2026-12-04.

## Capacidades

- Predicción de soluciones ACOPF: aproxima tensiones, inyecciones de potencia y flujos de línea para redes eléctricas.
- Generalización entre topologías: entrenado en 20 configuraciones de red distintas (14 a 13.659 buses).
- Manejo de contingencias N-1: incluye casos `opf_n1` además de casos de flujo de potencia base (`opf_ft`).
- Codificación de heterogeneidad estructural: distingue buses, generadores, cargas, shunts, líneas AC y transformadores con atributos propios.
- Inferencia por lotes: soporta `DataLoader` con `batch_size` configurable y ejecución por GPU o CPU.
- Predicción de muestra única: API `predict_single` para integración en pipelines.
- Transformación de nodo virtual: soporte opcional para aumento de grafo por muestra (`virtual_node_transform`).
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes; es un modelo numérico de dominio específico.

## Casos de uso

- Estudios de contingencia N-1: el modelo predice el estado de la red tras la pérdida de una línea o transformador en milisegundos, sustituyendo al solver ACOPF en análisis masivos de contingencias donde evaluar cada caso con un solver no lineal sería prohibitivo.
- Planificación de expansión de red: permite evaluar rápidamente el impacto de nuevas líneas o generadores sobre tensiones y flujos, integrando el surrogate en bucles de optimización de inversión.
- Operación en tiempo real: como aproximador de ACOPF, puede servir de soporte a sistemas de gestión de energía (EMS) para estimar puntos de operación factibles con latencia baja.
- Filtrado previo de candidatos: en pipelines de optimización, usar LUMINA para descartar configuraciones con alta probabilidad de violación de restricciones antes de invocar el solver exacto, reduciendo el coste computacional.
- Análisis de sensibilidad y escenarios: generar rápidamente predicciones sobre miles de muestras de demanda y generación para estudiar la robustez de la red.
- Investigación en aprendizaje para sistemas de potencia: servir de baseline o componente en modelos mayores de *grid foundation models*, dado su bajo coste de parámetros y su licencia permisiva.
- Despliegue en entornos con recursos limitados: con 3,8 M de parámetros, cabe en CPU y en GPU de consumo, lo que facilita su uso en laboratorios y entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de validación final (0,012497 con pérdida de lagrangiano aumentado) y remite a una figura `pareto_front.png` con la relación precisión-violación de restricciones entre checkpoints, sin cifras numéricas de MMLU, HumanEval, GSM8K ni métricas equivalentes de ACOPF.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (3,8 M de parámetros ≈ 15 MB de pesos); el repo ocupa 0,5 GB por incluir checkpoint y safetensors.
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 4090, A100, H100; el modelo es tan pequeño que la GPU no es un cuello de botella.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el paquete `lumina-inference`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un GNN).
- Latencia y throughput: no disponibles en la información proporcionada; dependen del tamaño del grafo de entrada y del lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUMINA (argonne) | 3,8 M | no aplica (grafos) | ACOPF surrogate | Apache 2.0 | Hugging Face |
| Solver ACOPF tradicional (p. ej. IPOPT, PowerModels) | no aplica | no aplica | ACOPF exacto | variable (open source) | amplia |
| OPFData (DeepMind) | no aplica (dataset) | no aplica | Dataset ACOPF | MIT | Google Cloud Storage |

No se dispone de información sobre otros modelos GNN comparables de ACOPF en la información proporcionada; la comparativa con alternativas neuronales queda como no disponible.

## Limitaciones y advertencias

- Es un surrogate: las predicciones son aproximaciones y pueden violar restricciones físicas; no sustituyen al solver exacto en decisiones críticas de operación.
- La pérdida de validación (0,012497) solo es comparable entre releases con el mismo tipo de pérdida (lagrangiano aumentado), no con MSE.
- El modelo requiere indicar el `case_name` al cargar, ya que un checkpoint con estadísticas de demanda de varios casos no puede inferir cuál aplicar.
- Los casos de entrenamiento están limitados a las 20 configuraciones listadas; el rendimiento en topologías fuera de esa distribución no está garantizado.
- No dispone de capacidades lingüísticas, de visión ni de agentes; no debe evaluarse con benchmarks de LLM.
- No se documentan sesgos ni limitaciones idiomáticas por ser un modelo numérico de dominio específico.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda citar el trabajo original y el dataset OPFData (MIT) según sus términos.
- La fecha de creación (2026-06-10) y de entrenamiento (2026-12-04) son posteriores a la fecha de actualización (2026-12-05), lo que sugiere posible inconsistencia en los metadatos; conviene verificar la versión antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/argonne/LUMINA
- Repositorio de inferencia: https://github.com/argonne-gridfm/lumina-inference
- Dataset OPFData (DeepMind): https://doi.org/10.48550/arXiv.2406.07234
- OPFData en Google Cloud Storage: https://storage.googleapis.com
- Figura de Pareto de checkpoints: `pareto_front.png` en el repositorio de Hugging Face
