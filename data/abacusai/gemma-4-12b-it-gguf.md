# abacusai/gemma-4-12B-it-GGUF

## Resumen

`gemma-4-12B-it-GGUF` es la coleccion de pesos cuantizados en formato GGUF del modelo instructivo `google/gemma-4-12B-it`, publicada por Abacus.AI para su uso directo en llama.cpp, Ollama y LM Studio. El modelo base lo desarrolla Google y cuenta con 11.907.350.576 parametros (aproximadamente 12B). La conversion a GGUF la realiza Abacus.AI con llama.cpp (build b12969) sin modificar los pesos, generando artefactos con matriz de importancia (imatrix) para reducir la perdida de calidad en cuantizaciones de baja precision.

El repositorio publica cinco niveles de cuantizacion (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0), ademas de la matriz de importancia y un proyector multimodal en F32 (`mmproj`), lo que indica que el modelo base admite entrada de imagenes. Abacus.AI publica estos ficheros como referencia para sus propios modelos de la familia DIAL (Dynamic Inference-Time Activation Levels), de modo que puedan compararse base y variantes DIAL en el mismo nivel de cuantizacion y con las mismas herramientas.

Es relevante ahora porque permite ejecutar un modelo instructivo de 12B con ventana de contexto larga (la propia model card indica pruebas a 32.000 tokens) en hardware de consumo, incluyendo vision y tool calling, manteniendo la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Google "gemma-4-12B-it"; no se detalla arquitectura en la model card) |
| Parametros totales | 11.907.350.576 (~11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens segun los ejemplos y las tablas de memoria de la model card |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF) + imatrix |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con sujecion a la politica de usos prohibidos de Gemma referenciada por el modelo base) |
| Formato de pesos | GGUF (llama.cpp), mas proyector multimodal `mmproj-gemma-4-12B-it-F32.gguf` |

Ficheros publicados:

| Fichero | Cuantizacion | Tamano | VRAM a 32K de contexto |
|---|---|---:|---:|
| `gemma-4-12B-it-IQ4_XS.gguf` | IQ4_XS | 6,64 GB | 7,8 GiB |
| `gemma-4-12B-it-Q4_K_M.gguf` | Q4_K_M | 7,38 GB | 8,5 GiB |
| `gemma-4-12B-it-Q5_K_M.gguf` | Q5_K_M | 8,55 GB | 9,6 GiB |
| `gemma-4-12B-it-Q6_K.gguf` | Q6_K | 9,79 GB | 10,7 GiB |
| `gemma-4-12B-it-Q8_0.gguf` | Q8_0 | 12,67 GB | 13,4 GiB |
| `imatrix.gguf` | matriz de importancia | 0,01 GB | - |
| `mmproj-gemma-4-12B-it-F32.gguf` | proyector multimodal | 0,21 GB | - |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base mas alla de su identificacion como `google/gemma-4-12B-it` con 11.907.350.576 parametros. La model card de esta conversion no describe atencion, capas, datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica del modelo base en la informacion disponible.

El proceso de generacion de estos pesos si esta documentado: la conversion se realizo desde `google/gemma-4-12B-it` en la revision `43c9d014b231474fa7212dbb48a762566c2b255d` con llama.cpp b12969, aplicando una matriz de importancia (`imatrix.gguf`, incluida en el repositorio) para las cuantizaciones de baja precision. Cada fichero fue cargado en `llama-server` y verificado con peticiones de prueba que cubren modo pensamiento activado, modo pensamiento desactivado, una llamada a herramienta y una imagen. Las cifras de memoria GPU corresponden a un slot unico a 32.768 tokens de contexto, todas las capas en GPU y sin proyector.

## Capacidades

