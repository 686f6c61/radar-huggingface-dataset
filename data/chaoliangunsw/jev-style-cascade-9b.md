# chaoliangUNSW/Jev-Style-Cascade-9B

## Resumen

Jev-Style-Cascade-9B es una cascada de decisión congelada publicada por chaoliangUNSW (Chaoliang Yan) que combina dos modelos: un modelo de decisión de 2B (Jev-Style-2B-Decision-v3) que responde primero, y JevK5-9B, de terceros (alibiserikbay), al que se derivan únicamente las consultas en las que el primer nivel no alcanza su umbral de confianza. El repositorio no contiene pesos nuevos: aloja la definición de la cascada (`cascade.json`), el criterio de selección del umbral y su evaluación. Se trata de un sistema de clasificación de texto y enrutamiento con decisiones tipadas ("system one"), no de un modelo generativo de propósito general.

El interés técnico reside en su enfoque de calibración: el modelo de 2B resuelve por sí solo el 53 % de los ítems públicos de JevBench y el 43 % de un conjunto de calibración de 4.992 preguntas, lo que reduce el coste computacional frente a invocar siempre el modelo de 9B. La cascada alcanza un 87,9 % de acierto en los 231 ítems públicos de JevBench con un error de calibración (ECE) de 0,026 y una latencia mediana de 29 ms por petición en una RTX 5090.

El paquete `jev-style` (versión 0.4.0 o superior) carga la cascada mediante `JevStyle(cascade="cascade-9b")` o `jev-style serve --cascade cascade-9b`. El autor mantiene el proyecto de forma independiente, sin afiliación con TypeSafe. La release recomendada actualmente por el autor es 2B v4 (texto e imágenes); esta cascada de 9B corresponde al estado congelado del 3 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de dos niveles: modelo de decisión de 2B (nivel 1) y JevK5-9B (nivel 2); arquitectura interna de cada componente no disponible |
| Parametros totales | 2B (nivel 1) + 9B (nivel 2) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 25.600 tokens por petición (probado hasta 25.275) |
| Tipos de cuantizacion | no disponible (el nivel 1 se ejecuta en PyTorch float32) |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio no contiene pesos; se descargan de los repositorios de origen en revisiones fijadas) |

## Arquitectura y entrenamiento

La cascada es un mecanismo de enrutamiento por confianza sobre dos modelos independientes. El nivel 1, Jev-Style-2B-Decision-v3, procesa cada consulta y emite una decisión tipada (por ejemplo, elección entre categorías o respuesta sí/no); si su confianza supera un umbral predefinido, la respuesta se devuelve directamente. En caso contrario, la consulta se deriva al nivel 2, JevK5-9B, un modelo de 9B de terceros bajo licencia Apache 2.0. El umbral se eligió sobre un conjunto de calibración de 4.992 preguntas y queda fijado en `cascade.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en ninguno de los dos componentes. El autor indica que la procedencia del entrenamiento es específica de cada release y que la release 2B v4 se entrenó en parte con etiquetas suaves destiladas de TypeSafe Jev 1.14 a través de su API pública; esta cascada, sin embargo, emplea la versión v3 del modelo de 2B. La innovación destacable es la calibración del umbral para maximizar el porcentaje de consultas resueltas en el primer nivel sin degradar la precisión agregada.

## Capacidades

- Clasificación de texto local con etiquetas tipadas (categorías de elección múltiple y respuestas sí/no).
- Enrutamiento de consultas entre equipos o categorías mediante criterios definidos por el usuario.
- Puntuación de opciones fijas ("fixed-choice scoring").
- Decisión en dos niveles con trazabilidad: cada respuesta incluye el campo `tier` (1 = 2B, 2 = JevK5-9B) y `tier_model`, además de métricas de tiempo por nivel en `timing.tiers`.
- Procesamiento de contexto largo, hasta 25.600 tokens por petición.
- Ejecución completamente local mediante el paquete `jev-style`, sin dependencia de una API alojada.
- No se documentan capacidades de generación abierta, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; la release recomendada 2B v4 sí incorpora imágenes, pero esta cascada es solo texto.

## Casos de uso

- Enrutamiento de tickets de soporte: la cascada recibe el texto de la incidencia y devuelve la etiqueta del equipo adecuado (facturación, técnico, etc.) mediante preguntas de tipo `choice` con criterios explícitos; el nivel 1 resuelve aproximadamente la mitad de los casos sin coste del modelo de 9B.
- Clasificación de solicitudes de reembolso: con una pregunta de tipo `noul` ("el cliente pide dinero de vuelta"), el sistema decide sí/no sobre el texto de la reclamación, adecuado para triaje previo en flujos de atención al cliente.
- Moderación y filtrado de contenido: clasificación binaria o multiclase de textos entrantes antes de su publicación, con latencia de decenas de milisegundos que permite procesamiento en línea.
- Etiquetado de datos a escala: procesamiento por lotes de grandes volúmenes de texto con decisiones tipadas reproducibles, aprovechando que el 43-53 % de las consultas se resuelven en el nivel de 2B.
- Enrutamiento en pipelines internos: integración mediante el endpoint local `/v1/systemone` para dirigir documentos o mensajes a distintos procesos downstream según la etiqueta devuelta.
- Evaluación comparativa de sistemas de decisión: el repositorio incluye la configuración y la metodología de evaluación sobre JevBench, útil para reproducir la comparación de enrutamiento documentada por el autor.
- Despliegue en infraestructura propia con requisitos de privacidad: al ejecutarse íntegramente en local con pesos descargados y verificados por SHA256, los datos no salen de la máquina.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| JevBench, ítems públicos (231) | 87,9 % (203/231); la cifra publicada de Jev 1.13.0 en los mismos ítems es 86,6 % |
| Preguntas resueltas por el 2B en solitario | 53 % de los ítems de JevBench; 43 % del conjunto de calibración de 4.992 preguntas |
| Error de calibración (ECE) en JevBench | 0,026 |
| Decision Index 0.2.1 (previsión offline) | 46,08 (34,83 con el 2B en solitario) |
| Latencia mediana por petición, RTX 5090 | 29 ms en ítems de JevBench; 38 ms en el conjunto de calibración |

Nota del autor: la evaluación es una ejecución propia sobre los ítems públicos únicamente (harness jevbench en la revisión bb05a335, adaptador `typesafe` contra su servidor, 2 de octubre de 2026), no una fila de leaderboard; la clasificación del board también emplea ítems sellados.

## Requisitos de hardware

- Una GPU NVIDIA con 32 GB de VRAM, ya que ambos modelos permanecen residentes en memoria simultáneamente.
- El nivel 1 se ejecuta en PyTorch float32; el nivel 2 requiere el runtime `allebee/jevk5` (no disponible en PyPI), instalable desde su repositorio Git en la versión v0.3.3.
- Latencia medida en una RTX 5090: 29 ms de mediana en ítems de JevBench y 38 ms en el conjunto de calibración. No se documentan cifras de throughput.
- No se indica compatibilidad con GPUs de consumo de menos de 32 GB; con 32 GB la única referencia explícita es la RTX 5090.
- Despliegue mediante `jev-style serve --cascade cascade-9b --backend torch --device cuda`, con la variable `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Alternativa alojada: API operada por el autor que sirve el modelo 2B v4 (solo texto, contexto de 8.192 tokens, entradas de hasta 8.000), sin cuota fija por cuenta y con respuestas 429 con cabecera `Retry-After` cuando la capacidad compartida está saturada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Style-Cascade-9B | 2B + 9B (cascada) | 25.600 tokens | 87,9 % en JevBench público; ECE 0,026 | Apache 2.0 | Pesos en repositorios de origen; carga vía paquete `jev-style` |
| Jev-Style-2B-Decision-v3 (nivel 1 en solitario) | 2B | no disponible | 34,83 en Decision Index 0.2.1; resuelve el 43-53 % de las consultas | Apache 2.0 | Hugging Face |
| JevK5-9B (nivel 2 en solitario) | 9B | no disponible | no disponible | Apache 2.0 | Hugging Face (alibiserikbay) |
| Jev 1.13.0 (TypeSafe) | no disponible | no disponible | 86,6 % en los mismos ítems públicos de JevBench | no disponible | API alojada |

