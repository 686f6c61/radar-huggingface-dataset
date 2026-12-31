# manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf

## Resumen

`manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf` es un modelo de generacion de texto en formato GGUF derivado de Qwen2.5-0.5B-Instruct (494.032.768 parametros) y ajustado mediante un adaptador LoRA con SFT y DPO para una unica tarea: enrutar tickets de soporte empresarial a una de cuatro colas (billing, technical, account, feature_request) devolviendo JSON estricto con los campos `queue` y `reason`. Lo publica Manav Shrivastava, arquitecto de soluciones de IA empresarial, como parte de su coleccion Enterprise AI Fine-Tuning Ladder, que repite una misma tarea de triaje con cinco metodos distintos de fine-tuning.

El problema que aborda es el triaje local y privado de tickets sin salida de datos a servicios en la nube: al tratarse de un modelo de 0,5B cuantizado a Q4_K_M (380 MB), puede ejecutarse integramente en CPU con llama.cpp, Ollama o LM Studio, lo que lo convierte en una referencia de coste de servicio y no en un asistente generalista. Su relevancia ahora es metodologica: documenta de forma explicita un pipeline completo (adaptador LoRA fusionado, conversion a GGUF f16 y cuantizacion Q4_K_M) con una evaluacion honesta y de alcance reducido, en un momento en el que abundan los modelos pequenos sin trazabilidad de evaluacion.

La informacion disponible no detalla la longitud de contexto ni los tipos de cuantizacion mas alla de Q4_K_M y f16, por lo que esos campos se marcan como no disponibles o se acotan a lo declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct), con adaptador LoRA SFT + DPO fusionado en los pesos |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (380 MB) y f16 GGUF (949 MB) en el repositorio |
| Idiomas soportados | Ingles (en); el modelo base Qwen2.5-0.5B-Instruct es multilingue, pero el ajuste se limita a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2.5, en concreto la variante instruct de 0,5B (494.032.768 parametros de pesos completos segun los metadatos del Hub). Sobre ese modelo base se aplico un ajuste supervisado (SFT) seguido de optimizacion por preferencias con DPO mediante un adaptador LoRA, el cual se fusiono posteriormente en los pesos del modelo base. Despues, el resultado se convirtio a GGUF en precision f16 (949 MB) y se cuantizo a Q4_K_M (380 MB), donde el autor senala que las embeddings del vocabulario domino el tamano final dado lo reducido del modelo.

No se publican datos sobre el volumen o la composicion del corpus de entrenamiento mas alla del dataset `manavshrivastava/enterprise-ticket-triage` (tickets sinteticos). La innovacion tecnica destacable no es arquitectonica, sino de metodologia reproducible: el mismo pipeline de ajuste se evalua de forma honesta y se acota el alcance de la evaluacion (8 tickets sinteticos de hold-out, JSON valido 8/8 y cola correcta 8/8 medidos sobre el adaptador antes de la fusion y cuantizacion). No hay informacion sobre tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Enrutamiento de tickets de soporte a cuatro colas (`billing`, `technical`, `account`, `feature_request`) devolviendo JSON estricto con `queue` y `reason`.
- Generacion de texto en modalidad conversacional de un solo turno (la documentacion recomienda `--single-turn`).
- Salida estructurada JSON con validacion documentada en la evaluacion del autor.
- Ejecucion local en CPU mediante llama.cpp, Ollama o LM Studio.
- Capacidad multilingue heredada del modelo base Qwen2.5, aunque el ajuste solo se evaluo en ingles.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Triaje local de tickets en entornos con requisitos de privacidad: el modelo clasifica un ticket en una de las cuatro colas sin que el texto abandone la maquina, gracias a que el archivo Q4_K_M de 380 MB se ejecuta en CPU con llama.cpp y permite cumplir politicas de no exfiltracion de datos.
- Referencia de coste de servicio para modelos de 0,5B: permite estimar el throughput y la latencia de un despliegue en CPU (18,5 tokens/s de generacion y 104,6 tokens/s de prompt en un equipo de 4 nucleos) antes de decidir si conviene escalar a hardware mayor o a un modelo mas grande.
- Preclasificacion de la cola de un helpdesk: como paso previo a un enrutado humano, el modelo reduce el trabajo manual en tickets sinteticos o de bajo riesgo; la propia model card recomienda que una persona confirme los tickets ambiguos.
- Prototipado de pipelines de ajuste: sirve como ejemplo reproducible de un flujo SFT + DPO con LoRA, fusion, conversion a GGUF y cuantizacion, util para equipos que quieran replicar el proceso con sus propios datos.
- Punto de partida para adaptar un ticket triage a dominios propios: el modelo base de 0,5B y el formato de salida JSON fijo permiten reentrenar el adaptador con nuevas colas o lenguajes sin rehacer la arquitectura.
- Generacion de salida estructurada en herramientas internas: el JSON valido documentado (8/8 en el conjunto de prueba) permite que un sistema aguas abajo consuma `queue` y `reason` sin parseo heuristico, siempre que la salida se valide con un esquema.
- Evaluacion comparativa de metodos de fine-tuning: al pertenecer a la coleccion Enterprise AI Fine-Tuning Ladder, el artefacto permite contrastar el resultado de este pipeline con las otras cuatro variantes sobre la misma tarea.

