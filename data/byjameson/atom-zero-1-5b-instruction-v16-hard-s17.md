# byjameson/atom-zero-1.5b-instruction-v16-hard-s17

## Resumen

Atom Zero 1.5B instruction v16 hard-format (s17) es un adaptador LoRA publicado por el usuario byjameson sobre el modelo base byjameson/atom-zero-1.5b. No es un modelo independiente, sino un componente especializado del pipeline de verificacion v4.11.0 (verificador con reintentos acotados) del proyecto Atom Zero. Su funcion concreta es forzar el cumplimiento de restricciones de formato estrictas: conteos exactos de palabras, frases o vinetas, limites de palabras, claves JSON, palabras de inicio, palabras emparejadas y respuestas de un unico entero.

El adaptador se entrena con una mezcla de 1.200 filas de formato duro (400 de cada familia: min_words, number_only y starts_with, con 400 respuestas unicas por familia) durante 400 pasos, con beta KL de 0.2 y semilla 17, sobre una unica GPU Kaggle T4. Segun la model card, el adaptador por si solo no supera el umbral de calidad de 58/65 y sus filas de guarda benignas son debiles (15/24 en holdout45); se concibe explicitamente como una pieza de un conjunto guiado por verificador, no como un producto autonomo ni como una afirmacion de seguridad general.

Su relevancia actual es limitada pero ilustrativa: muestra un patron de ingenieria poco comun en Hugging Face, el de adaptadores especializados en restricciones verificables por parser, integrados en un pipeline que selecciona y valida respuestas. El repositorio es pequeno (0,1 GB) y tiene 37 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer causal de 1,5B; arquitectura detallada del base no disponible |
| Parametros totales | No disponible para el base; LoRA de rango 32 y alpha 64 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); tamano del adaptador: 147.770.496 bytes |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 64 (147.770.496 bytes, SHA-256 `055221fe6c320ee380c335520fe08ad5b8fb5e97b23f493de98846040f9860ec`) montado sobre byjameson/atom-zero-1.5b. La inicializacion y la referencia KL corresponden a la version 4.8.0 v11b s23. El entrenamiento se realizo sobre una mezcla de 1.200 filas de formato duro, con 400 ejemplos por cada una de las tres familias (min_words, number_only, starts_with) y 400 respuestas unicas por familia, durante 400 pasos con beta KL de 0.2 y semilla 17, en una sola GPU Kaggle T4. No se detalla la arquitectura interna del modelo base (tipo de atencion, posicionamiento, datos de preentrenamiento), por lo que no hay informacion sobre innovaciones como decodificacion especulativa o atencion lineal.

La innovacion tecnica del conjunto no reside en el adaptador en si, sino en el pipeline que lo rodea: el verificador v18 intenta este adaptador para prompts de min_words, number_only y starts_with (y cualquier prompt cuya regla parseada pase la respuesta), validando la salida con un parser/checker antes de aceptarla. La model card indica que la ganancia proviene del pipeline de parser y verificacion, no del escalado de inferencia, y que anadir dos candidatos muestreados por adaptador no aporto ninguna fila adicional sobre la decodificacion greedy en holdout46.

## Capacidades

- Generacion de texto con restricciones de formato verificables: conteo exacto de palabras, frases y vinetas, limites de palabras, claves JSON, palabra de inicio, palabras emparejadas y respuesta de un unico entero.
- Especializacion en tres familias de tarea: min_words, number_only y starts_with.
- Integracion con un pipeline de verificacion (atomzero-verify-chat) que parsea la regla del prompt y comprueba la respuesta.
- Aritmetica basica en el contexto de number_only (el ejemplo de la model card pide el resultado de 863 x 4 como entero).
- No es la ruta de chat ni de seguridad del sistema: los prompts de chat recaen en la ruta base 4.8.0.
- Soporte de tool calling, agentes, vision, audio, modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Cumplimiento de limites de longitud en generacion de contenido: el adaptador fuerza respuestas de un numero exacto de palabras o con un limite maximo, util para campos de formulario, metaetiquetas SEO o descripciones con restriccion de caracteres en los que un parser posterior valida el resultado.
- Respuestas numericas de un solo entero: en pipelines de evaluacion automatica o cuestionarios, el adaptador devuelve unicamente el entero solicitado, evitando texto explicativo que rompa el parseo.
- Formato JSON con claves fijas: para integraciones con APIs o sistemas de registro donde la salida debe contener exactamente las claves pedidas y ser parseable sin postprocesado.
- Control de palabra inicial: generacion de titulares, etiquetas o respuestas que deben empezar por una palabra concreta, por ejemplo en plantillas de correo o categorizacion.
- Tareas de conteo y listas: produccion de listas con un numero exacto de vinetas o frases, adecuada para resumenes estructurados o checklists generados automaticamente.
- Componente de un ensemble guiado por verificador: dentro del pipeline v4.11.0, el adaptador se selecciona para filas de formato duro y se combina con otros adaptadores y con el checker, lo que permite elevar la tasa de acierto del conjunto (64/65 en holdout49 y holdout46) frente al adaptador aislado (48/65 y 55/65).
- Evaluacion de tecnicas de alineacion con KL: por su configuracion documentada (beta 0.2, 400 pasos, mezcla de 1.200 filas), sirve como caso reproducible para estudiar el efecto de la regularizacion KL en adaptadores de formato.

