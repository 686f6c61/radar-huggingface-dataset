# cbc-528a/vietextract-1.5b

## Resumen

ViExtract-EC 1.5B es un modelo de extracción de información en vietnamita desarrollado por el usuario cbc-528a. Se trata de un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, orientado a una tarea muy concreta: rellenar un marco JSON proporcionado por el llamador a partir de un registro de chat en bruto. El modelo no genera texto libre, sino que devuelve un JSON estructurado cuyas hojas son subcadenas literales del chat original, sin normalización ni coerción de tipos.

El modelo resuelve el problema de la extracción estructurada de pedidos y datos de cliente en conversaciones comerciales vietnamitas (venta, reparación, alquiler, reclutamiento, eventos, etc.). Su contrato es estricto: los valores ausentes se representan con `null` (o `[]` en arrays), los arrays preservan el orden del chat y, ante correcciones en la conversación, prevalece el último valor acordado. Esta rigurosidad lo hace adecuado para pipelines donde la salida debe ser parseable y fiel al texto fuente.

Con 1.543.714.304 parámetros y licencia Apache 2.0, llega como hermano mayor del modelo de 0.5B del mismo autor, con el que comparte prompt, contrato y conjunto de datos de entrenamiento. La ganancia de capacidad se concentra en los arrays (+0.035 de item F1 y +4,8 puntos de exactitud en el recuento de ítems), lo que lo posiciona como opción para marcos JSON con listas de elementos frente al 0.5B, más rápido y suficiente para marcos simples de alto volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA r=16 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado a ≤1536 tokens (p95 de 953 tokens) |
| Tipos de cuantizacion | no disponible (la model card solo menciona fp16 y fp32) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repositorio | 6,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only, y se ajusta mediante LoRA con rango 16 en precisión fp16, con una ventana de 1536 tokens durante el entrenamiento. Se realizó una única época sobre 10.841 muestras (1.356 pasos, 24,7 s por paso en una GTX 1070, 9 h 19 min en total), con un pico de 6,43 GiB de VRAM. La inferencia debe hacerse con decodificación greedy y sin plantilla de chat: el bloque de instrucciones literal forma parte del modelo.

Los datos de entrenamiento son 15.319 conversaciones sintéticas en vietnamita repartidas en nueve dominios transaccionales (restauración y reparto, belleza y spa, comercio electrónico, reparación del hogar, alquiler, reclutamiento a tiempo parcial, reparación de motos y vehículos eléctricos, limpieza y lavandería y mudanzas, y eventos). La generación sigue un enfoque «fact-sheet-first»: primero se planifican los hechos, después se escribe el chat para expresarlos y omitir el resto, se inyectan cuatro capas de ruido, se extraen las etiquetas del texto ruidoso y se reancla cada hoja a un fragmento literal. La mezcla de dificultad es 25/25/25/25 (D1–D4) y el 71% de las conversaciones son comprador↔vendedor, el 16% comprador↔comprador y el 13% chats de grupo con el agente dentro del grupo de compra. Se retrenó sobre el mismo conjunto que el modelo de 0.5B (incluidas las 1.921 conversaciones centradas en fenómenos) para que ambos sean directamente comparables.

## Capacidades

- Extracción de información guiada por esquema: rellena un marco JSON arbitrario con hojas escalares, objetos anidados y arrays de objetos.
- Salida JSON estructurada con validez del 99,8% y validez de forma del 99,5% en el conjunto de evaluación.
- Valores literales: las hojas son subcadenas textuales del chat, sin normalización de números, fechas ni moneda.
- Manejo de información ausente: `null` para escalares y `[]` para arrays, nunca cadenas vacías.
- Resolución de correcciones: ante un valor rectificado a mitad de conversación, prevalece el último valor acordado.
- Procesamiento de chats multiturno con un turno por línea y ruido conversacional inyectado.
- Cobertura de nueve dominios transaccionales en vietnamita.
- No soporta tool calling ni function calling; no es un modelo de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al vietnamita.

## Casos de uso

- Extracción de pedidos en comercio electrónico: el modelo rellena marcos con cliente, líneas de pedido (nombre, cantidad, precio) y notas a partir de chats de venta, manteniendo los valores literales para su trazabilidad en el sistema de gestión.
- Automatización de atención al cliente en restauración y reparto: a partir de la conversación de un pedido, extrae los ítems y cantidades acordados para generar la orden en el sistema de cocina, con resolución del último valor cuando el cliente cambia el pedido.
- Digitalización de reservas en belleza y spa: rellena un marco con nombre del cliente, servicio, fecha y notas a partir de conversaciones de mensajería, sin normalizar los formatos de fecha tal y como los escribió el cliente.
- Gestión de solicitudes de reparación del hogar: extrae el tipo de avería, la dirección y los datos de contacto desde chats multiturno con ruido, útil para clasificar y priorizar tickets en un CRM.
- Procesamiento de solicitudes de alquiler: rellena marcos con datos del inmueble, fechas y condiciones a partir de conversaciones entre arrendador e inquilino, con arrays para múltiples propiedades mencionadas.
- Filtrado de candidatos en reclutamiento a tiempo parcial: extrae nombre, puesto de interés, disponibilidad y experiencia desde chats de grupo, aprovechando la tolerancia al ruido y a los chats comprador↔comprador.
- Enriquecimiento de registros de eventos: convierte conversaciones de organización de eventos en marcos estructurados con asistentes, servicios y presupuesto para su volcado en hojas de cálculo o bases de datos.
- Preprocesado para pipelines de datos: al devolver JSON válido en el 99,8% de los casos, puede encadenarse antes de validadores de esquema sin necesidad de JSON guiado.

