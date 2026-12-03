# brendanchatt/plato-maps

## Resumen

`brendanchatt/plato-maps` no es un modelo de lenguaje, sino una coleccion de mapas de alineacion de representaciones precalculados para transferir estados ocultos entre modelos LLM. Concretamente, el repositorio contiene un unico artefacto (`map.safetensors`, tambien publicado como `distilgpt2_l3_to_gpt2_l6.safetensors`) que implementa una transformacion ortogonal de Procrustes en forma cerrada, acompanada de un factor de escala global, para traducir activaciones de la capa 3 de `distilgpt2` al espacio de representacion de la capa 6 de `gpt2`.

El trabajo se inspira en la investigacion "Plato's Key" de Hazy Research (Vivien Cheng, Jerry Liu, Morris Yau y Chris Re, noviembre de 2026), aunque se trata de una coleccion independiente y no oficial. Su proposito es permitir la transferencia de informacion entre modelos de forma interpretable y sin reentrenamiento: dado un estado oculto del modelo donante, el mapa produce un vector en el espacio del receptor que puede inyectarse en su forward pass.

La relevancia actual es doble: por un lado, demuestra que ciertas representaciones internas de LLMs distintos son alineables linealmente con alta fidelidad (R² = 0,9783, similitud coseno = 0,9971 en el ajuste); por otro, ofrece un ejemplo reproducible de edicion de hechos (fact swapping) verificado, en el que el receptor `gpt2` pasa de predecir "Berlin" con un 28,34% de probabilidad a predecir "Paris" con un 62,24% tras la inyeccion. El paquete pesa 0,0 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapa lineal ortogonal (Procrustes en forma cerrada) con escala global; no es un modelo neuronal |
| Parametros totales | No disponible (matriz de 768 × 768 mas escalar de escala; el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (opera sobre estados ocultos individuales, no sobre secuencias) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en `float32` |
| Idiomas soportados | No disponible (el mapa es independiente del idioma; los modelos donante y receptor son `distilgpt2` y `gpt2`, entrenados principalmente en ingles) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (con metadatos de procedencia completos); ajuste interno en `float64` mediante SVD delgada |

## Arquitectura y entrenamiento

El artefacto no entrena una red neuronal: ajusta una transformacion ortogonal `R` y un factor de escala `s` que minimizan el error de reconstruccion entre estados ocultos del donante y del receptor. El ajuste se realiza en forma cerrada mediante una SVD delgada en `float64` sobre pares de activaciones, y el resultado se serializa en `float32` dentro de un fichero `.safetensors` que incluye metadatos de procedencia (modelos, capas, dimension, escala, R² y similitud coseno). El mapa concreto disponible conecta `distilgpt2` capa 3 (768 dimensiones) con `gpt2` capa 6 (768 dimensiones), con escala `s = 1,333`.

El ajuste se realizo sobre 210 prompts de entidades reservados para validacion, excluyendo estrictamente Alemania, Berlin, Francia y Paris. Esta exclusion es relevante porque permite evaluar la generalizacion del mapa en el experimento de fact swap sin fuga de datos. La innovacion tecnica principal es la simplicidad: una transformacion lineal global basta para alinear representaciones entre dos modelos con arquitecturas y tokenizadores distintos, lo que abre la puerta a tecnicas de interpretabilidad cruzada, edicion de conocimiento e inyeccion de capacidades sin reentrenamiento.

## Capacidades

- Transferencia de representaciones entre modelos: traduce un estado oculto del donante (`distilgpt2`, capa 3) al espacio del receptor (`gpt2`, capa 6) mediante `z_recipient = key_map(z_donor)`.
- Edicion de hechos verificada: el demo `germany_paris_demo.py` demuestra que la inyeccion del estado del donante cambia la prediccion del receptor de "Berlin" a "Paris".
- Integracion con la libreria `plato-maps` (PyPI): carga directa desde el Hub con `Map.from_hub(...)` y acceso a metadatos de procedencia.
- Interpretabilidad mecanistica: facilita el estudio de correspondencias entre capas y espacios latentes de modelos distintos.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso por si mismo; es un componente auxiliar que se combina con los modelos donante y receptor.
- Capacidades multilingues: no disponibles (heredadas de `distilgpt2`/`gpt2`, esencialmente ingles).

## Casos de uso

- Edicion de conocimiento en produccion: inyectar un estado oculto de un modelo donante en un receptor para corregir o sustituir un hecho sin reentrenar, como en el ejemplo Alemania → Paris; util para actualizar datos factuales en asistentes desplegados.
- Investigacion en interpretabilidad comparada: estudiar que capas y dimensiones de dos LLM codifican la misma informacion semantica, usando el mapa como sonda lineal entre espacios latentes.
- Destilacion ligera de capacidades: transferir representaciones de un modelo mayor (`distilgpt2`) a uno base (`gpt2`) para mejorar tareas concretas sin coste de entrenamiento completo.
- Evaluacion de robustez y fidelidad de alineaciones: reproducir el experimento con prompts reservados para medir R² y similitud coseno en nuevos pares de capas o modelos.
- Ensenanza y divulgacion: el demo reproducible y el paquete en PyPI permiten ilustrar conceptos de alineacion de representaciones y Procrustes en cursos o talleres.
- Base para pipelines de transferencia multi-modelo: extender la coleccion con nuevos mapas (otros pares de modelos o capas) manteniendo el mismo formato `safetensors` y metadatos de procedencia.
- Auditoria de sesgos factuales: comparar las distribuciones de next-token antes y despues de la inyeccion para detectar que hechos son mas o menos manipulables.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fit R² (distilgpt2 L3 → gpt2 L6) | 0,9783 |
| Similitud coseno | 0,9971 |
| Escala global (s) | 1,333 |
| Dimension | 768 → 768 |
| Prompts de ajuste/validacion | 210 (excluyendo Alemania, Berlin, Francia y Paris) |

Resultados del demo de fact swap en `gpt2` (top-5 next tokens):

| Token | Baseline | Tras el swap |
|---|---|---|
| Berlin | 28,34% | — |
| Dresden | 11,10% | — |
| Frankfurt | 10,43% | — |
| Munich | 9,80% | — |
| Hamburg | 8,12% | — |
| Paris | — | 62,24% |
| Marse | — | 10,16% |
| Nice | — | 2,27% |
| Saint | — | 1,88% |
| Lyon | — | 1,77% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el artefacto no es un modelo generativo evaluable con esas pruebas.

## Requisitos de hardware

- VRAM estimada para el mapa: despreciable (matriz de 768 × 768 en `float32`, unos pocos MB); el coste real lo determina el forward pass de `distilgpt2` y `gpt2`.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o incluso CPU es suficiente para ejecutar el demo, dado el tamano de los modelos implicados (~82M y ~124M parametros respectivamente).
- Cabe en cualquier GPU consumer y en CPU; no requiere A100 ni H100.
- Opciones de despliegue: `plato-maps` con extra `[transformers]` (`pip install "plato-maps[transformers]"`), integrable en pipelines de PyTorch/Transformers; no aplica vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia y throughput: no disponibles de forma oficial; por el tamano de los modelos, la inferencia es de milisegundos en GPU consumer.

## Comparativa con modelos similares

| Artefacto | Tipo | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|
| `brendanchatt/plato-maps` | Mapa Procrustes precalculado (distilgpt2 L3 → gpt2 L6) | 768 → 768 | MIT | Hugging Face + PyPI |
| Plato's Key (Hazy Research) | Metodo de investigacion original (no publicado como artefacto en la informacion disponible) | No disponible | No disponible | Blog de investigacion |
| Mapas Procrustes genericos (implementaciones ad hoc) | Transformacion lineal ajustada por el usuario | Variable | Variable | No disponible |

No se dispone de informacion sobre otros repositorios de mapas precalculados comparables; la comparativa se limita al trabajo original de Hazy Research y a implementaciones genericas.

## Limitaciones y advertencias

- Cobertura minima: solo existe un mapa publicado (`distilgpt2` capa 3 → `gpt2` capa 6); no cubre otros pares de modelos, capas ni dimensiones.
- Dependencia de los modelos base: el mapa solo es valido para las versiones y tokenizadores exactos de `distilgpt2` y `gpt2`; cambios en los checkpoints pueden invalidarlo.
- Generalizacion limitada: el ajuste se realizo sobre 210 prompts de entidades; el rendimiento en dominios muy distintos (codigo, matematicas, textos largos) no esta documentado.
- Riesgo de alucinacion inducida: la inyeccion de estados puede forzar predicciones incorrectas; el demo muestra como "Paris" pasa a dominar, lo que ilustra el potencial de manipulacion factual.
- Sesgos heredados: cualquier sesgo de `distilgpt2` y `gpt2` (entrenados principalmente en ingles) se propaga a traves de las representaciones transferidas.
- Limitaciones de idioma: no hay soporte multilingue documentado; los modelos base estan orientados al ingles.
- Restricciones de licencia: MIT permite uso comercial, pero el aviso indica que es una coleccion no oficial inspirada en Hazy Research; conviene revisar los terminos de los modelos base (`distilgpt2` y `gpt2` tienen sus propias licencias).
- Caveat para produccion: es un artefacto de investigacion con 0 descargas y 1 like; no hay garantias de mantenimiento, soporte ni estabilidad de API.
- No es un modelo generativo: no debe evaluarse con benchmarks de LLM ni usarse como sustituto de un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/brendanchatt/plato-maps
- Libreria en PyPI: https://pypi.org/project/plato-maps/
- Codigo y documentacion (GitHub): https://github.com/brendanchatt/plato-maps
- Investigacion original (Plato's Key, Hazy Research): https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key
- Demo de fact swap: `examples/germany_paris_demo.py` en el repositorio de GitHub
