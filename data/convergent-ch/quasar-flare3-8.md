# Convergent-ch/Quasar-Flare3.8

## Resumen

Quasar-Flare3.8 (abreviado Flare 3.8) es un modelo de chat en ingles de 1.080.632.832 parametros desarrollado por Convergent-ch. No se ha entrenado desde cero: es un ajuste fino con LoRA de OpenBMB MiniCPM5-1B, con arquitectura Llama de 24 capas, tamano oculto 1536 y atencion con consultas agrupadas (2 cabezas KV). Hereda del modelo base una ventana de contexto de 131.072 tokens y la capacidad de activar o desactivar el razonamiento por peticion mediante etiquetas think.

Es el primer modelo de la linea Flare de Convergent, orientada a ajustar modelos base abiertos. Su aportacion concreta es la identidad propia (el modelo se identifica como Quasar-Flare3.8 de Convergent) y respuestas de chat mas breves y directas: 54 palabras de media frente a 133 del base. A cambio, pierde rendimiento en codigo y matematicas respecto a su modelo base, algo que el propio autor declara de forma explicita.

Su relevancia practica es limitada por ahora: el repositorio tiene 0 descargas y 0 likes, se publico el 24 de diciembre de 2026 y el autor recomienda MiniCPM5-1B si se buscan las mejores puntuaciones en benchmarks a este tamano. Resulta util como ejemplo reproducible de ajuste LoRA con datos de chat, codigo y matematicas, y como modelo de 1B con contexto muy largo para tareas ligeras en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama: 24 capas, hidden size 1536, atencion con consultas agrupadas (GQA) de 2 cabezas KV |
| Parametros totales | 1.080.632.832 (1,08B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | GGUF Q8_0 publicado (1,15 GB); safetensors en precision original (el repo ocupa 3,3 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y GGUF |
| Modelo base | openbmb/MiniCPM5-1B |
| Formato de chat | ChatML (etiquetas de inicio y fin de turno), plantilla incluida |
| Modo razonamiento | Activable por peticion (enable_thinking / parametro think), como el modelo base |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de arquitectura Llama con 24 capas, dimension oculta 1536 y atencion GQA con solo 2 cabezas KV, lo que reduce el coste de la cache KV en contextos largos. Hereda del modelo base la ventana de 131.072 tokens y el mecanismo de razonamiento conmutable (etiquetas think).

El ajuste consistio en un LoRA de rango 64 aplicado a todas las proyecciones de atencion y MLP, entrenado durante una epoca sobre 49,6 millones de tokens repartidos en 104.429 ejemplos, y posteriormente fusionado en los pesos base. La composicion del dataset es: 14,0M tokens de chat e instrucciones generales, 8,0M de codigo con respuesta directa, 14,0M de codigo con razonamiento paso a paso, 0,1M de tareas de entrenamiento de MBPP, 12,0M de matematicas con razonamiento corto y largo, 1,0M de aritmetica y 0,5M de identidad. Las fuentes son smoltalk, OpenCodeInstruct, OpenCodeReasoning, OpenMathInstruct-2, OpenR1-Math-220k y MBPP. El autor indica que se eliminaron de los datos de entrenamiento los problemas solapados con los conjuntos de test de GSM8K, HumanEval y MBPP.

El autor atribuye el descenso en benchmarks a que sus datos de entrenamiento fueron mas debiles que el post-entrenamiento original del modelo base, y anuncia una version siguiente (Flare 3.8 Pro) entrenada sobre respuestas verificadas del propio modelo.

## Capacidades

- Generacion de texto y conversacion en ingles con formato ChatML.
- Razonamiento paso a paso conmutable: el modelo puede responder directamente o razonar antes de contestar segun la peticion.
- Generacion de codigo: funciones y fragmentos en Python y tareas de programacion de estilo HumanEval y MBPP, con modo de respuesta directa o con razonamiento.
- Matematicas: aritmetica y problemas de palabras de estilo GSM8K, con razonamiento corto y largo.
- Identidad estable: el modelo se identifica como Quasar-Flare3.8 de Convergent (6 de 6 comprobaciones de identidad, frente a 0 del base).
- Respuestas de chat concisas (54 palabras de media en el test de chat del autor, frente a 133 del base).
- Capacidades multilingues: solo ingles.
- No se documentan soporte de tool calling, function calling, uso de agentes, vision, audio ni entrada multimodal.

## Casos de uso

- Asistente de chat en local: con 1,08B parametros y una cuantizacion Q8_0 de 1,15 GB cabe en cualquier portatil, y su estilo breve (54 palabras de media) reduce el consumo de tokens en conversaciones de bajo valor informativo.
- Autocompletado y preguntas sobre documentos largos: la ventana de 131.072 tokens permite cargar contratos, manuales o transcripciones extensas sin trocear, aunque el modo razonamiento debe usarse con moderacion por el coste en tokens.
- Apoyo a desarrolladores en tareas pequenas de Python: generacion de funciones aisladas del estilo de HumanEval o MBPP con el modo de razonamiento activado; adecuado para prototipos, no para codigo critico dado su 58,5% en HumanEval.
- Ensenanza y tutoria de aritmetica y problemas de palabras: el modo de razonamiento muestra pasos intermedios, util para explicar la resolucion de problemas de nivel escolar (52 aciertos de 100 en GSM8K sin razonamiento, 62 con razonamiento).
- Entorno de pruebas para experimentos de ajuste fino: al estar construido con un LoRA fusionado sobre MiniCPM5-1B y documentar la receta y el dataset, sirve como plantilla para experimentos de fine-tuning a escala 1B.
- Despliegue en CPU o edge mediante Ollama: el Modelfile publicado fija temperatura 0.3, top_p 0.9 y repeat_penalty 1.15, una configuracion lista para entornos sin GPU.
- Identificacion y enmascaramiento de marca en aplicaciones: quien necesite que el asistente declare un nombre concreto puede usar el comportamiento de identidad del modelo; quien no lo necesite debe evitarlo, porque el nombre se menciona en las respuestas sobre si mismo.

## Benchmarks y rendimiento

Evaluacion del propio autor, con un unico script de test para ambos modelos y las mismas condiciones: HumanEval y MBPP con decodificacion greedy y sin razonamiento, ejecutando el codigo contra los tests ocultos; GSM8K sobre 100 problemas de test; test de chat propio de 60 prompts con 111 comprobaciones automaticas sobre tres semillas.

| Test | MiniCPM5-1B (base) | Quasar-Flare3.8 |
|---|---|---|
| Test de chat, todas las comprobaciones | 98 / 111 | 102 / 111 |
| Test de chat, sin comprobaciones de identidad | 98 / 105 | 96 / 105 |
| Conoce su nombre y fabricante | 0 / 6 | 6 / 6 |
| Bucles infinitos en el test de chat | 0 | 0 |
| Longitud media de respuesta (test de chat) | 133 palabras | 54 palabras |
| HumanEval (164 tareas) | 113 (68,9 %) | 96 (58,5 %) |
| MBPP (500 tareas) | 236 (47,2 %) | 193 (38,6 %) |
| GSM8K, sin razonamiento (100) | 63 | 52 |
| GSM8K, con razonamiento (100) | 76 | 62 |

La lectura honesta del propio autor: Flare 3.8 gana en identidad y concision, pero pierde entre 10 y 14 puntos en HumanEval, MBPP y GSM8K frente al base. No hay resultados de MMLU ni de otros benchmarks publicados en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16/fp16: el repo completo ocupa 3,3 GB, por lo que se necesita una GPU con al menos 4 GB de VRAM para los pesos y margen adicional para la cache KV.
- Cuantizacion Q8_0 publicada (1,15 GB): cabe en GPU de consumo de 4 GB o mas, como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cuantizaciones menores (Q4, Q5): no estan publicadas en la informacion disponible, pero al derivar de un modelo de 1,08B son viables en CPU y en placas con poca memoria.
- GPU recomendadas: para desarrollo y pruebas, cualquier RTX 3060/4060 o superior; para servir en produccion, aunque el modelo es pequeno, interesan A10, L4 o A100 si se quieren lotes grandes. No se publican requisitos especificos por GPU.
- Ventana de contexto: los 131.072 tokens son costosos en memoria de cache KV si se llenan completos; con GQA de 2 cabezas KV el coste es menor, pero conviene limitar la extension practica segun la VRAM disponible.
- Despliegue: Ollama (Modelfile publicado que carga quasar-flare3.8.gguf en Q8_0), transformers con `AutoModelForCausalLM`, y llama.cpp al existir GGUF. El tag de libreria indica text-generation-inference y endpoints compatibles.
- Latencia y throughput: no disponibles. No se publican mediciones de tokens por segundo ni tiempo de primera respuesta.
- Hiperparametros de generacion recomendados por el autor: temperatura 0.3, top_p 0.9, repeat_penalty 1.15.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Quasar-Flare3.8 (Convergent-ch) | 1,08B | 131.072 | HumanEval 58,5 %, MBPP 38,6 %, GSM8K 52 (sin razonamiento) / 62 (con razonamiento) | Apache 2.0 | safetensors y GGUF Q8_0; 0 descargas |
| MiniCPM5-1B (OpenBMB), modelo base | No especificado en la ficha; es el parent de Flare 3.8 | 131.072 (heredado) | HumanEval 68,9 %, MBPP 47,2 %, GSM8K 63 (sin razonamiento) / 76 (con razonamiento) | Apache 2.0 | Repositorio publico en Hugging Face |
| Otros ajustes de 1B en ingles | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa que documenta el autor es exclusivamente frente a su modelo base, y en ella MiniCPM5-1B es superior en codigo y matematicas, mientras que Flare 3.8 solo gana en identidad y longitud de respuesta. No se proporcionan datos de terceros con los que contrastar.

## Limitaciones y advertencias

- Rendimiento inferior al modelo base en los tres benchmarks publicados de codigo y matematicas: HumanEval 58,5 % frente a 68,9 % y GSM8K con razonamiento 62 frente a 76. El autor lo reconoce y recomienda MiniCPM5-1B si priman los resultados.
- Tendencia a la alucinacion: el propio autor advierte de que, al ser un modelo pequeno, puede inventar hechos, nombres y numeros. Es imprescindible verificar cualquier dato en aplicaciones reales.
- Solo ingles: no hay soporte declarado de castellano ni de otros idiomas; los resultados fuera del ingles no estan documentados.
- Sesgos: no hay información publicada sobre sesgos sociales, culturales o de seguridad.
- Ventana de contexto: aunque se heredan 131.072 tokens, no se han publicado pruebas de recuperacion de informacion en contextos largos, y los benchmarks se limitaron a conjuntos de cientos de tareas.
- Riesgo de identidad fija: el modelo se presenta como Quasar-Flare3.8 de Convergent, lo que puede filtrarse en productos de terceros que lo envuelvan.
- LoRA de una sola epoca sobre 49,6M tokens con datos de calidad declarada como inferior al post-entrenamiento del base: el autor anticipa una version superior (Flare 3.8 Pro) entrenada sobre respuestas verificadas, por lo que esta version puede quedar obsoleta pronto.
- Sin ecosistema de uso: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de estabilidad en produccion.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion y de redistribucion de avisos; conviene revisar el cumplimiento al redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Quasar-Flare3.8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Datasets citados en la model card: HuggingFaceTB/smoltalk, nvidia/OpenCodeInstruct, nvidia/OpenCodeReasoning, nvidia/OpenMathInstruct-2, open-r1/OpenR1-Math-220k y google-research-datasets/mbpp, todos disponibles en Hugging Face.
- No se han mencionado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
