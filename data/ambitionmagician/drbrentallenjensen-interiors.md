# ambitionmagician/drbrentallenjensen-interiors

## Resumen

`drbrentallenjensen-interiors` es un modelo de lenguaje especializado en decoración de interiores histórica, publicado por el autor independiente Dr. Brent Allen Jensen dentro de su línea "Deep Archives" (Forgotten Crafts #6). Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3-1.7B (1.720.574.976 parámetros), distribuido en formato GGUF bajo licencia Apache-2.0 y con soporte únicamente para inglés.

El modelo responde preguntas sobre la tradición decorativa de finales del siglo XIX y principios del XX: planificación de estancias, tratamiento de paredes, color, cortinajes, mobiliario y principios de idoneidad, simplicidad y proporción, todo ello según el lenguaje de los decoradores de la época. Fue entrenado sobre cuatro libros de dominio público verificados (176.029 palabras en total) que abarcan el período 1897-1913.

Su relevancia radica en el enfoque metodológico: es un especialista pequeño y evaluado contra su propio modelo base con un examen sellado de 50 preguntas retenidas, con mejora de F1 de 0,247 a 0,359 y respuestas mucho más concisas (de ~920 a ~190 caracteres de media). Es un ejemplo de ajuste fino de bajo coste orientado a un dominio documental concreto y trazabilidad de fuentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-1.7B) con ajuste fino LoRA |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,1 GB |
| Modelo base | Qwen/Qwen3-1.7B |
| Libreria | gguf |
| Pipeline | text-generation |
| Fecha de creacion | 2026-12-04 |
| Ultima actualizacion | 2026-12-30 |
| Descargas | 278 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B y se ajusta mediante LoRA sobre las proyecciones q/v con rango r=8, alpha=16 y dropout de 0,05. El entrenamiento consistió en 265 actualizaciones sobre un paquete de 1.564 filas (955 pares pregunta/respuesta fundamentados en las fuentes más texto de época en bruto, 227.574 tokens), con tasa de aprendizaje 1,5e-4 y programación coseno. Se entrenó y examinó en diciembre de 2026.

Las fuentes son cuatro libros de dominio público: *The Decoration of Houses* (Edith Wharton y Ogden Codman Jr., 1897, 65.189 palabras), *The House in Good Taste* (Elsie de Wolfe, 1913, 58.717), *Principles of Home Decoration* (Candace Wheeler, 1903, 35.264) y *A Book of Distinctive Interiors* (William A. Vollmer, ed., 1912, 16.859), que suman 176.029 palabras. El examen de evaluación se selló manteniendo fuera el último 15 % de cada libro fuente antes de iniciar el entrenamiento, sin fuga de datos verificada. El formato de entrenamiento es de pregunta/respuesta simple, no de chat: se indica usar la plantilla `<question>` seguida de `Solution:`.

## Capacidades

- Generación de texto en inglés especializada en decoración de interiores histórica (período 1897-1913).
- Respuestas directas y concisas sobre planificación de estancias, color, luz, paredes, cortinajes y mobiliario.
- Explicación de términos y conceptos históricos del oficio (por ejemplo, la correspondencia del Villa Trianon con términos modernos).
- Recuperación de datos concretos: cantidades, procesos, personas y fechas citadas en las fuentes.
- Conocimiento de terminología arcaica del período.
- No se dispone de información sobre tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Multilingüe: no; solo inglés.

## Casos de uso

- Consulta histórica para interioristas: preguntar cómo se planificaba un salón o cómo se trataban el color y la luz en una casa de época, con respuestas concisas y ancladas en autores de referencia verificado.
- Preservación y divulgación de patrimonio: recuperar el léxico y los criterios de decoradores como Wharton, de Wolfe o Wheeler para documentación museística, archivística o educativa.
- Docencia y estudios de historia del diseño: generar explicaciones breves sobre principios de idoneidad, simplicidad y proporción de la tradición decorativa para materiales didácticos.
- Glosario y terminología: resolver dudas sobre términos históricos de decoración y su equivalencia moderna, útil para digitalizar catálogos o textos antiguos.
- Investigación documental asistida: obtener resúmenes y extracción de entidades (personas, fechas, cantidades) de literatura decorativa de dominio público, con la cautela de verificar todo dato crítico contra fuentes primarias.
- Asistencia en proyectos de rehabilitación con enfoque histórico: consultar qué prácticas se documentaban en el período como base para propuestas contemporáneas, siempre traducidas a estándares actuales.
- Ejecución local en equipos modestos: al ser un modelo de 1,72 mil millones en GGUF, se puede desplegar con Ollama para pruebas de concepto sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados del examen sellado del propio autor (50 preguntas retenidas, último 15 % de cada fuente excluido del entrenamiento):

