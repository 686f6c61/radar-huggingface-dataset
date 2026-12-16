# luluw/Nanbeige4.3-3B-en-64k-trim-GGUF

## Resumen

Nanbeige4.3-3B-en-64k-trim-GGUF es una version recortada en vocabulario del modelo Nanbeige/Nanbeige4.3-3B, publicada por el usuario luluw en formato GGUF. El modelo original, desarrollado por Nanbeige, es un modelo compacto de 3B parametros no de embedding orientado a tareas agenticas (codigo, uso de herramientas, trabajo de oficina, investigacion profunda y razonamiento), construido sobre una arquitectura Looped Transformer y entrenado mediante destilacion on-policy (OPD) a partir del modelo profesor Nanbeige4.3-33B.

Esta variante concreta reduce el vocabulario del tokenizador de 166.107 a 65.536 tokens, eliminando aproximadamente 618 millones de parametros (un 14,8 % del total) correspondientes a filas de embedding y de la LM head, sin reentrenar el resto de pesos. Solo se conservan tokens de ingles, codigo Python (principalmente), emoji y matematicas, segun el analisis de cobertura del autor.

La relevancia de esta version radica en que reduce el tamano del modelo a unos 3,55B parametros y lo distribuye en GGUF para su uso con llama.cpp, Ollama y otros motores locales, manteniendo intacta la plantilla de chat y los tokens especiales. Es una opcion interesante para despliegues en ingles con recursos limitados, aunque al ser un recorte de vocabulario sin reentrenamiento conviene validar su comportamiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (modelo base Nanbeige4.3-3B) |
| Parametros totales | 3.551.665.152 (~3,55 B) en esta version recortada; 4.169.800.704 (~4,17 B) en el modelo original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64k (segun el nombre del repositorio; no se detalla mas en la informacion disponible) |
| Tipos de cuantizacion | GGUF cuantizado; el autor menciona QAT (quantization-aware training) en las etiquetas, pero no se listan los niveles concretos (Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | Ingles (en); el recorte de vocabulario elimina tokens de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado como transformers) |

Datos adicionales del recorte de vocabulario:

| Propiedad | Modelo original | Esta release |
|---|---|---|
| Vocabulario del tokenizador | 166.107 tokens | 65.536 tokens |
| Parametros eliminados | — | 618.135.552 (~618 M) |
| Reduccion de parametros | — | ~14,8 % |
| Pesos de embedding | Original | Recortados (filas copiadas, sin reentrenamiento) |
| Pesos de LM head | Original | Recortados (filas copiadas, sin reentrenamiento) |
| Resto de pesos | Sin cambios | Sin cambios |
| Tipo de tokenizador | Byte-level BPE | BPE byte-level podado (vocabulario + merges) |
| Tokens especiales / de chat | Original | Todos preservados |
| Plantilla de chat | Original | Sin cambios |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding, construida sobre Nanbeige4.2-3B. Segun la model card, el entrenamiento combina SFT y RL con una etapa intermedia de On-Policy Distillation (OPD) desde el profesor Nanbeige4.3-33B: se cura un conjunto de trayectorias multi-turno (mezclando formatos con y sin modo thinking, sobremuestreando casos de recuperacion de errores de herramienta y turnos estructurales criticos como planificacion y resumen) y se aplica un objetivo de OPD ponderado por recompensa que combina ventajas densas token a token (KL inversa respecto al profesor congelado) con pesos de respuesta normalizados por lote obtenidos de juicio por pares.

Los datasets listados en las etiquetas incluyen lbourdois/fineweb-2-trimming, codeparrot/codeparrot-clean, ise-uiuc/Magicoder-OSS-Instruct-75K, m-a-p/CodeFeedback-Filtered-Instruction, nvidia/OpenCodeReasoning, meta-math/MetaMathQA y open-r1/OpenR1-Math-220k. Esta variante concreta no reentrena: solo recorta filas de embedding y LM head y poda el tokenizador, por lo que la innovacion tecnica de esta release es exclusivamente la reduccion de vocabulario (vocabulary trimming) con cobertura casi total en ingles (99,9 %) y del 100 % en las categorias de codigo, matematicas y chat evaluadas por el autor.

## Capacidades

