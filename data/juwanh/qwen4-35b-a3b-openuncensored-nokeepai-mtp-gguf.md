# JuwanH/Qwen4-35B-A3B-OpenUncensored-nokeepai-MTP-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-nokeepai-MTP-GGUF es una cuantizacion GGUF en Q4_K_M del modelo Qwen4-35B-A3B de Qwen (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos), sobre el que se ha aplicado un finetune de ablation direccional (OpenUncensored) para reducir rechazos y, posteriormente, se le ha injertado un bloque de prediccion multi-token (MTP) procedente del modelo Unbound de nokeepai. El resultado es un unico fichero GGUF autocontenido (backbone + cabeza MTP) acompanado de una tabla de embeddings por capa (PLE) en IQ4_XS que el motor seppia carga por separado.

El trabajo del autor de este repositorio (JuwanH) es el injerto a nivel de GGUF de los 30 tensores del bloque MTP como `blk.40`, la reconstruccion de la cabecera del fichero y la medicion comparativa frente a otras cuatro cabezas MTP sobre el mismo backbone. Segun esas mediciones, esta configuracion es la mas rapida de las cinco probadas, especialmente en contextos largos (57,7 tok/s con prompt de 65,6K frente a 37,9-40,9 tok/s del resto), gracias a una tasa de aceptacion de 1,46 tokens por ronda.

Es relevante porque demuestra que se puede anadir decodificacion especulativa MTP a un GGUF ya cuantizado sin reentrenar, y porque las cifras se han medido en hardware de borde (Jetson Orin) con una ventana de contexto de 229.376 tokens, lo que lo hace interesante para despliegues locales con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con bloque MTP adicional (`blk.40`) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 229.376 tokens (configuracion medida con seppia) |
| Tipos de cuantizacion | Q4_K_M (backbone + MTP), IQ4_XS (tabla PLE) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 ficheros: modelo principal y PLE) |

## Arquitectura y entrenamiento

El backbone es Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos por token. Sobre ese backbone, OpenUncensored aplica un finetune de ablation direccional para reducir comportamientos de rechazo. El autor de este repositorio no reentrena nada: parte de una cuantizacion Q4_K_M con imatrix (origen exacto del build no trazado) y le injerta a nivel de fichero GGUF el bloque MTP de nokeepai Unbound, compuesto por 30 tensores (atencion, FFN de expertos MoE, experto compartido, gate, `eh_proj`, normas y cabeza compartida) que se anaden como `blk.40`, truncando la cola del fichero y reconstruyendo la cabecera. Las 30 regiones anadidas se verificaron por hash tras la escritura.

La innovacion tecnica principal es la decodificacion especulativa mediante prediccion multi-token (MTP): el bloque `blk.40` predice varios tokens por paso de decodificacion, que luego se aceptan o rechazan. La tabla PLE (per-layer embedding) en IQ4_XS es un fichero separado que seppia carga con `--ple-path` y no forma parte del drafter ni es un shard del modelo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en ninguna de las etapas.

## Capacidades

- Generacion de texto en ingles y chino.
- Razonamiento y generacion de codigo (capacidades heredadas del backbone Qwen4-35B-A3B; no se detallan en la model card).
- Decodificacion especulativa con MTP: 1,03-1,46 tokens aceptados por ronda segun la longitud del prompt.
- Contexto largo: hasta 229.376 tokens en la configuracion medida.
- Comportamiento "uncensored" (menos rechazos) por el finetune de ablation direccional.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en un Jetson Orin y procesa prompts de 25,6K tokens en 17,5 s y de 65,6K en 46 s, lo que permite asistentes con contexto muy largo en hardware embebido sin GPU de datacenter.
- Analisis de documentos extensos: con 229.376 tokens de ventana se pueden cargar contratos, manuales tecnicos o bases de codigo completas y hacer preguntas sobre ellos en una sola pasada, manteniendo velocidad de decodificacion alta (57,7 tok/s a 65,6K).
- Generacion de codigo asistida en local: el backbone Qwen4-35B-A3B es apto para generacion de codigo, y la cuantizacion Q4_K_M (22,4 GB) permite ejecutarlo en estaciones de trabajo con una sola GPU consumer de gama alta o en servidores con memoria unificada.
- Servidores de inferencia con throughput mejorado: la cabeza MTP acelera la decodificacion sin cambiar el backbone, por lo que se puede sustituir un GGUF Qwen4-35B-A3B estandar por este en un servidor seppia para ganar velocidad en contexto largo.
- Investigacion sobre decodificacion especulativa: el repositorio documenta cinco cabezas MTP con mediciones comparadas y condiciones reproducibles (temperatura 0, KV seal4, mismo prompt), lo que sirve como referencia metodologica para evaluar drafters.
- Aplicaciones en chino e ingles: el modelo soporta ambos idiomas, util para atencion al cliente o traduccion tecnica bilingue en despliegues locales.
- Prototipado de agentes con memoria extensa: la combinacion de contexto de 229K y decodificacion rapida reduce el coste de mantener historiales largos en bucles multi-paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica una comparativa de velocidad de decodificacion entre cinco cabezas MTP sobre el mismo backbone:

