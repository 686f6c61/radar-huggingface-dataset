# fraQtl/Qwen3.8-27B-GGUF

## Resumen

fraQtl/Qwen3.8-27B-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B, desarrollado originalmente por el equipo Qwen y publicado bajo licencia Apache 2.0. El autor de esta version cuantizada, fraQtl, aplica una tecnica de redondeo ponderada por Hessiano (GPTQ) sobre el mapa de tipos Q4_0 de unsloth, manteniendo exactamente el mismo tamano de fichero (16.056.478.528 bytes) pero reduciendo la divergencia respecto al modelo original en bf16. El resultado es un fichero de 16,1 GB que preserva mejor el comportamiento del modelo base que la cuantizacion Q4_0 de referencia.

El modelo base cuenta con 27.320.697.856 parametros (27,3B) y esta disenado para generacion de texto conversacional, razonamiento y uso de herramientas (tool calling). La cuantizacion esta pensada para su uso con llama.cpp y entornos compatibles con GGUF, lo que permite ejecutar un modelo de 27B en hardware de consumo con requisitos de VRAM moderados.

La relevancia de esta ficha radica en su enfoque metodologico: en lugar de presentar una cuantizacion mas, el autor documenta con rigor estadistico (test de McNemar, intervalos de confianza, conjunto de validacion sellado) la fidelidad de su fichero respecto al original y frente a una alternativa establecida (unsloth Q4_0). No se dispone de informacion sobre la arquitectura interna del modelo base, los datos de entrenamiento ni los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del fichero | 16.056.478.528 bytes (16,1 GB) |
| SHA256 | c19ade1353f7fe3fe5d4f82da35746b5257e969e1a7ea4f96d7713ddb2039890 |
| Modelo base | Qwen/Qwen3.8-27B |
| Metodo de cuantizacion | GPTQ (redondeo ponderado por Hessiano) sobre mapa de tipos Q4_0 de unsloth |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base Qwen3.8-27B (tipo de transformer, atencion, numero de capas, dimensiones ocultas, contexto nativo) ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. El unico dato estructural confirmado es el numero total de parametros: 27.320.697.856.

Lo que si esta documentado es el proceso de cuantizacion aplicado por fraQtl. El autor sustituye el redondeo al vecino mas cercano (round-to-nearest) por un redondeo ponderado por Hessiano basado en GPTQ (Frantar et al., 2022), utilizando una matriz de importancia derivada de una mezcla de calibracion propia compuesta por conversaciones de chat y de uso de herramientas, renderizadas con la plantilla de chat original de Qwen. Todos los tensores se fijan al mapa de tipos Q4_0 de unsloth, de modo que el fichero resultante ocupa exactamente los mismos bytes que el comparador. La innovacion, por tanto, no esta en la arquitectura del modelo sino en la preservacion de su comportamiento tras la cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat propia de Qwen.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU-Pro con 12.032 preguntas).
- Tool calling / function calling: evaluado con BFCL v4 live (2.251 prompts en vivo), con un total de 1.756 respuestas correctas frente a 1.776 del original bf16.
- Modo "thinking" desactivable: las evaluaciones se realizaron con thinking off y respuesta por primera letra en MMLU-Pro.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible; el autor indica explicitamente que se trata de un modelo de texto ("Text model only").
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente, aunque el soporte de tool calling es un requisito habitual para flujos agenticos.

## Casos de uso

