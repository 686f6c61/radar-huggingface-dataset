# nahuel990/two-qubit-entanglement-detector

## Resumen

`nahuel990/two-qubit-entanglement-detector` es un conjunto de redes neuronales pequenas (aproximadamente 100 000 parametros cada una) publicadas en formato ONNX que clasifican si un estado cuantico de dos qubits esta entrelazado a partir de un subconjunto de valores esperados de operadores de Pauli. El autor, `nahuel990`, entrena una red distinta por cada presupuesto de medicion: desde tomografia completa (15 numeros) hasta solo tres correlaciones (XX, YY, ZZ).

El interes esta en los presupuestos bajos. Con las mismas tres cifras, el test estandar basado en |⟨XX⟩| + |⟨YY⟩| + |⟨ZZ⟩| > 1 detecta el 28,8 % de los estados entrelazados, mientras que la red alcanza el 51,9 % manteniendo una tasa de falsos positivos del 1 % sobre estados separables. Con nueve correlaciones o tomografia completa, los tests analiticos conocidos igualan o superan a la red y ademas ofrecen garantia teorica, por lo que el modelo solo aporta valor cuando se dispone de menos mediciones.

Se trata de un clasificador tabular de dominio muy especifico (informacion cuantica, dos qubits), no de un modelo de lenguaje. La licencia es Apache 2.0 y el repositorio ocupa 0,0 GB, con pesos exportados a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP de 3 capas ocultas (256, 256, 128) con activacion GELU |
| Parametros totales | Aproximadamente 100 000 por red |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (pesos ONNX en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Cada modelo es un perceptron multicapa (MLP) con tres capas ocultas de 256, 256 y 128 neuronas y activacion GELU, entrenado con AdamW, learning rate one-cycle de 2e-3, 8 epocas, batch de 4096 y perdida BCE. El entrenamiento de cada red tarda unos 40 segundos en una CPU Apple M3. La salida es un logit que, pasado por sigmoide, da la probabilidad de entrelazamiento; el umbral se elige sobre un conjunto de validacion separado para fijar una tasa de falsos positivos del 1 %.

Los datos sinteticos se generan con `gen.py` a partir de tres familias a partes iguales: estados mixtos aleatorios de Ginibre de rango 1 a 4, estados puros Haar aleatorios mezclados con ruido blanco, y estados de Bell rotados localmente mezclados con ruido blanco (tipo Werner). Las etiquetas provienen del test exacto de Peres-Horodecki (PPT), necesario y suficiente para dos qubits; se descartan los estados a menos de 1e-6 de la frontera. El conjunto se reparte en 2 000 000 de estados de entrenamiento (semilla 1), 200 000 de validacion (semilla 2) y 200 000 de test (semilla 3), con clases balanceadas al 50 %. El script `shots.py` reentrena la red de tres numeros anadiendo ruido de medicion: cada valor esperado se muestrea con un numero fijo de shots y se regenera el ruido en cada epoca.

## Capacidades

- Clasificacion binaria de entrelazamiento en estados de dos qubits a partir de valores esperados de Pauli.
- Funciona con distintos presupuestos de medicion: 3 entradas (XX, YY, ZZ), 6 (ajustes locales XX y ZZ), 9 (ajustes locales XX, YY, ZZ), 9 correlaciones completas y 15 entradas de tomografia completa.
- Variantes entrenadas con ruido de medicion para 100, 1 000 y 10 000 shots por ajuste.
- Inferencia ligera mediante ONNX Runtime, sin dependencias de frameworks de deep learning.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni capacidades multilingues: es un clasificador tabular de un unico proposito.

## Casos de uso

- Deteccion rapida de entrelazamiento con presupuesto minimo de mediciones: en un experimento donde solo se miden las correlaciones XX, YY y ZZ, la red identifica el 51,9 % de los estados entrelazados con un 1 % de falsos positivos, frente al 28,8 % del test de suma de valores absolutos.
- Integracion en pipelines de adquisicion en laboratorio: al ser un ONNX de unos 100 000 parametros, se ejecuta en CPU en milisegundos y puede incrustarse en el bucle de control de un experimento para prefiltrar estados candidatos antes de un analisis mas costoso.
- Analisis de datos historicos con ruido de shots: las variantes `diag_correlations_3_shots{100,1000,10000}.onnx` permiten clasificar registros existentes eligiendo el modelo acorde al numero de shots por ajuste.
- Filtrado previo a tomografia completa: usar la red como criba barata sobre muchos estados y reservar la reconstruccion completa y el test PPT exacto solo para los casos ambiguos.
- Investigacion sobre detectores aprendidos de entrelazamiento: el codigo de generacion (`gen.py`) y entrenamiento (`train.py`) sirve como base reproducible para estudiar el compromiso entre presupuesto de medicion y tasa de deteccion.
- Docencia y demostraciones: el ejemplo de uso con ONNX Runtime y NumPy permite ilustrar en clase la diferencia entre tests analiticos con garantia y clasificadores heuristicos sin ella.

## Benchmarks y rendimiento

Resultados sobre 200 000 estados de test (mitad entrelazados), con el umbral de la red fijado para como maximo un 1 % de falsos positivos sobre estados separables:

| Medido | Entradas | Precision de la red (umbral 0,5) | Red detecta (1 % falsos positivos) | Mejor test estandar con las mismas entradas |
|---|---|---|---|---|
| Solo XX, YY, ZZ | 3 | 86,7 % | 51,9 % | 28,8 % (suma de valores absolutos > 1, sin falsos positivos) |
| Ajustes locales XX y ZZ | 6 | 87,5 % | 54,8 % | No comparado |
| Ajustes locales XX, YY, ZZ | 9 | 92,1 % | 70,6 % | 28,8 % (mismo test) |
| Las 9 correlaciones | 9 | 96,1 % | 91,9 % | 92,3 % (norma de traza de la matriz de correlacion > 1, sin falsos positivos) |
| Tomografia completa | 15 | 97,6 % | 95,7 % | 100 % (reconstruir el estado, test PPT exacto) |

Con ruido de medicion (numero finito de shots), red de tres numeros reentrenada con ese ruido:

| Shots por ajuste | Red detecta | Falsos positivos de la red | Test estandar detecta | Falsos positivos del test estandar |
|---|---|---|---|---|
| 100 | 40,7 % | 1,0 % | 31,6 % | 0,5 % |
| 1 000 | 50,5 % | 1,0 % | 29,2 % | 0,02 % |
| 10 000 | 51,8 % | 1,0 % | 28,9 % | 0 % |

## Requisitos de hardware

- VRAM estimada: practicamente nula; cada red tiene unos 100 000 parametros en float32 (menos de 1 MB de pesos).
- GPU recomendadas: no requiere GPU. Se ejecuta en CPU mediante ONNX Runtime; el entrenamiento de cada modelo tarda unos 40 segundos en una CPU Apple M3.
- Cabe en cualquier GPU de consumo, aunque no es necesario usarla.
- Opciones de despliegue: ONNX Runtime (Python, C++, etc.); no hay pesos en GGUF ni soporte documentado para vLLM, Ollama o TGI, que no aplican a un clasificador tabular.
- Latencia y throughput: no disponibles de forma explicita; por el tamano del modelo y el uso de ONNX Runtime en CPU, la inferencia por muestra es del orden de microsegundos a milisegundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| two-qubit-entanglement-detector | MLP tabular (ONNX) | ~100 000 | No aplica | 51,9 % de deteccion con 3 correlaciones y 1 % de falsos positivos | Apache 2.0 | Hugging Face |
| Test |⟨XX⟩|+|⟨YY⟩|+|⟨ZZ⟩| > 1 | Test analitico | No aplica | No aplica | 28,8 % de deteccion, sin falsos positivos | No aplica | Implementacion trivial |
| Test PPT exacto (Peres-Horodecki) | Test analitico | No aplica | No aplica | 100 % con tomografia completa | No aplica | Implementacion estandar |

No se dispone de informacion sobre otros modelos neuronales comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los tests estandar nunca clasifican un estado separable como entrelazado; las redes si lo hacen, a la tasa que se elija con el umbral, y esa tasa esta medida sobre esta distribucion concreta de estados. Otras fuentes de estados pueden alterarla.
- Los modelos principales asumen valores esperados exactos; para datos con ruido de shots hay que usar las variantes `shots`.
- Solo valido para dos qubits.
- Con 9 correlaciones o tomografia completa, los tests analiticos conocidos igualan o superan a la red y ademas ofrecen garantia teorica; la red solo es ventajosa por debajo de ese presupuesto de mediciones.
- El modelo depende de la distribucion de entrenamiento (Ginibre, Haar con ruido y Werner-like); no hay evidencia de generalizacion a familias de estados no representadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o validacion por terceros.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia.

## Enlaces

- Hugging Face: https://huggingface.co/nahuel990/two-qubit-entanglement-detector
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
