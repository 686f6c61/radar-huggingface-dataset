# AmrHatem22/arabic-news-extract-translate-lora

## Resumen

`arabic-news-extract-translate-lora` es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por el usuario AmrHatem22. Su propósito es realizar extracción estructurada de información a partir de artículos de noticias en árabe, devolviendo un objeto JSON con título, palabras clave, resumen en viñetas, categoría temática y entidades nombradas con sus tipos (organización, persona, localidad). Adicionalmente, el adaptador incorpora capacidad de traducción entre árabe e inglés tanto del contenido extraído como del artículo original.

El modelo resuelve un problema concreto de procesamiento de noticias en árabe: convertir texto no estructurado en datos estructurados listos para ingesta en bases de datos o pipelines analíticos, sin necesidad de un modelo de gran tamaño. Al apoyarse en Qwen2.5-1.5B-Instruct, hereda una ventana de contexto amplia y capacidades multilingües del modelo base, aunque el ajuste se centra en árabe como idioma principal y en inglés para la traducción.

Es relevante por su enfoque práctico y ligero: un adaptador de bajo rango que se puede cargar sobre un modelo de 1.500 millones de parámetros y desplegar en hardware modesto. La licencia Apache 2.0 facilita su uso comercial. El repositorio ocupa 2,7 GB, coherente con el adaptador más los artefactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (modelo base: 1.500 millones; el adaptador LoRA añade un subconjunto no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Arabe (principal), ingles (traduccion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El ajuste se realizó mediante LoRA con la librería PEFT 0.18.1, sobre el dataset `news_finetune_train`. El entrenamiento abarcó 1.014 pasos (3 épocas) con un batch total de 8 (batch de 1 por dispositivo, 2 dispositivos, acumulación de gradiente de 4), learning rate de 1e-4, optimizador AdamW fused, scheduler coseno con warmup del 10 % y semilla 42.

La pérdida de validación descendió desde 0,3996 en el paso 100 hasta 0,3579 al final del entrenamiento, con un mínimo intermedio de 0,3432 en el paso 600. No se documentan detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación principal es la especialización en una tarea de extracción estructurada con salida JSON y traducción integrada, sobre un modelo base pequeño y eficiente.

## Capacidades

- Extracción estructurada de información de artículos de noticias en árabe, con salida en JSON: título, palabras clave, resumen en viñetas, categoría y entidades nombradas con tipos.
- Reconocimiento de entidades nombradas (organización, persona, localidad) dentro del texto.
- Traducción entre árabe e inglés, tanto del contenido extraído como del artículo completo.
- Generación de texto conversacional (heredada del modelo base Instruct).
- Soporte de decodificación restringida para garantizar JSON válido (por ejemplo, JSON schema en vLLM).
- Capacidades multilingües limitadas a árabe e inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Ingesta automatizada de noticias en árabe: el modelo convierte artículos en bruto en registros JSON estructurados (título, categoría, entidades) listos para insertar en una base de datos o un motor de búsqueda, gracias a su salida JSON con decodificación restringida.
- Monitorización de medios y análisis de tendencias: al extraer categorías y entidades de forma consistente con temperatura 0, se pueden agregar métricas sobre qué organizaciones o personas aparecen en las noticias a lo largo del tiempo.
- Traducción de resúmenes de prensa árabe a inglés: el adaptador traduce tanto el artículo como el resumen extraído, lo que permite a redacciones angloparlantes consumir prensa árabe sin un traductor separado.
- Construcción de resúmenes en viñetas para boletines: el modelo genera un resumen estructurado por puntos que se puede enviar directamente a un sistema de newsletter o a un panel de control.
- Enriquecimiento de datasets para investigación: investigadores que necesiten corpus de noticias árabes anotados con entidades y categorías pueden usar el adaptador para preanotar y revisar después manualmente.
- Clasificación temática de artículos: la categoría devuelta en el JSON permite enrutar noticias a secciones o flujos de trabajo específicos en un CMS o agregador.
- Prototipado rápido en hardware modesto: al ser un adaptador sobre un modelo de 1.500 millones de parámetros, se puede desplegar en una GPU de consumo para validar pipelines de extracción antes de escalar.

## Benchmarks y rendimiento

La model card declara un `model-index` con el nombre `news-finetune-Amrr` pero sin resultados de benchmarks. El único dato de evaluación disponible es la pérdida de validación final de 0,3579.

| Metrica | Valor |
|---|---|
| Validation loss (final) | 0,3579 |
| Validation loss (minima observada) | 0,3432 (paso 600) |
| Training loss (final) | 0,1872 (paso 1014) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.500 millones de parámetros en FP16 requiere aproximadamente 3 GB de VRAM; en cuantización de 4 bits, alrededor de 1-1,5 GB. El adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. Para cuantización 4 bits, basta con GPUs de gama media.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más en FP16, y en tarjetas con 4 GB en cuantización.
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de JSON schema para salida restringida), llama.cpp/Ollama si se convierte el modelo fusionado a GGUF, y TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo de 1.500 millones de parámetros, se espera una latencia baja en GPU modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arabic-news-extract-translate-lora | 1.500 M (base) + LoRA | No disponible | Extraccion JSON + traduccion arabe/ingles | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M | No disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.000 M | No disponible en la informacion | Generacion de texto general | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card indica que el modelo puede incluir títulos como "Dr." dentro de los nombres de personas, lo que puede degradar la calidad de las entidades extraídas.
- Puede inferir entidades que no están explícitamente mencionadas en el texto, lo que introduce riesgo de alucinación en la extracción.
- El rendimiento está optimizado para árabe e inglés; otros idiomas no están soportados según la documentación.
- Se recomienda temperatura 0 para salidas repetibles; valores superiores pueden producir JSON inconsistente.
- Para garantizar JSON válido conviene usar decodificación restringida (por ejemplo, JSON schema en vLLM); sin ella, la salida puede no ser parseable.
- La sección de usos previstos y limitaciones de la model card está marcada como "More information needed", por lo que faltan advertencias formales del autor.
- No se documentan sesgos conocidos ni evaluación de sesgos; al entrenarse sobre noticias, puede heredar sesgos editoriales del corpus.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-1.5B-Instruct, cuya licencia también debe respetarse.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AmrHatem22/arabic-news-extract-translate-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Librería PEFT: https://github.com/huggingface/peft
- LLaMA-Factory: https://github.com/hiyouga/LLaMA-Factory
