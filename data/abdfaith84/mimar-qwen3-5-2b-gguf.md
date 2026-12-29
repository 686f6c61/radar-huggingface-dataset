# abdfaith84/Mimar-Qwen3.5-2B-GGUF

## Resumen

Mimar-Qwen3.5-2B-GGUF es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-2B, publicado por el usuario abdfaith84 en formato GGUF. El modelo esta especializado en una unica tarea: convertir una descripcion libre en arabe (cocinas, habitaciones, talleres de herreria, puertas y pergolas) en un plan de escena JSON estructurado para la aplicacion Mimar, que despues distribuye los elementos mediante un analizador de posiciones sin solapamientos. El propio autor subraya que el modelo genera unicamente el plan semantico; el calculo de posiciones y el dibujo corresponden a la aplicacion.

Se trata de un modelo pequeno (variante de 2B parametros del Qwen3.5) con adaptador LoRA de rango 32, cuantizado en Q4_K_M, con un peso principal de aproximadamente 1,32 GB y un repositorio de 5,6 GB que incluye varias versiones historicas (v2, v3.1, v4 y la version piloto). Su relevancia radica en el uso de un ajuste muy focalizado sobre un modelo pequeno para ejecucion local en movil: el autor indica que requiere un telefono con 6 GB de RAM o mas y que el tiempo de generacion tipico es de uno a dos minutos en un dispositivo de gama media. La version v4, publicada el 23 de diciembre de 2026, mejora notablemente las categorias de color, dimensiones explicitas y correcciones respecto a la v3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-2B con adaptador LoRA r=32) |
| Parametros totales | No disponible (el autor indica que el recuento de parametros del repo no esta verificado; el modelo base es de la familia de 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version incluida en el repo) |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo completo y adaptador LoRA en GGUF por separado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (licencia Apache-2.0) y aplica un adaptador LoRA de rango 32. El entrenamiento se realizo en tres iteraciones de datos procedimentales en arabe, con el formato exacto del prompt corto de la aplicacion Mimar. La version v3 se entreno durante dos epocas sobre 10.600 ejemplos procedimentales centrados en relaciones espaciales, herreria y materiales, sin destilacion de otros modelos. La v3.1 anadio 4.000 ejemplos extra con una epoca adicional de ajuste complementario. La v4, la mas reciente, anade 6.000 ejemplos procedimentales (correcciones del tipo "la misma cocina pero con...", descripciones ambiguas sin inventar datos, color y medida explicita combinados, herreria y relaciones, y replay) y se obtiene con una epoca de ajuste complementario sobre el adaptador v3.1.

El autor indica que los datos de entrenamiento y las descripciones de usuario no se han publicado: el repositorio contiene solo los pesos, el adaptador LoRA y la model card. La evaluacion se realizo con el prompt real de la aplicacion, gramatica restringida y cuantizacion Q4, sobre un conjunto de 181 descripciones arabes escritas a mano que no se usaron en el entrenamiento (incluyendo un caso real procedente del movil del usuario).

## Capacidades

- Generacion de planes de escena JSON estructurados a partir de descripciones libres en arabe.
- Extraccion de elementos, relaciones espaciales, materiales y dimensiones explicitas.
- Gestion de correcciones incrementales del tipo "el mismo espacio pero con..." (tasa F1 de 0.987 en la v4).
- Tratamiento basico de descripciones ambiguas sin inventar datos (F1 de 0.389 en la v4).
- Soporte de objetos propios de herreria: puertas, barandillas, pergolas, pozos, talleres.
- Generacion con salida JSON valida al 100 % en el protocolo evaluado (prompt corto de la aplicacion mas gramatica).
- Capacidad especifica para el dominio de la aplicacion Mimar; no es un asistente conversacional general.

## Casos de uso

- Planificacion de escenas de interiores en la aplicacion Mimar: el modelo convierte una descripcion en arabe ("cocina con isla y estanteria alta") en un plan JSON con elementos y relaciones que la aplicacion distribuye sin solapamientos; su tamano (2B en Q4, aproximadamente 1,32 GB) permite ejecutarlo en movil sin conexion.
- Generacion de planos para herreria: las descripciones de puertas, barandillas y pergolas se traducen a relaciones explicitas y materiales; la v4 alcanza un F1 de 0.971 en herreria externa y 1.000 en medidas explicitas, adecuado para configuradores de presupuesto en pequenos talleres.
- Correccion iterativa de disenos: la capacidad de procesar variaciones del tipo "el mismo espacio pero de color negro y 3 metros de ancho" (F1 de 0.987) permite iterar sobre una escena sin reiniciar el plan, lo que encaja en flujos de edicion movil.
- Generacion de planes para superficies comerciales o de restauracion: la extraccion de relaciones y materiales permite construir plantillas reutilizables en pantallas o en terminales de hosteleria con salida JSON para un renderizador posterior.
- Integracion en pipelines de diseño asistido: la salida JSON validada al 100 % en el protocolo evaluado permite pasar el plan directamente a un analizador de posiciones o a un motor de render estilizado sin postprocesado complejo.
- Evaluacion de herramientas de IA local en arabe: sirve como banco de pruebas para medir latencia y comportamiento de modelo pequeno en movil (un minuto a dos por generacion en telefono de gama media con 6 GB de RAM).

