# KhiGemma/prelude-9b-legal-fr

## Resumen

Prelude 9B Legal FR es un ajuste fino especializado en derecho frances y de la Union Europea del modelo base `openeurollm/prelude-base`, un transformer denso de tipo `Qwen3ForCausalLM` con 9.093.567.488 parametros y un vocabulario de 256K tokens. Lo desarrolla el autor independiente KhiGemma y esta disenado especificamente para tareas de generacion aumentada por recuperacion (RAG) en el ambito juridico: responde estrictamente a partir de extractos legales suministrados en el contexto, cita identificadores entre corchetes de forma literal, rechaza premisas juridicas falsas y se abstiene cuando falta contexto.

El modelo resuelve un problema concreto y critico en el dominio legal: la fabricacion de citas y reglas juridicas inexistentes. En lugar de maximizar la fluidez, el entrenamiento prioriza la fidelidad al contexto (grounding), la trazabilidad de las citas y la correccion de premisas erroneas del usuario. Esto lo hace relevante para pipelines de asistencia juridica donde la verificabilidad es un requisito de produccion y no un adorno.

Su entrenamiento combina un SFT con QLoRA de 4 bits sobre 3.304 ejemplos multichunk de Legifrance y EUR-Lex, seguido de un DPO on-policy balanceado con una politica de referencia anclada al checkpoint SFT. Se distribuye bajo licencia Apache 2.0 con pesos en safetensors, un adaptador LoRA y una cuantizacion GGUF Q4_K_M lista para Ollama y llama.cpp. Su tamano de 9B lo situa en la franja de modelos que caben en GPU de consumo con cuantizacion agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, `Qwen3ForCausalLM` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens en entrenamiento y en el Modelfile de Ollama (`num_ctx=4096`); el modelo base soporta ventanas mayores, pero la evaluacion se realizo a 4096 |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA PEFT en safetensors; el modelo base admite cuantizaciones adicionales no publicadas en el repo |
| Idiomas soportados | Frances (fr); entrenado y evaluado exclusivamente en frances juridico |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |
| Tamano del repo | 11,7 GB |
| Tamano del GGUF Q4_K_M | 5,65 GB |
| Parametros entrenables (LoRA) | 43,65M (0,48% del total) |
| Configuracion LoRA | `r=16`, `lora_alpha=16`, `embed_tokens` y `lm_head` congelados |
| Dataset SFT | 3.304 ejemplos multichunk (Legifrance + EUR-Lex) |
| Dataset DPO | 566 pares sin solapamiento (`KhiGemma/prelude-9b-legal-fr-dpo`) |
| Vocabulario | 256K tokens |
| Plantilla de chat | ChatML |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-base`, un transformer causal denso de la familia Qwen3 con 9,09B parametros y vocabulario de 256K tokens. Sobre esa base se aplica un ajuste en dos etapas. La primera es un SFT con QLoRA de 4 bits (`v2`) con rango 16, alpha 16 y 43,65M parametros entrenables (0,48%), manteniendo congelados `embed_tokens` y `lm_head`. El dataset consta de 3.304 ejemplos multichunk de RAG juridico construidos a partir de Legifrance y EUR-Lex, con `max_seq_length=4096`.

La segunda etapa es un DPO on-policy balanceado (`v3.1`) con `beta=0.2`, `lr=5e-6`, schedule coseno y 2 epocas (136 pasos de optimizador). La innovacion tecnica destacable es el uso de una politica de referencia de doble adaptador anclada directamente al checkpoint SFT en lugar del modelo base crudo, lo que evita que el DPO degrade las habilidades de grounding aprendidas en el SFT. El modelo profesor para generar las preferencias fue `opencode-go/deepseek-v4.1-flash`, sobre el dataset de 566 pares sin solapamiento. Los resultados de entrenamiento reportados son `eval_loss=0.0589`, `rewards/margins=3.74` y `rewards/accuracies=1.0`. No se menciona decodificacion especulativa ni mecanismos de atencion lineal; el modelo es un transformer denso convencional con atencion completa.

## Capacidades

- Generacion de texto juridico en frances con grounding estricto al contexto suministrado.
- Citacion literal de identificadores de articulos y decisiones entre corchetes, tal como aparecen en los extractos.
- Rechazo y correccion de premisas juridicas falsas (tasa de correccion del 93,33% en la evaluacion final).
- Abstenerse cuando el contexto no contiene la informacion solicitada (recall de abstencion del 87,18% en casos `hard_negative`).
- Manejo de contexto multichunk con ventana de 4096 tokens, incluyendo pruebas de `lost_in_the_middle` y `long_context`.
- Razonamiento multi-hop limitado: sintesis entre varios articulos con un techo reconocido de 12/40 en la evaluacion.
- Formato conversacional ChatML con plantilla de chat verificada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito.
- Capacidad multilingue limitada al frances; no se reporta soporte de otros idiomas.

## Casos de uso

- Asistencia juridica con RAG sobre Legifrance: el modelo recibe extractos de articulos recuperados por un retriever y genera respuestas citando cada identificador entre corchetes, lo que permite verificar cada afirmacion contra la fuente oficial. Es adecuado porque su tasa de citas no alucinadas es del 99,66%.
- Revision de contratos y clausulas: dado un fragmento contractual y los articulos aplicables, el modelo senala la base legal de cada clausula y detecta premisas incorrectas del redactor, gracias a su tasa de correccion de premisas falsas del 93,33%.
- Atencion al ciudadano en ventanilla digital: conversaciones multi-turno en frances donde el modelo solo responde a partir de extractos oficiales y se abstiene cuando la consulta queda fuera del contexto recuperado, evitando inventar reglas.
- Verificacion de citas en documentos juridicos existentes: el modelo puede comprobar si una cita entre corchetes aparece literalmente en los extractos suministrados, actuando como validador de trazabilidad en pipelines de control de calidad.
- Formacion y divulgacion juridica: generacion de explicaciones ancladas a textos oficiales para materiales docentes, con la ventaja de que cada afirmacion es rastreable a un articulo concreto.
- Despliegue local en estaciones de trabajo juridicas: con el GGUF Q4_K_M de 5,65 GB y 5,36 GB de VRAM, cabe en GPU de consumo y permite procesar documentacion sensible sin enviar datos a la nube, con 17,52 tok/s y 9,26 s de latencia media en Ollama.
- Filtrado de consultas no respondibles: el modelo puede actuar como clasificador de abstenibilidad en un pipeline previo, derivando a un humano las consultas que no cubre el corpus recuperado.

## Benchmarks y rendimiento

Evaluacion sobre 294 muestras congeladas (174 en distribucion multichunk + 120 fuera de distribucion adversariales), con 0% de solapamiento contra 951 articulos y 292 preguntas congeladas, decodificacion determinista (`temperature=0.0`, `num_ctx=4096`) y juez LLM `opencode-go/deepseek-v4.1-flash`.

| Metrica | SFT baseline (v2) | DPO final (v3.1) | Delta |
|---|---:|---:|---:|
| Passed All Checks | 63,9% (188/294) | 69,0% (203/294) | +5,1 pp |
| Non-Hallucinated Citation Rate | 99,66% | 99,66% | +0,00 pp |
| Gold Target Citation Recall | 79,22% (202/255) | 89,02% (227/255) | +9,80 pp |
| Leading False-Premise Correction | 60,00% (18/30) | 93,33% (28/30) | +33,33 pp |
| Long Context | 76,0% (19/25) | 88,0% (22/25) | +12,0 pp |
| Abstention Recall (hard_negative) | 89,74% (35/39) | 87,18% (34/39) | -2,56 pp |
| False Refusal Rate | 15,29% (39/255) | 12,55% (32/255) | -2,74 pp |
| Claim-Level Faithfulness (LLM Judge) | 86,64% | 87,18% | +0,54 pp |

Desglose por arquetipo (`Passed All Checks / Total`):

| Arquetipo | SFT baseline (v2) | DPO final (v3.1) | Delta |
|---|---:|---:|---:|
| `article_number_swap` | 22/30 | 26/30 | +4 |
| `counterfactual_override` | 25/30 | 26/30 | +1 |
| `hard_negative` | 35/39 | 34/39 | -1 |
| `leading_false_premise` | 9/30 | 13/30 | +4 |
| `long_context` | 19/25 | 22/25 | +3 |
| `lost_in_the_middle` | 23/30 | 27/30 | +4 |
| `multi_hop` | 12/40 | 12/40 | 0 |
| `single_needle` | 43/70 | 43/70 | 0 |

Telemetria de inferencia local en Ollama con Q4_K_M: 9,26 s de latencia media, 17,52 tok/s y 5,36 GB de VRAM.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,36 GB con Q4_K_M (medido); en FP16 el modelo de 9,09B requiere aproximadamente 18-19 GB de VRAM solo para pesos, mas overhead de contexto.
- GPU recomendadas: para Q4_K_M basta una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 o superior; para FP16 se recomienda A100 40 GB, H100 o RTX 4090 de 24 GB.
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M publicada, en tarjetas con 6 GB o mas de VRAM.
- Opciones de despliegue: Ollama (Modelfile incluido con `num_ctx=4096`, `temperature=0.1`, `min_p=0.1`), llama.cpp, y el adaptador LoRA PEFT sobre el modelo base para despliegues con vLLM o TGI tras fusionar el adaptador.
- Latencia y throughput estimados: 9,26 s de latencia media y 17,52 tok/s en inferencia local con Q4_K_M en Ollama; no se reportan datos para despliegues en GPU de datacenter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Prelude 9B Legal FR | 9,09B | 4096 (entrenamiento) | RAG juridico FR/UE con grounding y abstencion | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| `openeurollm/prelude-base` | 9,18B | No disponible | Modelo base generalista europeo | Apache 2.0 | Hugging Face |
| Modelos juridicos franceses especializados de 7-13B | 7-13B | Variable | Ajuste juridico general | Variable | Variable |

No se dispone de datos de benchmarks comparativos con modelos alternativos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. El modelo base `openeurollm/prelude-base` es la referencia directa mas cercana, pero no se han publicado en esta ficha sus resultados en las mismas pruebas.

## Limitaciones y advertencias

- Trade-off entre abstencion y falso rechazo: el DPO balanceado recupera una abstencion fuerte (87,18%) pero introduce un 12,55% de falsos rechazos en preguntas respondibles, lo que puede frustrar al usuario en consultas legitimas.
- Techo de sintesis multi-hop: como modelo de respuesta directa de 9B sin trazas explicitas de razonamiento, la sintesis entre varios articulos se estanca en 12/40 y la fidelidad a nivel de afirmacion es del 87,18%; el cruce de referencias estatutarias complejas sigue siendo una limitacion.
- Nota sobre el conjunto de evaluacion: 4 de los contextos fallidos de `single_needle` contenian extractos legales solo con encabezado (titulos de articulo o decreto sin cuerpo sustantivo), lo que puede inflar artificialmente la tasa de fallo en esa categoria.
- Riesgo de alucinacion: aunque la tasa de citas no alucinadas es del 99,66%, el 0,34% restante y el 12,82% de infidelidad a nivel de afirmacion implican que ninguna salida debe publicarse sin verificacion contra Legifrance y EUR-Lex.
- Limitacion idiomatica: el modelo solo esta entrenado y evaluado en frances; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Limitacion de contexto: la ventana de entrenamiento y evaluacion es de 4096 tokens; no se ha validado el comportamiento con ventanas mayores aunque el modelo base las soporte.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no constituye asesoramiento juridico y el autor lo declara explicitamente como checkpoint de investigacion RAG.
- Caveat de produccion: requiere un system prompt especifico (incluido en la model card en frances) para mantener el comportamiento de grounding y citacion; sin el, las garantias de fidelidad no estan validadas.
- El juez de evaluacion es el mismo modelo profesor (`opencode-go/deepseek-v4.1-flash`), lo que puede introducir sesgo de evaluacion favorable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhiGemma/prelude-9b-legal-fr
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Dataset DPO: https://huggingface.co/datasets/KhiGemma/prelude-9b-legal-fr-dpo
- Legifrance (fuente de corpus juridico frances): https://www.legifrance.gouv.fr
- EUR-Lex (fuente de corpus juridico de la UE): https://eur-lex.europa.eu
- Ollama (despliegue local): https://ollama.com
- llama.cpp (inferencia GGUF): https://github.com/ggml-org/llama.cpp
