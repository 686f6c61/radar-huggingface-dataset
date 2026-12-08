# MediaAtlas/sraka-27b-v3-javna-narocila-lora

## Resumen

Sraka 27B v3 · javna naročila (LoRA) es un adaptador LoRA publicado por MediaAtlas sobre el modelo base MediaAtlas/sraka-27b-v3, que a su vez deriva de Qwen3.8-27B. Está especializado en tareas de extracción de información y clasificación de texto sobre contratación pública eslovena (javna naročila): lectura de pliegos de licitación, lectura de documentación de adjudicaciones, clasificación de lo que compra un órgano de contratación, clasificación de lo que vende un proveedor, desambiguación del rol de una palabra en descripciones de compra y detección de necesidades en licitaciones menores de obra.

El adaptador no es un modelo generalista: es un ajuste fino supervisado sobre 5.543 ejemplos construidos a partir de documentación pública del portal de contratación pública de Eslovenia y de listados anuales de contratos. Las etiquetas y lecturas de referencia provienen en gran parte de Claude (Anthropic), por lo que el adaptador actúa como destilación de esas respuestas en tareas acotadas. El modelo base es multimodal (se carga como modelo de texto e imagen) y el adaptador se ancla bajo la clave `language_model`.

Es relevante para equipos que construyan productos verticales de contratación pública en esloveno: frente al modelo base sin adaptador, mejora la clasificación de categorías de compra (91,2 % frente a 70,6 %), la clasificación de lo que vende el proveedor (78,7 % frente a 67,0 %) y la detección de necesidades en obra menor (87,6 % de recuperación frente a 71,7 %). El repo ocupa 1,9 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso multimodal; modelo base MediaAtlas/sraka-27b-v3 (derivado de Qwen3.8-27B) |
| Parametros totales | no disponible para el adaptador; el modelo base se denomina 27B (cifra exacta no confirmada en la información) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el adaptador; el base puede cuantizarse por los medios habituales del ecosistema, sin datos publicados |
| Idiomas soportados | esloveno (sl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base no se distribuye en este repo |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar cargado con PEFT sobre el modelo base MediaAtlas/sraka-27b-v3. El modelo base se describe como multimodal (se carga con `AutoModelForImageTextToText`), y el adaptador espera que la torre de lenguaje quede expuesta bajo `language_model`; si una versión reciente de `transformers` carga el base como `AutoModelForCausalLM`, los pesos del adaptador no se enganchan y el modelo responde sin ajuste. La inferencia se hace sin modo de razonamiento (`enable_thinking=False`): la entrada es una instrucción de tarea con opciones más el texto, y la salida es directamente un JSON o una etiqueta.

El entrenamiento usa 5.543 ejemplos mezclados por tarea (estado 2026-11-21): 1.248 de decisión de tipo, 252 de marcado de tipo, 351 de lectura de pliego, 166 de lectura de adjudicación, 3 de lectura de adjudicación demasiado larga, 777 de decisión de venta, 723 de marcado de venta, 53 de decisión de término, 1.234 de marcado de término y 739 de obra. Los textos son públicos (documentación de licitación y anuncios del portal esloveno de contratación pública, más listados anuales), con correos, teléfonos y líneas de contacto recortados. Las lecturas de referencia provienen de Claude y solo se conservan las que tienen citas literales presentes en el texto; las etiquetas `mark` las asignó Claude a ciegas y las etiquetas `decision` son respuestas del propio modelo de decisión de MediaAtlas, solo donde este mostraba confianza. No se mencionan RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Extracción de requisitos de pliegos de licitación en JSON con citas textuales verificables.
- Extracción de requisitos de documentación de adjudicaciones en JSON con citas.
- Clasificación de lo que compra un órgano de contratación en una de 39 categorías.
- Clasificación de lo que un proveedor vende principalmente al sector público.
- Desambiguación del rol de una palabra dentro de descripciones de compras.
- Detección de necesidades en licitaciones menores de obra.
- Salida estructurada directa (JSON o etiqueta única) sin texto conversacional adicional.
- Funcionamiento en modo no-thinking, adecuado para pipelines deterministas.
- Capacidad multimodal heredada del modelo base (carga como modelo de texto e imagen), aunque el adaptador se ha entrenado para tareas textuales de contratación.
- No se documenta soporte de tool calling, uso agéntico ni capacidades multilingües más allá del esloveno.

## Casos de uso

- Extracción de requisitos de pliegos: dado el texto de un pliego, el adaptador devuelve un JSON con los requisitos y las citas literales que los respaldan, lo que permite revisión humana dirigida sobre los pasajes citados en lugar de releer el documento completo.
- Clasificación automática de compras públicas: cada anuncio se etiqueta en una de las 39 categorías con un 91,2 % de acierto en el conjunto de retención, útil para construir catálogos y paneles de gasto por categoría.
- Perfilado de proveedores: a partir de sus contratos históricos, el modelo estima qué vende principalmente un proveedor al sector público (78,7 % de acierto), lo que alimenta motores de recomendación de licitaciones y análisis de mercado.
- Detección de necesidades en obra menor: el modelo localiza las necesidades marcadas en licitaciones pequeñas de construcción con un 87,6 % de recuperación y un 93,3 % de precisión entre las listadas, adecuado para triaje previo a la redacción de ofertas.
- Enriquecimiento de descripciones de compra: la desambiguación del rol de una palabra (86,0 % de acierto) sirve para normalizar descripciones heterogéneas antes de indexarlas en un buscador semántico o en un sistema de analítica.
- Lectura asistida de adjudicaciones: el adaptador extrae lo que necesitará el adjudicatario con citas verificables, lo que permite generar listas de comprobación para la ejecución del contrato con revisión humana sobre las citas.
- Automatización de bandejas de revisión: combinado con el modelo base, puede preetiquetar grandes volúmenes de anuncios y reservar el esfuerzo humano para los casos de baja confianza o sin JSON válido.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de retención (una quinta parte de cada tarea, nunca usada en entrenamiento). La comparación es entre el adaptador actual (2026-11-22), la versión anterior (2026-11-12) y el modelo base sin adaptador.

| Tarea | Con adaptador | Versión anterior | Base sin adaptador |
|---|---|---|---|
| Lectura de pliego: citas confirmadas por el profesor | 77,2 % (406/526); sin JSON 19/91 | 81,0 % (426/526); sin JSON 16/91 | 66,7 % (351/526); sin JSON 6/91 |
| Lectura de adjudicación: citas confirmadas | 108,9 % (317/291); sin JSON 1/51 | 103,2 % (226/219); sin JSON 1/40 | 113,1 % (329/291); sin JSON 0/51 |
| Qué compra el órgano de contratación (39 clases) | 91,2 % de 68 (modelo decision: 61,8 %) | 86,8 % de 68 | 70,6 % de 68 |
| Qué vende el proveedor al sector público | 78,7 % de 197 (modelo decision: 62,4 %) | 78,2 % de 197 | 67,0 % de 197 |
| Rol de la palabra en descripciones de compra | 86,0 % de 286 (modelo decision: 59,8 %) | 87,4 % de 286 | 77,3 % de 286 |
| Necesidades en obra menor | recuperación 87,6 %; precisión 93,3 % (161) | recuperación 90,9 %; precisión 95,0 % (161) | recuperación 71,7 %; precisión 46,9 % (161) |

El propio autor advierte que, en las tareas de lectura, una cita presente en el texto demuestra que el fragmento no es inventado, pero no que el valor leído sea correcto; en las tareas cortas, la referencia es la etiqueta del anotador. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador pesa 1,9 GB, pero requiere cargar el modelo base completo (denominado 27B) para funcionar; el adaptador por sí solo no infiere.
- VRAM estimada: no disponible en la información. Como referencia orientativa, un transformer denso de ~27B en bf16 requiere del orden de 54 GB solo para pesos, antes de caché KV y activaciones; en cuantización de 8 bits bajaría a ~27 GB y en 4 bits a ~14 GB, aunque estas cifras no están confirmadas para este modelo concreto.
- GPU recomendadas: no disponibles en la información. Por tamaño, el base en bf16 encaja en A100 80 GB o H100 80 GB; en cuantización de 4 bits podría caber en una RTX 4090 de 24 GB, sin datos publicados que lo confirmen.
- Despliegue: PEFT sobre `transformers` con `AutoModelForImageTextToText` y `PeftModel.from_pretrained`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sraka 27B v3 · javna naročila (LoRA) | base ~27B + adaptador | no disponible | 91,2 % en clasificación de compra; 78,7 % en perfil de proveedor | Apache-2.0 | Hugging Face (adaptador) |
| MediaAtlas/sraka-27b-v3 (base sin adaptador) | ~27B | no disponible | 70,6 % en clasificación de compra; 67,0 % en perfil de proveedor | Apache-2.0 | Hugging Face |
| Qwen3.8-27B (ancestro del base) | ~27B | no disponible | no evaluado en estas tareas | Apache-2.0 (según el autor) | Hugging Face |
| Claude (Anthropic) como profesor | no disponible | no disponible | referencia de etiquetado, no comparable directamente | propietaria | API |

No se dispone de comparaciones con otros adaptadores de contratación pública en esloveno en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con datos de unas pocas semanas de licitaciones y con listados hasta 2025; lee peor otros tipos de texto no vistos.
- No es asesoramiento jurídico: el texto oficial es siempre la publicación original y las respuestas de lectura deben verificarse contra las citas.
- En las tareas de lectura, una cita válida no garantiza que el valor extraído sea correcto; el autor lo señala explícitamente.
- El adaptador solo funciona con el modelo base MediaAtlas/sraka-27b-v3; con otras bases o con una carga incorrecta (por ejemplo, `AutoModelForCausalLM` en lugar de `AutoModelForImageTextToText`) los pesos no se enganchan y responde el base sin ajuste.
- El adaptador está entrenado a partir de salidas de Claude y del modelo de decisión propio, por lo que hereda sus sesgos y errores de anotación.
- Los ejemplos de entrenamiento no son públicos, lo que limita la reproducibilidad externa.
- Idioma limitado al esloveno; no se documenta comportamiento en castellano ni en otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base, que deben verificarse por separado.
- No se documentan tool calling, modo agéntico ni modo thinking; el autor indica usarlo con `enable_thinking=False`.

## Enlaces

- Hugging Face: https://huggingface.co/MediaAtlas/sraka-27b-v3-javna-narocila-lora
- Modelo base: https://huggingface.co/MediaAtlas/sraka-27b-v3
- Portal esloveno de contratación pública (fuente de datos): https://www.gov.si/teme/javna-narocila/ (referencia genérica; el autor cita «Javne informacije Slovenije – portal javnih naročil»)
- Modelo de decisión de MediaAtlas: https://decision.mediaatlas.si
- No se han encontrado en la información disponible papers, blogs, repositorios ni demos adicionales.
