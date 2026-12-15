# DuoNeural/cdm-adapter-qwen2.5-1.5b-gsm8k

## Resumen
El CDM Adapter sobre Qwen 2.5 1.5B Instruct es un adaptador PEFT de geometria hiperbolica desarrollado por DuoNeural Lab (proyecto Archon) que se inyecta en el modelo base Qwen/Qwen2.5-1.5B-Instruct congelado para mejorar el razonamiento matematico en GSM8K. En lugar de proyecciones euclideas de bajo rango como LoRA, enruta el flujo residual a traves de la bola de Poincare mediante un router de K=8 slots y curvatura aprendida por punto de inyeccion.

El adaptador anade aproximadamente 1,38 millones de parametros entrenables (7 puntos de inyeccion, uno cada 4 capas de las 28 del modelo base) y alcanza un 47,00% de pass@1 en GSM8K (n=500, decodificacion greedy), practicamente identico al 47,40% de LoRA rank-8 con el mismo presupuesto de parametros. Su interes reside en que la organizacion geometrica de los slots emerge de forma no supervisada durante el entrenamiento (pureza de cristal 0,44 y curvatura que se autocorrige de 0,95 a 0,8828), un comportamiento que el autor presenta como novedad frente a trabajos previos de PEFT hiperbolico como HypLoRA, HPLLM o HyPASE.

Es relevante ahora como demostracion reproducible de PEFT hiperbolico aplicado a un modelo de 1,5B en una tarea concreta de aritmetica de varios pasos, con un coste de entrenamiento bajo (2000 pasos sobre el split de entrenamiento de GSM8K). No obstante, el repositorio no publica pesos en formato estandar de PEFT ni resultados fuera de GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT hiperbolico (CDM: Competitive Docking routing en bola de Poincare) sobre transformer Qwen 2.5 1.5B Instruct congelado |
| Parametros totales | Modelo base 1,54B (congelado) + 1.379.910 parametros entrenables del adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen 2.5 1.5B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | cdm_adapter_weights.pt (checkpoint PyTorch cargado con torch.load); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento
El adaptador sustituye la perturbacion euclidea de bajo rango por un cuello de botella hiperbolico de dimension d_hyp=64. Cada punto de inyeccion proyecta el estado oculto (d_model=1536) a un espacio tangente, lo empuja a la bola de Poincare con una exponencial en el origen, lo enruta mediante distancias hiperbolicas a K=8 slots aprendidos, lo devuelve al espacio tangente con la aplicacion logaritmica y lo proyecta de nuevo a la dimension residual con una suma residual escalada (inicializacion de escala 0,1). La curvatura c es un parametro aprendido por punto de inyeccion, inicializado en 0,95 y ajustado durante el entrenamiento hasta 0,8828. Los pesos del modelo base permanecen congelados.

El entrenamiento se realizo sobre el split de entrenamiento de openai/gsm8k (7473 ejemplos) con formato causal "Question: {q}\nAnswer: {a}", durante 2000 pasos con AdamW, tasa de aprendizaje 3e-4, planificador coseno y batch efectivo de 32. Durante el proceso, los slots hiperbolicos se organizaron de forma espontanea en un patron dominante: la pureza paso de aproximadamente 0,13 en el paso 0 a 0,44 en el paso 2000, sin regularizacion explicita que lo forzara. El autor denomina a este fenomeno "crystal dynamics" dentro de su marco DHP (Distributed Hyperbolic Phase).

## Capacidades
- Generacion de texto en ingles con el modelo base Qwen 2.5 1.5B Instruct.
- Razonamiento matematico de varios pasos orientado a problemas de tipo GSM8K (aritmetica elemental expresada en lenguaje natural).
- Razonamiento encadenado en formato pregunta-respuesta ("Question: ... Answer: ...").
- Capacidades heredadas del modelo base: instrucciones, generacion condicional y conversacion corta.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- No se documentan capacidades de vision, audio ni multimodalidad.
- Multilingue: limitado al ingles segun la model card.

