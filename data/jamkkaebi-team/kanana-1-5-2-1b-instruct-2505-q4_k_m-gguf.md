# jamkkaebi-team/kanana-1.5-2.1b-instruct-2505-Q4_K_M-GGUF

## Resumen

kanana-1.5-2.1b-instruct-2505 es un modelo de lenguaje de 2.316.824.832 parametros desarrollado por Kakao Corp., disenado para generacion de texto conversacional y ajustado para instrucciones. Esta ficha concreta no es el modelo original, sino una conversion a formato GGUF con cuantizacion Q4_K_M publicada por jamkkaebi-team, que la mantiene como ubicacion estable de descarga para el videojuego "Jamkkaebi", donde el modelo se ejecuta en el dispositivo (on-device).

El modelo base es un transformer decoder-only de tipo denso (no MoE) orientado a coreano e ingles, con licencia Apache 2.0. La version cuantizada ocupa 1.522.796.736 bytes (unos 1,5 GB) y esta pensada para inferencia con llama.cpp en hardware modesto, lo que la hace relevante para escenarios de despliegue local, edge computing y aplicaciones de juego o asistente sin conexion.

La conversion no introduce cambios en los pesos mas alla de la cuantizacion: no hay fine-tuning ni edicion de pesos. El archivo es byte a byte identico a la conversion previa publicada por TaeyoungLeeJack, generada con la herramienta GGUF-my-repo de ggml.ai. La longitud de contexto, la composicion del dataset de entrenamiento y los detalles de alineacion del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base: kanana-1.5-2.1b-instruct-2505) |
| Parametros totales | 2.316.824.832 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica disponible en este repo) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 2,1 mil millones de parametros, publicado por Kakao Corp. bajo licencia Apache 2.0. Esta version es una conversion mecanica a GGUF mediante llama.cpp y cuantizacion Q4_K_M, sin modificaciones adicionales de pesos ni entrenamiento posterior. La model card de esta conversion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo original uso RLHF, DPO u otras tecnicas de alineacion; esos datos corresponden a la model card del modelo base, que no se incluye en la informacion proporcionada.

No se documentan innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, arquitecturas hibridas) en la informacion disponible. El interes tecnico de esta ficha reside en la cuantizacion: Q4_K_M reduce el modelo a aproximadamente 1,5 GB, lo que permite ejecutarlo en CPU y en GPUs de consumo con poca VRAM, a costa de una perdida de precision respecto a los pesos originales en safetensors.

## Capacidades

- Generacion de texto conversacional multi-turno en coreano e ingles.
- Seguimiento de instrucciones (modelo etiquetado como instruct).
- Generacion de dialogos contextualizados, segun el caso de uso declarado por el publicador (dialogos de un personaje de juego).
- Capacidades de codigo, matematicas o razonamiento avanzado: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Dialogos de personajes en videojuegos on-device: el modelo se ejecuta localmente con llama.cpp y genera replicas de personaje sin conexion, que es exactamente el uso para el que se publico esta conversion (juego "Jamkkaebi").
- Asistentes locales en coreano para aplicaciones de escritorio o moviles: al ocupar unos 1,5 GB en Q4_K_M, cabe en dispositivos con recursos limitados y responde en coreano sin depender de APIs externas.
- Prototipado rapido de chatbots conversacionales: el formato GGUF permite cargar el modelo en Ollama o llama.cpp en minutos para validar flujos conversacionales antes de invertir en modelos mayores.
- Traduccion y asistencia bilingue coreano-ingles en entornos sin conectividad: el modelo soporta ambos idiomas y puede emplearse para tareas de parafrasis o reformulacion entre ellos.
- Educacion y demostraciones de IA local: util para talleres y cursos donde se necesita un modelo instruct pequeno que quepa en un portatil y no requiera GPU dedicada.
- Filtrado y clasificacion de texto ligera: generacion de respuestas cortas o etiquetado en pipelines de bajo coste donde la latencia y el consumo importan mas que la precision de un modelo grande.
- Generacion de contenido de texto corto en produccion con presupuesto de memoria ajustado: al ser Apache 2.0, se puede integrar en productos comerciales sin restricciones de licencia del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para el archivo Q4_K_M, mas overhead de contexto KV cache (depende de la longitud de contexto configurada).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; tarjetas como RTX 3060, RTX 4060 o superiores funcionan con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna, e incluso en iGPU con memoria compartida suficiente.
- Ejecucion en CPU: viable con llama.cpp; el modelo de 2,1B en Q4_K_M es adecuado para CPU con varios nucleos.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| kanana-1.5-2.1b-instruct-2505 (Q4_K_M, esta ficha) | 2,32B | no disponible | Apache 2.0 | GGUF | Enfocado en coreano e ingles, uso on-device |
| Modelo base kakaocorp/kanana-1.5-2.1b-instruct-2505 | 2,32B | no disponible | Apache 2.0 | safetensors | Pesos originales sin cuantizar |
| Alternativas de ~2B instruct (p. ej. Qwen2.5-1.5B-Instruct, Llama-3.2-1B/3B) | 1-3B | variable | variable | safetensors, GGUF | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion Q4_K_M introduce perdida de precision respecto a los pesos originales; puede degradar tareas sensibles como matematicas o codigo.
- El modelo solo declara soporte para coreano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a modelos de 2B parametros, mayor que en modelos de mayor tamano.
- No hay informacion sobre sesgos del modelo base en la documentacion de esta conversion.
- La longitud de contexto no esta documentada en esta ficha; conviene consultar la model card del modelo base antes de usarlo con contextos largos.
- Esta conversion no esta afiliada ni respaldada por Kakao Corp.; "Kanana" se usa solo para identificar el modelo original.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y la licencia del modelo base.
- El archivo es una re-subida de una conversion de terceros (TaeyoungLeeJack); conviene verificar el SHA-256 antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/jamkkaebi-team/kanana-1.5-2.1b-instruct-2505-Q4_K_M-GGUF
- Modelo base original: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505
- Conversion previa byte a byte identica: https://huggingface.co/TaeyoungLeeJack/kanana-1.5-2.1b-instruct-2505-Q4_K_M-GGUF
- Herramienta de conversion GGUF-my-repo (ggml.ai): no disponible como enlace directo en la informacion proporcionada
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
