# ambitionmagician/drbrentallenjensen-geochemistry

## Resumen

Geochemistry Specialist (Demo) es un modelo de lenguaje especializado en geoquímica desarrollado por el investigador independiente Dr. Brent Allen Jensen (Radical Blueprinting Research). Se construye a partir del modelo base SmolLM3-3B de Hugging Face, al que se le ha fusionado un adaptador especializado en geoquímica y posteriormente se ha cuantizado en formato GGUF Q4_K_M. El resultado es un modelo de 3.075.098.624 parámetros (aproximadamente 3,08 mil millones) orientado a la interpretación de datos geoquímicos: composición mineral, geoquímica acuosa, firmas isotópicas y procesos de alteración.

El modelo está pensado para ejecutarse localmente en hardware de escritorio o portátil convencional, sin necesidad de conexión a la nube ni de crear cuentas, lo que lo hace útil en contextos de campo o entornos sin conectividad. Se distribuye bajo licencia Apache-2.0 y está etiquetado como modelo conversacional de generación de texto en inglés. Su relevancia actual radica en la tendencia de modelos pequeños especializados (SLM) que, mediante adaptadores y cuantización agresiva, ofrecen asistentes de dominio acotado con requisitos de recursos muy bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolLM3-3B; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 3.075.098.624 (~3,08 mil millones) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de HuggingFaceTB/SmolLM3-3B como base y que se le ha fusionado un adaptador especializado en geoquimica ("Geochemistry specialist adapter merged in"), tras lo cual se ha cuantizado a GGUF Q4_K_M. No se detalla en la informacion proporcionada la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor reporta una metrica propia de evaluacion: un incremento de +0,6137 en F1 medio de conjuntos de tokens (token-set F1) sobre el modelo base en un examen de geoquimica propio con datos retenidos, compuesto por ejercicios plantillados en distribucion. El propio autor advierte que esta puntuacion de ejercicios no constituye una garantia de rendimiento en campo.

## Capacidades

- Generacion de texto conversacional en ingles.
- Interpretacion de tablas de ensayos geoquimicos (assays).
- Explicacion de conceptos de geoquimica: composicion mineral, geoquimica acuosa, firmas isotopicas y procesos de alteracion.
- Comparacion de opciones y resolucion de ejemplos paso a paso (worked examples).
- Generacion de preguntas de estudio y simulacion de examenes (quiz).
- Uso offline en local, sin dependencia de la nube.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun los metadatos.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Interpretacion de tablas de ensayos geoquimicos: el modelo puede recibir una tabla de analisis (por ejemplo, concentraciones de elementos) y explicar su significado en terminos de composicion mineral y contexto geologico, gracias a su adaptador especializado en geoquimica.
- Apoyo al estudio de geoquimica: sirve como companero de estudio para explicar conceptos, comparar opciones y resolver ejercicios paso a paso, adecuado por su caracter conversacional y su bajo requisito de recursos.
- Trabajo de campo sin conectividad: al ejecutarse en local con Ollama o llama.cpp y ocupar unos 1,9 GB en GGUF Q4_K_M, puede usarse en portatil o escritorio sin internet para consultas rapidas sobre procesos de alteracion o geoquimica acuosa.
- Generacion de preguntas para expertos: el modelo puede ayudar a redactar preguntas tecnicas para consultar a un especialista humano, util como herramienta de preparacion de consultas.
- Seguimiento de un elemento a traves de un sistema geoquimico: puede explicar el comportamiento y la distribucion de un elemento en un sistema acuoso o mineral, como apoyo conceptual.
- Formacion y docencia: como asistente offline para preparar material didactico introductorio o simulacros de examen en geoquimica, dado su enfoque de "study partner".
- Prototipado de asistentes de dominio en local: util para desarrolladores que quieran integrar un asistente especializado en geoquimica en pipelines locales mediante Ollama o llama.cpp, con licencia Apache-2.0 permisiva.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Token-set F1 medio (examen de geoquimica propio, datos retenidos) | +0,6137 sobre el modelo base | Ejercicios plantillados en distribucion; metrica reportada por el autor |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB para el archivo GGUF Q4_K_M; con overhead de contexto y runtime, del orden de 2 a 3 GB.
- GPU recomendadas: no se especifican en la informacion; por tamano, cabe en GPU consumer de gama media y en CPU.
- Cabe en GPU consumer: si, en tarjetas con al menos 3-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050 o superiores); tambien es viable en CPU.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-geochemistry`) y cualquier runner compatible con llama.cpp.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Geochemistry Specialist (Demo) | ~3,08 mil millones | no disponible | Apache-2.0 | GGUF en HF y Ollama | Especializado en geoquimica, adaptador fusionado sobre SmolLM3-3B |
| SmolLM3-3B (base) | ~3 mil millones | no disponible | no disponible en la informacion | HF | Modelo base generalista; el especialista reporta +0,6137 F1 en su examen propio |
| Otros SLM de ~3B (p. ej. Llama 3.2 3B, Qwen2.5 3B) | ~3 mil millones | no disponible en la informacion | no disponible en la informacion | HF | Alternativas generalistas; no especializadas en geoquimica |

No se dispone de datos comparativos de rendimiento con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor advierte que es un modelo demo pequeno y que "puede ser fluido y estar equivocado"; recomienda verificar cualquier dato critico contra fuentes primarias.
- Riesgo de alucinacion relevante en un dominio tecnico como la geoquimica; no debe usarse como sustituto del juicio profesional, la normativa vigente ni los procedimientos de sitio.
- La metrica reportada (+0,6137 F1) proviene de ejercicios plantillados en distribucion y no garantiza rendimiento en campo.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Longitud de contexto no disponible; se desconoce su capacidad para conversaciones o documentos largos.
- Licencia Apache-2.0 permisiva para uso comercial, pero sin garantias asociadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- El modelo Pro kit con biblioteca de referencia offline y ejemplos se distribuye por separado en Gumroad; la demo gratuita no incluye esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-geochemistry
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-geochemistry
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Pro kit (Gumroad): https://drbrentallenjensen.gumroad.com/l/tmoafj