## Benchmarks y rendimiento

Evaluacion sobre 181 descripciones arabes fuera del entrenamiento, prompt corto de la aplicacion con gramatica, cuantizacion Q4.

| Metrica | v3.1 | v4 |
|---|---|---|
| F1 de elementos | 0.859 | 0.882 |
| Relaciones | 0.820 | 0.819 |
| Materiales | 0.920 | 0.920 |
| Color | 0.284 | 0.854 |
| Medida explicita | 0.864 | 1.000 |
| Correcciones (n=18) | 0.803 | 0.987 |
| Descripcion ambigua (n=16) | 0.248 | 0.389 |
| JSON valido | 100 % | 100 % |

Caso real citado por el autor («puerta de hierro negro de 3 metros con barandilla y pergola sobre el asiento, estilo cinematografico»): F1 de 0.750 en ambas versiones, aunque la v4 identifica correctamente el color negro, la medida de 3 metros, la barandilla junto a la puerta y la pergola sobre el asiento. No hay datos comparativos con otros modelos fuera del repo.

## Requisitos de hardware

- VRAM/RAM: el autor indica que se necesita un telefono con 6 GB de RAM o mas; el archivo Q4_K_M ocupa 1.322.981.536 bytes (aproximadamente 1,32 GB) y el adaptador LoRA, 87.307.264 bytes (aproximadamente 87 MB).
- GPU: no se especifican GPUs recomendadas en la informacion disponible; por tamano del peso Q4, cabria en GPUs de consumo modesto (por ejemplo, cualquier GPU con 4 GB o mas de VRAM) mediante llama.cpp, aunque no hay datos publicados al respecto.
- Despliegue: formato GGUF, compatible con llama.cpp y Ollama por su tipo de archivo; la aplicacion Mimar lo integra en movil.
- Latencia: entre uno y dos minutos por generacion en un telefono de gama media con 6 GB de RAM, segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimar-Qwen3.5-2B-GGUF (v4) | Familia de 2B (no especificado por el autor) | No disponible | Plan de escena JSON en arabe para Mimar | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Modelo generalista | Apache-2.0 | Disponible en Hugging Face |
| Alternativas especializadas en plan JSON en arabe para interiores | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable claro en la informacion proporcionada es el propio modelo base Qwen/Qwen3.5-2B, del que Mimar hereda arquitectura y licencia pero se diferencia por el ajuste LoRA de dominio y la salida JSON estructurada mediante gramatica.

## Limitaciones y advertencias

- No es un asistente conversacional general: el autor lo describe como un modelo especifico para el plan de escena Mimar.
- La categoria de descripcion ambigua sigue siendo debil (F1 de 0.389 en v4), y las relaciones espaciales se mantienen practicamente sin cambios respecto a la v3.1 (0.819).
- Ligero retroceso en herreria externa: de 1.000 en v3.1 a 0.971 en v4.
- Evaluacion basada en solo 181 casos escritos a mano, con datos de entrenamiento procedimentales y no procedentes de usuarios reales.
- La salida JSON valida al 100 % depende del uso de gramatica restringida en el protocolo evaluado; no esta garantizado sin ella.
- El modelo no mejora la realismo visual del dibujo: la aplicacion Mimar renderiza de forma estilizada y la capa de realismo (imagen) es un modulo separado sobre el plan.
- Requiere al menos 6 GB de RAM en movil y tiempos de generacion de uno a dos minutos en gama media.
- Las descripciones y datos de entrenamiento no son publicos, lo que dificulta la reproducibilidad.
- El modelo esta entrenado y evaluado solo en arabe; no hay datos para otros idiomas.
- El recuento de parametros del repositorio no viene verificado por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abdfaith84/Mimar-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Otros enlaces (paper, blog, demo, codigo de la aplicacion Mimar): no disponibles
