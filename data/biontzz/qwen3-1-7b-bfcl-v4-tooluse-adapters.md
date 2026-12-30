# biontzz/Qwen3-1.7B-BFCL-v4-ToolUse-Adapters

## Resumen

Qwen3-1.7B-BFCL-v4-ToolUse-Adapters es una coleccion de adaptadores LoRA (formato PEFT) entrenados sobre Qwen/Qwen3-1.7B de Alibaba, publicados por el usuario biontzz como resultado de un proyecto de curso de NLP. El objetivo es mejorar el comportamiento del modelo base en tool use y function calling multirronda, evaluado sobre la suite oficial BFCL v4 completa (5.217 tareas, en BF16 con prefill de pensamiento).

El repositorio contiene cinco adaptadores organizados en dos etapas de entrenamiento: tres SFT de primera etapa (v3, v5, tm02), una fusion ortogonal de subespacios (m4-merged-lora) y dos adaptadores de segunda etapa sobre la fusion (rkl32b-ck20 con destilacion on-policy reverse-KL desde Qwen3-32B, y opd-ck10 con DPO on-policy). El mejor resultado publicado es 34,01 % de acierto global en BFCL v4 (+2,27 puntos porcentuales sobre la referencia del base, 31,74 %).

Es relevante porque muestra, con evaluacion reproducible y umbrales de mejora de dos puntos, que un modelo de 1,7 B parametros puede acercarse a un uso de herramientas multirronda funcional (22,62 % en multi-turno, +7,29 pp) mediante tecnicas de ajuste fino baratas: LoRA, fusion de subespacios y destilacion on-policy. El repositorio ocupa 0,5 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-1.7B; lo base es un transformer decoder-only |
| Parametros totales | no disponible (adaptador de 0,5 GB; modelo base: 1,7 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizacion | no disponible (los adaptadores se publican en safetensors; el uso descrito es BF16) |
| Idiomas soportados | no disponible (heredados del base Qwen3-1.7B, no declarados en el repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); subcarpetas m4-merged-lora, v3-ck300, v5-5400-ck1339, tm02-ck1628, rkl32b-ck20, opd-ck10 |

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre Qwen3-1.7B, un transformer causal de 1,7 B parametros. El entrenamiento se articula en dos etapas. La primera etapa son tres ajustes SFT distintos: "v3-ck300" con 3.600 ejemplos de feedback autoconstruido, "v5-5400-ck1339" con 5.400 ejemplos multi-turno ampliados y "tm02-ck1628" con 39.000 ejemplos de ToolMind en modo thinking. La segunda etapa combina los tres mediante una fusion ortogonal de subespacios con pesos 0,55·v3 + 0,25·v5 + 0,35·tm02, dando lugar a "m4-merged-lora".

Sobre esa fusion se aplican dos tecnicas posteriores: "rkl32b-ck20", destilacion on-policy por reverse-KL (top-32) desde un Qwen3-32B local durante 20 pasos, y "opd-ck10", DPO on-policy de 10 pasos con un juez "qwen3.8-flash". Ambas segundas etapas se cargan tras integrar m4 en el base con merge_and_unload, y pueden apilarse sobre el modelo fusionado. La model card menciona que las evaluaciones usan BFCL v4 completo con prefill de pensamiento (etiquetas think), pero no detalla hiperparametros de LoRA ni la composicion exacta de los datasets de la primera etapa.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredados de Qwen3-1.7B (etiquetas think).
- Tool use y function calling mejorados mediante LoRA: el foco del proyecto son las categorias de BFCL v4, incluida la multirronda.
- Gestion de conversaciones multi-turno con llamadas encadenadas a herramientas: la fusion m4 sube el multi-turno de 15,33 % a 22,62 %.
- Relevancia y deteccion de irrelevancia en la seleccion de funciones: el adaptador tm02 alcanza 93,75 % de relevance y rkl32b alcanza 77,41 % en irrelevance.
- Capacidad reflexiva sobre la propia llamada (categorias "Memory" y "Non-Live" de BFCL, con 20,00 % y 84,81 % respectivamente en los mejores adaptadores).
- Capacidades multilingues: no disponibles como dato declarado; dependen del modelo base.

## Casos de uso

- Agentes de automatizacion de tareas administrativas: el adaptador m4-merged-lora mejora la seleccion de funciones y la planificacion multirronda, util en flujos donde el modelo debe encadenar varias llamadas a API (consultar estado, actualizar, notificar) en un mismo dialogo.
- Asistentes de RAG con recuperacion en dos pasos: el modelo puede decidir primero si buscar y luego formular la consulta con los argumentos correctos, gracias al ajuste en deteccion de irrelevancia (77,41 % en irrel con rkl32b-ck20).
- Prototipado rapido de copilotos internos en un solo GPU de consumo: con 1,7 B de parametros y adaptadores LoRA de 0,5 GB, se puede desplegar en una RTX 4090 o incluso en una tarjeta de 16 GB en BF16, para validar pipelines de function calling antes de escalar a modelos mayores.
- Generacion de trazas sinteticas de llamadas a herramientas: el adaptador tm02-ck1628, entrenado con 39.000 ejemplos de ToolMind, es adecuado para generar datos de entrenamiento de tool use en dominios nuevos y luego filtrar por relevancia.
- Evaluacion de robustez de function calling en pipelines de CI: el repositorio expone todas las variantes y sus resultados en BFCL v4, de modo que se puede comparar el impacto de una fusion ortogonal frente a un DPO corto en la misma tarea antes de desplegar.
- Investigacion academica en destilacion on-policy: el adaptador rkl32b-ck20 documenta destilacion reverse-KL top-32 desde un 32B, un punto de partida reutilizable para experimentos de distillation con presupuesto reducido.
- Sistemas de soporte tecnico con llamadas a APIs de ticketing: el adaptador opd-ck10 tiene la menor tasa de truncamiento (29 casos) y el P95 mas rapido (54,98 s) en la evaluacion, adecuado para entornos con latencia acotada.

## Benchmarks y rendimiento

Resultados en BFCL v4 completo (5.217 tareas, BF16, prefill de pensamiento). La referencia del base es la media de 3 ejecuciones.

| Modelo / adaptador | Overall | Full without | Multi-turn | Otros destacados |
|---|---:|---:|---:|---|
| Base Qwen3-1.7B (media 3 runs) | 31,74 % | 46,81 % | 15,33 % | referencia |
| v3-ck300 (SFT 3.600) | 33,49 % (+1,75 pp) | 47,66 % | — | Memory 20,00 % |
| v5-5400-ck1339 (SFT 5.400) | 31,97 % (+0,23 pp) | 48,24 % | 20,00 % | — |
| tm02-ck1628 (SFT 39K) | 32,43 % (+0,69 pp) | 47,63 % | — | Relevance 93,75 % |
| m4-merged-lora (fusion) | 34,01 % (+2,27 pp) | 50,48 % (+3,67 pp) | 22,62 % (+7,29 pp) | Non-Live 84,81 % |
| rkl32b-ck20 (OPD reverse-KL) | 33,77 % (+2,03 pp) | 49,77 % (+2,96 pp) | — | Irrel 77,41 %; mejor en 5/7 categorias |
| opd-ck10 (DPO 10 pasos) | 33,27 % (+1,53 pp) | 49,33 % (+2,52 pp) | — | Web 6,50 %; P95 54,98 s; 29 truncados |

No se publican resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks fuera de BFCL v4.

## Requisitos de hardware

- VRAM estimada: el modelo base Qwen3-1.7B en BF16 requiere aproximadamente 3,4 GB para los pesos mas el cache KV; los adaptadores LoRA anaden del orden de 0,1-0,2 GB al cargarse (repo total 0,5 GB). Con cuantizacion 4 bits el base baja a ~1-1,5 GB, aunque el repositorio no publica cuantizaciones GGUF.
- GPU recomendadas: el modelo base cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y en cualquier GPU de centro de datos (A100, H100, L4, A10G). El ajuste fino de LoRA sobre este tamano es viables en una unica GPU de 16-24 GB.
- Opciones de despliegue: transformers + peft (uso documentado en la model card), con posible exportacion a vLLM o TGI si se fusiona el adaptador (merge_and_unload) y se sirve el modelo resultante. No se documenta soporte directo en llama.cpp u Ollama para los adaptadores.
- Latencia y throughput estimados: no disponibles; el unico dato de latencia es el P95 de evaluacion en BFCL v4 para opd-ck10 (54,98 s por tarea de la suite, en un entorno de evaluacion no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BFCL v4 Overall | Licencia | Notas |
|---|---|---|---|---:|---|
| Qwen3-1.7B-BFCL-v4-ToolUse-Adapters (m4) | 1,7 B + LoRA | no disponible | 34,01 % | Apache 2.0 | adaptadores PEFT sobre Qwen3-1.7B |
| Qwen3-1.7B base | 1,7 B | no disponible | 31,74 % | Apache 2.0 | referencia sin adaptador |
| Otros modelos de tool calling de ~1-3 B | no disponible | no disponible | no disponible | no disponible | no se dispone de datos comparables en la informacion proporcionada |

No se han publicado en la informacion disponible resultados comparativos con modelos externos de la misma categoria.

## Limitaciones y advertencias

- Rendimiento absoluto bajo: 34,01 % en BFCL v4 completo es un resultado modesto; el modelo falla en dos de cada tres tareas de la suite, por lo que no es apto como agente autonomo en produccion sin supervision.
- Requiere el base Qwen3-1.7B y la biblioteca peft; no es un modelo autonomo ni se distribuyen pesos fusionados listos para servir.
- Las segundas etapas (rkl32b-ck20, opd-ck10) exigen integrar primero m4-merged-lora en el base con merge_and_unload; cargar los adaptadores sin ese paso produce un comportamiento incorrecto.
- El adaptador opd-ck10 se entreno solo 10 pasos de DPO con un juez denominado "qwen3.8-flash"; el efecto puede ser sobreajustado a la distribucion de BFCL v4 y no generalizar a dominios ajenos.
- Riesgo de alucinacion en argumentos de llamada no medido: BFCL evalua acierto de la llamada, no fidelidad de los valores generados.
- Idiomas y soporte multilingue no declarados; cualquier uso fuera de ingles debe validarse.
- Sesgos: no se documentan analisis de sesgo del base Qwen3-1.7B ni del ajuste.
- El repositorio pertenece a un proyecto de curso academico; no hay garantia de mantenimiento, versionado ni soporte.
- Licencia Apache 2.0 permitida para uso comercial siempre que se conserve el aviso de copyright y se respete la atribucion; hereda tambien las condiciones del modelo base Qwen3-1.7B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/biontzz/Qwen3-1.7B-BFCL-v4-ToolUse-Adapters
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Codigo y memoria del proyecto (22 paginas): https://github.com/chendamon/NLP_Course_Project
- Datasets de feedback multi-turno autoconstruidos: https://huggingface.co/datasets/biontzz/Qwen3-1.7B-BFCL-v4-MultiTurn-Feedback
- Paper de BFCL v4: no disponible en la informacion proporcionada