| Categoria | Base Qwen3-1.7B (F1) | drbrentallenjensen-interiors (F1) |
|---|---|---|
| Global | 0,247 | 0,359 |
| Cantidades | 0,311 | 0,478 |
| Procesos | 0,275 | 0,397 |
| Personas y fechas | 0,159 | 0,235 |
| Terminos arcaicos | 0,236 | 0,263 |

En comparación cara a cara contra su propio modelo base: 39 victorias de 50, 9 derrotas y 2 empates. La longitud media de respuesta pasó de ~920 a ~190 caracteres. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas contra terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en cuantizaciones GGUF de 4 bits (tamaño de repositorio de 1,1 GB) y en torno a 3,5-4 GB en FP16, como referencia orientativa para un modelo de 1,72 mil millones de parámetros.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, funciona en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, de forma holgada en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama (el autor indica `ollama run ambitionmagician/drbrentallenjensen-interiors`), y por formato GGUF es susceptible de usarse con llama.cpp y servidores compatibles; endpoint compatible según los tags del Hub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| drbrentallenjensen-interiors | 1,72 B | no disponible | Apache-2.0 | GGUF | Decoracion de interiores historica (1897-1913) |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | no disponible | no disponible | Carpinteria historica |
| drbrentallenjensen-metalwork (Forgotten Crafts #2) | no disponible | no disponible | no disponible | no disponible | Metalurgia/trabajo del metal historico |
| drbrentallenjensen-machineshop (Forgotten Crafts #5) | no disponible | no disponible | no disponible | no disponible | Mecanizado historico |

Los modelos de la misma linea Deep Archives comparten metodología (fuentes de dominio publico, ajuste fino LoRA, examen sellado contra el modelo base), aunque los datos concretos de parametros, contexto y licencia de los hermanos de linea no aparecen en la informacion proporcionada. No se dispone de comparacion con modelos genericos de tamano similar ni de resultados contra terceros.

## Limitaciones y advertencias

- Es un especialista de dominio estricto: fuera de decoracion de interiores historica su utilidad es muy limitada.
- Contenido de epoca: los materiales, acabados y practicas descritos (por ejemplo, pinturas con plomo y quimicos del periodo) aparecen como practica habitual de su tiempo; todo ello es registro historico y nunca consejo vigente.
- Riesgo de alucinacion: al ser un modelo pequeño (1,72 B) con F1 global de 0,359 en el examen del autor, puede errar en datos concretos; el propio autor recomienda verificar cualquier dato critico contra fuentes primarias modernas.
- Solo ingles: no soporta castellano ni otros idiomas.
- Formato de entrada: el autor advierte que se entreno en formato pregunta/respuesta simple (`<question>` / `Solution:`), no en formato chat; usarlo con plantillas de conversacion puede degradar la calidad.
- Longitud de contexto: no disponible en la documentacion; adecuarlo a ventanas breves por precaucion.
- Licencia Apache-2.0: permisiva y apta para uso comercial, pero no exime de la responsabilidad de validar la correccion tecnica y de seguridad del contenido generado.
- Validacion independiente: las cifras de examen son proporcionadas por el autor y no aparecen replicadas por terceros; la cantidad de descargas (278) y cero likes indican baja adopcion publica.
- Tamano reducido: puede careder de cobertura de fuentes que no esten en los cuatro libros consultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-interiors
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Tienda del autor (kits Pro, biblioteca, embeddings): https://drbrentallenjensen.gumroad.com
