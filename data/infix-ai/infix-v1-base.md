# InfiX-ai/InfiX-V1-base

## Resumen

InfiX-V1-base es el modelo base preentrenado de la familia InfiX-V1, un modelo de lenguaje con arquitectura de mezcla de expertos (MoE) desarrollado por InfiX-ai. Cuenta con 209.000 millones de parametros totales y 14.000 millones activados por token, y ha sido preentrenado sobre 13,36 billones de tokens en chino e ingles. Su proposito es servir como punto de partida para preentrenamiento continuado, adaptacion de dominio e investigacion de post-entrenamiento.

La principal innovacion del modelo es el paradigma de entrenamiento PACE (Progressive Adaptive Cognitive Expansion), que combina crecimiento progresivo del modelo (InfiGrow), co-escalado de datos y modelo (InfiCoScale) y un balanceador de carga consciente de la comunicacion (InfiEPFlow). El modelo se construyo a partir de cuatro pasos de crecimiento partiendo de un modelo mas pequeno, lo que reduce el coste computacional frente a entrenar directamente a tamano final.

La arquitectura emplea atencion hibrida con sumideros de atencion aprendibles, 288 expertos enrutados con 13 activos por token, decodificacion especulativa DFlash2 y una ventana de contexto que el autor describe con datos de entrenamiento de contexto largo en la fase de mid-training. Se distribuye bajo licencia MIT en formato safetensors para la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (sliding-window attention + full attention) y sumideros de atencion aprendibles |
| Parametros totales | 209.000 millones (210.619.581.312 segun safetensors) |
| Parametros activos | 14.000 millones por token |
| Longitud de contexto | no disponible (se menciona entrenamiento con datos de contexto largo en mid-training, sin cifra concreta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino e ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

InfiX-V1-base es un transformer MoE de 42 capas organizadas en 10 bloques hibridos, cada uno compuesto por tres capas de atencion de ventana deslizante (SWA) seguidas de una capa de atencion completa (FA), con una ventana de 512 tokens. Cada capa incorpora un sumidero de atencion aprendible que mantiene accesibles los primeros tokens cuando quedan fuera de la ventana y estabiliza el entrenamiento. Las capas SWA tienen mas cabezas y mayor dimension de cabeza que las FA para compensar la perdida de alcance. La capa MoE es de grano fino: 288 expertos enrutados con 13 activos por token mas un experto compartido, con la primera capa densa, y balanceo de carga mediante estrategia de sesgo sin perdida auxiliar combinada con una pequena perdida de balance por secuencia.

El entrenamiento sigue el paradigma PACE. InfiGrow realiza cuatro pasos de crecimiento durante el preentrenamiento (mas expertos activados, apilado de capas, expansion de expertos enrutados duplicando expertos calientes con ruido y un nuevo aumento de expertos activados); cada paso parte de un modelo mas pequeno ya convergido, y solo un paso de crecimiento en profundidad alcanza la misma perdida con aproximadamente un 20 % menos de computo que entrenar a tamano fijo. InfiCoScale ajusta los datos en cada paso: los crecimientos en anchura incorporan datos de cola larga ricos en conocimiento y los crecimientos en profundidad incorporan matematicas y codigo mas complejos, con transiciones interpoladas. InfiEPFlow es un balanceador de carga en linea para paralelismo de expertos que reduce el trafico de comunicacion entre un 30 % y un 50 % y mejora la eficiencia de entrenamiento mas de un 8 % frente al balanceo forzado. El corpus total es de 13,36 billones de tokens filtrados y deduplicados en chino e ingles (web, codigo, matematicas, libros y articulos academicos), con mid-training que anade datos reescritos densos en conocimiento, datos de ingenieria de software agentica y datos de contexto largo. La decodificacion especulativa DFlash2 usa un borrador de 5 capas que genera un bloque de 7 tokens candidatos en una sola pasada, verificados en paralelo por el modelo principal.

## Capacidades

- Generacion de texto en chino e ingles.
- Razonamiento multi-paso, reforzado por las fases de crecimiento en profundidad con datos de matematicas y codigo.
- Generacion y comprension de codigo, incluyendo datos de ingenieria de software agentica en mid-training.
- Razonamiento matematico.
- Capacidad de contexto largo (entrenado con datos de contexto largo en mid-training; longitud exacta no disponible).
- Modelo base sin post-entrenamiento: no se documenta soporte nativo de tool calling ni de function calling.
- No se documentan capacidades de vision ni audio.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Preentrenamiento continuado: el modelo esta disenado explicitamente como base para continued pre-training; un equipo puede partir de los pesos y seguir entrenando con datos propios de dominio para especializarlo.
- Adaptacion de dominio: ajuste fino supervisado sobre corpus sectoriales (legal, medico, financiero) aprovechando la base bilingue chino-ingles y los 209.000 millones de parametros totales.
- Investigacion de post-entrenamiento: servir de punto de partida para experimentos de RLHF, DPO o destilacion, dado que es un checkpoint base sin alinear.
- Generacion de codigo en pipelines internos: su entrenamiento con datos de codigo y de ingenieria de software agentica lo hace adecuado para tareas de completado y sintesis de codigo tras el ajuste correspondiente.
- Razonamiento matematico asistido: util como base para sistemas de resolucion de problemas matematicos tras post-entrenamiento, gracias a los datos de matematicas complejas introducidos en las fases de crecimiento en profundidad.
- Procesamiento de documentos largos bilingues: el entrenamiento con datos de contexto largo permite abordar resumenes y extraccion sobre documentos extensos en chino e ingles, previa validacion de la ventana efectiva.
- Servicio de generacion de texto en produccion: con licencia MIT y pesos safetensors, puede desplegarse en infraestructura propia para tareas generativas generales una vez ajustado.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de benchmarks en la model card, pero la informacion disponible en esta ficha solo incluye la cabecera de la tabla (con InfiX-V1 como columna destacada) y no los valores numericos de las filas. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que, con computo equiparable, InfiX-V1-base ofrece aproximadamente 8 veces la "inteligencia por computo" del siguiente modelo mas eficiente comparado, y que iguala o supera a modelos base varias veces mayores, pero no se dispone de las cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 209.000 millones de parametros totales, en precision completa (BF16) se necesitan aproximadamente 418 GB solo para los pesos, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, alrededor de 210 GB; en 4 bits, alrededor de 105 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: para BF16 se requiere un nodo multi-GPU (por ejemplo, 8x H100 de 80 GB o 8x A100 de 80 GB). Para cuantizacion de 4 bits podria caber en configuraciones de 2-4 GPU de 80 GB, segun el backend.
- GPU de consumo: no cabe en GPU de consumo individual (RTX 4090 de 24 GB) ni en configuraciones de 2-4 tarjetas de consumo, dado el tamano total de los pesos incluso en 4 bits.
- Opciones de despliegue: al ser un MoE de gran tamano con codigo personalizado (custom_code) en transformers, los backends mas adecuados son vLLM y TGI para servicio multi-GPU; llama.cpp y Ollama no estan confirmados para esta arquitectura. La decodificacion especulativa DFlash2 requeriria soporte especifico del backend.
- Latencia y throughput: no disponibles. Los 14.000 millones de parametros activos por token reducen el coste de computo por token frente a un modelo denso de 209.000 millones, pero el autor no publica cifras de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos de referencia citados por el autor, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan los atributos conocidos con modelos MoE de categoria similar (cifras de terceros segun conocimiento general, no verificadas en la informacion proporcionada):

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InfiX-V1-base | 209.000 M | 14.000 M | no disponible | MIT | Hugging Face |
| Alternativas MoE de escala comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa fiable con alternativas concretas; el autor menciona comparaciones con modelos base varias veces mayores pero no detalla cuales ni con que resultados numericos en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base sin post-entrenamiento ni alineacion: no esta disenado para uso directo en produccion conversacional sin ajuste fino y alineacion previos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones.
- Sesgos conocidos: no documentados por el autor; al entrenarse con datos web en chino e ingles, es esperable que herede sesgos de esas fuentes.
- Idiomas: solo se documenta chino e ingles; el rendimiento en castellano no esta garantizado.
- Longitud de contexto: no se publica la cifra exacta, lo que dificulta planificar cargas de trabajo con documentos largos.
- Licencia MIT: permite uso comercial, pero el modelo base requiere trabajo adicional de ajuste y evaluacion antes de desplegarse.
- Requiere codigo personalizado (custom_code) en transformers, lo que puede complicar la integracion con backends de inferencia estandar.
- El requisito de hardware (multi-GPU de 80 GB) limita su uso a organizaciones con infraestructura significativa.
- No se documentan tecnicas de seguridad, filtrado de salidas ni evaluaciones de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/InfiX-ai/InfiX-V1-base
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.41324
