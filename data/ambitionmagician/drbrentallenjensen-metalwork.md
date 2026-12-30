# ambitionmagician/drbrentallenjensen-metalwork

## Resumen

drbrentallenjensen-metalwork es un modelo de lenguaje especializado en herrería y metalistería histórica, publicado por ambitionmagician (Dr. Brent Allen Jensen, Radical Blueprinting Research) como parte de la línea "Deep Archives / Forgotten Crafts". Se trata de un fine-tune LoRA del modelo base Qwen2.5-1.5B-Instruct, distribuido en formato GGUF y entrenado sobre seis libros de dominio público verificados de herrería, con un corpus total de 283.344 palabras de literatura de forja.

El modelo responde preguntas sobre la tradición histórica del oficio: soldadura de forja, temple y revenido, aceros para herramientas, toberas y hogares, herrado de caballos y práctica de taller, empleando la terminología de la época. Su relevancia actual radica en su orientación vertical: frente al modelo base, las respuestas son notablemente más concisas (de unos 510 caracteres a unos 135 en el conjunto de examen) y mejora la precisión en preguntas técnicas del dominio.

El entrenamiento se realizó en diciembre de 2026 con 185 actualizaciones sobre el corpus citado, y el modelo se publica bajo licencia Apache-2.0 con acceso libre a través de Hugging Face y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2.5-1.5B-Instruct (fine-tune LoRA, q/v, r8, alpha 16) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no detalladas en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 1,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,54B parametros, sobre el que se aplica un fine-tune LoRA con adaptadores en las proyecciones q/v, rango 8 y alpha 16. El proceso de entrenamiento consistio en 185 actualizaciones sobre 283.344 palabras extraidas de seis libros de herrería de dominio público verificados. No se menciona en la informacion disponible ningun uso de RLHF, DPO ni tecnicas de alineacion adicionales durante el ajuste.

La evaluacion se realizo sobre un examen sellado de 50 preguntas retenidas: se reservó el ultimo 15% de cada libro fuente antes de iniciar el entrenamiento, de modo que ninguna respuesta del examen estuviera presente en los datos de entrenamiento. No se describe en la informacion disponible ninguna innovacion tecnica adicional a la cuantizacion GGUF y al ajuste LoRA.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a preguntas y respuestas sobre herreria y metalisteria historica.
- Conocimiento especializado en soldadura de forja, temple y revenido, aceros para herramientas, toberas y hogares, herrado de caballos y practica de taller.
- Uso de terminologia historica del oficio (nombres de epoca para procesos y materiales).
- Respuestas concisas: en el examen sellado, la longitud media de respuesta cae de unos 510 caracteres (modelo base) a unos 135.
- Soporte de conversation multi-turno heredado del modelo base Qwen2.5-1.5B-Instruct.
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Tool calling, function calling, modo thinking, vision y audio: no se mencionan en la informacion disponible.

## Casos de uso

- Consulta tecnica de taller para aficionados a la forja: el modelo responde dudas sobre procesos historicos (temple, revenido, soldadura de forja) con respuestas directas y breves, adecuadas para consulta rapida durante el trabajo.
- Documentacion y divulgacion historica: redaccion de fichas, glosarios y articulos sobre tecnicas de herreria empleando la terminologia de epoca que el modelo ha aprendido del corpus.
- Reconstruccion de practicas de oficio en contextos de recreacion historica: el modelo puede explicar como se realizaban procesos con materiales y nombres antiguos, util para grupos de recreacion y museos.
- Asistente de estudio para investigadores de historia de las tecnicas: respuestas concisas sobre procesos y herramientas, utiles como primera aproximacion antes de consultar las fuentes primarias.
- Generacion de material didactico para cursos introductorios de forja historica: el modelo puede producir descripciones de procesos y glosarios en ingles con el vocabulario de los libros fuente.
- Chatbot tematico ligero para comunidades de herreros: con 1,54B parametros y formato GGUF, puede desplegarse en hardware modesto para responder preguntas frecuentes sobre el oficio historico.
- Exploracion de la linea Deep Archives: el modelo sirve como ejemplo de especializacion vertical de un modelo pequeno mediante LoRA sobre corpus de dominio publico restringido.

## Benchmarks y rendimiento

La model card reporta resultados de un examen sellado de 50 preguntas retenidas (15% final de cada libro fuente reservado antes del entrenamiento):

| Metrica | Modelo base (Qwen2.5-1.5B-Instruct) | Fine-tune (drbrentallenjensen-metalwork) |
|---|---|---|
| Precision en examen sellado (50 preguntas) | 0,137 | 0,264 |
| Victoria en comparacion directa | — | 40 de 50 (5 derrotas, 5 empates) |
| Categoria "process" | 0,183 | 0,372 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,54B parametros en GGUF, cabe en menos de 2 GB en cuantizaciones de 4 bits y en torno a 3-4 GB en fp16 (estimacion a partir del tamano del modelo; la model card no detalla cuantizaciones concretas).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090); tambien funciona en CPU con llama.cpp u Ollama.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-metalwork`), llama.cpp y otros backends compatibles con GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drbrentallenjensen-metalwork | 1,54B | no disponible | Examen sellado: 0,264 (base: 0,137); 40/50 victorias frente al base | apache-2.0 | Hugging Face y Ollama |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1,54B | no disponible | Examen sellado del dominio: 0,137 | apache-2.0 | Hugging Face y Ollama |
| drbrentallenjensen-woodwork (Forgotten Crafts #1) | no disponible | no disponible | no disponible | no disponible | Hugging Face (linea Deep Archives) |

La comparativa se limita al modelo base y a un modelo hermano de la misma linea; no se dispone de datos de benchmarks de los modelos hermanos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el corpus se compone de seis libros de dominio publico de herreria; el modelo refleja el vocabulario, las practicas y las asunciones de esas fuentes historicas, sin filtro moderno.
- Riesgo de alucinacion: con 1,54B parametros y una precision de 0,264 en el examen sellado, el modelo falla con frecuencia en preguntas tecnicas; no debe usarse como fuente autoritativa sin contrastar con los textos originales.
- Seguridad: la model card advierte explicitamente de que los libros fuente preceden a la seguridad moderna en el taller (forjas abiertas, temple en caliente, cementacion con cianuro de potasio, soldaduras con plomo, maquinaria sin proteccion). Todo lo que el modelo repita sobre estas practicas es registro historico, nunca consejo actual.
- Limitaciones de contexto e idioma: el modelo solo soporta ingles y la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la advertencia de seguridad y la naturaleza historica del contenido deben acompanar cualquier despliegue.
- Caveat para produccion: el rendimiento absoluto es bajo (0,264 de precision en el examen del dominio); es adecuado para divulgacion o consulta informal, no para asesoramiento tecnico operativo.
- La model card promociona kits de pago en Gumroad; el modelo en si es gratuito bajo Apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-metalwork
- Perfil de Ollama: ambitionmagician/drbrentallenjensen-metalwork
- Tienda del autor (kits Pro): https://drbrentallenjensen.gumroad.com
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Modelos hermanos de la linea Deep Archives (mencionados en la model card): drbrentallenjensen-woodwork, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-chocolate-granite (enlaces concretos no disponibles en la informacion proporcionada).