- Despliegue local de un modelo de 27B en estaciones de trabajo con GPU de consumo: el fichero Q4_0 de 16,1 GB permite ejecutar el modelo con llama.cpp en GPUs con 24 GB de VRAM (por ejemplo, RTX 3090 o RTX 4090), dejando margen para el contexto y el KV cache.
- Asistentes conversacionales multi-turno: el modelo base esta orientado a chat y esta evaluado en tareas de conocimiento general, por lo que es adecuado para atencion al cliente o asistentes internos donde se prioriza la fidelidad al comportamiento del modelo original.
- Pipelines de tool calling en produccion: al mantener un rendimiento a la par con el original en BFCL v4 live (1.756 frente a 1.776, diferencia dentro del margen preestablecido del 2 %), puede integrarse en sistemas que invocan APIs o funciones externas.
- Evaluacion y comparacion de tecnicas de cuantizacion: el repositorio documenta metodologia estadistica reproducible (McNemar, conjunto sellado), lo que lo convierte en una referencia util para investigadores que comparan esquemas de cuantizacion.
- Prototipado rapido en entornos sin GPU de datacenter: al ser GGUF compatible con llama.cpp, puede ejecutarse en CPU con RAM suficiente (16,1 GB de pesos mas overhead), aunque con latencia mayor.
- Base para ajuste fino o destilacion sobre un modelo cuantizado de referencia: util cuando se necesita un checkpoint compacto que preserve el comportamiento del original para tareas posteriores.
- Servicio de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` sugiere compatibilidad con infraestructura de endpoints de Hugging Face, aunque no se detalla en la informacion disponible.

## Benchmarks y rendimiento

Los datos de benchmark proceden de la model card del autor y comparan el fichero cuantizado con el original en bf16 y con la cuantizacion Q4_0 de unsloth.

MMLU-Pro (12.032 preguntas, thinking off, respuesta por primera letra):

| Fichero | Bytes | Respuestas cambiadas vs original (mitad par, sellada) | Cambiadas (todas) | Respuestas correctas rotas (todas) | Correctas (todas) |
|---|---|---|---|---|---|
| Original bf16 | — | — | — | — | 7.590 |
| unsloth Q4_0 | 16.056.478.688 | 789 | 1.555 | 473 | 7.475 |
| fraQtl Q4_0 (este repo) | 16.056.478.528 | 605 | 1.213 | 380 | 7.483 |

Contraste pareado frente a unsloth Q4_0 (McNemar exacto, bilateral): en la mitad par, 227 solo-nuestros frente a 411 solo-suyos, p = 3 × 10⁻¹³; en el total de preguntas, 477 frente a 819, p = 1,6 × 10⁻²¹. En respuestas correctas no hay diferencia significativa.

BFCL v4 live (bfcl-eval, 2.251 prompts en vivo, greedy, thinking off):

| Fichero | Total | Rotas vs original |
|---|---|---|
| Original bf16 | 1.776 | — |
| unsloth Q4_0 | 1.743 | 85 |
| fraQtl Q4_0 (este repo) | 1.756 | 64 |

Contraste pareado frente a unsloth Q4_0 (cota inferior unilateral al 95 %): total +13 [−7,1]; llamadas a herramientas con cota inferior −21,6 frente a un maximo permitido de −22,2 (nivel, dentro del margen); rechazos +22 [+6,6]. El autor califica el resultado como "de nivel" en tool calling, no como una mejora.

No se han publicado resultados de benchmarks de otros conjuntos (MMLU estandar, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,1 GB solo para los pesos en Q4_0; anadir el KV cache y overhead del runtime, lo que tipicamente exige entre 18 y 24 GB de VRAM para contextos moderados (estimacion, no medida por el autor; la model card indica "Not measured on device").
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para caber con contexto; A100 40 GB, H100 o L40S para despliegues con contextos largos o mayor concurrencia.
- Cabe en GPU de consumo: si, en GPUs de 24 GB; en GPUs de 16 GB seria necesario descargar capas a CPU o reducir contexto.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y otros runtimes compatibles con GGUF. vLLM y TGI no se mencionan en la informacion disponible para este fichero.
- Latencia y throughput estimados: no disponibles; el autor no realizo mediciones en dispositivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| fraQtl Qwen3.8-27B Q4_0 (este repo) | 27,3B | no disponible | Q4_0 (GPTQ) | Apache 2.0 | GGUF | 605 respuestas cambiadas en MMLU-Pro (mitad par); 1.756 en BFCL v4 live |
| unsloth Qwen3.8-27B Q4_0 | 27,3B | no disponible | Q4_0 | Apache 2.0 | GGUF | 789 respuestas cambiadas en MMLU-Pro (mitad par); 1.743 en BFCL v4 live |
| Qwen/Qwen3.8-27B (original) | 27,3B | no disponible | bf16 | Apache 2.0 | safetensors | Referencia: 7.590 correctas en MMLU-Pro; 1.776 en BFCL v4 live |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ha publicado un unico fichero Q4_0; no hay variantes Q5, Q8 ni otras cuantizaciones en este repositorio.
- El autor no ha medido el rendimiento en dispositivo ("Not measured on device"); los datos de VRAM y latencia son estimaciones.
- Modelo de texto unicamente; no soporta vision, audio ni otras modalidades.
- La evaluacion se limita a MMLU-Pro y BFCL v4 live; no hay datos de otros benchmarks ni de tareas de codigo o matematicas.
- El resultado en tool calling es "de nivel" respecto a unsloth Q4_0, no una mejora; la cota inferior del total (+13 [−7,1]) incluye valores negativos.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el soporte multilingue del modelo base en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen3.8-27B, ya que la cuantizacion hereda las obligaciones del original.
- La plantilla de chat utilizada en la calibracion es la de Qwen; un uso con otra plantilla puede degradar el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Referencia GPTQ (Frantar et al., 2022): https://arxiv.org/abs/2210.17323
- llama.cpp: https://github.com/ggerganov/llama.cpp
- BFCL (Berkeley Function Calling Leaderboard): https://gorilla.cs.berkeley.edu/leaderboard.html
- Imagen del repositorio: https://huggingface.co/fraQtl/Qwen3.8-27B-GGUF/resolve/main/Qwen3.8-27B-GGUF.png