## Benchmarks y rendimiento

Evaluación sobre 1.054 conversaciones reservadas, decodificación greedy y sin JSON guiado, con registros idénticos a los del modelo de 0.5B para permitir comparación directa.

| Metrica | 0.5B | 1.5B |
|---|---|---|
| Validez JSON | 99,8% | 99,8% |
| Validez de forma | 99,5% | 99,5% |
| Leaf F1 estricto | 0,815 | 0,839 |
| Leaf F1 tolerante a límites | 0,880 | 0,897 |
| Precision / recall (tolerante) | 0,865 / 0,896 | 0,886 / 0,909 |
| Item F1 (arrays) | 0,828 | 0,863 |
| Exactitud del recuento de ítems | 69,9% | 74,7% |
| Fabricación (valor ausente en el chat) | 0,4% | 0,6% |
| Latencia (GTX 1070, fp32) | 2,05 s | 3,77 s |

Por dificultad (leaf F1 tolerante a límites):

| | D1 fácil | D2 anidado | D3 arrays | D4 adversario |
|---|---|---|---|---|
| 0.5B | 0,933 | 0,829 | 0,890 | 0,931 |
| 1.5B | 0,946 | 0,844 | 0,912 | 0,939 |

Por dominio (leaf F1 estricto): comercio electrónico 0,875; restauración 0,859; reparación 0,858; belleza 0,849; eventos 0,837; alquiler 0,835; limpieza 0,819; motos 0,819; reclutamiento 0,788.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,1 GiB en fp16 y 6,2 GiB en fp32, según la model card.
- GPU recomendadas: Turing, Ampere o Hopper (RTX 20/30/40, A100, H100) en fp16, que es más rápido y reduce a la mitad la memoria.
- En GPUs Pascal (GTX 10-series) fp16 se ejecuta a 1/64 de velocidad, por lo que fp32 resulta unas 3 veces más rápido que fp16 para este modelo.
- Cabe en GPUs de consumo: una GTX 1070 ejecuta el modelo en fp32 con 6,2 GiB; cualquier GPU con 4 GiB o más en fp16 es suficiente.
- Opciones de despliegue: transformers con `attn_implementation="sdpa"` y `device_map`; el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`, por lo que es compatible con TGI y endpoints de Hugging Face. No se documentan opciones en llama.cpp, Ollama ni vLLM.
- Latencia: 3,77 s por extracción en una GTX 1070 con fp32 (frente a 2,05 s del modelo de 0.5B en el mismo hardware). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Leaf F1 (tolerante) | Item F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViExtract-EC 1.5B | 1,54 B | ≤1536 tokens (entrenamiento) | 0,897 | 0,863 | Apache 2.0 | Hugging Face |
| ViExtract-EC 0.5B (hermano) | no disponible | ≤1536 tokens (entrenamiento) | 0,880 | 0,828 | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,54 B | no disponible en la información proporcionada | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otras alternativas de extracción estructurada en vietnamita en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento sintético y en dominio: no hay garantía para dominios médico, legal, financiero ni fuera de dominio; la evaluación en el mundo real está planificada pero no publicada.
- Los arrays son la forma más débil: la exactitud del recuento de ítems es del 74,7% global y del 85% en pedidos multiítem; uno de cada cuatro pedidos sigue teniendo un número incorrecto de líneas. Cuatro experimentos, incluidos datos dirigidos, no movieron esta cifra, que el autor atribuye a un límite de definición de etiquetado, no de capacidad.
- Los campos de hora y notas concentran la mayoría de los errores de span restantes.
- Contexto limitado: entrenado a ≤1536 tokens (p95 de 953); para hilos más largos hay que trocear en límites de turno y unir para arrays o tomar la última mención para campos mutables.
- Sin normalización por diseño: números, fechas y moneda se devuelven tal y como se escribieron, lo que exige normalización posterior en el consumidor.
- Tasa de fabricación del 0,6%: en un volumen alto, algunos valores pueden no aparecer en el chat original, por lo que conviene validar la pertenencia de cada hoja al texto fuente.
- Debe usarse decodificación greedy y el bloque de instrucciones literal; no debe aplicarse plantilla de chat.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribución y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbc-528a/vietextract-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/cbc-528a
