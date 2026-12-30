# abacusai/gemma-4-31B-it-faithful-GGUF

## Resumen

gemma-4-31B-it-faithful-GGUF es la version cuantizada en formato GGUF de `abacusai/gemma-4-31B-it-faithful`, un modelo derivado de `google/gemma-4-31B-it` al que Abacus.AI ha integrado un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de fine-tuning, adaptador ni system prompt. El resultado publicitado por el autor es una reduccion de la tasa de alucinacion HHEM en el conjunto publico de Vectara del 6,58 % al 0,20 %.

Este repositorio contiene unicamente los pesos GGUF construidos para llama.cpp, Ollama y LM Studio, junto con la matriz de importancia usada en la cuantizacion y el proyector multimodal. El modelo base tiene aproximadamente 30.700 millones de parametros segun los metadatos del Hub, lo que lo sitúa en el rango de 30B, y se distribuye bajo licencia Apache 2.0.

Su relevancia practica reside en que permite desplegar localmente un modelo de 30B en cuantizaciones de 4 y 5 bits con requisitos de memoria de entre 20 y 25 GiB para 32K de contexto, manteniendo el comportamiento "faithful" que reduce las alucinaciones en tareas de generacion aumentada por recuperacion. La fecha de creacion del repositorio es el 29 de diciembre de 2026 y aun no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de google/gemma-4-31B-it) |
| Parametros totales | 30.697.345.596 (aprox. 30,7B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en las mediciones de memoria del autor) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (generadas con matriz de importancia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en F32 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. Los metadatos indican que el modelo deriva de `google/gemma-4-31B-it`, con unos 30,7B de parametros, y que el repositorio principal (`gemma-4-31B-it-faithful`) corresponde al modelo base con un DIAL integrado en sus pesos. Un DIAL es, segun el autor, un pequeno fichero de niveles de activacion que modifica el comportamiento del modelo sin fine-tuning, sin adaptadores y sin system prompt; en este modelo esos niveles ya estan fusionados en los pesos.

La cuantizacion se ha realizado con llama.cpp build b12969 a partir de los pesos bf16 del repositorio principal, empleando una matriz de importancia (`imatrix.gguf`, incluida en el repositorio). No se indica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La metrica principal reportada, la tasa de alucinacion HHEM (6,58 % a 0,20 %), se midio con los pesos bf16 y con el modo de razonamiento extendido desactivado ("thinking off").

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Modo de razonamiento extendido ("thinking on" / "thinking off"), seleccionable en tiempo de inferencia; las cifras principales de reduccion de alucinaciones corresponden a "thinking off".
- Soporte de llamadas a herramientas (tool calling): el autor afirma haber probado un tool call y una imagen antes de publicar cada fichero.
- Capacidades multimodales de imagen mediante el proyector `mmproj-gemma-4-31B-it-faithful-F32.gguf`.
- Reduccion de alucinaciones en tareas tipo RAG: tasa HHEM de 0,20 % en el conjunto publico de Vectara, frente al 6,58 % del modelo sin DIAL.
- Compatibilidad con endpoints (`endpoints_compatible`) y con el ecosistema llama.cpp/Ollama/LM Studio mediante el formato GGUF.

## Casos de uso

- Generacion aumentada por recuperacion (RAG) en entornos locales: el objetivo explicito del DIAL es reducir la tasa de alucinacion (HHEM 0,20 %), lo que lo hace adecuado para responder preguntas sobre documentos internos con control de fidelidad al contexto, desplegandolo con Ollama o llama-server.
- Atencion al cliente con ventana de contexto de 32K: la longitud de contexto usada en las mediciones del autor permite conversaciones multi-turno extensas y con historial largo sin reentrenamiento.
- Analisis de documentos con imagenes: el proyector multimodal F32 (2,30 GB) habilita el procesamiento de imagenes dentro del mismo pipeline llama.cpp, util para extraer informacion de capturas, formularios escaneados o graficos.
- Agentes y automatizacion con tool calling: el soporte verificado de llamadas a funciones permite integrar el modelo en flujos de agente que consultan APIs o bases de datos antes de responder.
- Despliegue en servidores con una sola GPU de 24 GB: con Q4_K_M (18,69 GB de fichero, 21,8 GiB de memoria a 32K) o Q5_K_M (21,85 GB, 24,7 GiB) cabe en tarjetas de gama profesional con 24-32 GiB, evitando costes de API externas.
- Resumen y extraccion de informacion con alta fidelidad: para tareas donde un error factual tiene coste, el enfoque "faithful" reduce el riesgo frente al modelo base sin DIAL, que el propio autor recomienda para comparar lado a lado.
- Prototipado y evaluacion por desarrolladores: al estar en GGUF con IQ4_XS (16,74 GB, 20,0 GiB a 32K) se puede evaluar antes de decidir si se despliega la version bf16 completa.

## Benchmarks y rendimiento

El unico dato numerico publicado en la documentacion disponible es la tasa de alucinacion HHEM sobre el conjunto publico de Vectara, medido sobre pesos bf16 y no sobre las cuantizaciones GGUF:

| Metrica | AbacusAI gemma-4-31B-it-faithful | Modelo base sin DIAL |
|---|---:|---:|
| HHEM hallucination rate (Vectara public set, thinking off) | 0,20 % | 6,58 % |

No se han publicado en la informacion disponible resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.), ni comparaciones tabulares con otros modelos mas alla del propio modelo base.