## Casos de uso
- Evaluacion de investigacion en PEFT hiperbolico: reproducir el experimento de CDM frente a LoRA rank-8 con el mismo presupuesto de parametros (~1,38M) sobre GSM8K, util para estudiar si la geometria hiperbolica aporta ventajas en tareas aritmeticas.
- Prototipado de tutoria matematica basica: el adaptador mejora el modelo base en problemas aritmeticos sencillos (de 3,40% a 47,00% de pass@1 en GSM8K), por lo que puede usarse en demos de resolucion de problemas escolares en ingles.
- Estudio de fenomenos emergentes en entrenamiento: la evolucion de la pureza de cristal y de la curvatura permite analizar como se auto-organiza un router hiperbolico sin supervisacion explicita.
- Banco de pruebas de tecnicas de adaptacion eficiente: comparar coste de entrenamiento (2000 pasos, batch 32) y rendimiento frente a LoRA u otros adaptadores en un modelo de 1,5B.
- Generacion de datos sinteticos de razonamiento aritmetico: usar el modelo adaptado para producir cadenas de solucion en ingles que luego se filtren por exactitud.
- Educacion e investigacion en geometria hiperbolica aplicada a deep learning: el codigo de las operaciones exp_map_zero y log_map_zero sirve como implementacion de referencia para experimentos docentes o academicos.
- Integracion en pipelines de evaluacion automatizada: el adaptador puede cargarse junto al modelo base en scripts de evaluacion con transformers para medir pass@1 en subconjuntos de GSM8K.

## Benchmarks y rendimiento

| Metodo | GSM8K pass@1 | Parametros entrenables | Train loss |
|---|---|---|---|
| Base congelado | 3,40% | 0 | No disponible |
| LoRA rank-8 | 47,40% | ~1,38M | 0,2791 |
| CDM Adapter | 47,00% | ~1,38M | 0,3741 |

Evaluacion sobre el split de test de GSM8K con n=500, decodificacion greedy y metrica pass@1. La diferencia de 0,40 puntos porcentuales (2 preguntas de 500) queda dentro del ruido estadistico segun el autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen 2.5 1.5B en bfloat16 ocupa aproximadamente 3 GB de pesos, mas el adaptador (~1,38M parametros, unos pocos MB) y la cache KV.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo base en precision reducida; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (por ejemplo RTX 3060, RTX 4060) en bfloat16 o float16, siempre que se disponga de suficiente memoria para la cache KV.
- Opciones de despliegue: el adaptador requiere el wrapper CDMAdapterWrapper del paquete cdm_adapter_impl y carga manual de cdm_adapter_weights.pt con torch.load; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros entrenables | Contexto | GSM8K pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CDM Adapter (Qwen 2.5 1.5B) | ~1,38M | No disponible | 47,00% (n=500) | Apache 2.0 | Hugging Face (repo DuoNeural) |
| LoRA rank-8 (Qwen 2.5 1.5B) | ~1,38M | No disponible | 47,40% (n=500) | Apache 2.0 (base) | No distribuido en este repo |
| Qwen 2.5 1.5B Instruct (base) | 0 | No disponible | 3,40% (n=500) | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) |
| HypLoRA / HPLLM / HyPASE | No disponible | No disponible | No disponible | No disponible | Referenciados como trabajo previo, sin datos en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al estar entrenado solo con GSM8K en ingles, el adaptador puede degradar o sesgar el comportamiento general del modelo base fuera de tareas aritmeticas.
- Riesgo de alucinacion: el modelo base es un LLM de 1,5B y el adaptador no incorpora mecanismos de verificacion; las soluciones matematicas pueden ser plausibles pero incorrectas.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no se especifica en la model card y depende del modelo base.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el adaptador depende del modelo base Qwen 2.5 1.5B Instruct, cuya licencia tambien debe respetarse.
- Dependencia de codigo externo: la inferencia requiere el paquete cdm_adapter_impl y el wrapper CDMAdapterWrapper, no incluidos en el repo de Hugging Face; el checkpoint se carga con torch.load, lo que implica ejecutar codigo potencialmente no auditado.
- Formato no estandar: no se distribuyen pesos en safetensors ni GGUF, lo que complica la integracion con ecosistemas de despliegue habituales (vLLM, llama.cpp, Ollama, TGI).
- Rendimiento limitado a una unica tarea: los resultados se limitan a GSM8K con n=500; no hay evidencia de generalizacion a otros dominios ni de mejoras frente a LoRA, con el que empata dentro del ruido estadistico.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por la comunidad.
- Las afirmaciones sobre "crystal self-organization" y "crystal purity" son fenomenologicas y no cuentan con validacion externa en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/DuoNeural/cdm-adapter-qwen2.5-1.5b-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
