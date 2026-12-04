# ambitionmagician/drbrentallenjensen-interiors

## Resumen

drbrentallenjensen-interiors es un ajuste fino (LoRA) del modelo Qwen/Qwen3-1.7B, publicado por el autor ambitionmagician bajo la linea de investigacion "Radical Blueprinting Research" atribuida a "Dr. Brent Allen Jensen". El modelo esta especializado en decoracion de interiores historica y se ha entrenado sobre cuatro libros de dominio publico de decoracion domestica publicados entre 1897 y 1913, sumando 176.029 palabras de literatura de interiores de la epoca. Forma parte de la linea "Deep Archives / Forgotten Crafts" (numero 6 de la serie), que agrupa especialistas entrenados sobre literatura tecnica de dominio publico.

El problema que aborda es acotar el comportamiento de un modelo pequeno (1.700 millones de parametros) hacia un dominio muy concreto: responder preguntas sobre disposicion y amueblamiento de habitaciones, tratamiento de paredes, color, cortinajes y principios de idoneidad, simplicidad y proporcion en el lenguaje de los decoradores de principios del siglo XX. Segun la model card, las respuestas son mucho mas concisas que las del modelo base (longitud media de ~920 a ~190 caracteres en el conjunto de examen).

Se distribuye en formato GGUF y en cuantizaciones listas para su uso con Ollama. Es relevante para quien necesite un modelo ligero, ejecutable en hardware modesto, especializado en un nicho historico-documental concreto, y como ejemplo de metodologia de evaluacion (examen sellado con particion hold-out del 15% de cada libro fuente). El contexto, el numero de tokens de entrenamiento y otros detalles tecnicos no se especifican mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B), ajuste fino LoRA sobre atencion q/v |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no especificadas en la informacion disponible) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 1.700 millones de parametros, y se ajusta mediante LoRA aplicado a las proyecciones de atencion q/v con rango 8, alpha 16 y dropout 0.05. El entrenamiento consistio en 265 updates sobre un paquete de 1.564 filas (955 pares pregunta/respuesta fundamentados en el texto mas texto periodistico en bruto), con un total de 227.574 tokens, tasa de aprendizaje 1.5e-4 con decaimiento coseno, ejecutado sobre la plataforma Handy en diciembre de 2026.

Los datos de entrenamiento provienen de cuatro obras de dominio publico: "The Decoration of Houses" (Wharton y Codman, 1897, 65.189 palabras), "The House in Good Taste" (de Wolfe, 1913, 58.717 palabras), "Principles of Home Decoration" (Wheeler, 1903, 35.264 palabras) y "A Book of Distinctive Interiors" (Vollmer, 1912, 16.859 palabras). La metodologia de evaluacion reserva el ultimo 15% de cada libro fuente antes de empezar el entrenamiento, de modo que ninguna respuesta del examen estuvo presente en los datos de entrenamiento (el autor afirma cero fuga de datos). No se menciona RLHF ni DPO; el ajuste es supervisado sobre pares pregunta/respuesta.

## Capacidades

- Generacion de texto en ingles orientada a preguntas y respuestas sobre decoracion de interiores historica.
- Respuestas sobre planificacion de estancias, tratamiento de paredes, color, cortinajes, mobiliario y principios de idoneidad, simplicidad y proporcion.
- Conocimiento de terminologia arcaica y referencias de la epoca (por ejemplo, "Villa Trianon") interpretadas en terminos modernos.
- Formato de respuesta entrenado en pares pregunta/respuesta, no en formato de chat conversacional.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Consulta documental sobre decoracion de epoca: el modelo responde preguntas concretas sobre disposicion y amueblamiento de habitaciones tal como se describian entre 1897 y 1913, util para historiadores del diseno y del interiorismo.
- Asistencia a restauradores y museos de casas historicas: permite recuperar criterios de tratamiento de paredes, color y cortinajes de la epoca para fundamentar decisiones de restauracion documentadas.
- Generacion de fichas y textos interpretativos: redactar descripciones breves y directas (respuestas de ~190 caracteres) sobre practicas decorativas historicas para paneles o catalogos.
- Apoyo a guionistas y divulgadores: obtener rapidamente detalles verosimiles sobre interiores domesticos de principios del siglo XX para narrativa o contenido divulgativo.
- Despliegue local ligero: al ser un GGUF de 1,1 GB sobre una base de 1.700 millones de parametros, puede ejecutarse con Ollama en equipos de consumo para prototipos y demostraciones sin coste de API.
- Estudio de metodologia de ajuste fino: sirve como caso de referencia de LoRA de bajo rango con examen sellado y comparacion head-to-head contra el modelo base, util para investigadores que disenen sus propias evaluaciones.

## Benchmarks y rendimiento

Resultados del examen sellado de 50 preguntas retenidas, segun la model card:

| Metrica | Modelo base | Ajuste fino |
|---|---|---|
| F1 medio | 0.247 | 0.359 |
| Cantidades | 0.311 | 0.478 |
| Procesos | 0.275 | 0.397 |
| Personas y fechas | 0.159 | 0.235 |
| Terminos arcaicos | 0.236 | 0.263 |
| Comparacion head-to-head | — | 39 victorias, 9 derrotas, 2 empates sobre 50 |
| Longitud media de respuesta | ~920 caracteres | ~190 caracteres |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.700 millones de parametros en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 1 a 2 GB, aunque el dato exacto no figura en la informacion.
- GPU recomendadas: no especificadas. Por tamano, cualquier GPU consumer reciente (serie RTX 30/40, entre otras) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, dado el tamano del modelo y el repositorio de 1,1 GB.
- Opciones de despliegue: Ollama (comando `ollama run ambitionmagician/drbrentallenjensen-interiors`), llama.cpp y otras herramientas compatibles con GGUF. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-interiors | 1.700 M | no disponible | Decoracion de interiores historica (1897-1913) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-1.7B (base) | 1.700 M | no disponible | Proposito general | Apache 2.0 (segun la base) | Hugging Face |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | Carpinteria historica | no disponible | Hugging Face, misma linea |

La comparativa con alternativas de la misma categoria (especialistas de dominio sobre literatura historica) se limita a los modelos de la propia linea Deep Archives, cuyos datos tecnicos no se detallan en la informacion proporcionada. Frente a su modelo base, el ajuste fino mejora el F1 de 0.247 a 0.359 en el examen propio, a costa de respuestas mucho mas cortas y de una especializacion estrecha que reduce su utilidad general.

## Limitaciones y advertencias

- Especializacion muy estrecha: entrenado sobre 176.029 palabras de cuatro libros, su conocimiento fuera del dominio de decoracion historica sera limitado y probablemente inferior al del modelo base.
- Riesgo de alucinacion: al ser un modelo pequeno ajustado sobre un corpus reducido, puede generar detalles historicos plausibles pero incorrectos; conviene verificar contra las fuentes originales.
- Contenido historico potencialmente peligroso: la model card advierte que las obras describen practicas de su epoca, incluidos materiales como pinturas con plomo y productos quimicos de la epoca; el modelo las repite como registro historico, nunca como consejo actual.
- Idioma: solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Formato de uso: entrenado en formato pregunta/respuesta, no de chat; usarlo en formato conversacional puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre la exactitud del contenido generado.
- Atribucion y trazabilidad: la autoria se presenta bajo una identidad ("Dr. Brent Allen Jensen") y una linea de investigacion ("Radical Blueprinting Research") sin verificacion externa en la informacion disponible; conviene tratar las afirmaciones de la model card con cautela.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-interiors
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
