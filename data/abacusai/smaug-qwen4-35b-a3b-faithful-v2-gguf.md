# abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF

## Resumen

Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF es la version cuantizada en formato GGUF del modelo abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2, publicado por Abacus.AI. Se trata de un derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE, con 55.518.065.792 parametros en los metadatos del Hub y la denominacion 35B-A3B en el nombre, que sugiere unos 35.000 millones de parametros totales y unos 3.000 millones activos por token) al que se ha fusionado en los pesos un DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin necesidad de un fine-tune, un adaptador LoRA ni un system prompt.

El objetivo declarado es reducir la tasa de alucinacion: la model card reporta una caida de la tasa de alucinacion medida con HHEM sobre el conjunto publico de Vectara de 5,49% a 1,39%, sin copiar la fuente. Este repo aporta las cuantizaciones listas para llama.cpp, Ollama y LM Studio, junto con la matriz de importancia (imatrix), el proyector multimodal (mmproj) y cabezas de prediccion multi-token (MTP) para decodificacion especulativa.

Su relevancia practica es doble: por un lado, ofrece una via para desplegar en hardware de consumo un MoE que en bf16 rondaria los 111 GB, gracias a variantes desde IQ4_XS (31,02 GB) hasta Q8_0 (59,40 GB); por otro lado, ejemplifica la tecnica DIAL como alternativa ligera al post-entrenamiento clasico. El repo tiene, en el momento de la consulta, 0 descargas y 0 likes, y fue creado el 30 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen/Qwen4-35B-A3B (transformer con mezcla de expertos); detalle interno no disponible |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (nombre del modelo: 35B) |
| Parametros activos | No disponible (el sufijo A3B del nombre indica ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | No disponible de forma explicita; la model card mide memoria GPU a 32.768 tokens y el ejemplo de llama-server usa -c 32768 |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; cuantizacion con imatrix; MTP draft en Q4_K_M y Q8_0; proyector F16 |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (incluye imatrix.gguf, mmproj F16 y ficheros MTP) |

Tamano de los ficheros y memoria GPU estimada por el autor (un slot, contexto de 32.768 tokens, todas las capas en GPU, sin proyector):

| Fichero | Cuantizacion | Tamano | VRAM a 32K |
|---|---|---:|---:|
| IQ4_XS | IQ4_XS | 31,02 GB | 19,5 GiB |
| Q4_K_M | Q4_K_M | 36,01 GB | 21,8 GiB |
| Q5_K_M | Q5_K_M | 40,84 GB | 25,0 GiB |
| Q6_K | Q6_K | 51,01 GB | 28,5 GiB |
| Q8_0 | Q8_0 | 59,40 GB | 36,2 GiB |
| imatrix.gguf | matriz de importancia | 0,39 GB | - |
| mmproj F16 | proyector multimodal | 0,90 GB | - |
| mtp Q4_K_M | borrador MTP | 1,29 GB | - |
| mtp Q8_0 | borrador MTP | 2,02 GB | - |

El tamano total del repositorio es de 222,9 GB.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos (MoE) de Qwen. Sobre ese base, Abacus.AI aplica DIAL (Dynamic Inference-Time Activation Levels): un conjunto pequeno de niveles de activacion que se fusiona en los pesos y altera la distribucion de respuestas del modelo en tiempo de inferencia, sin reentrenamiento, sin adaptadores y sin instrucciones en el prompt de sistema. El repo GGUF no detalla el numero de capas, el numero de expertos, la dimension oculta ni el esquema de atencion; esos datos corresponden al modelo Qwen original y no aparecen en la informacion disponible.

No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. Si se documenta el uso de una matriz de importancia (imatrix.gguf) generada con llama.cpp para cuantizar, lo que suele mejorar la fidelidad de las cuantizaciones de baja precision. El repo incluye asimismo una cabeza de prediccion multi-token (MTP) reutilizable como modelo borrador para decodificacion especulativa, y un proyector multimodal F16 que habilita entrada de imagenes. Los pesos se construyeron con llama.cpp b12969 a partir de los pesos bf16 del repositorio principal, y el autor indica que todos los ficheros fueron cargados en llama-server y respondieron a peticiones de prueba (razonamiento activado, razonamiento desactivado, una llamada a herramienta y una imagen).

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas no especificados, con la plantilla de chat de Qwen y soporte de modo de razonamiento (etiquetas think), activable o desactivable mediante `enable_thinking`.
- Reduccion de alucinacion como caracteristica principal: el DIAL fusionado busca respuestas mas fieles a la evidencia, segun la metrica HHEM reportada.
- Soporte de tool calling / function calling: la model card menciona que se probo una llamada a herramienta en cada fichero GGUF; el ejemplo de llama-server usa `--jinja` para habilitar la plantilla de chat con herramientas.
- Capacidad multimodal de entrada de imagen al cargar el proyector `mmproj-...-F16.gguf`.
- Decodificacion especulativa mediante las cabezas MTP incluidas (`-md` en llama.cpp), orientada a reducir la latencia de generacion.
- Razonamiento multi-paso con modo de pensamiento, recomendandose desactivarlo para obtener los resultados de fidelidad publicados.
- Compatible con endpoints y flujos de llama.cpp, Ollama y LM Studio; etiquetado como `endpoints_compatible` en el Hub.

## Casos de uso

- Generacion aumentada por recuperacion (RAG) con baja tasa de alucinacion: el caso principal del modelo, ya que el DIAL reduce la probabilidad de afirmar contenido no presente en el contexto recuperado. Apto para asistentes documentales, soporte interno y resumenes verificables donde una cita incorrecta tiene coste alto.
- Atencion al cliente automatizada: conversaciones multi-turno con 32K tokens de contexto permiten mantener historial, politicas y datos de pedido en una sola ventana; el despliegue con Ollama o llama-server simplifica la integracion en backends existentes.
- Analisis de documentos con imagenes: con el proyector mmproj se pueden procesar capturas, escaneos o diagramas junto con texto, por ejemplo para extraer datos de facturas o revisar formularios.
- Agentes con uso de herramientas: el soporte de function calling y la decodificacion rapida con MTP encajan en flujos de agente que encadenan busquedas, consultas a API y sintesis final.
- Asistente de codigo y revision de parches: el modelo puede generar y explicar codigo, y su ventana de contexto permite cargar varios ficheros; util en revisiones de PR o explicacion de errores de compilacion.
- Resumen fiel de actas y transcripciones: al penalizar contenido no respaldado, es adecuado para condensar reuniones o informes largos sin introducir datos ficticios.
- Evaluacion comparativa de cuantizaciones: el repo incluye el modelo base sin DIAL en abacusai/Qwen4-35B-A3B-GGUF para comparar lado a lado el efecto de la tecnica DIAL en igualdad de cuantizacion.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB usando IQ4_XS o Q4_K_M a 32K de contexto, con el modelo completo en GPU.

## Benchmarks y rendimiento

Unico dato publicado en la informacion disponible:

| Metrica | Valor | Conjunto | Notas |
|---|---:|---|---|
| Tasa de alucinacion HHEM | 5,49% -> 1,39% | Conjunto publico de Vectara | Medido sobre pesos bf16 del repo principal, no sobre los GGUF; razonamiento desactivado |

El autor aclara que estas cifras se obtuvieron en sus propias ejecuciones con los pesos bf16, y que los ficheros cuantizados pueden comportarse de forma ligeramente distinta. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras pruebas estandar.

## Requisitos de hardware

- VRAM estimada por el autor para un slot, contexto de 32.768 tokens, todas las capas en GPU y sin proyector: 19,5 GiB (IQ4_XS), 21,8 GiB (Q4_K_M), 25,0 GiB (Q5_K_M), 28,5 GiB (Q6_K) y 36,2 GiB (Q8_0). Sumar unos 0,9 GB si se carga el proyector de imagen y hasta 2 GB si se usa una cabeza MTP.
- GPU recomendadas: IQ4_XS y Q4_K_M caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con el contexto indicado. Q5_K_M requiere 32 GB o mas (RTX 5090 de 32 GB, A6000 de 48 GB). Q6_K y Q8_0 encajan en A100 40/80 GB, H100 80 GB y A6000 48 GB.
- Modelos por encima de 24 GB no caben en GPUs consumer de 16 GB; en esas tarjetas habria que reducir contexto o descargar capas a CPU, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (`ollama run hf.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF:Q4_K_M`), LM Studio y cualquier runtime compatible con GGUF. Para servir en produccion con mayor throughput, llama.cpp con `--jinja` y, si se requiere, MTP con `-md`; vLLM y TGI no soportan GGUF de forma nativa segun la informacion disponible.
- Latencia y throughput: no disponible. El autor solo indica cualitativamente que las cabezas MTP aceleran la decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF | 55.518.065.792 totales (metadatos); ~3B activos segun nombre | 32K en el ejemplo de despliegue | HHEM 1,39% (bf16, ejecuciones del autor) | apache-2.0 | GGUF en Hugging Face, 0 descargas y 0 likes |
| Smaug-Qwen4-35B-A3B-Faithful-v2 (bf16) | 55.518.065.792 totales | No disponible | HHEM 1,39% (referencia de la metrica) | apache-2.0 | Repo principal en Hugging Face |
| Qwen4-35B-A3B (abacusai/Qwen4-35B-A3B-GGUF) | Same base, sin DIAL | No disponible | HHEM 5,49% sin DIAL | apache-2.0 | Repo de comparacion en Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables (no hay datos de Qwen4 nativo ni de otros MoE de 30-60B) para construir una comparativa externa mas amplia.

## Limitaciones y advertencias

- Las cifras de HHEM se midieron sobre bf16, no sobre las cuantizaciones GGUF presentes en este repo; el comportamiento real con IQ4_XS o Q4_K_M puede diferir.
- Los resultados publicados corresponden a razonamiento desactivado (`"enable_thinking": false`); con el modo de pensamiento activo la tasa de alucinacion no esta medida en la informacion disponible.
- No se documentan idiomas soportados ni sesgos conocidos; no hay garantia de rendimiento en castellano.
- Al ser un derivado con DIAL fusionado, el comportamiento puede desviarse del Qwen4 original en tareas distintas de la fidelidad factual; conviene validar el modelo en el dominio propio.
- La reduccion de alucinacion no elimina el riesgo de error: un 1,39% de tasa HHEM sigue implicando afirmaciones no respaldadas en casos concretos.
- Requiere un runtime con soporte de plantilla de chat Jinja y de la plantilla de Qwen; en runtimes sin `--jinja` el tool calling puede fallar.
- El repositorio ocupa 222,9 GB; descargar solo el fichero de cuantizacion deseado requiere seleccion de archivos individuales.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de aviso de licencia y NOTICE (el autor remite a `LICENSE` y `NOTICE` del repo principal).
- El modelo no tiene todavia adopcion medible en el Hub (0 descargas), por lo que no acompana aun de evidencia de la comunidad.

## Enlaces

- Repo GGUF: https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2-GGUF
- Modelo principal (bf16): https://huggingface.co/abacusai/Smaug-Qwen4-35B-A3B-Faithful-v2
- Repo base cuantizado para comparacion: https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abacus.AI: https://abacus.ai
- Otros enlaces (paper de DIAL, blog, demo): no disponibles en la informacion proporcionada
