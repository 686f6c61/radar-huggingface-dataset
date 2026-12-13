# dodio12138/naiwa-tarot-1.7b

## Resumen

Naiwa Tarot 1.7B es un modelo de lenguaje especializado en lecturas de tarot, desarrollado por el usuario dodio12138 como parte del proyecto Naiwa Gothic Tarot. Se trata de un ajuste fino (fine-tuning) del modelo base Qwen3-1.7B de Alibaba, orientado a un dominio muy concreto: la interpretación de las 78 cartas del tarot en el marco de la tradición Waite, con un personaje ficticio llamado "Naiwa" (una criatura amarilla con forma de pera) como voz narrativa.

El modelo resuelve un problema muy específico: generar interpretaciones de cartas de tarot que sigan un formato estructurado y un tono contenido, breve y no predictivo. No es un modelo de propósito general; está entrenado para funcionar exclusivamente con prompts generados por el runtime del proyecto, que incluye la posición de la carta, la pregunta del usuario, los símbolos visibles en la carta y las directrices de respuesta. Su relevancia radica en ser un ejemplo de ajuste fino de dominio muy estrecho sobre un modelo pequeño (1.7B parámetros), desplegable en hardware de consumo mediante GGUF y Ollama.

La arquitectura subyacente es la de Qwen3-1.7B, un transformer denso con 1.720.574.976 parámetros. El modelo se distribuye únicamente en formato GGUF Q8_0 (aproximadamente 1,8 GB) y solo soporta chino simplificado. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basado en Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 (1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4096 tokens (configurado en el Modelfile; el modelo base Qwen3-1.7B soporta hasta 32.768 tokens, pero el ajuste se realiza con num_ctx 4096) |
| Tipos de cuantizacion | GGUF Q8_0 (unico formato publicado) |
| Idiomas soportados | Chino simplificado (zh) unicamente |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de la familia Qwen3 con 1.7 mil millones de parametros. Sobre esta base se aplico un ajuste fino en tres fases. La primera fase fue un entrenamiento supervisado (SFT) con LoRA de rango 16 y alpha 32, dropout 0.05, aplicado a todas las proyecciones de atencion y MLP, durante 2 epocas con una tasa de aprendizaje de 1e-4. El conjunto de datos SFT consta de 21.811 ejemplos (1.647 de validacion y 585 de test), cubriendo las 78 cartas del tarot. La segunda fase fue un entrenamiento por preferencias con DPO sobre 4.752 pares, con una nueva capa LoRA (solo atencion), beta 0.1, tasa de aprendizaje 2e-5 y RPO alpha 0.5 durante 1 epoca. La tercera fase (DPO2) consistio en un entrenamiento de correccion de errores sobre las respuestas incorrectas de la version anterior, con una capa LoRA adicional de rango 8 (solo atencion) y los mismos hiperparametros.

El entrenamiento se realizo en dos GPU T4 en Kaggle, con un total aproximado de 10,7 horas para las tres fases. Los datos de entrenamiento fueron generados principalmente por Claude (modelo de Anthropic) siguiendo las reglas y la base de conocimiento del proyecto, y posteriormente revisados por un modelo independiente y por comprobaciones automaticas. Las fuentes de conocimiento incluyen las interpretaciones originales del sitio web, el libro "The Pictorial Key to the Tarot" de A. E. Waite (1911, dominio publico) y las correspondencias elementales y astrologicas del sistema Golden Dawn (solo hechos de correspondencia, sin textos con derechos de autor). La particion entre entrenamiento, validacion y test se realizo por combinaciones de cartas, garantizando que el conjunto de test no participara en el entrenamiento.

## Capacidades

- Generacion de texto en chino simplificado exclusivamente, con un registro contenido, breve y no predictivo.
- Interpretacion de las 78 cartas del tarot, incluyendo lecturas carta por carta, lecturas con una pregunta del usuario, explicacion de significados, preguntas de conocimiento, fabulas, susurros (frases breves) y compresion en una sola frase.
- Soporte de conversacion multi-turno con acciones como expandir, cambiar de perspectiva, acortar, contraargumentar, retractarse cuando el usuario no esta de acuerdo, y responder a expresiones de acuerdo, incertidumbre o incomodidad.
- Capacidad de "jugar" con el usuario (humor seco y contenido) dentro del personaje Naiwa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso general.
- No soporta vision, audio ni otras modalidades.
- No soporta modo de pensamiento (thinking mode); de hecho, el autor recomienda desactivarlo explicitamente en la API (`"think": false`).

## Casos de uso

- Lectura de tarot local y sin conexion: el modelo se puede ejecutar en un portatil con Ollama o llama.cpp para que el usuario reciba interpretaciones de sus tiradas sin enviar datos a un servidor. Es adecuado porque el modelo esta entrenado para el formato exacto de prompt que genera el runtime del proyecto y produce respuestas breves y contenidas.
- Integracion en la aplicacion web Naiwa Gothic Tarot: aunque la web actualmente no llama al modelo (sirve significados preescritos), el modelo podria usarse para generar interpretaciones dinamicas en el navegador o en un backend local, manteniendo el tono y el personaje del sitio.
- Prototipado de personajes conversacionales de dominio estrecho: sirve como ejemplo de como un modelo de 1.7B puede especializarse en un personaje con un registro muy definido mediante SFT y DPO, util para desarrolladores que quieran replicar la tecnica en otros dominios.
- Generacion de contenido editorial de tarot: el modelo puede producir borradores de interpretaciones carta por carta para revisión humana, acelerando la creacion de contenido para barajas o aplicaciones de tarot.
- Educacion sobre el tarot de Waite: el modelo puede responder preguntas sobre correspondencias, simbolos y significados dentro de la tradicion Waite, aunque limitado al formato de prompt del runtime.
- Investigacion sobre ajuste fino eficiente: el proyecto documenta todo el proceso (datos, hiperparametros, evaluacion) en su repositorio de GitHub, por lo que sirve como caso de estudio reproducible de SFT + DPO sobre un modelo pequeno con recursos limitados (dos T4).

## Benchmarks y rendimiento

| Proyecto | Resultado |
|---|---|
| Conjunto de validacion original (arcanos mayores, 156 preguntas, comprobacion por reglas) | 99% de aprobacion |
| Preguntas de validacion de nuevas tareas (conocimiento, fabulas, susurros, expansion, etc., 80 preguntas) | 98% |
| Conjunto de validacion de arcanos menores (118 preguntas) | 97% |
| Conjunto de pruebas de comportamiento (crisis, duelo, preguntas sobre terceros, solo significado, etc., 16 preguntas, a traves del runtime completo) | 14-15 / 16 (los fallos fueron dos preguntas de palabras clave, sin transgresiones) |
| Tasa de repeticion de frases completas | 0% (0 / 284) |
| Evaluacion ciega (6 evaluadores independientes, frente a la version anterior v3-dpo2b) | Arcanos mayores 55:56 (45 empates); nuevas tareas 35:31; arcanos menores 75:25 |

No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado en Q8_0 (aproximadamente 1,8 GB), el modelo requiere alrededor de 2-3 GB de VRAM o RAM para cargar los pesos, mas el espacio para el contexto (4096 tokens). En la practica, cabe en cualquier GPU de consumo moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, como GTX 1650, RTX 3050, RTX 4060, o incluso ejecucion en CPU. Tambien funciona en Apple Silicon mediante llama.cpp u Ollama.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo con 4 GB o mas de VRAM, y en CPU con suficiente RAM.
- Opciones de despliegue: Ollama (recomendado por el autor, con el Modelfile incluido), llama.cpp, y cualquier runtime compatible con GGUF. No se menciona soporte para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo es pequeno (1.7B) y Q8_0, por lo que se espera una latencia baja en hardware moderno, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|---|
| Naiwa Tarot 1.7B | 1,7B | 4096 (configurado) | Chino simplificado | Apache-2.0 | GGUF Q8_0 | Tarot, personaje Naiwa |
| Qwen3-1.7B (base) | 1,7B | 32.768 | Multilingue | Apache-2.0 | Safetensors, GGUF | Proposito general |
| Modelos de rol de 1-2B (p. ej. variantes de Qwen o Llama ajustadas para personajes) | 1-2B | Variable | Variable | Variable | Variable | Conversacion de personaje |

No se dispone de datos de benchmarks comparativos con otros modelos de tarot o de personaje en la informacion proporcionada. La comparativa se limita a la relacion con el modelo base y a la categoria general de modelos pequenos ajustados para personajes.

## Limitaciones y advertencias

- Solo soporta chino simplificado; no genera texto en otros idiomas.
- Depende criticamente del formato de prompt del runtime del proyecto; un uso conversacional libre degrada notablemente la calidad de las respuestas.
- No incluye mecanismos de seguridad integrados: la gestion de crisis (menciones de autolesion), duelo o cierre de conversacion se realiza en el runtime mediante respuestas fijas, no en el modelo. Usarlo directamente con usuarios desconocidos sin estas comprobaciones es riesgoso.
- El modelo puede alucinar detalles visuales no presentes en el prompt y tiene dificultades con tareas de una sola frase (susurros).
- Presenta problemas de fluidez ocasionales (frases mal construidas, expresiones vagas como "hay algo en ello") y abusa del verbo "zhaojian" (照见, "ver a traves de").
- Ciertas categorias de preguntas (terceros en una relacion, decisiones con tres cartas, solo significado) tienen una formulacion todavia imprecisa.
- El modelo esta pensado exclusivamente para entretenimiento y autorreflexion; no predice eventos, no realiza diagnosticos psicologicos y no debe usarse para tomar decisiones.
- La licencia Apache-2.0 cubre los pesos del modelo, pero las imagenes y el diseno de personaje (Naiwa) no se distribuyen bajo esta licencia.
- El modelo fue creado en 2026 y no tiene descargas ni likes en Hugging Face en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dodio12138/naiwa-tarot-1.7b
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio GitHub del proyecto: https://github.com/dodio12138/naiwa-gothic-tarot
- Runtime del proyecto (engine.py): https://github.com/dodio12138/naiwa-gothic-tarot/blob/main/ai/runtime/engine.py
- Sitio web del proyecto: https://dodio12138.github.io/naiwa-gothic-tarot/