- Generacion de texto conversacional de tipo instructivo (`-it`).
- Razonamiento con modo pensamiento activable y desactivable: la model card indica que se probo el modelo con "thinking on" y "thinking off", lo que implica un modo de razonamiento configurable (etiquetas think en el modelo base).
- Soporte de tool calling / function calling: se verifica expresamente una llamada a herramienta en las pruebas de validacion.
- Capacidades multimodales de imagen: se distribuye el proyector `mmproj-gemma-4-12B-it-F32.gguf` (0,21 GB) y se probo una peticion con imagen.
- Contexto largo: los ejemplos y las tablas de memoria asumen 32.768 tokens.
- Compatibilidad con el ecosistema llama.cpp: uso de plantilla Jinja via `--jinja`, integracion en Ollama y LM Studio.
- Multilingue: no disponible (no se enumeran idiomas soportados).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo con GPU de consumo: con la cuantizacion Q4_K_M (7,38 GB) el modelo cabe en una GPU de 12-16 GB y ofrece hasta 32.768 tokens de contexto, suficiente para sesiones de chat largas sin salir del equipo.
- Atencion al cliente automatizada en local: las conversaciones multi-turno se benefician del contexto de 32K y de la plantilla Jinja compatible con llama-server, lo que permite servir la API tal cual la espera el bot sin traducir el formato.
- Automatizacion con herramientas: la verificacion explicita de tool calling permite integrar el modelo en un orquestador que ejecute acciones (consultas, escrituras) y devuelva resultados al modelo en un bucle agente.
- Analisis de documentos e imagenes: combinando el modelo con `mmproj-gemma-4-12B-it-F32.gguf`, se pueden procesar capturas, facturas o diagramas junto con texto en un mismo prompt.
- Prototipado de investigacion sobre cuantizacion: Abacus.AI publica estos ficheros como linea base para comparar con sus modelos DIAL (gemma-4-12B-it-faithful) en el mismo nivel de cuantizacion, ideal para medir el impacto de tecnicas de activacion dinamica frente al modelo sin modificar.
- Despliegue en entornos sin conexion (air-gapped): el formato GGUF con Ollama o llama.cpp funciona sin llamadas a servidores externos, adecuado para sectores con requisitos de confidencialidad de datos.
- Evaluacion de calidad de cuantizaciones: las cinco variantes permiten elegir el equilibrio entre memoria (de 6,64 GB a 12,67 GB) y fidelidad respecto al modelo original en FP/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (slot unico, 32K de contexto, todas las capas en GPU, sin proyector), segun la model card: 7,8 GiB (IQ4_XS), 8,5 GiB (Q4_K_M), 9,6 GiB (Q5_K_M), 10,7 GiB (Q6_K) y 13,4 GiB (Q8_0).
- GPUs recomendadas: no se especifican en la model card. Por los requisitos de VRAM, encajan tarjetas con 8-16 GB (por ejemplo, RTX 4080/4090 para Q5_K_M, Q6_K y Q8_0; tarjetas de 8 GB solo con IQ4_XS a contextos reducidos).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con IQ4_XS y contexto reducido; de forma comoda a partir de 12-16 GB con Q4_K_M o Q5_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf abacusai/gemma-4-12B-it-GGUF:Q4_K_M --jinja -c 32768`), Ollama (`ollama run hf.co/abacusai/gemma-4-12B-it-GGUF:Q4_K_M`) y LM Studio. La model card no menciona vLLM ni TGI, que no consumen GGUF directamente.
- Proyector multimodal: anadir `--mmproj mmproj-gemma-4-12B-it-F32.gguf` para entrada de imagenes (fichero adicional de 0,21 GB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No hay datos de benchmarks en la informacion disponible, por lo que la comparativa se limita a disponibilidad y formato.

| Modelo | Parametros | Contexto | Formato publicado aqui | Licencia | Notas |
|---|---|---|---|---|---|
| `abacusai/gemma-4-12B-it-GGUF` | 11,9B | 32.768 tokens | GGUF (5 niveles + imatrix + mmproj) | Apache 2.0 | Conversion sin modificar del modelo de Google |
| `google/gemma-4-12B-it` | 11,9B (mismos pesos) | no disponible en la documentacion de esta ficha | No disponible en esta ficha | Apache 2.0 | Original en pesos completos; requiere otra pasada de cuantizacion |
| `abacusai/gemma-4-12B-it-faithful` | no disponible | no disponible | No disponible en esta ficha | no disponible | Variante DIAL de Abacus.AI sobre el mismo base, pensada para comparacion lado a lado |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni datos de entrenamiento, por lo que no se puede evaluar la composicion del corpus ni sus sesgos asociados.
- Riesgo de alucinacion: no cuantificado; al ser un modelo instructivo de 12B, se espera el comportamiento estandar de este tamano, pero no hay evaluaciones publicadas en la informacion disponible.
- La model card no enumera los idiomas soportados; el rendimiento en idiomas distintos del ingles no esta garantizado.
- Licencia Apache 2.0, pero el uso esta sujeto tambien a la politica de usos prohibidos de Gemma referenciada por la model card del modelo base; revisar esa politica antes de desplegar en produccion.
- Los pesos son cuantizaciones con perdida (excepto Q8_0, que es de 8 bits). La fidelidad frente al modelo original no se ha medido en benchmarks en la informacion disponible.
- El proyector multimodal solo se incluye en F32 y es opcional; sin el, el modelo no procesa imagenes.
- Los datos de memoria corresponden a un unico slot y 32K de contexto; con batching concurrente o contextos mayores la VRAM necesaria crece.
- El repositorio no esta respaldado por Google (aviso explicito en la model card): es una conversion de terceros.
- Repositorio recien creado (29 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta: poca validacion externa acumulada.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/abacusai/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Variante DIAL relacionada: https://huggingface.co/abacusai/gemma-4-12B-it-faithful
- Abacus.AI: https://abacus.ai
- Repositorio de llama.cpp (formato GGUF y `llama-server`): no se proporciona enlace explicito en la informacion disponible.
- Papers y blogs: no disponible.
