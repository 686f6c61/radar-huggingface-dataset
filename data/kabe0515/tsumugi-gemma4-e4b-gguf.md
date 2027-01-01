# kabe0515/tsumugi-gemma4-e4b-gguf

## Resumen

Tsumugi (紡) es un sistema de memoria a largo plazo para LLM locales congelados que permite recordar conversaciones entre reinicios: las memorias se codifican en el estado interno del modelo mediante un empalme (splice) en la capa 5 con una puerta aprendida, en lugar de insertarse en el prompt. Este repositorio distribuye la edición Gemma 4 E4B de Tsumugi, portada por el autor kabe0515 desde la edición original de 12B.

El paquete incluye un GGUF Q8_0 sin modificar del modelo base TrevorJS/gemma-4-E4B-it-uncensored (una versión abliterada de Gemma 4 E4B de Google DeepMind), los pesos de la puerta entrenados por el autor (`tsumugi_gates_e4b.npz`) y un parche de llama.cpp necesario para ejecutar el empalme de memoria en E4B. Los pesos completos suman 7.518.069.290 parámetros según los metadatos del Hub, con un tamaño de repositorio de 9,0 GB.

Es relevante porque propone un mecanismo de memoria persistente que no consume ventana de contexto y sobrevive a reinicios, aunque exige un fork parcheado de llama.cpp y almacena secuencias de token IDs en la base de datos local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Gemma 4 E4B: 42 capas, hidden size 2560, con Per-Layer Embeddings (PLE) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo principal); mmproj en F16 |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), mas `tsumugi_gates_e4b.npz` y parche `plefix-all.diff` |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B de Google DeepMind: un transformer de 42 capas con hidden size de 2560 y Per-Layer Embeddings (PLE). TrevorJS realizó una versión abliterada (sin censura) del modelo instruct, de la que este repositorio es un espejo Q8_0 sin modificar. El componente Tsumugi, desarrollado por kabe0515, añade: un empalme directo de memoria en la capa 5 (L5), una puerta aprendida en post-L28 (`gate_inp`, capa 29) distribuida como `tsumugi_gates_e4b.npz`, y un tratamiento específico de PLE.

La innovación técnica clave de la edición E4B es la gestión de PLE: un empalme ingenuo resultaba ilegible porque la entrada por capa se derivaba de tokens placeholder. Tsumugi E4B transporta los token IDs originales del texto de memoria junto al payload del splice y recalcula las entradas PLE por capa para el span empalmado, mientras el prompt visible y las capas 0–5 conservan el estado derivado de los placeholders, igual que en la edición de 12B. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline de tipo conversational), en línea con el modelo instruct Gemma 4 E4B.
- Memoria a largo plazo persistente entre reinicios: las memorias se almacenan en el estado interno del modelo y no en el prompt.
- Copia exacta de memoria empalmada (copy-back) bajo la condición estricta de que los tokens originales no estén en el prompt, con pruebas de aceptación superadas según el autor.
- Pregunta-respuesta sobre la memoria empalmada.
- Guardado y recuperación de memorias (save/recall) mediante el coordinador de Tsumugi, con persistencia tras reinicio.
- Corrección y borrado de memorias almacenadas.
- Liberación de VRAM en reposo y reactivación posterior.
- Capacidades multilingües limitadas a japonés e inglés.
- Compatibilidad con endpoints (`endpoints_compatible`), orientado a llama.cpp.
- El modelo sin el parche conversa con normalidad, pero no lee memorias almacenadas.

## Casos de uso

- Asistente personal local con memoria persistente: el modelo recuerda hechos de conversaciones anteriores entre reinicios mediante el empalme en L5, sin gastar ventana de contexto en repeticiones; adecuado porque la memoria reside en el estado interno y se recupera con la puerta aprendida.
- Chatbot de soporte de larga duración en japonés o inglés: mantiene el historial de preferencias del usuario entre sesiones gracias a la persistencia de memorias del coordinador, con corrección y borrado cuando el usuario lo solicita.
- Diario o registro personal asistido: el sistema guarda y recuerda entradas mediante el round-trip save/recall; el modelo responde preguntas sobre lo empalmado según las pruebas de QA del autor.
- Despliegue en entornos con presupuesto de contexto ajustado: al no pegar la memoria en el prompt, el empalme evita el coste de tokens de histórico, útil en GPU con ventana moderada y flujos multi-turno.
- Agente de automatización doméstica en local (ja/en): con endpoints compatibles y llama.cpp parcheado, se puede integrar en servicios locales que liberan VRAM en reposo y se reactivan bajo demanda.
- Investigación en memoria neuromórfica de LLM: la combinación de splice en L5, puerta aprendida post-L28 y recomputación de PLE sirve como banco de pruebas reproducible para estudiar codificación de memoria en estado interno de modelos congelados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

