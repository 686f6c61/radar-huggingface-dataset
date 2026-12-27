# byjameson/atom-zero-1.5b-instruction-v16-hard-s17

## Resumen

Atom Zero 1.5B instruction v16 hard-format adapter (s17) es un adaptador LoRA de instrucciones publicado por el usuario `byjameson` sobre el modelo base `byjameson/atom-zero-1.5b`, un modelo de generacion de texto de 1.500 millones de parametros. El adaptador esta especializado en el cumplimiento estricto de restricciones de formato en la respuesta: recuento exacto de palabras, respuestas de un unico entero, inicio con una palabra concreta, limites de longitud, claves JSON o palabras emparejadas.

No es un modelo autonomo ni una reclamacion de producto: el propio autor lo describe como un componente del pipeline verificador de reintentos acotados version 4.11.0, pensado para combinarse con un adaptador de formato (`atom-zero-1.5b-instruction-v14-s13`) y una capa de seguridad. El adaptador se entrena con LoRA de rango 32 y alpha 64 sobre un conjunto de 1.200 filas, en 400 pasos, con un unico acelerador gratuito Kaggle T4, y ocupa 147.770.496 bytes en el repositorio (0,1 GB).

Su relevancia es acotada pero concreta: sirve como pieza de un sistema de verificacion post-generacion que comprueba con un parser si la salida cumple la regla de formato solicitada, en lugar de confiar unicamente en el prompt de instruccion. La fecha de creacion del repositorio es el 12 de diciembre de 2026 y la ultima actualizacion el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal de texto; rango 32, alpha 64 |
| Parametros totales | 1,5B en el modelo base (adaptador LoRA de 147.770.496 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); libreria `peft` |
| Modelo base | byjameson/atom-zero-1.5b |
| Pipeline | text-generation |
| Tamano del repositorio | 0,1 GB |
| SHA-256 del adaptador | 055221fe6c320ee380c335520fe08ad5b8fb5e97b23f493de98846040f9860ec |
| Inicializacion / referencia KL | 4.8.0 v11b s23 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 acoplado al modelo base `byjameson/atom-zero-1.5b`, con inicializacion y referencia de divergencia KL tomadas de la version 4.8.0 v11b s23. El entrenamiento usa una mezcla de 1.200 filas de formato duro: 400 filas de `min_words`, 400 de `number_only` y 400 de `starts_with`, con 400 respuestas unicas por familia. Se ejecutaron 400 pasos con beta de KL de 0,2, semilla 17 y un unico Kaggle T4 gratuito.

No se documenta en la informacion disponible la arquitectura interna del modelo base (atencion, tipo de normalizacion, numero de capas o de cabezas), el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. La innovacion tecnica del enfoque no esta en el adaptador en si, sino en el pipeline que lo rodea: un verificador de formato que analiza la respuesta generada con un parser y reintenta de forma acotada si la regla no se cumple. El autor indica que el pipeline v18 prueba este adaptador para prompts `min_words`, `number_only` y `starts_with`, y tambien para cualquier prompt cuya regla parseada apruebe la respuesta. Ademas, el gate 4.10.0 anadio dos candidatos muestreados por adaptador sin ganar ninguna fila sobre decodificacion greedy en holdout46, por lo que la mejora procede del parser y del checker, no del escalado de inferencia.

## Capacidades

- Generacion de texto de instrucciones con restricciones de formato estrictas: recuento exacto de palabras, frases y vinetas, limites de palabras, claves JSON, palabra de inicio, palabras emparejadas y respuesta de un unico entero.
- Especializacion en tres familias de tarea: `min_words` (longitud minima), `number_only` (respuesta numerica unicamente) y `starts_with` (inicio con una palabra concreta).
- Integracion con el pipeline verificador `atomzero-verify-chat`, que comprueba con parser si la respuesta cumple la regla y reintenta de forma acotada.
- Capacidad de chat y ruta de seguridad: los prompts de chat recaen en la ruta base del 4.8.0; el adaptador no se usa como ruta de chat ni de seguridad.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor no reclama capacidades de seguridad general ni de ASI/RSI.
- Vision y audio: no disponible.

## Casos de uso

