# KeremTT/paladin-4b-v1

## Resumen

Paladin 4B v1 es un ajuste fino mediante LoRA del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario KeremTT y orientado a tareas de asistencia educativa en turco. Se trata de la segunda iteracion de la familia Paladin, una serie de modelos pequenos pensada para funcionar en hardware de consumo y para desplegarse localmente con llama.cpp u Ollama. El modelo resuelve el problema de disponer de un asistente conversacional en turco con un tamano manejable (4.022 millones de parametros) y licencia permisiva.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros totales y un repositorio de 2,5 GB que contiene unicamente una cuantizacion GGUF de 4 bits (Q4_K_M). No se publican pesos en safetensors ni versiones en bf16 dentro de este repositorio.

Es relevante ahora por dos motivos: por un lado, demuestra el flujo habitual de ajuste fino con LoRA sobre modelos Qwen3 pequenos para dominios verticales (educacion en turco); por otro, el propio autor lo ha marcado como archivado y recomienda migrar a Paladin v5, que incorpora SFT y DPO, soporte de 13 herramientas y respuestas con citas. La ficha se limita, por tanto, a documentar una version historica de la familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo publicado: `paladin-4b-v1.Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino con LoRA sobre Qwen3-4B-Instruct-2507, un transformer denso de 4.022 millones de parametros. La model card indica que el entrenamiento se realizo en dos fases encadenadas: esta v1 constituye el punto de partida y la v2 continuo el entrenamiento a partir de la LoRA de esta version. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en esta version (el DPO se introduce en la v5).

La innovacion tecnica destacable no esta en la arquitectura, heredada de Qwen3, sino en el enfoque de producto: una serie de versiones incrementales (v0 a v5) sobre el mismo modelo base, cada una anadiendo capacidades (respuestas con fuentes, ejemplos de uso de herramientas, soporte de librerias). El repositorio solo distribuye el resultado final cuantizado, sin los adaptadores LoRA ni los pesos completos.

## Capacidades

- Generacion de texto conversacional en turco e ingles, orientada a asistencia educativa.
- Razonamiento basico y respuesta a preguntas dentro del dominio de estudio.
- Soporte de tool calling: no disponible en esta version (se incorpora a partir de la v3, con 13 herramientas en la v5).
- Soporte de agentes y razonamiento multi-paso: no disponible en esta version.
- Capacidades multilingues limitadas a turco e ingles.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.
- Generacion de codigo: no documentada especificamente para esta version.

## Casos de uso

- Asistente de estudio para estudiantes turcoparlantes: el modelo puede mantener conversaciones de refuerzo sobre materias escolares en turco, aprovechando el ajuste fino sobre el dominio educativo.
- Despliegue local en equipos modestos: al distribuirse como GGUF Q4_K_M de 2,5 GB, puede ejecutarse en portatiles sin GPU dedicada mediante llama.cpp u Ollama, lo que lo hace util para aulas con hardware limitado.
- Prototipado rapido de chatbots educativos: sirve como base para validar flujos conversacionales antes de migrar a versiones superiores (v3, v5) con soporte de herramientas.
- Traduccion y explicacion de conceptos entre turco e ingles: el modelo cubre ambos idiomas y puede usarse para aclarar terminologia academica en contextos bilingues.
- Generacion de material de repaso: redaccion de resumenes, preguntas de autoevaluacion y explicaciones simplificadas a partir de apuntes en turco.
- Evaluacion comparativa de tecnicas de ajuste fino: al existir una cadena de versiones v0-v5 sobre el mismo base, es util como caso de estudio de entrenamiento incremental con LoRA para investigadores.
- Base para fine-tuning posterior: su licencia Apache 2.0 permite reutilizarlo y ajustarlo en proyectos comerciales o academicos, aunque el autor recomienda partir de v5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la comparacion de metricas se encuentra en la tarjeta de Paladin v5, pero no reproduce cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con la cuantizacion Q4_K_M incluida en el repositorio.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter (A100, H100) el modelo es sobredimensionado para su tamano y no aprovecha el hardware.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF. No se distribuyen pesos en safetensors, por lo que vLLM o TGI requeririan convertir el modelo o disponer de los pesos completos, que no estan en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Paladin 4B v1 | 4.022 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Archivado; el autor recomienda v5 |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache 2.0 | Pesos completos y GGUF | Modelo generalista sin ajuste en turco |
| Paladin v5 | no disponible | no disponible | no disponible | no disponible | Version actual de la familia, con SFT + DPO y 13 herramientas |

La comparacion con otras familias de 4B (Llama 3.2 3B, Gemma 3 4B, Phi-4-mini) no puede completarse con datos de la informacion proporcionada.

## Limitaciones y advertencias

- Version archivada: el autor indica explicitamente que el repositorio se conserva solo por motivos de archivo y recomienda usar Paladin v5.
- Solo se publica una cuantizacion GGUF de 4 bits; no hay pesos completos ni adaptadores LoRA, lo que limita la evaluacion de precisión y el reentrenamiento a partir de este repositorio.
- Alucinacion: al ser un ajuste fino de un modelo de 4B sin datos de evaluacion publicados, el riesgo de respuestas incorrectas en contenido educativo es alto y no esta cuantificado.
- Sesgos: no documentados; el entrenamiento se centra en turco e ingles, por lo que el rendimiento en otros idiomas sera degradado.
- Limitaciones de contexto: no se especifica la ventana de contexto en la informacion disponible; conviene no asumir la del modelo base sin verificacion.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al no haber benchmarks publicados no hay garantias de calidad para produccion.
- Tool calling y agentes: no soportados en esta version; quien los necesite debe migrar a v3 o superior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KeremTT/paladin-4b-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version actual recomendada (v5): https://huggingface.co/KeremTT/paladin-v5
- Version anterior (v0): https://huggingface.co/KeremTT/paladin-4b-v0
- Version v2: https://huggingface.co/KeremTT/paladin-4b-v2
- Version v3: https://huggingface.co/KeremTT/paladin-v3
- Version v4: https://huggingface.co/KeremTT/paladin-v4
- Version v4 en bf16: https://huggingface.co/KeremTT/paladin-4b-v4
