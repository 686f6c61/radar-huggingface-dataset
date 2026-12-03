# chenyumo/moziAI-35B-A3B-MOE-MTP

## Resumen

MoziAier-35B-V3.9 es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo MoziAier (usuario chenyumo en Hugging Face), orientado a tareas de dominio financiero y a la ejecución de tareas de largo horizonte. Se construye sobre el modelo base Occamy-1.0-35B-A3B, que sigue la arquitectura Qwen3.6-35B-A3B, y añade la metodología de entrenamiento propia del equipo, un marco de razonamiento de siete dimensiones, un mecanismo de agente denominado LOOP y un algoritmo de cuantización híbrida propietario llamado MoziSmartBit.

La propuesta diferencial del modelo es su relación entre capacidad y huella de memoria: con 34.660.610.688 parámetros totales en un esquema MoE, el archivo GGUF cuantizado ocupa 13,95 GB (frente a los 21-22 GB de un Q4_K_M convencional), lo que permite ejecutarlo desde 8 GB de VRAM con offload a RAM del sistema, o de forma completamente residente en una GPU de 16 GB con contexto de 250K. Soporta visión mediante un módulo mmproj separado de 0,61 GB y tool calling.

La versión V3.9, publicada el 23 de noviembre de 2026, se centra en la estabilidad de tareas multi-paso sobre un contexto de clase 250K (262.144 tokens), lo que la hace adecuada para agentes que encadenan decenas de llamadas a herramientas, análisis de documentos extensos o trabajo de ingeniería sobre múltiples archivos. El modelo se distribuye en formato GGUF para llama.cpp y clientes compatibles como Ollama, LM Studio o Jan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), arquitectura Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (35B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | MoziSmartBit hybrid (capas de expertos IQ3_XXS con imatrix occamy); KV cache q4_0 (obligatorio) o q8_0 (no cabe en 16 GB) |
| Idiomas soportados | en, zh (heredados del base: 201 idiomas y dialectos según model card) |
| Licencia | other (uso comercial gratuito según la model card) |
| Formato de pesos | GGUF (llama.cpp), mmproj Q8_0 para visión |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts de 35B parámetros totales, heredada del base Occamy-1.0-35B-A3B, que a su vez sigue el diseño Qwen3.6-35B-A3B. El número de parámetros activos por token no se especifica en la información disponible. Sobre esta base, el equipo MoziAier aplica su propia metodología de entrenamiento, un marco de razonamiento estructurado en siete dimensiones que adapta la profundidad del pensamiento a la complejidad de la tarea, y un mecanismo de agente LOOP orientado a la autoverificación en trabajos complejos.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica más destacada es el algoritmo de cuantización híbrida MoziSmartBit, que combina capas de expertos en IQ3_XXS con una imatrix específica (occamy) y logra una perplejidad de 8,3044, solo un 0,47 % superior a la del modelo en BF16, reduciendo el peso en disco de 21-22 GB a 13,95 GB. El modelo no incluye cabeza MTP, por lo que la decodificación especulativa no está soportada y debe permanecer desactivada.

## Capacidades

- Generación de texto y razonamiento estructurado mediante el marco de siete dimensiones adaptado a la complejidad de la tarea.
- Ejecución de tareas de largo horizonte (long-horizon): cadenas multi-paso estables sobre contexto de clase 250K, con autoverificación vía mecanismo LOOP.
- Tool calling y function calling para integración en agentes.
- Capacidades de visión: lectura de capturas de pantalla locales y gráficos mediante el módulo mmproj Q8_0.
- Dominio financiero: preguntas y respuestas financieras y codificación de estrategias cuantitativas.
- Capacidades multilingües: herencia de los 201 idiomas y dialectos del base Qwen3.6, con comprensión excelente en chino e inglés según la model card.
- Modo de razonamiento adaptativo según complejidad de la tarea.
- Modelo etiquetado como "uncensored" por el autor.

## Casos de uso

- Análisis de documentos financieros extensos: el modelo puede procesar informes anuales, prospectos o transcripciones de resultados completos dentro de su ventana de 250K tokens, manteniendo coherencia entre secciones y permitiendo preguntas de seguimiento sobre el mismo documento sin recargar contexto.
- Agentes autónomos con decenas de llamadas a herramientas: gracias al mecanismo LOOP y al contexto largo, puede encadenar flujos de trabajo multi-paso (consulta de APIs, cálculo, validación) sin perder el hilo, adecuado para automatización de back-office financiero.
- Generación y revisión de código de estrategias cuantitativas: soporta tool calling y puede integrarse en pipelines donde se generan, ejecutan y validan scripts de backtesting sobre datos de mercado.
- Asistente de atención al cliente especializado en productos financieros: conversaciones multi-turno con contexto largo y capacidad de consultar herramientas internas (saldos, historial, estado de solicitudes) mediante function calling.
- Análisis de gráficos y capturas de pantalla: el módulo de visión permite interpretar charts de cotizaciones, dashboards de riesgo o capturas de terminales de trading y extraer conclusiones en texto.
- Ingeniería asistida sobre múltiples archivos: con 250K de contexto puede mantener en memoria varios archivos de un repositorio y realizar refactorizaciones o auditorías cruzadas sin fragmentar el trabajo.
- Despliegue local en estaciones de trabajo con GPU de consumo: al caber en 16 GB de VRAM de forma residente (o 8 GB con offload), permite prototipar agentes financieros en hardware asequible sin depender de APIs externas.

## Benchmarks y rendimiento

La model card menciona una evaluación siguiendo la línea base de Occamy-1.0 (MMLU, GSM8K, HumanEval y otros) y una perplejidad de 8,3044 (+0,47 % respecto a BF16), pero los resultados numéricos de los benchmarks no están incluidos en la información disponible.

| Metrica | Resultado |
|---|---|
| Perplejidad (IQ3_XXS hybrid) | 8,3044 (+0,47 % vs BF16) |
| MMLU | no disponible |
| GSM8K | no disponible |
| HumanEval | no disponible |

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB, con offload de capas a RAM del sistema (contexto de 16K-32K, KV cache q4_0); funcional pero más lento.
- VRAM recomendada: 12 GB para 64K-128K de contexto (Q&A de documentos diario); 16 GB para contexto de 192K con unos 0,4 GB de margen, o 250K medido en unos 15,5 GB (al límite).
- 24 GB o más: contexto completo de 256K más visión, configuración más segura.
- El KV cache debe ser q4_0; q8_0 incrementa la VRAM lo suficiente como para no caber en una tarjeta de 16 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja` y plantilla de chat explícita), Ollama (mediante Modelfile), LM Studio, Jan.
- Es obligatorio especificar la plantilla de chat (`MoziAier-35B-V3.9-chat-template.jinja`); los clientes principales no leen de forma fiable la plantilla embebida en el GGUF.
- Decodificación especulativa: no soportada (sin cabeza MTP), debe permanecer desactivada.
- Parámetros recomendados: temperatura 0,6-0,7, top_p 0,9-0,95, top_k 20, repeat_penalty 1,0-1,05, flash attention activada, 1 slot paralelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MoziAier-35B-V3.9 | 35B MoE (34,66B) | 256K | other (uso comercial gratuito) | GGUF | Cuantización híbrida de 13,95 GB; visión; tool calling; dominio financiero |
| Occamy-1.0-35B-A3B (base) | 35B MoE | no disponible | no disponible | no disponible | Base del modelo; arquitectura Qwen3.6-35B-A3B |
| Ornith-1.5-35B-A3B (base anterior de V3.8) | 35B MoE | no disponible | no disponible | no disponible | Base de la versión V3.8, no comparable directamente con V3.9 |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- La plantilla de chat debe configurarse explícitamente en la mayoría de clientes; de lo contrario pueden aparecer marcadores de rol incorrectos o formato de tool calling erróneo, e incluso fallos de arranque en llama.cpp.
- El modelo está etiquetado como "uncensored", lo que implica menor filtrado de contenido y mayor necesidad de salvaguardas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente crítico en dominio financiero; requiere verificación humana y anclaje a fuentes.
- La decodificación especulativa no está soportada; no puede aprovecharse la aceleración por cabeza MTP.
- El KV cache q8_0 no cabe en GPU de 16 GB, lo que limita la configuración a q4_0 en hardware de consumo.
- La licencia es "other" con uso comercial gratuito según la model card, pero no se detallan los términos legales completos; conviene revisarlos antes de un despliegue comercial.
- Los idiomas declarados en Hugging Face son en y zh; el soporte de los 201 idiomas del base es una afirmación de la model card no verificada de forma independiente.
- El rendimiento en tareas de largo horizonte sobre 250K puede degradarse en configuraciones al límite de VRAM (16 GB con 250K), según advierte el propio autor.
- No hay datos publicados de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información disponible, lo que dificulta la comparación objetiva con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/chenyumo/moziAI-35B-A3B-MOE-MTP
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- README en chino simplificado: README.zh.md (referenciado en la model card)
- README en chino tradicional: V3.9/README.zh-hant.md
- README en japonés: V3.9/README.ja.md
- README en coreano: V3.9/README.ko.md
- README en hindi: V3.9/README.hi.md
- README en alemán: V3.9/README.de.md
- README en francés: V3.9/README.fr.md
- README en neerlandés: V3.9/README.nl.md
- README en italiano: V3.9/README.it.md
- README en ruso: V3.9/README.ru.md