| Cabeza MTP | Prompt 39 tok, 300 gen (tok/s) | Prompt 25,6K, 200 gen (tok/s) | Prompt 65,6K, 200 gen (tok/s) | Tokens aceptados / ronda |
|---|---:|---:|---:|---|
| Heretic v3 (baseline) | 46,3 | 48,9 | 37,9 | 1,09 / 1,40 / 0,74 |
| ressl | 44,7 | 49,0 | 40,6 | 0,86 / 1,16 / 0,74 |
| AtomicChat | 40,5 | 43,7 | 40,9 | 0,72 / 0,99 / 0,69 |
| benthecarman | 47,4 | 54,4 | 39,2 | 1,09 / 1,43 / 0,64 |
| nokeepai (este repo) | 47,9 | 54,5 | 57,7 | 1,03 / 1,46 / 1,46 |

En decodificacion en caliente con nokeepai se midieron 65,5 / 69,6 / 68,5 tok/s en las mismas tres longitudes. Condiciones: mismo backbone y servidor, seppia con `--drafter mtp`, KV `seal4`, contexto 229.376, profundidad de draft por defecto, temperatura 0. Algunas ejecuciones de 65,6K se detuvieron antes (93-195 de 200 tokens generados); la fila de nokeepai completo los 200.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero principal Q4_K_M ocupa 22,4 GB y la tabla PLE IQ4_XS 11,5 GB, es decir, unos 34 GB en disco para ambos artefactos; en memoria hay que anadir la cache KV para el contexto configurado (229.376 tokens con KV `seal4`).
- GPU recomendadas: no se especifican en la model card; las mediciones se hicieron en un Jetson Orin (memoria unificada), lo que indica que el modelo esta pensado para hardware de borde con 32-64 GB de memoria.
- GPU consumer: no hay datos de consumo en RTX 4090 u otras; por tamano (22,4 GB de pesos) no cabe en GPUs de 16 GB y requiere al menos 24 GB solo para pesos, mas cache KV.
- Opciones de despliegue: el autor solo documenta seppia (`seppia serve ... --drafter mtp --ple-path ...`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: en Jetson Orin a 229.376 de contexto, un prompt de 25,6K hace prefill en 17,5 s y uno de 65,6K en 46 s; un prompt de 115K hace prefill en 83 s y decodifica a ~73 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B OpenUncensored + nokeepai MTP, Q4_K_M) | 35B totales / 3B activos (aprox.) | 229.376 | 47,9-57,7 tok/s en decodificacion segun longitud de prompt | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (aprox.) | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos (aprox.) | no disponible | no disponible | Apache-2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF | 35B totales / 3B activos (aprox.) | no disponible | no disponible | Apache-2.0 | Hugging Face (GGUF IQ4_XS) |

El resto de cabezas MTP comparadas en la tabla de rendimiento (Heretic v3, ressl, AtomicChat, benthecarman) no tienen ficha ni datos de parametros o contexto en la informacion proporcionada.

## Limitaciones y advertencias

- El finetune "uncensored" reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o danino; hay que aplicar filtros propios si se despliega en produccion.
- Riesgo de alucinacion: no hay datos especificos, pero es un comportamiento esperable en modelos de lenguaje cuantizados; la cuantizacion Q4_K_M introduce perdida adicional respecto al modelo en precision completa.
- Idiomas limitados a ingles y chino; no se garantiza un buen rendimiento en castellano.
- La procedencia exacta del build Q4_K_M del backbone no se pudo trazar a un re-upload concreto, lo que complica la reproducibilidad completa del linaje.
- La compatibilidad con motores distintos de seppia no esta documentada; el uso de la cabeza MTP y de la tabla PLE depende de ese motor.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y los derivados tienen sus propias condiciones que deben revisarse (enlace a la LICENSE en el README).
- El autor indica que algunas ejecuciones de 65,6K se detuvieron antes de completar los 200 tokens generados; el comportamiento en contextos muy largos puede ser irregular segun la configuracion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 15 de diciembre de 2026) sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JuwanH/Qwen4-35B-A3B-OpenUncensored-nokeepai-MTP-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Finetune OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo Unbound de nokeepai: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Web de nokeep: https://nokeep.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