- Generacion de texto en ingles y conversacion multi-turno.
- Razonamiento y resolucion de problemas matematicos (el modelo base se entrena con MetaMathQA y OpenR1-Math-220k).
- Generacion y razonamiento sobre codigo, principalmente Python, con datos de Magicoder, CodeFeedback y OpenCodeReasoning.
- Uso de herramientas (tool calling / function calling) y comportamiento agentico de multiples pasos, segun la model card del modelo base.
- Modo thinking y modo no-thinking (enable_thinking=False) para interaccion de baja latencia; el modelo base mantiene el rendimiento en modo no-thinking.
- Generalizacion entre distintos harness de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code, segun la model card del base).
- Soporte de tokens de emoji y de chat preservados tras el recorte.
- Capacidades multilingues limitadas: esta version solo conserva tokens de ingles, por lo que no es adecuada para otros idiomas.

## Casos de uso

- Asistente de codigo en local para Python: el recorte conserva el 100 % de los tokens de codigo Python evaluados, y el modelo base esta entrenado con datasets de codigo e instrucciones, por lo que puede generar y revisar codigo en entornos sin GPU de gama alta usando llama.cpp u Ollama.
- Agentes locales con tool calling: el modelo base destaca en tareas agenticas de largo horizonte (uso de herramientas, planificacion, recuperacion de errores), y el formato GGUF permite integrarlo en harness locales como Ollama.
- Automatizacion de trabajo de oficina y tareas profesionales: la model card del base menciona benchmarks de trabajo profesional y OfficeQA-Pro v2; en esta version en ingles puede usarse para resumen, redaccion y analisis de documentos.
- Investigacion profunda asistida: el modelo base se evalua en benchmarks de deep research y puede emplearse para sintetizar informacion y planificar busquedas en pipelines agenticos.
- Razonamiento matematico en aplicaciones educativas o de calculo: los datos de entrenamiento incluyen MetaMathQA y OpenR1-Math-220k, y el recorte mantiene el 100 % de tokens matematicos.
- Despliegue en hardware de consumo: con ~3,55B parametros y formato GGUF, cabe en GPUs consumer y en CPU, adecuado para prototipos, demos y entornos de desarrollo.
- Chatbots en ingles con contexto largo: el nombre del repositorio indica 64k de contexto, util para conversaciones multi-turno o documentos extensos en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version recortada. La model card del modelo base menciona que Nanbeige4.3-3B supera a todas las lineas base de <=4B en 41 benchmarks y lidera frente a modelos de 9B-15B, pero no se incluyen cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~3,55B parametros, las cuantizaciones GGUF tipicas (Q4, Q5, Q8) suelen situarse en el rango de 2-4 GB, pero no se confirma en la informacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es apto para GPUs consumer.
- Cabe en GPU consumer: si, por el tamano del modelo (~3,55B parametros en GGUF), aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp, Ollama (ambos en las etiquetas), transformers y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-en-64k-trim-GGUF (esta version) | ~3,55 B | 64k (segun nombre) | Sin datos propios; el base supera a <=4B en 41 benchmarks segun su model card | Apache 2.0 | Hugging Face, GGUF |
| Nanbeige/Nanbeige4.3-3B (original) | ~4,17 B | No disponible | Referencia del base | Apache 2.0 | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-GGUF | ~4,17 B | No disponible | Igual que el base | Apache 2.0 | Hugging Face |
| Nanbeige4.3-33B (profesor) | 33 B | No disponible | Profesor de destilacion | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de idiomas distintos del ingles; el modelo no es adecuado para tareas multilingues.
- El recorte se realizo copiando filas de embedding y LM head sin reentrenamiento, por lo que puede haber degradacion en casos limite no cubiertos por el analisis de cobertura del autor.
- La cobertura de ingles es del 99,9 %, no del 100 %, segun la tabla del autor.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como en cualquier LLM, existe riesgo en tareas factuales.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; es una publicacion reciente y poco validada por la comunidad.
- No se detallan los niveles de cuantizacion GGUF incluidos ni el contexto efectivo real; el "64k" proviene del nombre del repositorio.
- La informacion de benchmarks del modelo base no incluye cifras verificables en esta ficha.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/luluw/Nanbeige4.3-3B-en-64k-trim-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Version GGUF original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Modelo previo de la familia: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
