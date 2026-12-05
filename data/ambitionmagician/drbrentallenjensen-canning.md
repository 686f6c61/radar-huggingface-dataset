# ambitionmagician/drbrentallenjensen-canning

## Resumen

drbrentallenjensen-canning es un ajuste fino por LoRA del modelo Qwen3-1.7B, publicado por el autor ambitionmagician dentro de la línea "Deep Archives" atribuida a Brent Allen Jensen. El modelo está especializado en la preservación de alimentos de la época de la Primera Guerra Mundial: envasado en conserva, secado, encurtidos, salmueras y almíbares tal como se describían en textos estadounidenses de 1917 y 1918. Resuelve un problema muy concreto: ofrecer una ventana de consulta sobre terminología y prácticas históricas de conservación, orientada a historiadores, escritores y divulgadores.

El modelo base Qwen3-1.7B aporta una arquitectura transformer densa de 1.720.574.976 parámetros, licencia Apache-2.0 y una ventana de contexto heredada del modelo original. El ajuste fino se aplicó únicamente sobre las proyecciones q/v con rango 8 y alpha 16, entrenado en CPU sobre un mini-PC de escritorio, lo que da una idea de la escala modesta del proyecto. Se distribuye en formato GGUF cuantizado Q4_K_M, con un tamaño de repositorio de 1,1 GB.

La relevancia de esta ficha es doble: por un lado, documenta un caso de especialización extrema sobre un corpus pequeño y verificado; por otro, sirve de ejemplo de cómo un modelo pequeño puede superar a su base en una tarea acotada cuando el conjunto de evaluación se construye con cuidado (F1 pasa de 0,170 a 0,334 en un examen sellado de 50 preguntas). El autor advierte de forma explícita que el contenido es un registro histórico y en ningún caso debe usarse como guía práctica de conservación de alimentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-1.7B) con ajuste LoRA en proyecciones q/v |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantización | GGUF Q4_K_M (único publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`canning-Q4_K_M.gguf`, 1.107.408.576 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros. Sobre él se aplicó un ajuste fino LoRA restringido a las proyecciones q/v, con rango 8 y alpha 16. El entrenamiento consistió en 300 pasos de optimizador con tasa de aprendizaje 1,5e-4, longitud de secuencia 1024 con empaquetado (packing), sobre 1.536 ejemplos de entrenamiento generados a partir de 950 pares pregunta-respuesta extraídos de los cuatro libros del corpus. Todo el entrenamiento se ejecutó en CPU, en un mini-PC KAMRUI AMR5 con procesador Ryzen, sin GPU de centro de datos.

El corpus de entrenamiento son cuatro textos de dominio público sobre conservación de alimentos fechados en 1917-1918: *Successful Canning and Preserving* de Ola Powell (124.057 palabras), *Everywoman's Canning Book* de Mary L. Hughes (23.311 palabras), *Home Canning and Drying of Vegetables and Fruits* del USDA (18.854 palabras) y *The Preservation of Food: Home Canning* de Chapman (15.134 palabras), sumando 181.356 palabras. Antes de construir los datos, el corpus se filtró pasaje a pasaje contra una taxonomía de 17 códigos de peligro derivada de estándares modernos del USDA y del NCHFP, revisada por un modelo independiente; los pasajes marcados se aislaron y excluyeron del entrenamiento. El formato de entrenamiento es de completación plano: la pregunta seguida de la etiqueta literal `Solution:`, no un formato de chat.

## Capacidades

- Generación de texto en inglés sobre terminología histórica de conservación de alimentos (por ejemplo, el significado de "blanch" o de una salmuera "ropy").
- Respuesta a preguntas sobre preparación de tarros, espacio de cabeza, almíbares, salmueras, secado y encurtidos según la práctica de 1917-1918.
- Reproducción del registro y la voz de los textos de la época, útil para recreación histórica y divulgación.
- Completación en formato pregunta + `Solution:`, no conversacional multi-turno nativo.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento en la información disponible.
- Multilingüe limitado al inglés.

## Casos de uso

- Consulta terminológica histórica: un historiador de la alimentación pregunta por el significado de términos de la época y el modelo responde con la definición que daban los manuales de 1917-1918, gracias al ajuste sobre ese vocabulario concreto.
- Documentación para escritores de ficción histórica: un novelista ambientado en la Gran Guerra consulta cómo se describía el proceso de envasado en tarros de cristal para que el diálogo y los detalles de época resulten verosímiles.
- Apoyo a museos y exposiciones: comisarios que preparan paneles sobre la vida doméstica en la Primera Guerra Mundial pueden usar el modelo para redactar textos explicativos sobre la conservación de alimentos en el hogar.
- Investigación sobre historia de la seguridad alimentaria: el modelo permite contrastar cómo se entendía la conservación antes de la ciencia moderna del botulismo, sirviendo como fuente secundaria de estudio (nunca como guía práctica).
- Generación de material didáctico sobre patrimonio culinario: educadores pueden obtener descripciones de técnicas históricas de secado y encurtido para talleres de historia local.
- Recreación de recetas y métodos históricos con fines documentales: el modelo puede describir el método tal como aparecía en los textos, siempre acompañado de la advertencia de que no debe reproducirse en la práctica.
- Prototipado de asistentes temáticos de bajo coste: al ser un GGUF Q4_K_M de 1,1 GB, cabe en hardware modesto y permite desplegar un chatbot especializado en historia de la conservación sin infraestructura de GPU.

## Benchmarks y rendimiento

El autor publica resultados de un examen sellado de 50 preguntas, con pasajes reservados antes de construir el paquete de entrenamiento para garantizar cero filtración. La barra de aprobado se fijó de antemano en base + 0,05. Se puntuaron tres checkpoints y se seleccionó el de 200 pasos. La evaluación se hizo en CPU a plena precisión (base + adaptador), con decodificación greedy, en el formato de entrenamiento.

| Métrica | Base | Ajustado (paso 200) |
|---|---|---|
| F1 global (50 preguntas) | 0,170 | 0,334 |
| Chapman — *The Preservation of Food* (1917) | 0,194 | 0,418 |
| USDA — *Home Canning and Drying* (1918) | 0,161 | 0,413 |
| Powell — *Successful Canning and Preserving* (1917) | 0,182 | 0,315 |
| Hughes — *Everywoman's Canning Book* (1918) | 0,130 | 0,282 |

Comparativa cara a cara en las 50 preguntas: el modelo ajustado gana 42, el base gana 4 y hay 4 empates. Checkpoints puntuados: paso 200 → 0,334 (publicado), paso 250 → 0,331, paso 300 → 0,331. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en Q4_K_M para los pesos; con overhead de contexto, cabe holgadamente en 2-4 GB de memoria.
- GPU recomendadas: no requiere GPU de centro de datos; funciona en CPU. Cualquier GPU consumer con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060) es suficiente.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Ollama (comando documentado por el autor), llama.cpp y cualquier runtime compatible con GGUF. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se completó en CPU sobre un mini-PC Ryzen, lo que sugiere que la inferencia es viable en hardware de escritorio modesto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Formato |
|---|---|---|---|---|---|
| drbrentallenjensen-canning | 1,72 B | No disponible | Conservación histórica de alimentos (1917-1918) | Apache-2.0 | GGUF Q4_K_M |
| Qwen/Qwen3-1.7B (base) | 1,72 B | No disponible | Propósito general | Apache-2.0 | Safetensors, GGUF |
| drbrentallenjensen-homesteading | No disponible | No disponible | Vida autosuficiente histórica (misma línea Deep Archives) | No disponible | No disponible |
| drbrentallenjensen-old-recipes | No disponible | No disponible | Recetas antiguas (misma línea Deep Archives) | No disponible | No disponible |

