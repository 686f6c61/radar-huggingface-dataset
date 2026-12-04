# abdulmunimjemal/tweet-humanizer-qwen3-4b

## Resumen

Tweet Humanizer es un adaptador LoRA de rango 32 sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por abdulmunimjemal. Su propósito es reescribir publicaciones de X (Twitter) generadas por IA para que se lean como las escribiría una persona real, preservando el significado original. Resuelve un problema acotado pero concreto: los textos generados por modelos suelen presentar patrones estilísticos reconocibles (uniformidad sintáctica, entusiasmo genérico, estructuras de lista) que delatan su origen artificial y que este adaptador intenta atenuar.

El adaptador se entrenó en dos rondas sobre el conjunto de datos poseljacob/tweet-human-vs-ai-v5. La primera ronda utilizó pares de borrador generado por IA y tuit humano real; la segunda empleó únicamente las mejores reescrituras (una de cada seis por borrador) seleccionadas por un ensemble de detectores que las clasificó como humanas manteniendo el significado, con un umbral de similitud coseno MiniLM de al menos 0,80. De 1.907 borradores se conservaron 565 para esta segunda fase.

El modelo hereda la arquitectura y el tamaño del base Qwen3-4B-Instruct-2507, pero el repositorio solo contiene los pesos del adaptador (0,3 GB en formato safetensors con PEFT). Es relevante para quienes necesitan humanizar contenido en inglés para redes sociales sin desplegar un modelo mayor, aunque su alcance es estrecho: un único idioma, un único dominio (tuits) y una licencia Apache 2.0 que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (el adaptador LoRA no declara su recuento; el base Qwen3-4B tiene 4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros. El entrenamiento se realizó en dos fases. La primera empleó pares de borrador generado por IA y tuit humano real del dataset poseljacob/tweet-human-vs-ai-v5. La segunda fase utilizó únicamente las reescrituras ganadoras: para cada borrador se generaron seis variantes y se seleccionaron aquellas que un ensemble de detectores (publicado por el mismo autor como tweet-human-vs-ai-detectors) clasificó como humanas y que además conservaban el significado, medido con similitud coseno MiniLM mayor o igual a 0,80. De 1.907 borradores se conservaron 565 para esta ronda final.

La innovación técnica principal es el uso del propio ensemble detector como filtro de selección de datos, lo que crea un bucle de retroalimentación entre generación y evaluación. El autor advierte explícitamente que este mismo ensemble otorga las puntuaciones reportadas, por lo que parte de la mejora puede ser específica de ese detector y no generalizarse a otros sistemas de detección. No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reescritura de publicaciones de X (Twitter) generadas por IA para aproximar su estilo al de un humano real.
- Preservación del significado original, con una tasa de retención medida de 0,82 en la evaluación del autor.
- Generación de texto conversacional en inglés, heredada del base Qwen3-4B-Instruct-2507.
- Reducción de la longitud del texto respecto al original (las reescrituras tienden a ser más cortas).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Humanización de contenido para redes sociales: el adaptador reescribe borradores generados por IA antes de publicarlos en X, reduciendo los patrones estilísticos que delatan su origen artificial y manteniendo el mensaje central.
- Gestión de cuentas corporativas en X: permite a equipos de marketing producir publicaciones con un tono más natural sin redactar manualmente cada tuit, partiendo de un borrador generado por un LLM mayor.
- Preprocesado en pipelines de publicación automatizada: se integra como paso intermedio entre la generación del borrador y la publicación, aplicando el adaptador sobre el base Qwen3-4B para transformar el texto antes de enviarlo a la API de X.
- Creación de contenido para creadores individuales: un usuario puede generar un borrador con cualquier LLM y pasarlo por este adaptador para obtener una versión con registro más humano antes de revisarla y publicarla.
- Investigación sobre detección de texto generado por IA: sirve como caso de estudio de un modelo entrenado específicamente para evadir un detector concreto, útil para estudiar la robustez de sistemas de detección.
- Generación de variantes de un mismo mensaje: al producir reescrituras con distinto grado de naturalidad, permite a un equipo elegir entre varias versiones de un tuit según el tono deseado.
- Evaluación de la fidelidad semántica en parafraseo: el par de métricas (puntuación humana y retención de significado) lo convierte en un banco de pruebas para estudiar el compromiso entre naturalidad y fidelidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 256 tuits de IA de 10 autores no vistos, evaluados con el mismo ensemble de detectores que seleccionó los datos de entrenamiento:

| Modelo | Puntuacion humana | Juzgado humano | Significado conservado |
|---|---|---|---|
| Tuits originales de IA | 0,094 | 4% | 1,00 |
| Reescritura con Qwen3-4B base | 0,233 | 12% | 0,92 |
| Este modelo, ronda 1 | 0,282 | 19% | 0,75 |
| Este modelo (final) | 0,416 | 36% | 0,82 |
| Tuits humanos reales | 0,589 | 63% | No aplica |

El autor advierte que el ensemble que otorga estas puntuaciones es el mismo que seleccionó los datos de entrenamiento, por lo que parte de la mejora puede ser específica de ese detector. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA pesa 0,3 GB, pero requiere cargar el modelo base Qwen3-4B-Instruct-2507 (aproximadamente 8 GB en fp16) para funcionar.
- VRAM estimada: unos 8-9 GB en fp16 para el base más el adaptador; unos 3-4 GB con cuantización de 4 bits del base.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para cuantización 4 bits basta con 4-6 GB (RTX 3050, GTX 1660 Super).
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en fp16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: PEFT con transformers (carga del adaptador sobre el base), llama.cpp u Ollama tras fusionar el adaptador con el base y convertir a GGUF, y vLLM con soporte de adaptadores LoRA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tweet Humanizer (este) | 4.000 M (base) + LoRA r32 | No disponible | Humanizacion de tuits en ingles | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos de parafraseo genericos (p. ej. T5-base) | ~220 M | 512 tokens tipicos | Parafraseo general | Apache 2.0 | Hugging Face |

La comparación con parafraseadores genéricos es aproximada: este adaptador está especializado en el dominio de tuits y en la evasión de detectores concretos, mientras que un parafraseador genérico no optimiza ese objetivo. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- El dominio es muy estrecho: está optimizado para tuits de X y puede degradar su comportamiento en textos más largos o de otro tipo.
- Las reescrituras tienden a ser más cortas que el original y pueden eliminar detalles o desplazar el sentido del mensaje (retención de significado de 0,82, no de 1,00).
- El autor reconoce que parte de la mejora medida puede deberse al sesgo del ensemble detector usado tanto para seleccionar datos como para evaluar; el rendimiento frente a otros detectores no está verificado.
- Riesgo de alucinación inherente al modelo base Qwen3-4B-Instruct-2507, no evaluado específicamente para esta tarea.
- El uso del adaptador para evadir sistemas de detección de contenido generado por IA puede entrar en conflicto con políticas de plataformas o normativas de transparencia; la licencia Apache 2.0 permite uso comercial, pero no exime de esas obligaciones.
- El repositorio tiene un volumen muy bajo de descargas (13) y ninguna validación externa, por lo que su robustez en producción no está contrastada.
- No se documentan sesgos específicos del adaptador; los del base Qwen3-4B-Instruct-2507 son aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdulmunimjemal/tweet-humanizer-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Ensemble de detectores del autor: https://huggingface.co/abdulmunimjemal/tweet-human-vs-ai-detectors
- Repositorio del autor en Hugging Face: https://huggingface.co/abdulmunimjemal
