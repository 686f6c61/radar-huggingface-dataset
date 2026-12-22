# Leohi6/gliner-multi-v2.1-m3-gold

## Resumen

`gliner-multi-v2.1-m3-gold` es un modelo de reconocimiento de entidades nombradas (NER) de tipo zero-shot basado en GLiNER, desarrollado por el usuario Leohi6 como un fine-tuning de `urchade/gliner_multi-v2.1`. Está especializado en la extracción de menciones de seis tipos de entidad (Person, Time, Location, Object, Event y Concept) en conversaciones en chino, dentro del contexto del grafo de contexto M3 del proyecto de robótica Delta.

El modelo se entrenó sobre el conjunto "gold set 1" (gold_01-10) durante 12 épocas y es el que carga el pipeline M3 (`demo_m3/graph_pipeline.py`) bajo el alias `gliner_multi-v2.1-gold`. Su relevancia es acotada: se trata de un artefacto de proyecto interno con muy poca tracción pública (6 descargas, 0 likes), pero resulta útil como ejemplo de fine-tuning de GLiNER para extracción estructurada de entidades en dominios conversacionales específicos.

La arquitectura subyacente es la de GLiNER, un modelo encoder de tipo transformer que permite detectar entidades a partir de etiquetas definidas en tiempo de inferencia (zero-shot NER), sin necesidad de un conjunto fijo de clases entrenadas previamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con emparejamiento de etiquetas para NER zero-shot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; el repo ocupa 1.2 GB) |
| Idiomas soportados | zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería `gliner`) |

## Arquitectura y entrenamiento

El modelo parte de `urchade/gliner_multi-v2.1`, un modelo GLiNER multilingüe que combina un encoder transformer con un mecanismo de emparejamiento entre representaciones de tokens y representaciones de etiquetas de entidad. Esto permite especificar en inferencia las clases a extraer (por ejemplo, Person o Concept) sin reentrenar el modelo.

El fine-tuning se realizó sobre el conjunto "gold set 1" (gold_01-10) durante 12 épocas, adaptando el modelo base a las seis categorías del grafo M3 del proyecto Delta: Person, Time, Location, Object, Event y Concept. El archivo `m3_config.json` del repositorio recoge los prompts y umbrales que el pipeline M3 utiliza con este modelo (umbral general de 0.7 y umbral de 0.3 para Concept). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO.

## Capacidades

- Extracción de entidades nombradas zero-shot mediante etiquetas definidas en inferencia.
- Detección especializada de seis tipos de mención en chino: Person, Time, Location, Object, Event y Concept.
- Procesamiento de conversaciones en chino para construcción de grafos de contexto.
- Clasificación a nivel de token (pipeline `token-classification`).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Construcción de grafos de contexto conversacional: el modelo alimenta el pipeline M3 (`demo_m3/graph_pipeline.py`) extrayendo menciones de personas, tiempos, lugares, objetos, eventos y conceptos de diálogos en chino para poblar nodos y relaciones del grafo.
- Extracción de entidades en transcripciones de interacción con robots: al estar orientado al proyecto Delta, permite identificar objetos y ubicaciones mencionados por usuarios en conversaciones con sistemas robóticos.
- Anonimización y etiquetado de conversaciones en chino: la detección de Person y Location facilita el enmascarado de datos personales en corpus de diálogo antes de su publicación o análisis.
- Análisis de eventos y líneas temporales: la clase Time y Event permite extraer referencias temporales y sucesos de registros conversacionales para construir cronologías.
- Indexación semántica de diálogos: las menciones extraídas pueden usarse como metadatos para búsqueda y recuperación sobre conversaciones almacenadas.
- Prototipado de NER zero-shot en dominios nuevos: al heredar el mecanismo de etiquetas de GLiNER, sirve como punto de partida para adaptar la extracción a otras taxonomías definiendo nuevas etiquetas en inferencia, aunque el fine-tuning específico está orientado al chino y a las seis clases M3.

## Benchmarks y rendimiento

El autor reporta una única evaluación sobre el conjunto retenido gold2, sin reglas:

| Metrica | Valor |
|---|---|
| All F1 | 0.75 |
| Person F1 | 0.80 |
| Concept F1 | 0.41 |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1.2 GB en pesos PyTorch, por lo que la inferencia en precisión completa requiere del orden de 2-4 GB de VRAM, aunque este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. Al tratarse de un modelo encoder de tamaño moderado, es probable que funcione en GPUs consumer, pero no hay datos publicados.
- Cabe en GPU consumer: no confirmado; por tamaño de pesos (1.2 GB) es plausible en GPUs con 4 GB o más de VRAM, sin datos oficiales.
- Opciones de despliegue: librería `gliner` de Python (`GLiNER.from_pretrained("Leohi6/gliner-multi-v2.1-m3-gold")`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leohi6/gliner-multi-v2.1-m3-gold | no disponible | no disponible | All F1 0.75 en gold2 | Apache 2.0 | Hugging Face (6 descargas) |
| urchade/gliner_multi-v2.1 (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| urchade/gliner_multi | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento entre este fine-tuning y el modelo base ni con otros modelos GLiNER en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para chino (`language: [zh]`); su rendimiento en otros idiomas no está garantizado.
- El F1 de la clase Concept es bajo (0.41), lo que indica una detección poco fiable de conceptos abstractos.
- El conjunto de evaluación (gold2) es pequeño y específico del proyecto Delta; los resultados no son necesariamente extrapolables a otros dominios.
- Riesgo de alucinación de menciones: como todo modelo NER, puede generar falsos positivos en texto ambiguo, especialmente con el umbral reducido de 0.3 para Concept.
- El modelo es un artefacto de proyecto con muy poca validación externa (6 descargas, 0 likes); no se recomienda su uso en producción sin evaluación propia.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `urchade/gliner_multi-v2.1` debe verificarse por separado.
- No hay información sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Leohi6/gliner-multi-v2.1-m3-gold
- Modelo base: https://huggingface.co/urchade/gliner_multi-v2.1
