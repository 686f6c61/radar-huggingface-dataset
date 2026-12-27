# EryriLabs/gemma-4-12b-cymraeg-v6-GGUF

## Resumen

EryriLabs/gemma-4-12b-cymraeg-v6-GGUF es la distribucion cuantizada en formato GGUF del modelo conversacional en gales `gemma-4-12b-cymraeg-v6`, desarrollado por EryriLabs a partir de `google/gemma-4-12b-it`. El objetivo es ofrecer un modelo abierto de calidad conversacional en gales (cymraeg) listo para ejecutarse localmente con llama.cpp y todas las herramientas construidas sobre el, sin depender de infraestructura en la nube.

El modelo tiene 11.907.350.576 parametros (aproximadamente 12 mil millones) y soporta gales e ingles. Se construye mediante preentrenamiento continuado sobre unos 307 millones de tokens de texto abierto en gales (el split completo de MADLAD-400 en gales mas los corpus de techiaith), seguido de ajuste supervisado conversacional. La evaluacion publicada por el autor muestra ventaja frente a BangorAI/Mistral-7B-Cymraeg-Welsh-v2 en conversacion de un turno (66.7 % de victorias sobre 100 prompts) y en memoria entre turnos de un dialogo de 14 turnos (4.34 frente a 3.74).

La relevancia inmediata reside en que se trata de una de las pocas alternativas abiertas en gales dentro de la clase ~7-12B, con licencia Apache 2.0 y pesos GGUF distribuidos publicamente. El repositorio ocupa 48.2 GB y, en el momento de la consulta, cuenta con 1820 descargas y 0 likes. El unico cuant publicado es Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de `google/gemma-4-12b-it`); no se detallan variantes concretas |
| Parametros totales | 11.907.350.576 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K (unica publicada; Q8_0 y Q4_K_M no se publican en este repo, pero son regenerables desde el repositorio fuente) |
| Idiomas soportados | Gales (cy) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | EryriLabs/gemma-4-12b-cymraeg-v6 |
| Lineage de partida | google/gemma-4-12b-it |
| Tamano del repositorio | 48.2 GB |
| Etiqueta de pipeline | no disponible |
| Compatibilidad de endpoints | endpoints_compatible |
| Fecha de creacion | 2026-08-21 |
| Fecha de actualizacion | 2026-12-26 |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Gemma 4 de Google, es decir, un transformer autoregresivo de unos 12 mil millones de parametros. EryriLabs parte de `google/gemma-4-12b-it` y aplica un pipeline de tres adaptadores encadenados: un primero que entrena embeddings durante la primera fase del preentrenamiento continuado (CPT), y los siguientes para el CPT y el ajuste conversacional. Los pesos bf16 fusionados no estan publicados; solo se ofrece la version GGUF y los adaptadores en el repositorio fuente, de modo que el modelo merged es regenerable.

El preentrenamiento continuado consume aproximadamente 307 millones de tokens de texto abierto en gales: el split completo de MADLAD-400 en gales junto a los corpus liberados por techiaith en la Universidad de Bangor y por el sector publico gales. Sobre esa base se aplica ajuste supervisado conversacional, sin que la model card documente el uso de RLHF o DPO. El foco del diseno esta en el registro conversacional en gales: la evaluacion compara v2 (5.9M tokens crudos), v5 (71M CPT) y v6 (307M CPT), mostrando que el aumento de inmersion mejora coherencia y correccion de hechos mas que la elegancia de frase.

## Capacidades

- Generacion de texto conversacional en gales e ingles, con control de registro ti/chi en gales.
- Memoria entre turnos en dialogos multi-turno (destaca en la evaluacion de 14 turnos con historial: 4.34 frente a 3.74).
- Capacidad de seguir y mantener el hilo de instrucciones de sistema (la model card recomienda un system prompt en gales para mejorar el comportamiento en conversaciones largas).
- Generacion de codigo y matematicas: no se documenta de forma especifica en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking: el autor recomienda explicitamente desactivarlo ("thinking off"). No se describen etiquetas think en la model card.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Capacidades de edicion/transformacion de texto: la model card senala que el modelo "realiza mutaciones mucho mejor de lo que las explica".

## Casos de uso