Datos de rendimiento medidos por el autor en una Tesla V100 de 32 GB:

| Metrica | Valor |
|---|---|
| Decode (Q8_0) | ≈ 82 tok/s |
| Procesamiento de prompt | ≈ 470 tok/s |
| Incremento de VRAM del modelo | ≈ 7 GB |
| Pruebas de aceptación en E4B | superadas (copy-back exacto, QA sobre memoria empalmada, round-trip save/recall, persistencia tras reinicio, corrección y borrado, liberación de VRAM y reactivación) |

## Requisitos de hardware

- VRAM estimada para el modelo: ≈ 7 GB según la medición del autor con Q8_0 en Tesla V100 32 GB.
- Tamaño en disco: archivo GGUF principal de 8.031.235.616 bytes (Q8_0) más mmproj F16 de 990.372.672 bytes; repositorio de 9,0 GB en total.
- GPU de referencia: Tesla V100 de 32 GB; no disponemos de mediciones en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: por las cifras de ~7 GB de VRAM, es previsible que quepa en tarjetas con 12 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay mediciones públicas que lo confirmen.
- Opciones de despliegue: llama.cpp con el fork parcheado de Tsumugi (obligatorio para la funcionalidad de memoria); el modelo sin parche puede usarse con llama.cpp estándar en modo chat. No se mencionan vLLM, Ollama ni TGI.
- Latencia/throughput: ≈ 82 tok/s de decode y ≈ 470 tok/s de prompt processing en V100 32 GB, medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tsumugi Gemma 4 E4B (este) | 7.518.069.290 | no disponible | Apache-2.0 | Hugging Face, GGUF Q8_0 + parche | Memoria persistente vía splice L5 |
| kabe0515/tsumugi-gemma4-12b-gguf | no disponible | no disponible | no disponible | Hugging Face | Edición original de 12B; no depende de token IDs almacenados |
| TrevorJS/gemma-4-E4B-it-uncensored-GGUF | 7.518.069.290 (base) | no disponible | no disponible en la información dada | Hugging Face | Modelo base abliterado, sin sistema de memoria |
| google/gemma-4-E4B-it | 7.518.069.290 (base) | no disponible | Apache-2.0 (según la model card) | Hugging Face | Modelo instruct original de Google DeepMind |

La comparativa de rendimiento numérico con estos modelos no está disponible más allá de los datos medidos por el autor en la edición E4B.

## Limitaciones y advertencias

- El empalme de memoria no funciona con un llama.cpp estándar: es obligatorio aplicar `plefix-all.diff` al fork de Tsumugi; sin el parche, el modelo conversa pero no lee las memorias almacenadas.
- La recomputación de PLE en E-series obliga a almacenar la secuencia de token IDs de cada memoria en la base de datos local (`token_ids`), inversible al texto original con el vocabulario del modelo; esto choca con el principio de "sin texto crudo en el almacén" y exige cuidado al gestionar la base de datos.
- Sesgos conocidos: no disponible; al tratarse de una versión abliterada del modelo base, pueden aparecer respuestas sin las salvaguardas habituales del instruct original.
- Riesgo de alucinación: no disponible; aplican los riesgos habituales de un LLM de este tamaño sin evidencia publicada de benchmarks.
- Idiomas limitados a japonés e inglés.
- Aunque la licencia declarada es Apache-2.0 (también para los pesos de la puerta), conviene verificar las condiciones del modelo base de Google y del build de TrevorJS, y el estado legal de las versiones abliteradas para uso en producción.
- Rendimiento y estabilidad solo verificados en una Tesla V100 de 32 GB; otras GPU y backends no tienen datos públicos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema joven y sin validación independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/kabe0515/tsumugi-gemma4-e4b-gguf
- Edición de 12B: https://huggingface.co/kabe0515/tsumugi-gemma4-12b-gguf
- Modelo base (GGUF): https://huggingface.co/TrevorJS/gemma-4-E4B-it-uncensored-GGUF
- Modelo base original: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio de Tsumugi para llama.cpp: https://github.com/kabedayo/tsumugi-llamacpp
