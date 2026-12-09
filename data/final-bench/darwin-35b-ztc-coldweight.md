# FINAL-Bench/Darwin-35B-ZTC-ColdWeight

## Resumen

Darwin-35B-ZTC-ColdWeight es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por FINAL-Bench, construido sobre la generacion Qwen4 y distribuido con licencia Apache 2.0. Combina tres tecnologias propietarias del autor: Darwin (evolucion de modelos a partir de modelos padre), ZTC o Zero-Token Confidence (una capa de decision que estima la confianza interna del modelo sin consumir tokens adicionales) y ColdWeight (inyeccion de conocimiento fundamentado en tiempo de respuesta sin modificar los pesos). El modelo declara 35B parametros totales con aproximadamente 3B activos por token, aunque el recuento real de safetensors en el repositorio asciende a 56.823.261.843 parametros.

Su propuesta central es el computo adaptativo en tiempo de test: el modelo responde primero con un presupuesto de razonamiento de 49.152 tokens y, en funcion de la confianza estimada por ZTC, solo las preguntas de baja confianza se vuelven a resolver con un presupuesto duplicado y voto mayoritario. Segun la model card, este protocolo eleva el resultado en GPQA Diamond de 168/198 a 176/198 (88,89). Esta orientado a razonamiento cientifico, matematicas, agentes y recuperacion aumentada, con soporte bilingue ingles-coreano.

Es relevante ahora porque ejemplifica una tendencia creciente: separar el conocimiento factual del modelo base y gestionarlo como un almacen externo (ColdWeight) mientras el modelo se reserva para razonamiento, ademas de usar senales de calibracion interna para decidir donde gastar computo. El modelo se publica en FP8, con soporte declarado para vLLM, text-generation-inference y despliegue en DGX Spark y H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (familia qwen4_moe), con capa de decision ZTC y modulo ColdWeight |
| Parametros totales | 56.823.261.843 (segun safetensors); la model card declara 35B |
| Parametros activos | Aproximadamente 3B por token (variante A3B) |
| Longitud de contexto | No disponible de forma explicita; el presupuesto de pensamiento llega a 49.152 tokens y 98.304 en la segunda pasada |
| Tipos de cuantizacion | FP8 en la publicacion principal; existe una variante GGUF para CPU en el repositorio POCKET |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); GGUF en el repositorio POCKET-Darwin-35B-ZTC-ColdWeight-GGUF |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso de la generacion Qwen4, con aproximadamente 3B parametros activos por token sobre un total declarado de 35B (el recuento real de safetensors indica 56,8B, discrepancia que la model card no explica). Sobre esa base, FINAL-Bench aplica su metodologia Darwin, descrita como una evolucion de modelos que parte de modelos padre y conserva unicamente las modificaciones que producen mejoras medibles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

Las innovaciones tecnicas declaradas son tres. ZTC (Zero-Token Confidence) lee el estado interno del modelo para estimar la confianza de cada respuesta sin generar tokens adicionales, y se usa como puerta para el computo adaptativo: solo las preguntas de baja confianza o con pensamiento truncado se re-resuelven con presupuesto duplicado y voto mayoritario. ColdWeight inyecta conocimiento externo (en el caso documentado, Wikipedia en coreano de diciembre de 2026) en el momento de la respuesta sin tocar los pesos, lo que convierte parte del rendimiento en un problema de recuperacion mas que de memorizacion. El modelo se distribuye en FP8 y declara compatibilidad con vLLM y text-generation-inference.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y cadena de pensamiento, con presupuesto de pensamiento configurable (hasta 49.152 y 98.304 tokens en el protocolo de evaluacion).
- Razonamiento cientifico y STEM de nivel avanzado, orientado explicitamente a GPQA Diamond, matematicas y preguntas de nivel posgrado.
- Estimacion de confianza y calibracion mediante ZTC, util para enrutar respuestas a revision humana o a una segunda pasada.
- Computo adaptativo en tiempo de test: autoconstencia y voto mayoritario sobre el subconjunto de preguntas de baja confianza.
- Recuperacion aumentada y fundamentacion de conocimiento con ColdWeight, sin reentrenamiento.
- Soporte bilingue ingles-coreano, con enfasis declarado en conocimiento factual coreano.
- Capacidades de agente y conversacion multi-turno (etiquetas agent, chat, conversational, instruct).
- Procesamiento image-text-to-text segun las etiquetas del repositorio, aunque la model card no detalla el modulo de vision.
- Soporte declarado de tool calling y function calling a traves de las etiquetas de agente, sin especificacion de formato en la informacion disponible.

## Casos de uso

