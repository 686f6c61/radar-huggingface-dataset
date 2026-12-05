# chadstthomas/CTRL-0.6B

## Resumen

CTRL-0.6B es un ajuste fino mediante QLoRA del modelo Qwen3-0.6B de Alibaba, desarrollado por chadstthomas bajo la marca Expedient. Su proposito es actuar como modelo de soporte empresarial de recuperacion aumentada (retrieval-grounded), es decir, responder preguntas de atencion al cliente apoyandose en pasajes de una base de conocimiento curada que se le inyectan en el prompt. El modelo resuelve el problema de la fidelidad numerica en respuestas de soporte: sin contexto recuperado, un modelo de este tamano inventa o pierde cifras; con los pasajes correctos delante, las reproduce con alta precision.

La relevancia actual del modelo es su perfil de despliegue: se distribuye tambien como un GGUF Q4_K_M de 378 MB que se ejecuta integramente en el navegador mediante llama.cpp compilado a WASM, sin backend ni descarga de embedder (los vectores estan precalculados). Esto lo convierte en un ejemplo practico de inferencia de un LLM en el cliente para asistencia de producto.

Arquitectura transformer decoder-only heredada de Qwen3-0.6B (596 millones de parametros totales), con un adaptador LoRA de rango 16 sobre el modelo base. El entrenamiento se realizo sobre 939 filas de QA en unos 14 minutos en una GPU de portatil de 6 GB, lo que ilustra la economia del ajuste fino para dominios estrechos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B) con adaptador LoRA (QLoRA) |
| Parametros totales | 596.049.920 (modelo base); adaptador LoRA r16 / alpha 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B; no declarada en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF de 378 MB); NF4 double-quant en entrenamiento; bf16 en computo |
| Idiomas soportados | no disponible (corpus de entrenamiento en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (build de navegador) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros, sobre el que se aplica un adaptador QLoRA con rango 16, alpha 32, learning rate 2e-4 con schedule coseno, batch efectivo de 16 y 4 epocas, completando 211 pasos en aproximadamente 14 minutos sobre una RTX 4050 Laptop de 6 GB. La cuantizacion del base durante el entrenamiento es NF4 con doble cuantizacion y computo en bf16. La supervision es solo sobre el turno del asistente, en formato Qwen ChatML con un bloque think vacio: el modelo aprende a responder directamente sin cadena de razonamiento visible.

El corpus de entrenamiento consta de 939 filas de QA: 257 revisadas manualmente por el equipo y 682 promovidas mediante verificacion automatizada contra las paginas fuente. La innovacion practica del proyecto no esta en la arquitectura sino en el protocolo de medicion: cada cifra publicada esta anclada a ficheros con hash (LINEAGE.json y MEASUREMENTS.md), y se documentan estudios negativos, como el sidecar de memoria condicional estilo Engram (tabla de lookup por n-gramas, arXiv:2601.07372), que no supero el umbral de mejora de +0.05 en recall closed-book y degradaba la precision de 0.776 a 0.617. Tambien se probo un reentrenamiento IAR con recuperacion-merge lineal (arXiv:2608.20281). La recuperacion del demo usa embeddings de BAAI/bge-small-en-v1.5 con pooling CLS y normalizacion L2, precalculados para evitar ejecutar un embedder en el navegador.

## Capacidades

- Generacion de texto conversacional orientada a soporte de producto y preguntas frecuentes.
- Recuperacion aumentada: responde con fidelidad a los pasajes inyectados en el prompt; recall de numeros de referencia del 96,2% con contexto recuperado frente al 69,2% sin contexto en el conjunto de 26 preguntas.
- Abstenerse cuando la instruccion del sistema lo indica (abstencion solo por prompt, sin puerta de confianza calibrada en esta variante).
- Ejecucion en navegador: el GGUF Q4_K_M de 378 MB corre con llama.cpp WASM mediante @wllama/wllama 2.3.1.
- Compatibilidad con endpoints (tag endpoints_compatible) y uso via PEFT sobre el base.
- No dispone de modo thinking activo (se entrena con bloque think vacio), ni vision, ni audio, ni tool calling declarado, ni capacidades multilingues verificadas.

## Casos de uso

- Asistente de soporte en la pagina web del producto: el modelo se ejecuta en el navegador del cliente con el GGUF de 378 MB y responde sobre politicas, precios y procedimientos usando los pasajes recuperados de la base de conocimiento, sin enviar datos a un servidor.
- Demo interactiva de bajo coste: integracion en un Space o pagina estatica para mostrar recuperacion aumentada sin infraestructura de GPU, gracias al binario WASM y a los vectores precalculados.
- Base para prototipos de RAG en dominios estrechos: sirve como punto de partida para equipos que quieran replicar el pipeline QLoRA (211 pasos, 14 minutos) con su propia base de 900-1000 preguntas.
- Filtrado y respuesta de FAQ internas: con el corpus de 939 pasajes, responde consultas de empleados sobre procedimientos con numeros exactos (plazos, importes, versiones), donde la precision numerica es critica.
- Evaluacion de tecnicas de memoria condicional: el repositorio documenta experimentos Engram e IAR con umbrales y resultados, util como referencia metodologica para investigadores que disenen inyeccion de conocimiento.
- Moderacion de respuestas con abstención: en flujos donde el modelo debe declinar responder si no hay contexto suficiente, la instruccion ABSTAIN del system prompt permite configurar ese comportamiento, aunque sin garantia calibrada.
- Despliegue en dispositivos con recursos limitados: cualquier build de llama.cpp ejecuta el GGUF, lo que permite usarlo en portatiles sin GPU dedicada para tareas de clasificacion o respuesta guiada.

## Benchmarks y rendimiento

| Medicion | Base Qwen3-0.6B | CTRL-0.6B closed-book | CTRL-0.6B open-book |
|---|---|---|---|
| Recall de numeros, 26 preguntas | 0.692 | 0.692 | 0.962 |
| Precision de numeros, 26 preguntas | no medida | 0.846 | 1.000 |
| Recall de numeros, 94 preguntas | 0.713 | 0.713 | no medida |
| Precision de numeros, 94 preguntas | 0.776 | 0.776 | no medida |
| Hit@3 de recuperacion | — | — | 26/26 y 94/94 |
| Tasa de aprobacion en sonda de 40 items | no disponible | 0.775 | — |
| Perplejidad WikiText-2 | no disponible | 26.92 | — |
| Tasa de numeros inventados fuera de dominio | no disponible | 0.278 | — |

La decodificacion fue greedy. El modelo no mejora al base en closed-book; la ganancia aparece exclusivamente cuando recibe los extractos recuperados. CTRL-2B, la variante mayor, alcanzo 0.772 de recall closed-book y 0.865 de precision en las mismas 26 preguntas.

## Requisitos de hardware

- Inferencia del adaptador completo en bf16: aproximadamente 1,2 GB de VRAM (596 M parametros a 2 bytes), holgado en cualquier GPU consumer.
- GGUF Q4_K_M: 378 MB en disco; cabe en CPU y en navegador, sin GPU.
- GPU recomendadas: cualquier GPU con 2 GB o mas para el adaptador; el entrenamiento se completo en una RTX 4050 Laptop de 6 GB.
- Despliegue: llama.cpp (cualquier build), @wllama/wllama 2.3.1 en navegador, PEFT sobre transformers para el adaptador, y endpoints compatibles.
- Latencia y throughput: no disponibles; el entrenamiento de 211 pasos tardo unos 14 minutos en la RTX 4050.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CTRL-0.6B | 596 M | no disponible | QLoRA sobre Qwen3-0.6B, RAG de soporte | Apache 2.0 | Hugging Face, GGUF, demo en navegador |
| Qwen3-0.6B | 596 M | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| CTRL-2B | no disponible | no disponible | Variante mayor con puerta de abstencion calibrada | no disponible | Hugging Face |
| MiniCPM5-2B | no disponible | no disponible | Base usado para calibrar el umbral Lens 0.74 de CTRL-2B | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no mejora al base sin contexto recuperado: el recall closed-book es identico (0.692 y 0.713). Su valor depende del pipeline de recuperacion.
- La abstención en el demo es solo por instruccion en el prompt; no hay puerta de confianza calibrada y el umbral Lens 0.74 de CTRL-2B no es transferible.
- Riesgo de alucinacion fuera de dominio: tasa de numeros inventados de 0.278 en la sonda OOD.
- El corpus y la evaluacion estan en ingles; no hay idiomas declarados ni validacion multilingue.
- La ventana de contexto no se especifica en la model card; conviene verificar la del base antes de disenar prompts largos.
- El estudio Engram mostro que memorizar el corpus degrada el conocimiento previo del backbone (precision de 0.776 a 0.617), advertencia relevante si se plantea inyeccion de conocimiento agresiva.
- wllama 2.x incluye una version antigua de llama.cpp: las arquitecturas Qwen cargan, pero otras mas recientes pueden no hacerlo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con 215 descargas y 0 likes, lo que implica escasa validacion externa.
- Solo 26 y 94 preguntas de evaluacion: muestras pequenas, con intervalos de confianza amplios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chadstthomas/CTRL-0.6B
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Demo en navegador: https://huggingface.co/spaces/expedient-ai/ctrl-0.6b-demo
- Descarga del GGUF: https://huggingface.co/expedient-ai/CTRL-0.6B/resolve/main/ctrl-06b-v1-q4_k_m.gguf
- CTRL-2B: https://huggingface.co/expedient-ai/CTRL-2B
- Lineage: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/LINEAGE.json
- Mediciones: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/MEASUREMENTS.md
- Estudio Engram: https://huggingface.co/expedient-ai/CTRL-0.6B/blob/main/ENGRAM.md
- Paper Engram (arXiv:2601.07372): https://arxiv.org/abs/2601.07372
- Paper IAR (arXiv:2608.20281): https://arxiv.org/abs/2608.20281
- Embedder BAAI/bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5
- wllama: https://github.com/ngxson/wllama
