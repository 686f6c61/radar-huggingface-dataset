# masterofnone00/qwen3-4b-jsmill-persona-GGUF

## Resumen

`masterofnone00/qwen3-4b-jsmill-persona-GGUF` es la version cuantizada en GGUF de un fine-tune de Qwen3-4B entrenado para responder en primera persona como el filosofo utilitarista John Stuart Mill (1806-1873). Lo publica el usuario `masterofnone00` dentro de una serie de modelos de "persona" de filosofos, y esta pensado para ejecutarse localmente con llama.cpp, Ollama y LM Studio. El modelo resuelve un caso muy concreto: mantener una voz historica coherente (utilitarismo cualitativo, principio del dano, miedo a la tirania de la mayoria, reformismo gradual) en conversaciones sobre filosofia politica y moral.

El checkpoint contiene 4.022.468.096 parametros (4B) en formato GGUF 4 bits, con un archivo `qwen3-4b.Q4_K_M.gguf` de 2,5 GB y un repositorio de 5,0 GB. Se trata de la version 2, reentrenada desde cero sobre 1.800 conversaciones revisadas en lugar de las 1.500 de la v1, e incluye 150 respuestas de debate en las que el modelo replica a otros dos filosofos. La model card declara que no hay puntuacion de benchmark: la evaluacion fue manual.

Su relevancia es acotada pero clara: es un ejemplo de fine-tune de persona sobre un modelo pequeno con ventana de contexto propia de Qwen3, distribuido exclusivamente en GGUF para consumo local, con avisos explicitos del autor sobre alucinacion biografica y deriva de personaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B); detalles de capas no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits); unico archivo publicado en el repo |
| Idiomas soportados | ingles (tag `en` en la model card; idiomas del Hub no disponibles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); disponibles tambien LoRA adapter y modelo fusionado en 16 bits en repos separados |
| Modelo base | `masterofnone00/qwen3-4b-jsmill-persona-merged` |
| Dataset de entrenamiento | `masterofnone00/js-mill-train` (1.800 conversaciones revisadas) |
| Version del repo | v2 (revision `v2`); v1 disponible con `--revision v1` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y se ajusta mediante LoRA con la herramienta Unsloth (tag `unsloth` en el repo). El flujo declarado es: adapter LoRA, fusion en un checkpoint de 16 bits (`qwen3-4b-jsmill-persona-merged`) y cuantizacion posterior a GGUF Q4_K_M. La version 2 no continua desde la v1: se entrena desde cero sobre 1.800 conversaciones revisadas, frente a las 1.500 de la primera version. Ademas de las conversaciones, se anaden 150 respuestas de debate en las que el modelo contesta a otros dos filosofos.

No se documentan datos de preentrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF o DPO en la etapa base). La model card si advierte que muchas de las respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA y que sus hechos no se verificaron uno a uno contra fuentes. La evaluacion de la v2 se hizo a ojo sobre 19 preguntas y 2 prompts de debate, tres repeticiones cada uno, con temperatura 0,4; el autor indica que esas pruebas se realizaron con el adapter LoRA sobre la base de 4 bits y que los archivos fusionados y GGUF pueden responder de forma ligeramente distinta.

## Capacidades

- Generacion de texto conversacional en primera persona como John Stuart Mill.
- Razonamiento filosofico y moral dentro de una linea utilitarista cualitativa y del principio del dano.
- Argumentacion politica: gobierno representativo, representacion proporcional, educacion, reforma gradual, cooperativas de trabajadores; oposicion a la insurreccion violenta.
- Respuestas a preguntas modernas formuladas directamente, aplicando el marco del personaje (cambio principal respecto a la v1, que introducia disclaimers del tipo "no vivi para ver...").
- Respuestas de debate contra otros filosofos (150 ejemplos de entrenamiento).
- Control de longitud mediante el prompt de sistema: el modelo responde tipicamente en 104 palabras de media, con instruccion explicita de no superar las 120.
- Capacidad de admitir desconocimiento cuando el prompt de sistema lo requiera ("If you do not remember a detail, say so").
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el formato de plantilla Jinja de llama.cpp (`--jinja`).
- Soporte de etiquetas think: el ejemplo de ejecucion usa `--reasoning-budget 0` para desactivar el razonamiento de Qwen3.
- Instrucciones de no inventar citas, fechas ni numeros de pagina.
- Tool calling, capacidades de agente, vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Simulacion educativa de filosofia politica: el modelo responde en primera persona con el marco utilitarian de Mill, lo que permite usarlo en asignaturas de Historia de la Filosofia para discutir el principio del dano o la tirania de la mayoria, siempre que el docente advierta que no son las palabras reales del autor.
- Debate de aula entre personajes: junto a los modelos de Marx y Bakunin de la misma serie mencionados en la model card, permite montar un debate multi-personaje por turnos, con el modelo de Mill replicando a los otros dos filosofos.
- Practica de argumentacion y redaccion: al limitar las respuestas a 120 palabras con cierre de frase, sirve para ejercicios de composicion breve donde se exige una tesis, una distincion conceptual y una concesion.
- Asistente de estudio con citas controladas: como el prompt de sistema prohibe inventar citas y fechas y pide admitir cuando algo no se recuerda, puede usarse como interlocutor socratico, siempre verificando cualquier dato biografico fuera del modelo.
- Prototipado local de personajes en aplicaciones conversacionales: los 2,5 GB de Q4_K_M y la compatibilidad con Ollama y llama.cpp permiten desplegarlo en un portatil para probar interfaces de chat con personalidad fija antes de invertir en modelos mayores.
- Demostracion tecnica de fine-tuning casero: para desarrolladores que quieren ver el flujo completo Unsloth -> LoRA -> merge -> GGUF sobre un modelo de 4B, el repo y el dataset `js-mill-train` sirven como referencia reproducible.
- Generacion de texto argumentativo de estilo victoriano: util para redactar parrafos de opinion en tono mesurado y matizado sobre temas de libre expresion o experimentos de vida, con revision humana obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la evaluacion fue manual sobre 19 preguntas y 2 prompts de debate, tres veces cada uno, a temperatura 0,4, y sin puntuacion de benchmark.