- Razonamiento cientifico asistido: el modelo puede resolver preguntas de nivel GPQA con un primer pase rapido y derivar a segunda pasada solo las de baja confianza, lo que reduce coste frente a aplicar voto mayoritario a todas las consultas.
- Atencion al cliente en coreano e ingles: la combinacion de conversacion multi-turno y ColdWeight permite responder con conocimiento factual actualizado (por ejemplo, catalogo o base de conocimiento interna) sin reentrenar el modelo.
- Sistemas RAG con control de calidad: la senal de confianza de ZTC sirve como umbral para decidir si una respuesta se entrega, se reformula con mas contexto o se escala a un humano.
- Generacion de codigo y asistencia tecnica: el modo thinking con presupuesto amplio y el soporte de tool calling permiten integrarlo en pipelines de desarrollo con llamadas a herramientas externas.
- Analisis de documentacion tecnica larga: el presupuesto de pensamiento de decenas de miles de tokens facilita el razonamiento sobre expedientes, papers o informes extensos.
- Despliegue en hardware de borde o工作站 compacta: la variante GGUF del repositorio POCKET permite ejecucion en CPU y portatiles, y la model card menciona DGX Spark como plataforma de referencia.
- Evaluacion y benchmarking interno: el protocolo ZTC documentado en `.eval_results/gpqa_diamond.yaml` puede replicarse para medir calibracion y computo adaptativo en dominios propios.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| GPQA Diamond | 88,89 (176/198) | ZTC-gated adaptive compute; primer pase 168/198, 67 preguntas re-resueltas con presupuesto duplicado y voto mayoritario |
| GPQA Diamond (primer pase) | 84,85 (168/198) | Greedy, thinking on, presupuesto 49.152 tokens |
| GPQA Diamond, Qwen4-35B-A3B (referencia del autor) | 86,9 | Reportado por el proveedor |
| MultiLoKo (ko, dev) | 24,8 sin ColdWeight; 82,0 con ColdWeight | 250 preguntas, DGX Spark, temperatura 0 |
| KorQuAD 1.0 (validation) | 18,8 sin ColdWeight; 79,2 con ColdWeight | 250 preguntas, DGX Spark, temperatura 0 |
| Set interno de 591 preguntas factuales coreanas | 13,8 sin ColdWeight; 75,8 con ColdWeight | Construido desde Wikipedia coreana, puntuacion automatica |
| KoBALT (580 items held-out) | 0,6310 frente a 0,6241 del base Qwen4 | Longitud media de salida -17% (8.080 a 6.669 tokens); truncamientos 53 a 36 |
| Ko-MuSR (503 items held-out) | 0,7555 frente a 0,7495 del base Qwen4 | Longitud media de salida -25% (1.360 a 1.024 tokens) |

Nota: los resultados de GPQA Diamond incluyen computo adicional en la segunda pasada, por lo que no son directamente comparables con evaluaciones de un solo pase. Las cifras de ColdWeight miden recuperacion de conocimiento desde un almacen que contiene la misma Wikipedia coreana usada para construir las preguntas.

## Requisitos de hardware

- VRAM estimada en FP8: en torno a 57 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 80 GB para contexto largo.
- GPU recomendadas: H200 (mencionada en la model card), A100 80 GB, H100 80 GB; DGX Spark como plataforma de referencia declarada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en FP8; la via practica es la variante GGUF cuantizada del repositorio POCKET para CPU o GPU con poca memoria.
- Opciones de despliegue: vLLM y text-generation-inference (declarados), transformers, llama.cpp u Ollama mediante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste depende fuertemente del presupuesto de pensamiento y de si se activa la segunda pasada de ZTC.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Darwin-35B-ZTC-ColdWeight | 35B declarados (56,8B en safetensors) | ~3B | No disponible | 88,89 con computo adaptativo | Apache 2.0 | Hugging Face, FP8 y GGUF |
| Qwen4-35B-A3B | 35B | ~3B | No disponible | 86,9 (reportado por el proveedor) | No disponible en la informacion | Referencia citada por el autor |
| Alternativas MoE de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion con Qwen4-35B-A3B es la unica disponible y procede del propio autor del modelo; la ventaja de 88,89 frente a 86,9 se obtiene con computo adicional en 67 de las 198 preguntas, por lo que la comparacion no es equivalente en coste.

## Limitaciones y advertencias

- Discrepancia entre los 35B declarados y los 56,8B reales en safetensors; conviene verificar el tamano antes de dimensionar infraestructura.
- El resultado de GPQA Diamond depende de un protocolo de computo adaptativo con segunda pasada y voto mayoritario; no equivale a una evaluacion de un solo pase y no es directamente comparable con cifras estandar.
- Las mejoras de ColdWeight miden recuperacion de un almacen que contiene la misma Wikipedia coreana usada para generar las preguntas; el rendimiento en dominios sin ese almacen no esta documentado.
- Cobertura linguistica limitada a ingles y coreano; el rendimiento en castellano no esta evaluado.
- No se detallan datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinacion en conocimiento factual cuando ColdWeight no esta disponible o el almacen no cubre el dominio.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la model card esta truncada; la validacion independiente es practicamente inexistente.
- Aunque la licencia es Apache 2.0, el uso comercial deberia acompanarse de una evaluacion propia de calibracion y de las dependencias de la pila ZTC/ColdWeight, cuyo codigo no se detalla en la informacion disponible.
- El soporte de vision aparece en las etiquetas pero no se describe en la model card; no debe asumirse en produccion sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-35B-ZTC-ColdWeight
- Variante GGUF para CPU: https://huggingface.co/FINAL-Bench/POCKET-Darwin-35B-ZTC-ColdWeight-GGUF
- Coleccion Darwin Family: https://huggingface.co/collections/FINAL-Bench/darwin-family
- Coleccion ZTC Models: https://huggingface.co/collections/FINAL-Bench/ztc-models-jev-ecosystems
- Paper Darwin Family (arXiv 2605.14386): https://huggingface.co/papers/2605.14386
- Paper Latin Square (arXiv 2609.20269): https://huggingface.co/papers/2609.20269
- Dataset GPQA: https://huggingface.co/datasets/Idavidrein/gpqa
- Sitio del autor: https://vidraft.net
- Contacto: vidraft@mail.vidraft.net