- **Asistentes conversacionales en gales**: atender dialogos multi-turno en gales con registro adecuado (ti/chi), aprovechando el comportamiento medido en la evaluacion (67/100 respuestas calificadas como listas para conversacion frente a 44/100 de BangorAI). Recomendado con system prompt en gales y thinking desactivado.
- **Preservacion linguistica y herramientas educativas**: generar respuestas de chat y ejercicios en gales en aplicaciones de aprendizaje, con la ventaja de que el modelo mantiene el ingles como idioma secundario plenamente retenido (4.90 de fluidez, 20/20 respuestas en ingles correctas).
- **Chatbots de atencion ciudadana en gales**: el modelo evita el boilerplate de asistente (0 apariciones frente a 25 en BangorAI sobre 100 respuestas) y las negativas injustificadas (1 frente a 17), lo que reduce friccion en flujos de servicio publico donde el usuario pide acciones concretas.
- **Traduccion asistida y reescritura EN-CY**: dado el soporte bilingue y el control de registro, sirve como generador de borradores en gales a partir de instrucciones en ingles, con revision humana posterior dado el riesgo de fuga de idioma en respuestas largas.
- **Edicion y transformacion de texto en gales**: la model card destaca que el modelo aplica mutaciones (rellenar huecos, cambiar tiempo verbal, reformatear) mejor de lo que las explica, lo que encaja con pipelines de post-edicion.
- **Despliegue local en estaciones de trabajo**: al distribuirse en GGUF, puede integrarse en herramientas de escritorio o notebooks via llama.cpp, Ollama o bindings equivalentes sin enviar texto a servicios externos, algo relevante para datos sensibles en entornos bilingues gales/ingles.
- **Prototipado de evaluacion linguistica**: el repositorio fuente publica `eval/` con prompts, puntuaciones por respuesta y listas de incertidumbre, lo que permite reutilizar el modelo como referencia en estudios sobre calidad del gales generado.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion ciega con LLM juez Opus, no hablante nativo de gales). En la tabla de 40 prompts en gales:

| Modelo | Fluidez | Gramatica | Tarea | Respuestas listas para conversacion | Bucles |
|---|---|---|---|---|---|
| v2 (5.9M tokens crudos) | 4.00 | 3.85 | 3.20 | 20/40 | 4 |
| v5 (71M CPT) | 3.90 | 3.85 | 3.23 | 22/40 | 4 |
| v6 greedy (307M CPT) | 4.25 | 4.15 | 3.27 | 23/40 | 2 |
| v6 sampled (recomendado) | 4.35 | 4.10 | 3.17 | 22/40 | 0 |
| BangorAI Mistral 7B v2 | 4.85 | 4.65 | 3.35 | 14/40 | 0 |

Comparativa cabeza a cabeza con `BangorAI/Mistral-7B-Cymraeg-Welsh-v2`:

| Prueba | Resultado |
|---|---|
| 100 prompts conversacionales (1 turno) | v6 gana 66, pierde 33, 1 empate (win rate 66.7 %, IC 95 % 56.9-75.2, p = 0.0012) |
| 14 turnos con historial | v6 4.34 vs BangorAI 3.74 (por turno 8-2-4) |
| Memoria entre turnos | 3.92 -> 4.46 favorable a v6 |
| Pairwise 1 turno (comparativa adicional) | 15 victorias, 5 empates, 20 derrotas para v6 |
| Examen mixto 20 prompts | BangorAI 13 vs v6 7 |
| Calidad de lenguaje en prosa larga | BangorAI 4.52 vs v6 4.18 |
| Ingles retenido | 4.90 fluidez, 20/20 respuestas buenas |
| v6 vs v5 pairwise | 16 victorias, 16 empates, 8 derrotas |

Recuentos de banderas por 100 respuestas conversacionales:

