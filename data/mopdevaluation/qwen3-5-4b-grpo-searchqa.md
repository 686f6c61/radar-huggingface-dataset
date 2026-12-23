# mopdEvaluation/Qwen3.5-4B-GRPO-SearchQA

## Resumen

`Qwen3.5-4B-GRPO-SearchQA` es un ajuste fino del modelo base `Qwen/Qwen3.5-4B` desarrollado por el equipo de MOPD-Bench (aim-uofa) y publicado en el repositorio `mopdEvaluation`. Se trata de un modelo especializado en razonamiento de recuperacion multi-turno para preguntas y respuestas (Search-QA), entrenado mediante Group Relative Policy Optimization (GRPO) sobre datos de Search-R1 NQ y HotpotQA (169.615 preguntas sobre un indice E5 de Wikipedia de 21 millones de pasajes). El modelo esta disenado para ejecutar hasta 4 turnos de recuperacion antes de responder.

Su relevancia radica en su papel como "teacher" congelado dentro del benchmark MOPD-Bench (arXiv:2612.36522), cuyo objetivo es evaluar la destilacion on-policy multi-profesor para consolidar capacidades de seis dominios distintos en un unico estudiante de 4B. Este checkpoint concreto es el especialista de Search-QA a escala 4B, uno de los 18 profesores publicados (3 escalas x 6 dominios). El modelo tiene aproximadamente 4.000 millones de parametros, se distribuye en formato safetensors compatible con `transformers` y vLLM, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.5-4B; detalles internos no disponibles) |
| Parametros totales | ~4B (segun nombre del modelo y modelo base; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (safetensors en BF16/FP16 presumiblemente; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |
| Modelo base | Qwen/Qwen3.5-4B |
| Metodo de entrenamiento | GRPO (reinforcement learning) |
| Dominio objetivo | Search-QA multi-turno (hasta 4 turnos de recuperacion) |
| Dataset de entrenamiento | Search-R1 NQ + HotpotQA (169.615 preguntas, indice Wikipedia E5 de 21M pasajes) |
| Benchmark in-domain | Search-QA (3.125 preguntas estratificadas de 7 datasets de QA) |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer denso de la familia Qwen3.5, y se somete a un ajuste fino con GRPO (Group Relative Policy Optimization), una variante de RL sin critic que optimiza recompensas por grupo. El entrenamiento se centra en tareas de Search-QA multi-turno: el modelo aprende a formular consultas de recuperacion, integrar los pasajes devueltos por un indice de Wikipedia (E5, 21M pasajes) y razonar sobre la respuesta final, con hasta 4 turnos de recuperacion. El dataset de entrenamiento combina Search-R1 NQ y HotpotQA, con 169.615 preguntas en total.

La innovacion principal no esta en la arquitectura del modelo en si (que hereda la del base), sino en su rol dentro de MOPD-Bench: es un "teacher" congelado especializado en un dominio que se utiliza para destilar conocimiento hacia un estudiante unico de 4B. El paper asociado (arXiv:2612.36522) propone evaluar la consolidacion de capacidades mediante destilacion on-policy multi-profesor, y este checkpoint es uno de los 18 profesores publicados. No se detallan en la informacion disponible hiperparametros de GRPO, numero de pasos, composicion exacta de recompensas ni detalles de la funcion de recompensa.

## Capacidades

- Razonamiento de recuperacion multi-turno: hasta 4 turnos de consulta a un indice de recuperacion antes de emitir la respuesta final.
- Generacion de texto conversacional orientada a preguntas y respuestas.
- Razonamiento multi-paso sobre pasajes recuperados (estilo HotpotQA, que requiere combinar informacion de multiples documentos).
- Capacidad de formular consultas de busqueda intermedias (query generation) como parte del bucle de recuperacion.
- Integracion con pipelines de RAG (retrieval-augmented generation) y entornos de evaluacion de agentes de busqueda.
- Soporte de tool calling / function calling: no disponible explicitamente en la model card (el bucle de recuperacion se gestiona a nivel de entorno, no necesariamente via function calling nativo).
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de destilacion multi-profesor: usar este checkpoint como teacher congelado en MOPD-Bench para destilar la capacidad de Search-QA hacia un estudiante de 4B, comparando la consolidacion frente a otros dominios (matematicas, codigo, instrucciones, ALFWorld, WebShop).
- Sistemas de QA sobre Wikipedia a gran escala: el modelo esta entrenado sobre un indice E5 de 21M pasajes, por lo que es adecuado para responder preguntas factuales y multi-salto con recuperacion iterativa.
- Preguntas multi-salto (HotpotQA): su entrenamiento incluye HotpotQA, lo que lo hace util para preguntas que requieren combinar evidencia de varios articulos mediante multiples turnos de recuperacion.
- Investigacion en RL para agentes de busqueda: sirve como referencia o linea base para comparar algoritmos de RL (GRPO frente a otras variantes) en tareas de recuperacion multi-turno.
- Generacion de consultas de busqueda intermedias: puede integrarse en un pipeline RAG para reformular y descomponer preguntas complejas en subconsultas antes de la recuperacion final.
- Benchmarking de consolidacion de capacidades: permite medir cuanto de la habilidad de Search-QA se retiene cuando se destila junto con otras cinco habilidades en un unico estudiante, un problema practico en el despliegue de modelos pequenos multiuso.
- Fine-tuning posterior en dominio: al estar bajo Apache 2.0 y en safetensors, puede servir como punto de partida para ajustes adicionales en tareas de QA especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el benchmark in-domain Search-QA (3.125 preguntas estratificadas de 7 datasets) y el script de evaluacion `scripts/eval_gpu.sh --teacher searchqa --size 4b --benchmarks searchqa`, pero no incluye tablas de resultados numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo denso de ~4B en BF16, se suele requerir del orden de 8-10 GB de VRAM (pesos mas overhead de KV cache), pero este dato no esta confirmado en la model card.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar que funcione en GPUs consumer de gama alta (p. ej. RTX 4090) y en GPUs de datacenter (A100, H100), pero no hay confirmacion en la informacion.
- Cabe en consumer GPU: no confirmado; el repo pesa 9,3 GB, lo que sugiere pesos en BF16/FP16 y encaje en GPUs con >=12 GB si se usa cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: `transformers` y vLLM (mencionados explicitamente en la model card). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-GRPO-SearchQA (este) | ~4B | No disponible | Search-QA multi-turno (teacher) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-math | ~4B | No disponible | Matematicas (teacher) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen3.5-4B-GRPO-code | ~4B | No disponible | Generacion de codigo (teacher) | Apache 2.0 | Hugging Face (mopdEvaluation) |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Generalista | Apache 2.0 | Hugging Face |

Los tres primeros son profesores del mismo suite MOPD-Bench a escala 4B, diferenciados solo por el dominio de entrenamiento GRPO. El modelo base Qwen3.5-4B es el punto de partida comun. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado exclusivamente para Search-QA multi-turno; su rendimiento fuera de ese dominio (matematicas, codigo, instrucciones generales) no esta garantizado y probablemente sea inferior al del base.
- Dependencia del entorno de recuperacion: el bucle de recuperacion (indice E5 de Wikipedia, hasta 4 turnos) forma parte del entorno de entrenamiento; fuera de ese entorno o con otro indice, el comportamiento puede degradarse.
- Riesgo de alulcinacion: como todo modelo de QA con recuperacion, puede generar respuestas incorrectas si los pasajes recuperados son irrelevantes o si el modelo no cita correctamente la evidencia.
- Idiomas no declarados: no se especifican los idiomas soportados; no asumir multilingue sin validacion.
- Contexto no disponible: se desconoce la longitud de contexto maxima, lo que limita el diseno de pipelines que dependan de ventanas largas.
- Uso comercial: permitido bajo Apache 2.0, pero el modelo deriva de Qwen3.5-4B y conviene verificar las condiciones del modelo base (aunque la model card indica Apache 2.0 para el checkpoint).
- Recuento de parametros no verificado: el tamano exacto de pesos y los requisitos de VRAM deben medirse en el entorno real antes de planificar despliegues.
- Orientado a investigacion: su proposito principal es servir como teacher en MOPD-Bench; no esta pensado como modelo de produccion generalista.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-SearchQA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Project Page: https://aim-uofa.github.io/MOPD-Bench
- GitHub Repository: https://github.com/aim-uofa/MOPD-Bench
- Dataset & Environment Assets: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
