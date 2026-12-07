# KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS

## Resumen

JUPITER-UNCENSORED-7B-TO-110B-PLUS es un repositorio de modelos GGUF publicados por el usuario KKartikos que agrupa tres checkpoints de distintos tamanos bajo una misma marca. No se trata de un modelo entrenado desde cero, sino de una recopilacion de derivados cuantizados de tres modelos base: Dolphin 2.2.1 Mistral-7B (7B, arquitectura llama), Gemma 3 27B IT en una variante ablacionada (27B, arquitectura gemma3) y un derivado de Ripple-65B-Preview (65B, arquitectura ricursive). Cada tamano se distribuye como un unico fichero GGUF independiente, pensado para ejecutarse con llama.cpp.

El interes del repositorio es practico: ofrece tres opciones de compromiso entre memoria y capacidad en un solo lugar, con instrucciones de descarga selectiva y un notebook que detecta el entorno (Colab, Kaggle o local) y planifica la memoria antes de cargar. El modelo base declarado con mayor numero de parametros reales en safetensors es el de 27B (27.009.346.304 parametros), lo que sugiere que el checkpoint de 27B es el que conserva pesos completos en el repositorio, mientras que los demas se distribuyen unicamente en formato cuantizado.

La relevancia de este repositorio es limitada y conviene contextualizarla: se trata de un agregado de terceros con muy baja adopcion (1 like, unas 3.494 descargas), sin model card tecnica detallada, sin benchmarks y con una licencia heredada por fichero que obliga a revisar los terminos de cada modelo upstream. No es un modelo recomendable como base de produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres variantes: llama (7B), gemma3 (27B), ricursive (65B) |
| Parametros totales | 27.009.346.304 (dato de safetensors, corresponde al checkpoint de 27B); 7B y 65B segun nomenclatura |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (7B), 131.072 tokens (27B), 2.097.152 tokens (65B), segun metadatos GGUF |
| Tipos de cuantizacion | GGUF cuantizado; niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | other / per-file-upstream-terms (terminos heredados de cada modelo upstream) |
| Formato de pesos | GGUF (llama-cpp) |

## Arquitectura y entrenamiento

El repositorio no documenta ningun entrenamiento propio. Cada checkpoint es un derivado cuantizado de un modelo upstream distinto, y la unica informacion disponible sobre su construccion es la linea de linaje declarada en los metadatos GGUF y en las model cards de origen: Dolphin 2.2.1 Mistral-7B para el 7B, Gemma 3 27B IT (en una variante ablacionada, es decir, con los mecanismos de rechazo atenuados) para el 27B, y Ripple-65B-Preview para el 65B.

No se especifican tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO o ajuste adicional por parte del publicador. La innovacion tecnica del repositorio es de empaquetado y ergonomia de uso (descarga selectiva por fichero, notebook con planificacion de memoria, comprobacion de integridad del tamano descargado), no de modelado. El checkpoint de 65B emplea una arquitectura etiquetada como `ricursive`, por lo que requiere una build de llama.cpp que la soporte; este es un requisito de compatibilidad relevante.

## Capacidades

- Generacion de texto conversacional multiturno, con plantilla de chat segun el modelo upstream correspondiente.
- Razonamiento y generacion de codigo heredados de los modelos base (Mistral-7B, Gemma 3 27B, Ripple-65B), sin evaluacion publicada en este repositorio.
- Ventanas de contexto largas en las variantes mayores: hasta 131.072 tokens en el 27B y hasta 2.097.152 tokens en el 65B segun metadatos GGUF (valores teoricos que dependen de la memoria disponible).
- Modo conversacional integrado en llama-cli mediante `-cnv` y en Python mediante `create_chat_completion`.
- Capacidades multimodales: no disponibles en el 7B; el 27B deriva de Gemma 3 27B IT, pero el repositorio no confirma soporte de vision en el fichero GGUF distribuido.
- Tool calling y function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Prototipado local rapido con el 7B: con 4,37 GB de fichero y unos 5,5 GB de memoria de planificacion, permite arrancar un chat funcional en portatiles con GPU consumer modesta o incluso en CPU, ideal para validar prompts antes de escalar.
- Despliegue en estaciones de trabajo con 24 GB de VRAM usando el 27B: sus 16,55 GB de fichero y ~20,7 GB de planificacion encajan en una RTX 4090 o A5000, ofreciendo mayor profundidad de razonamiento que el 7B para tareas de analisis de texto.
- Procesamiento de documentos largos con el 27B: su contexto declarado de 131.072 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada, siempre que la memoria lo permita.
- Experimentacion con contexto masivo en el 65B: los 2.097.152 tokens declarados en metadatos permiten probar escenarios de recuperacion en contextos muy largos en maquinas de alta memoria (~48,5 GB de planificacion), utiles para investigacion sobre atencion de largo alcance.
- Entornos educativos y de investigacion sobre alineacion y censura: la naturaleza "uncensored" y la variante ablacionada del 27B permiten estudiar el comportamiento de modelos con rechazo atenuado, comparandolo con sus versiones originales.
- Ejecucion en notebooks cloud (Colab, Kaggle): el notebook incluido detecta el entorno, informa de GPU y RAM libre y descarga solo el fichero elegido, lo que facilita sesiones de prueba sin montar infraestructura propia.
- Uso offline y privado: al ser GGUF ejecutable con llama.cpp en local, permite procesar datos sensibles sin enviarlos a una API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput medidas.