## Benchmarks y rendimiento

Los datos proceden del `model-index` declarado por el autor (sin verificacion independiente, `verified: false`), sobre el split de test de `manavshrivastava/enterprise-ticket-triage` (8 tickets sinteticos de hold-out):

| Metrica | Valor | Nota |
|---|---|---|
| Queue accuracy (ticket queue routing) | 1,00 (8/8) | Medido sobre el adaptador antes de la fusion y la cuantizacion |
| JSON validity (ticket queue routing) | 1,00 (8/8) | Medido sobre el adaptador antes de la fusion y la cuantizacion |
| Velocidad de generacion (llama.cpp, CPU de 4 nucleos) | 18,5 tokens/s | Generacion; el prompt se proceso a 104,6 tokens/s |
| Throughput de prompt (llama.cpp, CPU de 4 nucleos) | 104,6 tokens/s | Dato de la seccion de ejecucion local de la model card |

El autor indica expresamente que el efecto de la cuantizacion se comprobo con un ejemplo de JSON de facturacion correcto en CPU, no con un conjunto de hold-out amplio. No hay resultados publicados de MMLU, HumanEval, GSM8K u otros benchmarks generales para este artefacto.

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q4_K_M ocupa 380 MB y el f16 GGUF ocupa 949 MB; el modelo completo en f16 requiere al menos esos 949 MB de memoria util, mas overhead de contexto.
- GPU recomendadas: no hay datos especificos; por tamano, cualquier GPU con mas de 1 GB de VRAM puede cargarlo en f16 (RTX 3060 o superior, A100, H100 sin problemas), aunque el caso de uso declarado es CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU actual, dado el tamano de 0,5B; el autor lo orienta a ejecucion en CPU sin GPU.
- Opciones de despliegue: llama.cpp (verificado con `llama-cli` en un equipo de 4 nucleos), Ollama y LM Studio, segun la model card; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia del Hub.
- Latencia y throughput estimados: 104,6 tokens/s de procesamiento de prompt y 18,5 tokens/s de generacion en una CPU de 4 nucleos con llama.cpp; el ejemplo de ejecucion con `-n 48` y `--temp 0` limita la salida a 48 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf | 494.032.768 | no disponible | Triaje de tickets (JSON), GGUF Q4_K_M | Apache 2.0 | Hugging Face (771 descargas, 1 like) |
| Qwen/Qwen2.5-0.5B-Instruct (modelo base) | 0,5B | no disponible en la informacion | Instrucciones generales, sin fine-tuning de triaje ni salida JSON forzada | Apache 2.0 | Hugging Face |
| manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo | 0,5B + adaptador | no disponible | Adaptador LoRA fuente antes de fusion y cuantizacion | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de benchmark comparativos con otros modelos de triaje ni con otras variantes de fine-tuning de la misma coleccion.

## Limitaciones y advertencias

- Evaluacion muy reducida: 8 tickets sinteticos de hold-out, con motivos plantillados y solo cuatro colas; el autor lo describe como una comprobacion de pipeline, no como una afirmacion de produccion.
- Efecto de la cuantizacion no verificado a escala: solo se comprobo con un ejemplo de JSON de facturacion correcto en CPU, no con un conjunto grande de hold-out.
- No usar para cierre automatizado de tickets ni para respuestas directas al cliente, segun la model card; los tickets ambiguos deben ser confirmados por una persona.
- Riesgo de alucinacion en la justificacion (`reason`) y en la asignacion de cola fuera de las cuatro categorias previstas; conviene validar la salida con un esquema JSON antes de consumirla.
- Idioma: el ajuste es en ingles (`en`); el comportamiento en castellano no esta evaluado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible, por lo que no puede garantizarse el manejo de conversaciones largas o hilos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero la ausencia de validacion en produccion y el reducido conjunto de evaluacion son el caveat principal.
- Los resultados del `model-index` estan marcados como no verificados (`verified: false`) y corresponden al adaptador antes de la fusion y la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador LoRA fuente: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Coleccion Enterprise AI Fine-Tuning Ladder: https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Sitio personal del autor: https://manavshrivastavagit.github.io
- GitHub del autor: https://github.com/manavshrivastavagit
- Newsletter AI at Scale en LinkedIn: https://www.linkedin.com/newsletters/ai-at-scale-7434854339673772032/
- Medium: https://medium.com/@manavshrivastava
- Substack: https://substack.com/@manavshrivastav
- Google Scholar: https://scholar.google.com/citations?user=pnl6W3MAAAAJ&hl=en
- Libro AI at Scale en Amazon India: https://www.amazon.in/dp/B0GR1R17YR
