# abdfaith84/Mimar-Qwen3.5-2B-GGUF

## Resumen

Mimar-Qwen3.5-2B-GGUF (v3.1) es un modelo derivado del base Qwen/Qwen3.5-2B, publicado por el usuario abdfaith84, especializado en una única tarea: convertir una descripción libre en árabe (cocinas, habitaciones, talleres de herrería, puertas y pérgolas) en un plan de escena en formato JSON estructurado para la aplicación Mimar, que después dibuja la escena mediante un analizador de posiciones sin solapamientos. El modelo produce únicamente el plan semántico; el cálculo de posiciones y el renderizado recaen en la aplicación.

Se trata de un ajuste fino mediante LoRA (r=32) sobre el modelo base de 2B de parámetros, distribuido en formato GGUF con cuantización Q4_K_M y con la pieza LoRA separada también en GGUF. La versión 3.1 añade 4.000 ejemplos adicionales a los 10.600 de la v3, con un epoch complementario, y mejora las métricas de evaluación respecto a la v2 (F1 de elementos de 0,800 a 0,870; relaciones de 0,687 a 0,792; materiales de 0,714 a 0,902).

Es relevante ahora por su enfoque de despliegue en dispositivo: el modelo está pensado para ejecutarse en teléfonos con 6 GB de RAM o más, con latencias de generación de uno a dos minutos en un dispositivo de gama media, y con el plan JSON garantizado válido en el 100 % de las pruebas del autor. Su alcance es acotado y no sustituye a un asistente conversacional general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-2B) con adaptador LoRA r=32 |
| Parametros totales | Modelo base de 2B (nombre Qwen3.5-2B); número exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (archivo principal); adaptador LoRA en GGUF |
| Idiomas soportados | Árabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (licencia Apache-2.0) y se ajusta mediante LoRA de rango 32. La versión v3 se entrenó durante dos epochs sobre 10.600 ejemplos procedentes de un generador programático, con el formato exacto del prompt corto de la aplicación y centrados en relaciones entre elementos, herrería y materiales; no se empleó destilación desde ningún otro modelo. La v3.1 incorpora 4.000 ejemplos adicionales (correcciones que preservan los elementos no modificados y descripciones cortas con múltiples elementos) y un epoch complementario de ajuste.

No se han publicado los datos de entrenamiento ni las descripciones de usuario utilizadas; el repositorio solo contiene el archivo del modelo, el adaptador LoRA y la model card. No se indica en la información disponible si hubo RLHF o DPO.

## Capacidades

- Conversión de descripciones libres en árabe a planes de escena JSON estructurados para la aplicación Mimar.
- Modelado de relaciones espaciales entre elementos (por ejemplo, pérgola sobre la base de la puerta) y conteo de elementos.
- Identificación de materiales y reconocimiento de dominio específico de herrería.
- Generación de JSON válido en el 100 % de las pruebas evaluadas por el autor.
- Soporte multilingüe limitado al árabe.
- No es un modelo de chat general ni incorpora tool calling, visión ni audio según la información disponible.

## Casos de uso

- Planificación de escenas para la aplicación Mimar: el modelo recibe la descripción en árabe del usuario y devuelve el JSON semántico que el analizador de posiciones de la aplicación utilizará para dibujar la escena sin solapamientos.
- Generación de planes para talleres de herrería: la versión 3.1 obtiene un F1 de 0,844 en dominio de herrería, lo que la hace adecuada para descripciones de puertas, barandillas o pérgolas en ese contexto.
- Procesamiento en dispositivo móvil: con la cuantización Q4_K_M y un requisito de 6 GB de RAM, puede ejecutarse en teléfonos de gama media del propio usuario, sin conexión a servicios en la nube.
- Aplicaciones de diseño de interiores simplificado: para descripciones de cocinas o habitaciones, el modelo extrae elementos, relaciones y materiales en JSON listo para consumo por un motor de renderizado estilizado.
- Validación de correcciones incrementales: los ejemplos de la v3.1 con preservación de elementos no modificados permiten usarlo en flujos donde el usuario ajusta una descripción previa y solo cambia parte de la escena.
- Prototipado de pipelines de extracción estructurada en árabe: por su tamaño pequeño y la salida JSON validada, sirve como componente de extracción en flujos donde el resto del procesamiento se hace en la aplicación cliente.

## Benchmarks y rendimiento

Evaluación del autor sobre 121 descripciones árabes escritas a mano que no entraron en el entrenamiento, con el prompt corto real de la aplicación, gramática y cuantización Q4, bajo el mismo protocolo para ambas versiones:

| Metrica | v2 | v3.1 |
|---|---|---|
| F1 elementos | 0,800 | 0,870 |
| F1 relaciones | 0,687 | 0,792 |
| F1 materiales | 0,714 | 0,902 |
| F1 herrería (dominio) | 0,708 | 0,844 |
| F1 conteo | 0,670 | 0,872 |
| JSON válido | 100 % | 100 % |

Caso real citado en la model card ("puerta de hierro negro de 3 metros de ancho con barandilla y pérgola sobre la base, estilo cinematográfico"): la v2 omitió la barandilla y colocó la pérgola sobre la puerta (F1 0,571); la v3.1 produjo los cuatro elementos y la pérgola sobre la base (F1 0,750). En correcciones, la v3.1 obtiene 0,833 frente a 0,907 de la v2 sobre una muestra pequeña (n=6). La categoría de descripción ambigua es la más débil (0,327).

## Requisitos de hardware

- Requisito declarado por el autor: teléfono con 6 GB de RAM o más.
- VRAM estimada: no disponible en la información proporcionada; el archivo GGUF principal ocupa 1.322.981.536 bytes y el repositorio completo 4,2 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: GGUF, compatible con runtimes de inferencia GGUF (llama.cpp, Ollama y similares); el adaptador LoRA se distribuye como archivo GGUF separado (87.307.264 bytes).
- Latencia: de uno a dos minutos por generación en un teléfono de gama media, según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimar-Qwen3.5-2B-GGUF v3.1 | Base de 2B con LoRA r=32 | No disponible | F1 elementos 0,870; JSON válido 100 % en 121 pruebas propias | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | No disponible en la información | Apache-2.0 | Hugging Face |
| Mimar-Qwen3.5-2B v2 | Base de 2B con LoRA | No disponible | F1 elementos 0,800; JSON válido 100 % en el mismo protocolo | Apache-2.0 | GGUF en el mismo repositorio |

No se han identificado en la información disponible otros modelos comparables especializados en planificación de escenas en árabe.

## Limitaciones y advertencias

- Las correcciones son más débiles que en la v2 sobre la muestra evaluada (0,833 frente a 0,907, n=6).
- La descripción ambigua es la categoría con peor rendimiento (0,327).
- Evaluación basada en solo 121 casos manuales y datos de entrenamiento programáticos, no humanos.
- El modelo mejora la interpretación de la descripción y el plan, no el realismo del dibujo; la aplicación usa un renderizado estilizado y simplificado.
- No está pensado como asistente conversacional general: su uso se restringe a la generación del plan de escena de Mimar.
- Soporte únicamente en árabe; cualquier caso en otro idioma carece de garantías.
- Riesgo de alucinación de elementos o relaciones en descripciones ambiguas, coherente con la puntuación más baja en esa categoría.
- Licencia Apache-2.0, igual que el modelo base; no se registran restricciones adicionales de uso comercial en la información disponible.
- Los datos de entrenamiento y las descripciones de usuario no están publicados, lo que impide auditar la composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdfaith84/Mimar-Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