## Requisitos de hardware

- VRAM estimada a 32.768 tokens de contexto, con todas las capas en GPU y sin proyector (datos del autor):
  - IQ4_XS: 16,74 GB de fichero, 20,0 GiB de memoria.
  - Q4_K_M: 18,69 GB de fichero, 21,8 GiB de memoria.
  - Q5_K_M: 21,85 GB de fichero, 24,7 GiB de memoria.
  - Q6_K: 25,20 GB de fichero, 27,9 GiB de memoria.
  - Q8_0: 32,64 GB de fichero, 34,8 GiB de memoria.
- Proyector multimodal adicional: 2,30 GB (mmproj F32), no incluido en las cifras de memoria anteriores.
- GPU recomendadas: tarjetas con 24 GiB o mas para Q4_K_M/Q5_K_M a 32K (por ejemplo, series profesionales de 24-32 GiB); no se especifican modelos concretos en la documentacion. Las cuantizaciones Q6_K y Q8_0 requieren 28 GiB y 35 GiB respectivamente, por encima de tarjetas de consumo habituales de 24 GiB.
- En GPU de consumo: las cuantizaciones IQ4_XS y Q4_K_M caben en tarjetas de 24 GiB con 32K de contexto; con contextos menores podrian caber en tarjetas de 16 GiB, aunque el autor no publica cifras para ese escenario.
- Opciones de despliegue: llama.cpp (llama-server), Ollama y LM Studio, segun la documentacion. Ejemplos de comandos proporcionados: `llama-server -hf abacusai/gemma-4-31B-it-faithful-GGUF:Q4_K_M --jinja -c 32768 --temp 0` y `ollama run hf.co/abacusai/gemma-4-31B-it-faithful-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| abacusai/gemma-4-31B-it-faithful-GGUF | ~30,7B | 32.768 tokens (uso declarado) | HHEM 0,20 % (thinking off, bf16) | apache-2.0 | GGUF en Hugging Face |
| abacusai/gemma-4-31B-it-faithful (bf16) | ~30,7B | no disponible | HHEM 0,20 % (medido en bf16, no en GGUF) | apache-2.0 | Peso bf16 en Hugging Face |
| abacusai/gemma-4-31B-it-GGUF (sin DIAL) | ~30,7B | no disponible | HHEM 6,58 % (modelo base) | apache-2.0 | GGUF en Hugging Face |

No hay datos en la informacion proporcionada sobre modelos de 30B de otros fabricantes para una comparativa externa; la unica comparacion documentada es frente a la variante sin DIAL del mismo modelo.

## Limitaciones y advertencias

- Las cifras de HHEM (6,58 % a 0,20 %) se midieron sobre los pesos bf16 del repositorio principal y en ejecuciones propias del autor, no sobre los ficheros GGUF; las cuantizaciones pueden comportarse de forma ligeramente distinta.
- El repositorio es muy reciente (creado el 29 de diciembre de 2026) y no tiene descargas ni likes registrados; no hay validacion independiente de las metricas reportadas.
- El comportamiento "faithful" esta asociado al modo "thinking off"; no se documenta como se degrada la tasa de alucinacion con el razonamiento extendido activado.
- La matriz de importancia reduce el error de cuantizacion, pero las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) pueden perder precision en tareas sensibles frente a Q6_K/Q8_0, algo que el propio autor advierte.
- Idiomas soportados: no disponibles en la informacion proporcionada, por lo que no se puede garantizar un rendimiento solido en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el autor remite a los ficheros `LICENSE` y `NOTICE` del repositorio principal, que pueden imponer avisos adicionales que deben revisarse antes de produccion.
- Riesgo de alucinacion no nulo: incluso con HHEM 0,20 %, el modelo sigue siendo generativo y requiere verificacion en aplicaciones criticas.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/abacusai/gemma-4-31B-it-faithful-GGUF
- Modelo principal (bf16, con DIAL): https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- Variante GGUF sin DIAL para comparacion: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Sitio de Abacus.AI (autor del DIAL): https://abacus.ai
- Modelo base original: google/gemma-4-31B-it (no se proporciona URL directa en la informacion disponible)