- Cumplimiento de longitud en resumenes: el adaptador esta entrenado para `min_words` y se usa cuando el sistema exige un numero minimo de palabras comprobado por el verificador antes de aceptar la respuesta.
- Respuestas aritmeticas de un unico entero: con `number_only` y un parser que valida que la salida sea un entero, se aplica en ejercicios de calculo, por ejemplo "What is 863 x 4? Enter the total as a single integer.".
- Respuestas con palabra de inicio obligatoria: encaja en plantillas de QA donde la respuesta debe empezar por un termino concreto, verificado tras la generacion.
- Claves JSON fijas en extraccion de datos: el pipeline contempla prompts con claves JSON obligatorias y comprueba la estructura de la salida antes de consumirla en un flujo posterior.
- Integracion en un pipeline de verificacion post-generacion: el uso recomendado es `atomzero-verify-chat` con `--format-adapter` y `--hard-adapter`, manteniendo activada la capa de seguridad en rutas compartidas.
- Generacion de vinetas con recuento exacto: util en tareas de instruccion con numero exacto de vinetas o frases, donde el parser comprueba el recuento antes de devolver la respuesta al usuario.
- Evaluacion de investigacion sobre control de formato: el adaptador sirve como referencia reproducible (semilla 17, 400 pasos, T4) para medir la brecha entre cumplimiento de formato con instruccion simple y con verificacion externa.

## Benchmarks y rendimiento

| Evaluacion | Adaptador solo | Pipeline 4.11.0 completo |
|---|---|---|
| Formal holdout49 | 48/65 | 64/65 (targeted 24/25, unknown 5/5) |
| Formal holdout46 | 55/65 | 64/65 (targeted 25/25, unknown 5/5) |
| Formal holdout45 | 54/65 (targeted 24/25, unknown 4/5) | no seleccionado para el conjunto |
| Holdout42 | 55/65 | no disponible |

Desglose adicional del adaptador solo en holdout45: `min_words` 4/5, `number_only` 5/5, `starts_with` 5/5. En holdout42: `min_words` 5/5, `number_only` 4/5, `starts_with` 5/5. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 1,5B de parametros; en FP16 se situa aproximadamente en 3 GB de pesos, y en cuantizaciones de 8 y 4 bits bajaria a rangos de 1,5-2,5 GB, aunque la informacion disponible no documenta cuantizaciones soportadas ni requisitos medidos. Cifras orientativas, no verificadas por el autor.
- GPU recomendadas: el adaptador se entreno en una Kaggle T4, por lo que una T4 (16 GB) es el entorno minimo documentado; GPUs de clase A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, un modelo de 1,5B en FP16 cabe en GPUs consumer de 8 GB o mas en teoria; la informacion disponible no aporta mediciones concretas.
- Opciones de despliegue: `transformers` con `peft` (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`); el ecosistema `atomzero` via `pip install "atomzero[hf]==4.11.0"`; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom Zero 1.5B instruction v16 hard-s17 (este adaptador) | 1,5B base + LoRA rango 32 | no disponible | 48-55/65 en formato duro como adaptador solo; 64/65 integrado en pipeline | no disponible | Hugging Face (56 descargas, 1 like) |
| byjameson/atom-zero-1.5b-instruction-v14-s13 | 1,5B base + LoRA | no disponible | no disponible en la informacion | no disponible | Hugging Face, citado como adaptador de formato del pipeline |
| byjameson/atom-zero-1.5b | 1,5B | no disponible | no disponible | no disponible | Hugging Face, modelo base |
| Modelos comparables de 1,5B (p. ej. de la familia Llama o Qwen) | 1,5B | no disponible | no disponible | no disponible | no disponible en la informacion |

No se han aportado en la informacion datos de modelos externos comparables; la comparativa se limita a las variantes del mismo proyecto.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el adaptador crudo es inseguro sin la capa de seguridad y que no constituye una reclamacion de producto independiente.
- El adaptador por si solo no supera el gate de 58/65 y sus filas de guarda benigna son debiles: 15/24 en holdout45.
- Es un especialista de formato duro, no la ruta de chat ni de seguridad; los prompts de chat recaen en la ruta base del 4.8.0.
- No se reclama capacidad general de seguridad ni de ASI/RSI.
- Riesgo de alucinacion: no documentado; el pipeline mitigador se basa en verificacion con parser, no en correccion factual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia no esta disponible en la informacion, por lo que el uso comercial no puede darse por permitido sin consultar el repositorio.
- Contexto e idiomas: no documentados; no hay garantia de cumplimiento de formato fuera de los idiomas o tareas entrenados.
- En produccion conviene usar la CLI `atomzero-verify-chat` con los dos adaptadores (formato y duro) y la capa de seguridad activada; usar solo el adaptador sin verificador no reproduce los resultados reportados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v16-hard-s17
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Demo de document-QA: https://modelscope.cn/studios/byjameson/atomzerodemo
- Release v4.9.0: https://github.com/byjameson/atom-zero/releases/tag/v4.9.0
- Sitio del proyecto: https://byjameson.github.io/atom-zero/
- Paquete PyPI: https://pypi.org/project/atomzero/4.9.0/
- Soporte de computo: https://www.hessian.ai/ y https://lium.io/