La comparación más directa es con su propio modelo base: el ajuste mejora el F1 de 0,170 a 0,334 en el examen específico, a costa de perder generalidad fuera del dominio. Los modelos hermanos de la línea Deep Archives comparten enfoque metodológico (ajuste sobre textos de dominio público y evaluación con examen sellado), pero no se dispone de sus especificaciones en la información proporcionada.

## Limitaciones y advertencias

- Riesgo grave para la seguridad: el contenido describe prácticas de conservación anteriores a la ciencia moderna del botulismo (envasado a baño maría de alimentos poco ácidos, sellos de parafina, esterilización fraccionada) que pueden ser letales si se siguen hoy. El propio autor lo advierte de forma explícita.
- El modelo es un registro histórico, no una guía práctica; no debe usarse para conservar alimentos reales.
- El filtro de peligro reduce el riesgo pero no lo elimina: el corpus original contiene prácticas inseguras y el modelo puede reproducirlas en otros contextos.
- Riesgo de alucinación: al ser un ajuste sobre un corpus pequeño (181.356 palabras) y 950 pares pregunta-respuesta, es probable que invente detalles fuera del dominio o cuando se le pregunta por prácticas no cubiertas.
- Formato de prompt rígido: espera pregunta + `Solution:`; su uso como chatbot conversacional puede degradar la calidad de las respuestas.
- Solo inglés; no hay soporte multilingüe documentado.
- Contexto limitado al del modelo base; no se documenta la longitud exacta.
- Licencia Apache-2.0 permite uso comercial, pero el contenido histórico y las advertencias de seguridad deben acompañar cualquier despliegue.
- Proyecto de muy baja adopción (0 descargas, 0 likes en el momento de la consulta); sin garantías de mantenimiento.
- La evaluación se limita a 50 preguntas de un examen propio; no hay validación con benchmarks estándar ni evaluación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-canning
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de la línea Deep Archives (referenciado en la model card, sin URL directa): modelos drbrentallenjensen-homesteading, drbrentallenjensen-smollm2-homesteading, drbrentallenjensen-bright-boy, drbrentallenjensen-perfumery, drbrentallenjensen-chocolate, drbrentallenjensen-candy, drbrentallenjensen-old-recipes, drbrentallenjensen-woodwork, drbrentallenjensen-metalwork, drbrentallenjensen-sewing.
- Referencia de seguridad alimentaria citada por el autor: USDA / National Center for Home Food Preservation (sin URL directa en la información disponible).
