# ambitionmagician/drbrentallenjensen-geosteering

## Resumen

Geosteering Specialist (Demo) es un ajuste fino especializado del modelo base HuggingFaceTB/SmolLM3-3B, desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research) y distribuido por la cuenta ambitionmagician en Hugging Face. Resuelve consultas tecnicas sobre geosteering: interpretacion en tiempo real de perforaciones dirigidas, registro de resistividad, prediccion litologica y optimizacion de trayectorias de pozo. El modelo se publica como adaptador especializado fusionado en el modelo base y cuantizado a GGUF Q4_K_M (1,9 GB), disenado para ejecutarse localmente en equipos de consumo, sin servicios en la nube ni cuentas de usuario.

Su relevancia actual radica en dos factores: la especializacion vertical sobre un dominio de ingenieria muy especifico (geosteering, disciplina de perforacion horizontal) y el despliegue offline, que permite consultar material tecnico en campo o sin conectividad. Con 3.075.098.624 parametros, es un modelo pequeno orientado a asistencia formativa y de referencia, no a la toma de decisiones operativas en tiempo real.

La ficha se elabora a partir de los metadatos del Hub y de la model card proporcionada; buena parte de las especificaciones tecnicas detalladas no han sido publicadas por el autor y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (heredada de SmolLM3-3B; detalles de atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 3.075.098.624 (3,07B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`library_name: gguf`) |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB/SmolLM3-3B como base y sobre el se ha fusionado un adaptador especializado en geosteering; el resultado se ha cuantizado a GGUF Q4_K_M. La model card no detalla la arquitectura de la atencion de SmolLM3-3B ni la configuracion de capas, por lo que esos datos de arquitectura fina no estan disponibles en la informacion proporcionada.

El entrenamiento del adaptador se evaluo mediante un examen interno ("sealed exam receipt") retenido en el dominio de geosteering, que consistio en ejercicios/drills con plantilla ("templated in-distribution drills"). El resultado reportado es un delta de +0,7878 en F1 medio de token-set sobre el modelo base. El autor matiza que la puntuacion de un drill no garantiza el rendimiento en campo. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF/DPO u otras fases de alineacion. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles sobre conceptos de geosteering: ventanas objetivo ("target windows"), correlacion de registros (log correlation), interpretacion en tiempo real.
- Interpretacion conceptual de registros de resistividad y prediccion de litologia.
- Asistencia en optimizacion de trayectorias de pozo ("well-path optimization") a nivel educativo y de referencia.
- Explicaciones simplificadas de conceptos, comparacion de dos opciones tecnicas y recorrido por ejemplos resueltos ("worked example").
- Generacion de preguntas para un examinador o para consultar a un experto real.
- Conversacion multi-turno basica (tag `conversational`, pipeline `text-generation`).
- Uso offline tras descargar el GGUF, sin cuentas ni servicios en la nube.
- Compatibilidad con herramientas de inferencia tipo llama.cpp y Ollama.
- No hay evidencia de soporte de tool calling, function calling, modo agentes, vision, audio ni razonamiento multi-paso avanzado; estas capacidades no se documentan en la informacion proporcionada.
- La model card menciona etiquetas think como parte del formato de conversacion heredado de SmolLM3-3B, pero no detalla su comportamiento en este ajuste.

## Casos de uso

- Formacion y estudio de geosteering: el modelo actua como companero de estudio para explicar conceptos (ventanas objetivo, correlacion de registros) y generar quizzes de repaso antes de un examen o certificacion.
- Consulta de campo sin conectividad: al ejecutarse en local con Ollama o llama.cpp, permite consultar terminologia y procedimientos conceptuales en un yacimiento o en un avion sin acceso a la nube.
- Apoyo a interpretacion de registros de resistividad: como primera referencia para revisar conceptos de lectura de registros y de litologia antes de validarlos con datos primarios de pozo.
- Preparacion de reuniones tecnicas: el modelo redacta preguntas para plantear a un geosteerer o ingeniero senior, funcionando como generador de borradores de consulta.
- Material docente y de onboarding: equipos de perforacion y estudiantes de ingenieria de petroleo pueden usarlo para recorrer ejemplos resueltos y comparar alternativas de diseno de trayectoria.
- Documentacion interna o FAQ de un servicio de consultoria: sirve como borrador de respuestas explicativas sobre conceptos de geosteering, siempre sujeto a revision por un especialista licenciado.
- Complemento en pipelines de formacion: integrado en entornos de prueba offline para generar material de estudio reproducible sin depender de APIs externas.

## Benchmarks y rendimiento

| Benchmark | Modelo | Comparativa | Resultado |
|---|---|---|---|
| Examen interno de geosteering (held-out, drills con plantilla) | Geosteering Specialist (Demo) | Frente a HuggingFaceTB/SmolLM3-3B base | +0,7878 F1 medio de token-set (delta) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica medida reportada es el delta interno del examen mencionado, cuyo valor absoluto y metodologia completa no se detallan.

## Requisitos de hardware

- El GGUF Q4_K_M ocupa aproximadamente 1,9 GB, por lo que la inferencia cabe con holgura en GPU de consumo; se estima un uso de VRAM en el entorno de 2-3 GB para el archivo de pesos, mas la reserva para contexto (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU de consumo con >=4 GB de VRAM (por ejemplo, series RTX 30xx/40xx de 6-8 GB o superiores) es adecuada; GPU de datacenter como A100 o H100 son innecesarias para este tamano. La informacion proporcionada no incluye recomendaciones especificas del autor.
- Cabe en GPU de consumo; tambien es viable en CPU mediante llama.cpp, aunque la latencia sera mayor (datos concretos de latencia y throughput no disponibles).
- Despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geosteering`) y cualquier runner compatible con llama.cpp. No se documentan opciones como vLLM o TGI para este artefacto GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Geosteering Specialist (Demo) | 3,07B | No disponible | Apache-2.0 | Geosteering (ingles) | GGUF Q4_K_M, Ollama, HF |
| HuggingFaceTB/SmolLM3-3B (base) | 3,07B | No disponible en la informacion | Apache-2.0 (segun metadatos del ajuste; verificar en el Hub del base) | Proposito general, multilingue (segun el base) | HF, multiples formatos |
| Modelos especializados de dominio 3B (p. ej. ajustes Qwen/Llama 3B) | ~3-4B | Varios | Variables (MIT/Apache/otras) | Dominios tecnicos especificos | GGUF/llama.cpp |

No se identifican en la informacion proporcionada modelos directamente comparables en el nicho de geosteering en abierto; la alternativa mas directa es el modelo base SmolLM3-3B sin ajustar. Los datos de contexto y benchmarks de los modelos alternativos no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Modelo de demostracion pequeno: el propio autor advierte que "puede ser fluido y estar equivocado". Riesgo de alucinacion relevante en datos tecnicos (valores de resistividad, litologia, parametros de pozo).
- No sustituye el juicio de un profesional licenciado, la normativa vigente ni los procedimientos de sitio; las recomendaciones son solo orientativas. Explicitamente no es un "piloto automatico" de la torre ni sustituto del geosteerer en obra.
- La evaluacion reporteda consiste en drills con plantilla dentro de la distribucion, lo que sobreestima el rendimiento fuera de dominio; el autor lo reconoce.
- Idiomas: solo ingles; no hay soporte documentado de espanol.
- Longitud de contexto no publicada: no se puede garantizar el manejo de documentos largos.
- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un ajuste sobre un modelo pequeno entrenado con datos de geosteering, cabe esperar sesgos hacia terminologia y supuestos de la fuente del autor.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos de licencia; conviene revisar la licencia del modelo base SmolLM3-3B.
- En produccion: no emplear como unica fuente en decisiones operativas; verificar cualquier dato "load-bearing" contra fuentes primarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geosteering
- Demo en Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geosteering
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- No se han encontrado en la busqueda web papers, blogs o repositorios adicionales del autor en la informacion proporcionada.
