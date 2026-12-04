# nahuel990/two-qubit-entanglement-detector

## Resumen

Two-qubit entanglement detector from partial measurements es un conjunto de pequeñas redes neuronales desarrolladas por el usuario nahuel990 que clasifican si un estado cuántico de dos qubits está entrelazado a partir de un número reducido de valores esperados de Pauli. El modelo no procesa lenguaje natural ni imágenes: es un clasificador tabular empaquetado en formato ONNX que recibe entre 3 y 15 correlaciones de Pauli y devuelve la probabilidad de entrelazamiento. Cada red ronda los 100.000 parámetros y existe una versión por cada presupuesto de medición, desde tomografía completa (15 números) hasta solo tres correlaciones (XX, YY, ZZ).

La relevancia del trabajo está en los presupuestos bajos: con únicamente tres correlaciones, el test estándar basado en |⟨XX⟩| + |⟨YY⟩| + |⟨ZZ⟩| > 1 detecta el 28,8 % de los estados entrelazados, mientras que la red alcanza el 51,9 % manteniendo una tasa de falsos positivos del 1 % sobre la distribución de estados empleada. En regímenes con muchas mediciones, los tests analíticos conocidos (norma de traza de la matriz de correlación, criterio PPT) igualan o superan a la red, por lo que el autor recomienda usar las redes solo cuando no se dispone de suficientes mediciones.

El modelo se entrenó con estados generados sintéticamente (Ginibre, Haar puros con ruido blanco y estados de Bell rotados localmente tipo Werner) y etiquetas derivadas del criterio exacto de Peres-Horodecki, que para dos qubits es necesario y suficiente. La licencia es Apache 2.0 y el repositorio ocupa 0,0 GB, lo que refleja el tamaño mínimo de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP con 3 capas ocultas (256, 256, 128) y activacion GELU |
| Parametros totales | Aproximadamente 100.000 por red |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion tabular con 3 a 15 entradas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con onnxruntime) |

## Arquitectura y entrenamiento

Cada red es un perceptron multicapa de tres capas ocultas con dimensiones 256, 256 y 128, activacion GELU y salida logit para clasificacion binaria. Se entrenó con AdamW, politica de learning rate one-cycle con pico 2e-3, 8 epocas, tamano de lote 4096 y perdida de entropia cruzada binaria. El coste de entrenamiento es de unos 40 segundos por modelo en una CPU Apple M3. Existen cinco variantes segun el conjunto de entradas: solo XX/YY/ZZ (3 entradas), ajustes locales XX y ZZ (6), ajustes locales XX/YY/ZZ (9), las nueve correlaciones completas (9) y tomografia completa (15).

El dataset de entrenamiento consta de 2.000.000 de estados (semilla 1) y conjuntos de validacion y test de 200.000 estados cada uno (semillas 2 y 3). La composicion es a partes iguales de tres familias: estados mixtos aleatorios de Ginibre de rango 1 a 4, estados puros Haar mezclados con ruido blanco, y estados de Bell rotados localmente mezclados con ruido blanco (tipo Werner). Las etiquetas provienen del test exacto de Peres-Horodecki (PPT), que para dos qubits es condicion necesaria y suficiente. Se descartan estados a menos de 1e-6 del limite de separabilidad y las clases quedan equilibradas al 50/50.

## Capacidades

- Clasificacion binaria de entrelazamiento en estados de dos qubits a partir de valores esperados de Pauli.
- Funcionamiento con presupuestos de medicion reducidos: desde 3 hasta 15 correlaciones de entrada.
- Deteccion de entrelazamiento en regimen de baja medicion con una tasa de falsos positivos configurable mediante umbral (el autor reporta resultados a 1 % de falsos positivos).
- Inferencia ligera en CPU mediante onnxruntime, sin requisitos de GPU.
- Soporte para nombres de caracteristica con convencion clara: primera letra qubit A, segunda qubit B, `I` identidad (por ejemplo, ⟨XI⟩ es la esperanza de X del qubit A).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un clasificador tabular especializado.

## Casos de uso

