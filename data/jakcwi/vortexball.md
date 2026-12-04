# JakCwi/vortexball

## Resumen

VortexBall es una arquitectura de modelo de lenguaje propuesta por el desarrollador independiente JakCwi que se presenta como un diseno "0-GEMM": elimina por completo las multiplicaciones de matrices densas en la auto-atencion, las capas feed-forward y la proyeccion de vocabulario, sustituyendolas por rotaciones de cuaterniones sobre esferas S³, tablas de busqueda geometricas de coste O(1) y una memoria de documento de tiempo lineal O(T). Segun la model card, opera en aritmetica de coma flotante continua a lo largo de 36 capas con dimension oculta d = 576 y un vocabulario de 50.000 tokens.

El modelo se apoya en tres componentes: un flujo residual sobre (S³)¹⁴⁴ que factoriza el estado oculto en 144 esferas unitarias y explota la estructura del grupo de Lie Sp(1) ≅ SU(2); una memoria de simplex con compuerta (GSM) que reemplaza las FFN densas por tablas de busqueda continuo-dispersas sobre una triangulacion de Freudenthal-Kuhn; y una cabeza de salida sectorial de tres niveles sin matrices. La relevancia actual reside en su propuesta de reducir el coste computacional del transformer eliminando el producto matricial, aunque a fecha de la informacion disponible no se han publicado pesos ni resultados empiricos.

El repositorio de Hugging Face tiene 0 descargas, 0 likes y un tamano de 0.0 GB, lo que indica que no contiene checkpoints. La model card describe exclusivamente el diseno arquitectonico y las invariantes verificadas; los resultados empiricos, los pesos preentrenados y los registros de evaluacion figuran como pendientes en la hoja de ruta de publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sin matrices (0-GEMM) con flujo residual sobre (S³)¹⁴⁴, memoria de simplex con compuerta y cabeza de salida sectorial |
| Parametros totales | no disponible (la referencia densa EUGEN 160M tiene 164,49 M, pero no se declara el recuento de VortexBall) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se han publicado checkpoints) |

## Arquitectura y entrenamiento

VortexBall sustituye las proyecciones lineales densas y el flujo residual euclideo sin restricciones por una formulacion geometrica sin matrices. El flujo residual vive en (S³)¹⁴⁴: el estado oculto se factoriza en 144 esferas unitarias y se parametriza mediante isometrias SO(4) izquierdas, derechas y bilaterales con norma espectral unitaria exacta y sin matrices de pesos. La informacion se intercambia entre bloques mediante desplazamientos ciclicos fijos que forman un grafo de Cayley dirigido sobre ℤ₁₄₄, y el contexto causal entre posiciones se propaga mediante una cuarta direccion de cuaternion (O(4) impropia) que lee y escribe una memoria Hebbian-Delta continua sobre simplices de Kuhn con coste O(T) en la longitud de secuencia.

Las capas feed-forward se reemplazan por la Gated Simplex Memory (GSM) en la bola unitaria 𝔹⁴: tablas de busqueda continuo-dispersas indexadas sobre un atlas de ocho cartas cubicas de S³ pegadas por costuras, con triangulacion de Freudenthal-Kuhn (complejidad de lectura O(1), 4 vertices por bloque y pesos baricentricos Lipschitz-continuos). Una compuerta de banda direccional y una contraccion radial suave sobre 𝔹⁴ suprimen recuperaciones desalineadas sin amplificar el ruido. La cabeza de salida realiza una factorizacion jerarquica exacta de probabilidad (sector → subgrupo → token) sobre 50.000 tokens, enrutada mediante productos de cuaterniones por grupos y emparejamiento angular con embeddings de salida esfericos.

En cuanto a entrenamiento, la model card indica que la evaluacion se hara contra el modelo denso de referencia EUGEN 160M (164,49 M de parametros, SwiGLU + MuonH de norma fija) sobre el mismo corpus y el mismo tokenizador BPE de 50k, comenzando con una puerta de 1× Chinchilla (aproximadamente 3.300 millones de tokens) y cuatro marcadores formales de exito (M1-M4): eficiencia computacional, calidad predictiva iso-datos, tiempo real hasta la calidad (TTQ) y salud mecanistica del sector. No se especifican la composicion del dataset, el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO. La model card advierte explicitamente que las constantes de inicializacion, los calendarios de estabilizacion, los tamanos de rejilla y tabla, los hiperparametros de entrenamiento y los detalles de implementacion se omiten en este informe inicial.

## Capacidades

- Generacion de texto: la arquitectura define una cabeza de salida sobre un vocabulario de 50.000 tokens, por lo que el diseno contempla la generacion autoregresiva, aunque no hay pesos publicados que permitan verificarla.
- Razonamiento y matematicas: no hay evidencia empirica publicada; la model card no reporta resultados en tareas de razonamiento ni de matemeticas.
- Codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; no se declaran idiomas soportados.
- Capacidades especiales: memoria de documento de coste O(T) con aislamiento estricto entre documentos (diferencia exacta de 0 a traves de fronteras de documento) y causalidad estricta verificada; preservacion de la variedad con desviacion maxima de norma unitaria de 1,8 × 10⁻⁷ en las 36 capas y 144 bloques en float32 y bf16; pesos de simplex de Kuhn con error de particion de la unidad ≤ 6,0 × 10⁻⁸ en float32 y 0 en float64, con pesos estrictamente no negativos.

