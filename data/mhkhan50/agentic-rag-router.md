# MHkhan50/agentic-rag-router

## Resumen

Agentic RAG Router es un conjunto de dos enrutadores neuronales pequenos publicados por MHkhan50 en Hugging Face. Su funcion no es generar texto, sino elegir, a partir unicamente de la pregunta del usuario, cual de cinco agentes de respuesta (combinaciones de Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct con y sin recuperacion) debe atenderla, ordenados de menor a mayor coste computacional.

El modelo parte de los embeddings de `intfloat/multilingual-e5-base` (768 dimensiones) y aplica una red `DynamicNeuralRouter` de aproximadamente 0,89 millones de parametros con una puerta sigmoide sobre caracteristicas, seguida de una capa lineal 768→384, LayerNorm, GELU, dropout y una capa lineal 384→5. Existen dos variantes: `router_correctness.pt`, que predice con cinco sigmoides la probabilidad de acierto de cada agente, y `router_oracle.pt`, que mediante softmax estima cual es el agente correcto mas barato.

Su relevancia actual es sobre todo metodologica y negativa: el articulo asociado (*Routers and Cascades Miss a 15-Point Oracle Gap in Multi-Agent RAG*, Zenodo) concluye que los enrutadores que solo ven la pregunta no logran acercarse al oraculo, que alcanza un 61,0 % de exactitud frente al 45,7 % del mejor agente individual. Los pesos se publican para reproducir esos resultados, no como enrutador recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward sobre embeddings: puerta sigmoide de caracteristicas + Linear 768→384 + LayerNorm + GELU + Dropout + Linear 384→5 (`DynamicNeuralRouter`) |
| Parametros totales | Aproximadamente 0,89 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (consume un unico vector de embedding de 768 dimensiones por pregunta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (diccionario `{"state_dict": ...}`, cargable con `torch.load(..., weights_only=True)`) |

## Arquitectura y entrenamiento

El enrutador es una red de clasificacion ligera que recibe el embedding de la pregunta, calculado con `intfloat/multilingual-e5-base` mediante mean pooling sobre la ultima capa oculta y normalizacion L2. La red aplica primero una puerta sigmoide sobre las caracteristicas de entrada (sigmoid feature gate), despues proyecta de 768 a 384 dimensiones, normaliza con LayerNorm, aplica activacion GELU y dropout 0,1, y termina en una proyeccion a 5 salidas. En `router_correctness.pt` las cinco salidas se interpretan como sigmoides independientes (probabilidad de acierto por agente); en `router_oracle.pt`, como un softmax sobre los cinco agentes.

El entrenamiento utilizo 2.000 preguntas en ingles, 500 de cada uno de los splits de validacion de NQ-Open, SQuAD v1.1, HotpotQA (distractor) y MuSiQue-Ans, divididas en 1.400 / 300 / 300 para entrenamiento, validacion y test. Cada pregunta fue respondida por los cinco agentes en Kaggle (2 × T4); una respuesta se considera correcta si su token F1 es mayor o igual que 0,6. El coste computacional se mide por pregunta en GFLOPs. Los agentes cubiertos son `A_direct_small` (Qwen2.5-1.5B-Instruct sin recuperacion), `B_direct_large` (Qwen2.5-7B-Instruct sin recuperacion), `C_rag_small` (Qwen2.5-1.5B-Instruct con recuperacion top-5), `D_rag_large` (Qwen2.5-7B-Instruct con recuperacion top-5) y `E_iterative_large` (Qwen2.5-7B-Instruct con hasta 3 pasos de razonamiento y recuperacion). El umbral tau* de decision se elige sobre validacion y se distingue por semilla.

## Capacidades

- Clasificacion de preguntas en ingles para elegir uno de cinco agentes de respuesta segun coste y probabilidad de acierto.
- Estimacion por agente de la probabilidad de respuesta correcta (`router_correctness`), con salida sigmoide por agente.
- Prediccion del agente correcto mas barato (`router_oracle`), con salida softmax sobre los cinco agentes.
- Consumo de embeddings de `intfloat/multilingual-e5-base` generados por el propio usuario; el enrutador no incluye el codificador.
- Integracion directa en pipelines de RAG multi-agente que combinen Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct.
- No dispone de generacion de texto, tool calling, capacidades de agente propias, vision ni audio.

## Casos de uso

- Enrutado de coste en un pipeline RAG de produccion: dado que el enrutador solo consume un embedding de 768 dimensiones y devuelve cinco probabilidades, puede colocarse delante de un enjambre de agentes (1.5B directo, 1.5B con RAG, 7B directo, 7B con RAG, 7B iterativo) para decidir la ruta con coste GFLOPs por pregunta conocido.
- Analisis de la brecha al oraculo en investigacion sobre enrutado: los pesos permiten reproducir las cifras del articulo (45,3 % del router de correccion, 43,7 % del router oracle, 61,0 % del oraculo) y servir como linea base para nuevas propuestas de enrutado o cascadas.
- Estudio de politicas de umbral: `config.json` expone tau* elegido en validacion y las metricas de cada semilla, lo que permite experimentar con politicas "agente mas barato con P(correct) ≥ tau, si no el mas fuerte" sin reentrenar.
- Comparacion de routers neuronales frente a kNN: el articulo reporta kNN (k=15) con 0,457 de exactitud media en el rango de computo 15,6-17,6 TFLOPs por pregunta, por lo que este modelo sirve de contraste en estudios de seleccion de estrategia de enrutado.
- Prototipo de investigacion en entornos academicos o de laboratorio con licencia Apache 2.0: util para validar la viabilidad de enrutadores de pregunta unica antes de invertir en enrutadores que observen contextos recuperados.
- Evaluacion de transferencia a otros dominios: al ser ponderado sobre un encoder multilingue E5, permite estudiar hasta que punto un router entrenado en NQ, SQuAD, HotpotQA y MuSiQue se degrada en otros conjuntos de preguntas cerradas.
- Docencia y replicacion: el codigo (`router.py`), el manifiesto del dataset oraculo y las instrucciones de carga en PyTorch estan incluidos, lo que lo hace adecuado para practicas sobre evaluacion de sistemas multi-agente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 300 preguntas de test:

| Router | Politica en tau* | Exactitud | Computo frente al agente mas fuerte |
|---|---|---|---|
| `router_correctness` | Agente mas barato con P(correct) ≥ 0,80; si no, E | 45,3 % | 97 % |
| `router_oracle` | Agente top (tau* = 0) | 43,7 % | 72 % |
| Agente E solo | — | 45,7 % | 100 % |
| Oraculo (cota superior) | — | 61,0 % | 61 % |

En el rango compartido de computo del articulo (15,6-17,6 TFLOPs por pregunta), media de 5 semillas: router de correccion 0,456 ± 0,002; kNN (k=15) 0,457; mezcla fija de agentes sin router 0,452.

## Requisitos de hardware

- Inferencia del enrutador: aproximadamente 0,89 M de parametros mas el codificador E5-base (unos 278 M de parametros); cabeholgadamente en cualquier GPU de consumo.
- GPU de consumo: cualquier RTX con al menos 4 GB de VRAM puede ejecutar el codificador E5 junto con la red; el enrutador en si ocupa apenas unos MB.
- GPU profesionales: A100, H100 o similares no son necesarias para el enrutador, pero si resultan utiles para ejecutar el agente 7B iterativo en los experimentos completos.
- Opciones de despliegue: el enrutador es PyTorch puro y se carga con `torch.load(..., weights_only=True)`; no se distribuye GGUF ni se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI, que irian destinados a los agentes subyacentes (Qwen2.5-1.5B-Instruct y 7B-Instruct), no al router.
- Latencia y throughput: no disponibles; el articulo reporta coste en GFLOPs por pregunta, no latencias medidas para el enrutador.

## Comparativa con modelos similares

| Modelo / estrategia | Parametros | Contexto | Exactitud en el test (300 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `router_correctness` (este) | ~0,89 M + E5-base 278 M | Embedding unico | 45,3 % | Apache 2.0 | Hugging Face |
| `router_oracle` (este) | ~0,89 M + E5-base 278 M | Embedding unico | 43,7 % | Apache 2.0 | Hugging Face |
| kNN (k=15) | No aplica (basado en ejemplos) | Embedding unico | 0,457 de media en 15,6-17,6 TFLOPs | No disponible | Linea base del articulo |
| Mezcla fija de agentes sin router | Cinco agentes Qwen2.5 (hasta 7B) | No aplica | 0,452 de media en 15,6-17,6 TFLOPs | Qwen2.5 (licencia propia) | Via los agentes originales |
| Oraculo | No aplica | No aplica | 61,0 % | No disponible | Cota superior del articulo |

No se ha encontrado en la informacion disponible una comparativa con otros enrutadores neuronales publicados.

## Limitaciones y advertencias

- Enrutado solo por pregunta: el enrutador nunca ve los pasajes recuperados ni las respuestas, lo que el propio articulo senala como causa de la brecha de 15 puntos frente al oraculo.
- Solo ingles: la prueba prevista de codigo mezclado ingles / roman urdu no se ha ejecutado.
- Acoplamiento a agentes fijos: prompts, agentes y umbral de correccion estan fijados a Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct con las estrategias del articulo; no transferira a otros agentes sin reentrenar.
- Uso exclusivamente de investigacion segun la model card ("research use only"), aunque la etiqueta de licencia es Apache 2.0; conviene revisar el conflicto antes de cualquier uso en produccion.
- Resultado negativo: los pesos se publican para verificar las cifras del articulo, no como enrutador recomendado; la exactitud es practicamente identica a la de una mezcla fija de agentes.
- Riesgo de sobreajuste al limite de 0,6 de token F1 como criterio de correccion y al tamano reducido de la muestra (2.000 preguntas en total, 300 de test).
- El umbral tau* se elige en validacion y puede no generalizar a otras distribuciones de preguntas.
- No hay informacion sobre sesgos o comportamientos de alucinacion porque el modelo no genera texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/agentic-rag-router
- Articulo: *Routers and Cascades Miss a 15-Point Oracle Gap in Multi-Agent RAG* (Zenodo), https://doi.org/10.5281/zenodo.24464707
- Codigo y pipeline de datos: https://github.com/MHKhan50/agentic-rag-router
- Software (Zenodo): https://doi.org/10.5281/zenodo.24339546
- Modelo base del codificador: https://huggingface.co/intfloat/multilingual-e5-base
