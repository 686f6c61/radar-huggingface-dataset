# MHkhan50/agentic-rag-router

## Resumen

Agentic RAG Router es un conjunto de dos routers neuronales pequenos (aproximadamente 0,89 M de parametros cada uno) publicados por MHkhan50 (Muzammal Hussain) que, a partir unicamente del embedding de una pregunta generado con `intfloat/multilingual-e5-base`, deciden cual de cinco agentes de question answering conviene invocar. Los agentes estan ordenados de menor a mayor coste computacional: respuesta directa con Qwen2.5-1.5B-Instruct, respuesta directa con Qwen2.5-7B-Instruct, RAG con recuperacion top-5 y generador pequeno, RAG con recuperacion top-5 y generador grande, y un agente iterativo con hasta tres pasos de razonamiento y recuperacion sobre el modelo de 7B.

El modelo no es un generador de texto, sino un componente de enrutamiento para sistemas multi-agente de RAG. Su relevancia reside en que acompana a un paper con resultado negativo: *Routers and Cascades Miss a 15-Point Oracle Gap in Multi-Agent RAG* (Zenodo, 2026). Mientras que un oraculo que elige el agente correcto mas barato alcanza un 61,0 % de precision sobre 300 preguntas de test, los routers basados solo en la pregunta —incluidos estos pesos— se quedan a menos de 1,5 puntos de una mezcla fija de agentes con el mismo presupuesto de computo. Los pesos se liberan para que se puedan verificar los numeros del paper, no como router recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (`DynamicNeuralRouter`): feature gate sigmoide, Linear 768→384, LayerNorm, GELU, Dropout, Linear 384→5 |
| Parametros totales | Aproximadamente 0,89 M por router |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el router consume un unico embedding de 768 dimensiones por pregunta) |
| Tipos de cuantizacion | No disponible (pesos PyTorch `.pt` en precision estandar) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0, con la etiqueta adicional `research-only` en la model card |
| Formato de pesos | PyTorch (`.pt`, diccionario `{"state_dict": ...}`, carga con `torch.load(..., weights_only=True)`) |
| Modelo base del encoder | `intfloat/multilingual-e5-base` |
| Tamano del repositorio | 0,0 GB |
| Pipeline | `other` |

## Arquitectura y entrenamiento

Cada router es una red `DynamicNeuralRouter` que recibe el embedding medio (mean pooling) y normalizado L2 de la pregunta, calculado con `intfloat/multilingual-e5-base`. La red aplica un feature gate sigmoide sobre las 768 dimensiones de entrada y pasa el resultado por una capa Linear 768→384, LayerNorm, activacion GELU, Dropout y una capa final Linear 384→5. Se publican dos variantes: `router_correctness.pt`, que produce cinco sigmoides (una probabilidad de acierto por agente) y selecciona el agente mas barato con probabilidad por encima del umbral τ* elegido en validacion; y `router_oracle.pt`, que produce un softmax sobre los cinco agentes y elige el de mayor probabilidad (τ* = 0).

El entrenamiento se realizo sobre 2.000 preguntas en ingles, 500 de cada uno de los splits de validacion de NQ-Open, SQuAD v1.1, HotpotQA (distractor) y MuSiQue-Ans, divididas en 1.400 / 300 / 300 para entrenamiento, validacion y test. Cada pregunta fue respondida por los cinco agentes en Kaggle (2 × T4) y se considero correcta una respuesta con token F1 ≥ 0,6. El computo se mide por pregunta en GFLOPs. Los routers `router_correctness.pt` (seed 4 de 5) y `router_oracle.pt` (seed 0 de 5) corresponden a las semillas con menor perdida de validacion.

## Capacidades

- Clasificacion de preguntas en una de cinco estrategias de respuesta (directa pequena, directa grande, RAG pequeno, RAG grande, RAG iterativo grande).
- Estimacion de la probabilidad de acierto de cada agente mediante cinco sigmoides independientes.
- Seleccion del agente mas barato que supere un umbral de confianza τ* configurable.
- Seleccion del agente mas probable mediante softmax (variante `router_oracle`).
- Funcionamiento exclusivamente con la pregunta: no consume pasajes recuperados ni respuestas previas.
- Soporte de enrutamiento multi-agente en pipelines de RAG.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Verificacion de resultados de investigacion: reproducir las cifras del paper *Routers and Cascades Miss a 15-Point Oracle Gap in Multi-Agent RAG* cargando `router_correctness.pt` y `router_oracle.pt` junto con `config.json`, que incluye el umbral τ* y las metricas de test por semilla.
- Enrutamiento en un sistema multi-agente de RAG: dado un pipeline con los cinco agentes descritos (Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct en configuraciones directa, RAG top-5 e iterativa), el router decide que agente invocar para cada pregunta y reduce el coste medio frente a usar siempre el agente mas caro.
- Control de coste en produccion de QA: el router `router_correctness` selecciona el agente mas barato con P(correct) ≥ τ*, lo que en el conjunto de test supone un 97 % del computo del agente mas fuerte (45,3 % de precision frente al 45,7 % del agente E solo).
- Linea base para experimentos de routing: comparar nuevos routers (por ejemplo, basados en kNN o en caracteristicas de recuperacion) contra estas redes de 0,89 M de parametros y contra la mezcla fija de agentes.
- Analisis del gap al oraculo: usar `router_oracle.pt` como referencia de routing sin informacion de recuperacion y medir la distancia respecto al oraculo (61,0 % de precision) para justificar arquitecturas que incorporen pasajes recuperados.
- Filtrado previo de consultas: en un sistema con agentes de distinto coste, el router puede evitar invocar el agente iterativo de 7B cuando una respuesta directa con el modelo pequeno tiene probabilidad suficiente.
- Docencia y prototipado: el codigo de inferencia cabe en unas pocas lineas de PyTorch y sirve para ilustrar el diseno de routers neuronales sobre embeddings de sentence transformers.