## Requisitos de hardware

- VRAM/RAM estimada (fichero + ~25 % de margen segun el autor): 7B ≈ 5,5 GB; 27B ≈ 20,7 GB; 65B ≈ 48,5 GB.
- GPU recomendadas: el 7B funciona en GPU consumer de 8 GB (RTX 3060 Ti, RTX 4060) o en CPU; el 27B encaja en 24 GB (RTX 4090, RTX 3090, A5000); el 65B requiere 48 GB o mas, lo que apunta a A100 80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: si, el 7B en 8 GB y el 27B en 24 GB; el 65B no en una sola GPU consumer.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp-python), y por compatibilidad de formato GGUF, herramientas derivadas como Ollama o servidores compatibles con llama.cpp; vLLM y TGI no estan documentados para estos ficheros.
- Latencia y throughput: no disponibles; dependen del hardware, del nivel de cuantizacion y de la longitud de contexto solicitada.
- Nota de compatibilidad: el fichero de 65B usa la arquitectura `ricursive`; verificar que la build de llama.cpp la soporta antes de descargar 38,80 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| JUPITER 7B (este repo) | 7B | 32.768 | GGUF | upstream por fichero | Derivado de Dolphin 2.2.1 Mistral-7B |
| Dolphin 2.2.1 Mistral-7B | 7B | 32.768 (tipico de Mistral-7B) | safetensors, GGUF | Apache 2.0 (upstream) | Modelo original sin censura, con card tecnica completa |
| JUPITER 27B (este repo) | 27B | 131.072 | GGUF | upstream por fichero | Derivado ablacionado de Gemma 3 27B IT |
| Gemma 3 27B IT | 27B | 131.072 | safetensors, GGUF | Gemma Terms of Use | Modelo oficial de Google con benchmarks publicados |
| JUPITER 65B (este repo) | 65B | 2.097.152 | GGUF | upstream por fichero | Derivado de Ripple-65B-Preview, arquitectura `ricursive` |

En todos los casos, los modelos upstream ofrecen documentacion tecnica, evaluaciones y terminos de licencia claros, ventajas que este repositorio agregado no aporta.

## Limitaciones y advertencias

- Ausencia total de benchmarks y de evaluacion propia: no hay evidencia publicada del rendimiento de estos checkpoints frente a sus originales.
- Licencia "per-file-upstream-terms": cada fichero hereda los terminos de su modelo de origen, que pueden diferir entre si y limitar el uso comercial; es obligatorio revisar la licencia de Dolphin 2.2.1 Mistral-7B, de Gemma 3 27B IT y de Ripple-65B-Preview antes de cualquier despliegue.
- Etiqueta "uncensored" y variante ablacionada en el 27B: mayor probabilidad de generar contenido sensible, ofensivo o inseguro; requiere filtros y supervision humana en cualquier aplicacion expuesta a usuarios.
- Riesgo de alucinacion no cuantificado: al no haber evaluaciones, no puede estimarse la fiabilidad factual, especialmente en el 65B con contextos de millones de tokens.
- Contextos maximos declarados en metadatos GGUF que no son practicos: 2.097.152 tokens en el 65B exigen memoria muy superior a la del propio fichero y degradan la calidad de atencion; deben tratarse como cotas teoricas.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en otros idiomas distintos del ingles.
- Repositorio de terceros con muy baja adopcion (1 like, ~3.494 descargas) y sin mantenimiento documentado; no hay historial de versiones ni issues resueltos que respalden su uso en produccion.
- El 65B depende de una arquitectura poco comun (`ricursive`) y puede no cargar en builds estandar de llama.cpp.
- El tamano de 60,1 GB del repositorio completo obliga a descargar ficheros selectivamente para no agotar el disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS
- Notebook incluido: https://huggingface.co/KKartikos/JUPITER-UNCENSORED-7B-TO-110B-PLUS/blob/main/notebook.ipynb
- Modelo base 7B (Dolphin 2.2.1 Mistral-7B): https://huggingface.co/dphn/dolphin-2.2.1-mistral-7b
- Modelo base 27B (Gemma 3 27B IT): https://huggingface.co/google/gemma-3-27b-it
- Modelo base 65B (Ripple-65B-Preview): https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- llama.cpp (runtime): https://github.com/ggml-org/llama.cpp