| Metrica declarada | v1 | v2 |
|---|---|---|
| Disclaimers genericos (p. ej. "I did not live to see...") | 16 de 63 respuestas | 0 de 63 respuestas |
| Longitud media en las 19 preguntas | 82 palabras | 104 palabras |
| Conversaciones de entrenamiento | 1.500 | 1.800 |
| Respuestas de debate en entrenamiento | no disponible | 150 |

Nota del autor: la comparacion se hizo con el adapter LoRA sobre la base de 4 bits; los archivos fusionados y GGUF pueden diferir ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB para los pesos Q4_K_M, mas la cache KV. Con el contexto completo de la arquitectura base la huella crece; no se publica la longitud de contexto soportada por el fine-tune.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Tarjetas de 8-16 GB (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090) ejecutan el modelo con holgura y permiten ventanas de contexto amplias.
- Cabe en GPU de consumo: si, en practicamente toda GPU dedicada con 4 GB o mas; tambien es viable en CPU con 4-8 GB de RAM libre usando llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-cli -hf masterofnone00/qwen3-4b-jsmill-persona-GGUF --jinja --reasoning-budget 0`), Ollama (el repo incluye un `Modelfile` para `ollama create`), LM Studio y servidores compatibles con endpoints GGUF. No se publica formato safetensors en este repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-4B Mill persona, GGUF v2) | 4.022 M | no disponible | evaluacion manual; 0 de 63 disclaimers en v2 | no disponible | GGUF en HF |
| Qwen3-4B original | 4B | no disponible aquí | benchmarks publicados por Alibaba (no incluidos en la informacion proporcionada) | no disponible en esta ficha | HF |
| Otros modelos de persona de la serie (Marx, Bakunin, mencionados en la model card) | no disponible | no disponible | el autor indica que Mill "deriva mas" que estos dos | no disponible | no disponible |
| `masterofnone00/qwen3-4b-jsmill-persona` (LoRA adapter) | 4B base + adapter | no disponible | misma evaluacion manual con el adapter | no disponible | HF |

## Limitaciones y advertencias

- Alucinacion biografica: el autor documenta un caso en que el modelo afirmo que su madre no tuvo otros hijos y que ella le enseno a leer; Mill fue el mayor de nueve hermanos y lo educo su padre. No hay que fiarse de fechas, acontecimientos ni citas.
- Deriva de personaje: el propio autor afirma que este modelo deriva mas que los de Marx y Bakunin de la misma serie; algunas respuestas pierden el hilo, se contradicen o toman posiciones que no se asocian a Mill. Recomienda comparar v1 y v2 antes de elegir.
- No son sus palabras: muchas respuestas de entrenamiento fueron escritas o reescritas por un modelo de IA y no se verificaron una a una contra fuentes. No debe citarse la salida como si fuera texto de John Stuart Mill.
- No es un modelo de consejo ni un relato equilibrado: es un modelo pequeno que interpreta un papel y defiende una postura.
- Idioma: entrenado en ingles (tag `en`); el rendimiento en castellano no esta documentado y es previsiblemente peor.
- Dependencia del prompt de sistema: el modelo se entreno mayoritariamente con un prompt de sistema concreto (incluye limite de 120 palabras); fuera de ese prompt el comportamiento puede degradarse.
- Licencia no disponible: no se especifica permiso de uso comercial del fine-tune. La licencia del modelo base Qwen3 debe verificarse aparte antes de cualquier uso en produccion.
- Cuantizacion unica: solo se ofrece Q4_K_M; no hay variantes de mayor o menor precision en este repo.
- Etiquetas think: el autor recomienda `--reasoning-budget 0` para el uso conversacional; sin esa opcion el modelo puede emitir razonamiento previo.

## Enlaces

- Repo GGUF en Hugging Face: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-GGUF
- LoRA adapter: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona
- Modelo fusionado 16 bits: https://huggingface.co/masterofnone00/qwen3-4b-jsmill-persona-merged
- Dataset de entrenamiento: https://huggingface.co/datasets/masterofnone00/js-mill-train
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Repositorio de Unsloth: no disponible en la informacion proporcionada