## Benchmarks y rendimiento

Los unicos resultados publicados son evaluaciones internas del pipeline sobre conjuntos de holdout propios, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Conjunto | Adaptador aislado | Pipeline 4.11.0 | Desglose |
|---|---|---|---|
| Holdout49 | 48/65 | 64/65 | targeted 24/25, unknown 5/5 |
| Holdout46 | 55/65 | 64/65 | targeted 25/25, unknown 5/5; el pipeline no selecciono este adaptador |
| Holdout45 | 54/65 | no disponible | targeted 24/25, unknown 4/5; min_words 4/5, number_only 5/5, starts_with 5/5; el pipeline lo selecciono en 2 filas |
| Holdout42 | 55/65 | no disponible | min_words 5/5, number_only 4/5, starts_with 5/5 |
| Filas de guarda benignas (h45) | 15/24 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador pesa 147.770.496 bytes (unos 0,14 GB) y se suma a los pesos del base de 1,5B. En fp16 el base ronda los 3 GB de pesos; en cuantizacion de 4 bits, del orden de 1 GB, aunque estos valores son estimaciones generales para un modelo de 1,5B y no cifras publicadas por el autor.
- GPU recomendadas: el autor entreno en una unica Kaggle T4, lo que indica que el adaptador se puede entrenar e inferir en GPU consumer de gama media.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 4-8 GB de VRAM en cuantizacion de 4 u 8 bits, aunque no hay mediciones publicadas.
- Opciones de despliegue: transformers con PEFT (ejemplo oficial con `PeftModel.from_pretrained`), y el CLI `atomzero-verify-chat` del paquete `atomzero[hf]==4.11.0`. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es un LoRA especializado en formato duro sobre un base de 1,5B de autoria propia (byjameson/atom-zero-1.5b), sin parametros de contexto, licencia ni benchmarks estandar publicados que permitan una comparacion rigurosa con alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Resultado en holdout propio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| atom-zero-1.5b-instruction-v16-hard-s17 | LoRA r32 sobre base 1,5B | No disponible | 48/65 a 55/65 aislado; 64/65 en pipeline | No disponible | Hugging Face (37 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El adaptador aislado no supera el umbral de calidad de 58/65 fijado por el autor; su rendimiento en filas de guarda benignas es debil (15/24 en holdout45).
- Es un componente de un ensemble guiado por verificador: usarlo sin la capa de seguridad y sin el pipeline de verificacion se considera inseguro segun la propia model card.
- No se reclama ninguna capacidad de seguridad general ni de tipo ASI/RSI.
- No es la ruta de chat ni de seguridad: los prompts conversacionales recaen en la ruta base 4.8.0.
- Licencia no disponible: no se puede confirmar si se permite uso comercial.
- Idiomas soportados no disponibles; el entrenamiento documentado se centra en tareas de formato en ingles ("What is 863 x 4? Enter the total as a single integer").
- Longitud de contexto no disponible, lo que impide planificar despliegues con prompts largos.
- Riesgo de alucinacion en contenido abierto: el adaptador esta entrenado para restricciones de formato, no para veracidad factual.
- Los benchmarks publicados son internos (holdouts propios de 65 filas) y no comparables con evaluaciones estandar; el tamano de muestra es pequeno.
- El pipeline no selecciono este adaptador en holdout46, lo que sugiere que su utilidad depende del conjunto de evaluacion y de la heuristica de seleccion.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v16-hard-s17
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Demo de QA sobre documentos (ModelScope): https://modelscope.cn/studios/byjameson/atomzerodemo
- Release v4.9.0 en GitHub: https://github.com/byjameson/atom-zero/releases/tag/v4.9.0
- Sitio del proyecto: https://byjameson.github.io/atom-zero/
- Paquete PyPI (atomzero 4.9.0): https://pypi.org/project/atomzero/4.9.0/
