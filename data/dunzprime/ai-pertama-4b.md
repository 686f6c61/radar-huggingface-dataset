# DUNZPRIME/ai-pertama-4b

## Resumen

ai-pertama-4b es un ajuste fino (fine-tuning) de Qwen3-4B-Instruct-2507 publicado por el usuario DUNZPRIME en Hugging Face. El modelo parte de la variante cuantizada en 4 bits de Unsloth (`unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`) y se ha entrenado sobre dos datasets propios centrados en Flutter: `DUNZPRIME/ai-pertama-flutter-v2` y `DUNZPRIME/flutter-agent-20k`. El objetivo declarado es especializar un modelo de 4.000 millones de parametros en generacion de codigo y asistencia para el framework Flutter.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo comunitario con 0 descargas y 1 like en el momento de la consulta, creado el 27 de diciembre de 2026 y actualizado un dia despues. Su interes tecnico reside en mostrar el flujo habitual de especializacion con Unsloth + TRL sobre un modelo Qwen3 ya cuantizado, manteniendo la licencia Apache 2.0 del modelo base y un tamano de repositorio de solo 0,3 GB.

No se dispone de informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento ni resultados de evaluacion; los datos que siguen se limitan a lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Instruct-2507; detalles internos no disponibles) |
| Parametros totales | 4.000 millones (segun el nombre del modelo; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3-4B-Instruct-2507 suele soportar contextos largos, pero no se especifica aqui) |
| Tipos de cuantizacion | El modelo base de partida esta cuantizado en 4 bits (bnb-4bit); no se enumeran otros formatos en la model card |
| Idiomas soportados | Ingles (`en`) e indonesio (`id`) segun las etiquetas; el campo `language` de la model card solo declara `en` e `id` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (etiqueta `safetensors`), compatible con Transformers y text-generation-inference |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit`, que a su vez deriva de Qwen3-4B-Instruct-2507. La model card no describe la arquitectura interna (numero de capas, dimensiones, atencion, etc.) ni el esquema de entrenamiento; unicamente indica que se ha entrenado con Unsloth y TRL (etiquetas `unsloth` y `trl`), lo que habitualmente implica LoRA/QLoRA sobre pesos cuantizados en 4 bits.

Los datos de entrenamiento son dos datasets publicados por el mismo autor: `DUNZPRIME/flutter-agent-20k` (dataset inicial) y `DUNZPRIME/ai-pertama-flutter-v2` (version 2, descrita como "bersih + contoh guru Flutter", es decir, limpia y con ejemplos de "guru Flutter"). No se especifica el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La model card menciona que el entrenamiento fue "2x faster with Unsloth", pero no aporta cifras de duracion, GPU utilizadas ni hiperparametros.

## Capacidades

- Generacion de texto en ingles e indonesio, segun las etiquetas del repositorio.
- Asistencia en codigo Flutter, presumiblemente orientada a la generacion de widgets, gestion de estado y estructura de proyectos Flutter, dado el nombre de los datasets.
- Posible soporte de comportamiento tipo agente (el dataset se llama `flutter-agent-20k`), aunque la model card no documenta tool calling ni function calling de forma explicita.
- Capacidades de razonamiento y modo "thinking": no documentadas para este ajuste; el modelo base Qwen3-Instruct-2507 suele emplear etiquetas think, pero no hay confirmacion en la informacion disponible.
- Capacidades multilingues: limitadas a `en` e `id` segun las etiquetas; no se declara soporte para castellano ni otros idiomas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de widgets Flutter: el modelo puede completar o crear widgets a partir de una descripcion en lenguaje natural, aprovechando los ejemplos del dataset de entrenamiento centrado en Flutter.
- Asistencia en tareas de refactorizacion de codigo Dart/Flutter: el modelo puede proponer cambios estructurales en archivos de proyecto Flutter, aunque la ausencia de datos de evaluacion hace recomendable validar el resultado.
- Explicacion de errores comunes de Flutter: dado el dataset de "ejemplos de guru Flutter", podria usarse para responder dudas sobre errores de compilacion o de layout en ingles e indonesio.
- Integracion en pipelines de generacion de codigo: al estar disponible en formato safetensors y con etiqueta `text-generation-inference`, se puede servir detras de TGI o Transformers para autocompletado orientado a Flutter.
- Prototipado de agentes para tareas especificas de Flutter: el dataset `flutter-agent-20k` sugiere que el modelo se ha entrenado para seguir instrucciones encadenadas o multi-paso en el dominio Flutter, aunque no hay confirmacion de tool calling nativo.
- Generacion de documentacion y comentarios en proyectos Flutter: el modelo puede redactar descripciones de funciones y clases a partir del codigo fuente, en ingles o indonesio.
- Uso educativo en entornos de habla indonesia: el soporte declarado de `id` lo hace adecuado para explicar conceptos de Flutter a desarrolladores indonesios, siempre que se verifiquen las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3-4 GB en cuantizacion de 4 bits (el modelo base de partida es bnb-4bit), y aproximadamente 8-9 GB en precision 16 bits si se de-cuantiza.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 (para mayor margen y contextos largos), A10G, L4 o superiores en entornos de servidor.
- Compatibilidad con GPU de consumo: si, cabe en tarjetas consumer de 8 GB o mas con cuantizacion de 4 bits, siempre que el contexto no sea muy largo.
- Opciones de despliegue: Transformers, text-generation-inference (etiqueta `text-generation-inference` en el repo), y tecnicas tipo vLLM o llama.cpp si se convierte a GGUF, aunque este ultimo formato no se menciona en la model card.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DUNZPRIME/ai-pertama-4b | ~4B (no detallado) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 1 like) | Fine-tuning comunitario de Qwen3-4B para Flutter |
| Qwen3-4B-Instruct-2507 | 4B | No disponible en esta ficha | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base general, no especializado en Flutter |
| unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit | 4B (4-bit) | No disponible en esta ficha | Apache 2.0 | Hugging Face | Variante cuantizada que sirve de base a este ajuste |
| Modelos especializados en Flutter de otros autores | No disponible | No disponible | Variable | No disponibles en la informacion | No se han identificado alternativas comparables concretas |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de Qwen3-4B-Instruct-2507, hereda los sesgos del modelo base, que no se detallan en esta ficha.
- Riesgo de alucinacion: elevado en codigo generado, ya que no hay evaluacion publicada y el ajuste se ha hecho sobre datasets propios sin validacion externa conocida.
- Limitaciones de idioma: el campo `language` de la model card solo declara `en` e `id`; no hay soporte declarado para castellano.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva tras el ajuste; no se garantiza que coincida con la del modelo base.
- Restricciones de licencia: la licencia es Apache 2.0, por lo que se permite uso comercial con atribucion, pero conviene revisar tambien las condiciones del modelo base y del dataset.
- Caveats para produccion: el modelo tiene 0 descargas y no ha superado evaluaciones conocidas; no se recomienda su uso en produccion sin validacion propia. Ademas, el hecho de partir de una version cuantizada en 4 bits puede degradar la calidad respecto al modelo original en tareas fuera del dominio Flutter.
- No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste se hizo con LoRA; todo ello limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DUNZPRIME/ai-pertama-4b
- Dataset v2: https://huggingface.co/datasets/DUNZPRIME/ai-pertama-flutter-v2
- Dataset inicial: https://huggingface.co/datasets/DUNZPRIME/flutter-agent-20k
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