## Benchmarks y rendimiento

Resultados de test publicados en la model card (300 preguntas):

| Router / politica | Precision | Computo frente al agente mas fuerte |
|---|---|---|
| `router_correctness` (agente mas barato con P ≥ 0,80, si no E) | 45,3 % | 97 % |
| `router_oracle` (top agent, τ* = 0) | 43,7 % | 72 % |
| Agente E solo (el mas fuerte) | 45,7 % | 100 % |
| Oraculo (cota superior) | 61,0 % | 61 % |

Precision media en el rango de computo compartido del paper (15,6–17,6 TFLOPs por pregunta), 5 semillas:

| Metodo | Precision media |
|---|---|
| Router de correccion | 0,456 ± 0,002 |
| kNN (k = 15) | 0,457 |
| Mezcla fija de agentes sin router | 0,452 |

## Requisitos de hardware

- VRAM estimada para inferencia del router: inferior a 1 GB; los pesos ocupan unos pocos megabytes (0,89 M de parametros por router).
- El cuello de botella es el encoder `intfloat/multilingual-e5-base` (aproximadamente 278 M de parametros), que requiere del orden de 1–2 GB de VRAM en FP32 o menos en FP16.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y tambien en CPU para inferencia por lotes pequenos.
- Despliegue: no requiere vLLM, llama.cpp ni Ollama; se carga directamente con PyTorch (`torch.load(..., weights_only=True)`) y `transformers` para el encoder. El autor proporciona un ejemplo de uso con `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste de inferencia del router es despreciable frente al de los agentes generadores (Qwen2.5-1.5B-Instruct y Qwen2.5-7B-Instruct).

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Precision en el test del paper | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agentic RAG Router (`router_correctness`) | ~0,89 M | No aplica (embedding de 768 d) | 45,3 % (97 % computo) | Apache 2.0 con etiqueta `research-only` | Hugging Face |
| Agentic RAG Router (`router_oracle`) | ~0,89 M | No aplica | 43,7 % (72 % computo) | Apache 2.0 con etiqueta `research-only` | Hugging Face |
| kNN (k = 15) sobre embeddings | No aplica | No aplica | 0,457 (media en rango de computo) | No disponible | Baseline del paper |
| Mezcla fija de agentes sin router | No aplica | No aplica | 0,452 (media en rango de computo) | No disponible | Baseline del paper |
| Oraculo | No aplica | No aplica | 61,0 % | No disponible | Cota superior teorica |

## Limitaciones y advertencias

- Routing basado solo en la pregunta: el router nunca ve los pasajes recuperados ni las respuestas, lo que segun el paper explica el gap de 15 puntos respecto al oraculo.
- Solo ingles. La prueba planificada de codigo mezclado ingles / roman urdu no se ha ejecutado.
- Los agentes, los prompts y el umbral de correccion estan fijados; un router entrenado para estos cinco agentes no transfiere a otros agentes sin reentrenamiento.
- Uso exclusivamente de investigacion (`research-only` en las etiquetas de la model card), pese a la licencia Apache 2.0.
- Los pesos se publican para verificar los numeros del paper, no como router recomendado para produccion.
- Riesgo de alucinacion: no aplica directamente al router (no genera texto), pero si a los agentes generadores que enruta.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El umbral τ* (0,80 para `router_correctness`) se eligio en validacion y puede no ser optimo para otros dominios o distribuciones de preguntas.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/agentic-rag-router
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24464707
- Codigo, pipeline de datos y baselines (GitHub): https://github.com/MHKhan50/agentic-rag-router
- Software (Zenodo): https://doi.org/10.5281/zenodo.24339546
- Modelo base del encoder: https://huggingface.co/intfloat/multilingual-e5-base