No se dispone de datos de benchmarks de JevK5-9B en solitario ni de comparaciones con modelos de clasificación convencionales en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es imprescindible usar el paquete `jev-style` con `cascade="cascade-9b"`; `JevStyle.from_pretrained` sobre este ID no funciona.
- Solo soporta inglés; no se documentan otros idiomas.
- Es un modelo de decisión y clasificación, no un modelo generativo: no produce texto libre ni código.
- La arquitectura interna, el entrenamiento y los sesgos de los dos componentes no están documentados en esta ficha; la evaluación de sesgos queda fuera del alcance de la información disponible.
- Riesgo de alucinación no evaluado para este sistema; al tratarse de decisiones tipadas, el modo de fallo relevante es la clasificación errónea, mitigada parcialmente por la calibración (ECE 0,026) pero no eliminada.
- La evaluación de rendimiento es una ejecución propia del autor sobre ítems públicos, no una fila de leaderboard; los ítems sellados del board no se han evaluado.
- La cifra de 87,9 % corresponde a una única ejecución del 2 de octubre de 2026 y a un harness en una revisión concreta; la reproducibilidad depende de fijar esas revisiones.
- El autor declara no tener afiliación ni respaldo de TypeSafe; la comparación con Jev 1.13.0 es una referencia, no una validación independiente.
- La licencia Apache 2.0 permite uso comercial, pero el nivel 2 es un modelo de terceros cuya procedencia de entrenamiento es específica de su release y debe verificarse por separado.
- La API alojada no ofrece cuota fija y puede devolver 429 bajo carga; no debe asumirse disponibilidad garantizada en producción.
- El paquete `jevk5` no está en PyPI y debe instalarse desde Git en la versión fijada v0.3.3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chaoliangUNSW/Jev-Style-Cascade-9B
- Modelo base nivel 1: https://huggingface.co/chaoliangUNSW/Jev-Style-2B-Decision-v3
- Modelo base nivel 2: https://huggingface.co/alibiserikbay/JevK5-9B
- Colección de releases anteriores: https://huggingface.co/collections/chaoliangUNSW/jev-style-earlier-releases-v1-v2-macjev-cascade-9b-6aeb8439efdc351f63cd0e03
- Web del proyecto: https://jevstyle.com/models/
- Guía de instalación y verificación local: https://jevstyle.com/guides/run-locally/
- Clasificación de texto en Python: https://jevstyle.com/guides/local-text-classification/
- Herramientas de enrutamiento local y Apple silicon: https://jevstyle.com/guides/local-decision-models/
- Decisiones sí/no con recibos o capturas: https://jevstyle.com/use-cases/local-vision-decisions/
- Comparación reproducible de enrutamiento: https://jevstyle.com/benchmarks/banking-routing/
- Estado del servicio alojado: https://jevstyle.com/api/#service-status
- Health check de la API: https://api.jevstyle.com/healthz
- Repositorio del paquete `jev-style`: https://github.com/lawrence3699/jev-style
- Runtime de JevK5: https://github.com/allebee/jevk5
- Harness de evaluación JevBench: https://github.com/fstandhartinger/jevbench