- Caracterizacion de estados cuanticos con recursos limitados: en un experimento con pocas mediciones disponibles, la red permite estimar si el estado preparado esta entrelazado usando solo tres correlaciones, algo que el test estandar no logra con la misma sensibilidad.
- Preseleccion en pipelines de tomografia: usar la red como filtro rapido para decidir que estados merecen una tomografia completa, reduciendo el numero de mediciones necesarias en el laboratorio.
- Monitorizacion en tiempo real de fuentes de pares entrelazados: con las tres correlaciones XX, YY y ZZ, la red puede integrarse en un bucle de adquisicion para detectar perdida de entrelazamiento en fuentes fotonicas o de spines.
- Docencia y divulgacion: el modelo sirve como ejemplo ejecutable de como un MLP aprende a aproximar un criterio de separabilidad cuantica a partir de datos etiquetados con PPT.
- Investigacion en aprendizaje automatico para fisica cuantica: la arquitectura y el dataset permiten reproducir y extender el experimento, por ejemplo anadiendo ruido de disparo finito o ampliando a mas qubits.
- Validacion cruzada de tests analiticos: comparar las predicciones de la red con la norma de traza de la matriz de correlacion o el criterio PPT para identificar regimenes donde los metodos clasicos fallan.
- Despliegue en entornos embebidos: al ser ONNX de unos 100.000 parametros, cabe en dispositivos con pocos recursos y puede ejecutarse junto al software de control del experimento.

## Benchmarks y rendimiento

Resultados sobre 200.000 estados de test (mitad entrelazados), con umbral elegido en un conjunto de validacion separado para limitar los falsos positivos al 1 % de los estados separables:

| Medicion | Entradas | Precision de red (umbral 0,5) | Red detecta (1 % falsos positivos) | Mejor test estandar sobre las mismas entradas |
|---|---|---|---|---|
| Solo XX, YY, ZZ | 3 | 86,7 % | 51,9 % | 28,8 % (suma de valores absolutos > 1, sin falsos positivos) |
| Ajustes locales XX y ZZ | 6 | 87,5 % | 54,8 % | No comparado (sin test estandar usado) |
| Ajustes locales XX, YY, ZZ | 9 | 92,1 % | 70,6 % | 28,8 % (mismo test) |
| Las 9 correlaciones | 9 | 96,1 % | 91,9 % | 92,3 % (norma de traza de la matriz de correlacion > 1, sin falsos positivos) |
| Tomografia completa | 15 | 97,6 % | 95,7 % | 100 % (reconstruir el estado, test PPT exacto) |

## Requisitos de hardware

- VRAM estimada: practicamente nula; los modelos son MLPs de unos 100.000 parametros y se ejecutan en CPU.
- GPU recomendadas: no se requieren; cualquier CPU moderna es suficiente. El autor entrena cada modelo en unos 40 segundos en una CPU Apple M3.
- Cabe en GPU de consumo: si, aunque no es necesario; tambien funciona en CPU y en dispositivos embebidos.
- Opciones de despliegue: onnxruntime (Python y otros lenguajes), con integracion directa mediante `InferenceSession` como muestra la model card.
- Latencia y throughput estimados: no disponibles de forma explicita; por el tamano del modelo y el uso de onnxruntime en CPU, la inferencia por muestra es del orden de microsegundos a milisegundos, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| two-qubit-entanglement-detector (nahuel990) | MLP tabular ONNX | Aproximadamente 100.000 | 3 a 15 correlaciones de Pauli | Apache 2.0 | Hugging Face |
| Test estandar \|⟨XX⟩\|+\|⟨YY⟩\|+\|⟨ZZ⟩\| > 1 | Test analitico | No aplica | 3 correlaciones | No aplica | Implementable directamente |
| Norma de traza de la matriz de correlacion > 1 | Test analitico | No aplica | 9 correlaciones | No aplica | Implementable directamente |
| Criterio PPT (Peres-Horodecki) | Test analitico exacto para dos qubits | No aplica | 15 (tomografia completa) | No aplica | Implementable directamente |

No se dispone de informacion sobre otros modelos de aprendizaje automatico comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Los tests estandar nunca clasifican un estado separable como entrelazado; las redes si pueden hacerlo, a la tasa que se elija con el umbral, y esa tasa depende de la distribucion de estados. Otras fuentes de estados pueden alterar la tasa de falsos positivos.
- Las entradas son valores esperados exactos; no se modelo el ruido de disparo finito de las mediciones reales, lo que puede degradar el rendimiento en experimentos reales.
- El modelo solo admite dos qubits; no es extensible directamente a sistemas de mas qubits.
- Con nueve correlaciones o tomografia completa, los tests analiticos conocidos son iguales o mejores y ademas ofrecen garantias teoricas; las redes solo aportan ventaja en presupuestos bajos de medicion.
- No procesa texto, imagenes ni audio; no dispone de capacidades de razonamiento general, tool calling ni agentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo es una herramienta de investigacion y no debe usarse como sustituto de tests con garantias en contextos donde la exactitud sea critica.
- El repositorio no incluye informacion sobre cuantizacion ni sobre rendimiento en otros formatos distintos de ONNX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nahuel990/two-qubit-entanglement-detector
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