| Metrica | v6 | BangorAI 7B |
|---|---|---|
| Boilerplate de asistente | 0 | 25 |
| Negativas a peticiones razonables | 1 | 17 |
| Fallos de registro ti/chi | 5 | 15 |
| Respuestas calificadas como listas para conversacion | 67 | 44 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (Q6_K)**: el repositorio ocupa 48.2 GB, por lo que el archivo del unico cuant esta en el orden de decenas de GB; se recomienda como minimo equipos con 32-40 GB de VRAM o descarga en CPU/RAM.
- **GPU recomendadas para Q6_K**: A100 40/80 GB, H100 80 GB, L40S 48 GB o configuraciones multi GPU con dos RTX 4090 (24 GB cada una) en tensor parallel para llama.cpp.
- **Compatibilidad con GPU de consumo**: si, sobre RTX 4090, RTX 3090 o GPUs con 24 GB si se regenera un cuant menor (por ejemplo Q4_K_M) desde el repositorio fuente; el Q6_K publicado con 48.2 GB de repositorio no cabe integro en una unica consumer GPU.
- **Opciones de despliegue**: llama.cpp, y cualquier herramienta construida sobre el (bindings tipo Ollama, LM Studio, etc.); la model card etiqueta el repositorio como compatible con endpoints OpenAI y marca la etiqueta `llama-cpp`. vLLM y TGI no estan documentados en la informacion disponible.
- **Latencia y throughput**: no disponible.
- **Recomendaciones de configuracion**: thinking off, temperature 0.3, top_p 0.9, min_p 0.05, repetition_penalty 1.1, max_new_tokens 160. La model card indica que el Q6_K es el cuant validado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Punto fuerte (segun la evaluacion de v6) | Punto debil |
|---|---|---|---|---|---|
| EryriLabs/gemma-4-12b-cymraeg-v6 (GGUF) | ~12B | no disponible | Apache 2.0 | Conversacion multi-turno, memoria entre turnos, control de registro y ausencia de boilerplate/refusals | Prosa larga y calidad de frase por debajo de BangorAI; bucles bajo greedy |
| BangorAI/Mistral-7B-Cymraeg-Welsh-v2 | ~7B | no disponible | no disponible | Mejor prosa, calidad de frase e idioma (4.52 vs 4.18); examen mixto (13-7) | Boilerplate (25/100), negativas (17/100), fallos ti/chi (15/100) |
| EryriLabs/gemma-4-12b-cymraeg-v5 | ~12B | no disponible | Apache 2.0 (base) | Version previa con CPT de 71M tokens; coherencia inferior a v6 | Rendimiento inferior en fluency/grammar y memoria |
| EryriLabs/gemma-4-12b-cymraeg-v2 | ~12B | no disponible | Apache 2.0 (base) | Version inicial con solo 5.9M tokens crudos | Puntuacion inferior en todos los ejes evaluados |

En las categorias sin modelo comparable en gales, la informacion disponible senala a BangorAI como la unica referencia de clase 7B.

## Limitaciones y advertencias

- **Fuga de ingles y bucles**: en respuestas largas (>150 tokens) puede filtrar ingles o entrar en bucles bajo decodificacion greedy; la model card recomienda limitar la generacion a unos 160 tokens y usar muestreo.
- **Negativas ocasionales**: 2 de 80 respuestas mostraron negativas no provocadas en la evaluacion.
- **Explicaciones frente a mutaciones**: el modelo transforma texto mejor de lo que explica las transformaciones, lo que afecta a tareas de ensenanza o justificacion de cambios.
- **Hechos numericos**: la model card aconseja fundamentar los hechos numericos desde el system prompt; riesgo de alucinacion en datos no anclados.
- **Juez LLM no nativo**: la evaluacion emplea Opus, que no es hablante nativo de gales; las conclusiones estructurales son fiables pero las de estilo fino menos, segun el propio autor.
- **Un solo cuant publicado**: Q6_K es el unico cuant validado en este repositorio; no hay Q4_K_M ni Q8_0 publicados por falta de presupuesto para pasarlos por la barrera de corrupcion. Existe una advertencia de un "cuantisation defect" documentado en el repositorio fuente.
- **Contexto no documentado**: no se indica la longitud maxima de contexto del modelo, algo relevante para conversaciones largas.
- **Licencia Apache 2.0**: heredada de `google/gemma-4-12b-it`, sin restricciones comerciales documentadas por parte del autor; no obstante, la model card declara el proyecto como release independiente de hobby/investigacion, "AS IS" y sin garantias.
- **Idiomas**: solo gales e ingles; no se documentan otros idiomas.
- **Repo sin likes y con 1820 descargas**: util para calibrar el nivel de soporte comunitario; el proyecto depende de un autor independiente.

## Enlaces

- [Hugging Face: EryriLabs/gemma-4-12b-cymraeg-v6-GGUF](https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6-GGUF)
- [Repositorio fuente: EryriLabs/gemma-4-12b-cymraeg-v6](https://huggingface.co/EryriLabs/gemma-4-12b-cymraeg-v6)
- [Modelo base: google/gemma-4-12b-it](https://huggingface.co/google/gemma-4-12b-it)
- [BangorAI/Mistral-7B-Cymraeg-Welsh-v2](https://huggingface.co/BangorAI/Mistral-7B-Cymraeg-Welsh-v2)
- [Web de EryriLabs Welsh AI](https://asiant.ai/)
- Ningun otro enlace (paper, blog, demo o repositorio adicional) aparece en la informacion disponible.