## Casos de uso

- Investigacion en arquitecturas sin matrices: VortexBall sirve como banco de pruebas para estudiar si un transformer puede operar sin GEMM manteniendo causalidad estricta y preservacion de la variedad; el codigo del cuerpo de 36 capas permite reproducir las invariantes declaradas.
- Procesamiento de documentos largos con aislamiento: la memoria de documento de coste O(T) y el aislamiento exacto entre documentos lo hacen adecuado, en teoria, para pipelines que concatenan multiples documentos y requieren que el contexto de uno no contamine a otro, como el analisis por lotes de expedientes.
- Prototipado de cabezas de salida jerarquicas: la factorizacion sector → subgrupo → token sobre 50.000 tokens puede reutilizarse en sistemas que necesitan reducir el coste de la proyeccion de vocabulario en la decodificacion.
- Educacion e investigacion docente: la formulacion geometrica (cuaterniones, SO(4), triangulacion de Freudenthal-Kuhn) es un material didactico concreto para cursos de geometria diferencial aplicada al aprendizaje automatico.
- Comparacion controlada de eficiencia: el protocolo contra EUGEN 160M sobre el mismo corpus y tokenizador permite, cuando se publiquen los resultados, medir el coste real de eliminar las GEMM en tiempo real hasta la calidad (TTQ).
- Desarrollo de kernels sin GEMM: las invariantes verificadas (0 llamadas a multiplicacion de matrices en forward y backward) sirven como referencia para implementar y validar kernels alternativos en compiladores y frameworks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe un protocolo de comparacion contra EUGEN 160M (1× Chinchilla, aproximadamente 3.300 millones de tokens, marcadores M1-M4) pero los resultados empiricos figuran como pendientes en la hoja de ruta. Las unicas metricas publicadas son invariantes de implementacion, no de calidad predictiva:

| Metrica | Valor |
|---|---|
| Llamadas a multiplicacion de matrices (forward + backward) | 0 |
| Desviacion maxima de norma unitaria (36 capas, 144 bloques, float32 y bf16) | 1,8 × 10⁻⁷ |
| Diferencia antes de la posicion de perturbacion y entre documentos | 0 |
| Error de particion de la unidad en pesos de simplex de Kuhn (float32) | ≤ 6,0 × 10⁻⁸ |
| Error de particion de la unidad en pesos de simplex de Kuhn (float64) | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se han publicado checkpoints ni el recuento de parametros de VortexBall.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; no hay pesos en formato safetensors, GGUF ni ningun otro, por lo que no puede desplegarse con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La arquitectura declara coste O(1) en las lecturas de tabla y O(T) en la memoria de documento, pero no se aportan mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| VortexBall | no disponible | no disponible | 0-GEMM con cuaterniones y simplex | Apache 2.0 | No publicados (repo de 0.0 GB) |
| EUGEN 160M | 164,49 M | no disponible | Transformer denso (SwiGLU + MuonH) | no disponible | Referencia interna del autor |
| BitNet b1.58 (aproximacion ternaria) | varia segun variante | no disponible | MatMul-free ternario | MIT (variantes) | Publicados |
| Transformer denso de referencia (tamano comparable) | ~160 M | 2.048-4.096 tokens tipico | Auto-atencion estandar | varia | Publicados |

La comparacion con BitNet b1.58 se incluye porque la model card lo cita como enfoque alternativo "MatMul-free" que, a diferencia de VortexBall, sigue recorriendo matrices de pesos densas. No se dispone de datos de rendimiento de VortexBall para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio de Hugging Face tiene 0.0 GB y 0 descargas; no es posible ejecutar el modelo ni reproducir ninguna capacidad.
- No hay resultados empiricos: la calidad predictiva, el rendimiento en tareas y la comparacion con EUGEN 160M estan pendientes de publicacion.
- Detalles de implementacion omitidos: la model card excluye constantes de inicializacion, calendarios de estabilizacion, tamanos de rejilla y tabla, hiperparametros y detalles de implementacion, lo que impide una reproduccion independiente.
- Longitud de contexto no declarada: se desconoce la ventana maxima soportada, un dato critico para evaluar la memoria de documento O(T).
- Idiomas no declarados: no se especifica que idiomas cubre el vocabulario BPE de 50k.
- Riesgo de alucinacion: no evaluado; sin pesos ni evaluaciones no puede caracterizarse.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero al no existir pesos la licencia solo cubre, de momento, el material publicado (informe tecnico).
- Madurez: se trata de un informe tecnico inicial de un autor independiente, no de un modelo listo para produccion; cualquier adopcion exigiria esperar a los checkpoints y a los registros de evaluacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JakCwi/vortexball
- Informe tecnico (referenciado en la model card): `VortexBall_Technical_Report.pdf`
- Informe de entrenamiento de EUGEN 160M (referencia comparativa): https://huggingface.co/datasets/JakCwi/K-CONF/blob/main/eugen_160m/EUGEN_160M_Training_Report.pdf
