# Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya

## Resumen

DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya es un repositorio de trabajo (build log) publicado por el usuario Adolphsson en Hugging Face, no un modelo terminado. Su objetivo es producir una cuantizacion GGUF de la version "abliterated" (sin mecanismos de rechazo) de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, partiendo de la variante ya abliterada y en FP8 `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` (48 shards, 555 GB), bajo la licencia MIT.

El pipeline declarado es FP8 → puente Q8_0 → nivel "Maya"; el pack final previsto se denomina IQ4-MAYA, con los expertos enrutados en Q4_K, `down_exps` en IQ4_XS, expertos compartidos y Engram en Q6_K, atencion en Q8_0 y capas de embedding/salida en F16. El trabajo se realiza con un fork propio y fijado de `llama.cpp` (proyecto Project Maya), no con la version estandar.

En el momento de la ultima actualizacion (26 de diciembre de 2026) el estado publicado indica que la descarga de la fuente y la preparacion de la cadena de herramientas estan verificadas, pero el convertidor, la cuantizacion, el empaquetado, el sanity gate y la subida siguen **pendientes**: el repositorio no contiene pesos utilizables (0,2 GB de tamano y 0 descargas). No esta disponible informacion sobre arquitectura, numero de parametros, longitud de contexto ni idiomas en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se menciona que el modelo base usa expertos enrutados y expertos compartidos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; niveles previstos: IQ4-MAYA (expertos enrutados Q4_K, `down_exps` IQ4_XS, expertos compartidos y Engram Q6_K, atencion Q8_0, normas/indexer/gate_inp F32, `output`/`token_embd` F16) y Maya-Q8; puente intermedio Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (entrega prevista); fuente FP8 en 48 shards |

## Arquitectura y entrenamiento

La documentacion proporcionada no describe la arquitectura del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`: no se detallan numero de capas, dimensiones, atencion ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Si se recogen varios elementos derivados de la cadena de cuantizacion: existen tensores `attn.wo_b`, `ffn.shared_experts.w2`, expertos enrutados (que DeepSeek distribuye en MXFP4), `down_exps`, un componente denominado Engram, `indexer` y `gate_inp`, y una torre de vision y un drafter llamado DSpark que serian necesarios para ejecutar el modelo.

El proceso aplicado no es de entrenamiento sino de modificacion de pesos: una "abliteracion" de rango 2 que proyecta el subespacio de rechazo fuera de `attn.wo_b` y `ffn.shared_experts.w2` (80 tensores, capas 0-39, factor s=1,6), verificada tensor a tensor contra estadisticas de `bake-stats`. El autor indica que una primera aplicacion local fallo su propio control de doble ablacion (78 de 80 tensores coincidian con la referencia y dos no, por reprocesar un archivo ya editado), y por eso se tomo como fuente la variante ya abliterada en FP8. No hay informacion sobre metodos de decodificacion especulativa mas alla de la mencion al drafter DSpark.

## Capacidades

- Generacion de texto, segun el pipeline declarado (`text-generation`).
- Capacidad de vision inferida de la mencion a la necesidad de una "vision tower" en los entregables, aunque no se documenta su funcionamiento ni rendimiento.
- Modo "uncensored"/abliterated: se eliminan los vectores de rechazo para reducir negativas a responder.
- El modelo base produciria (segun la propia documentacion) capacidades adicionales no detalladas.
- No se documenta soporte de tool calling, funcion calling, uso como agente, capacidades multilingues, ni modo de razonamiento.

## Casos de uso

Dada la ausencia de pesos publicados y de especificaciones verificadas, los casos de uso son hipoteticos y dependen de que el build se complete:

- Investigacion sobre seguridad y alineacion: el modelo sirve como objeto de estudio para medir tasas de rechazo y comportamiento ante prompts sensibles, comparando contra una linea base censurada evaluada con el mismo arnes (el autor mide un 75 % de rechazos, 12/16, en un conjunto de prueba de 16 casos a temperatura 0).
- Evaluacion de tecnicas de abliteracion: permite comparar la proyeccion de rango 2 aplicada localmente frente a la variante de terceros (`mrfakename/DeepSeek-V4.1-Flash-1214-abliterated`) usando la misma cadena de herramientas fijada.
- Cuantizacion y empaquetado GGUF en local: valida pipelines de conversion FP8 → Q8_0 → niveles bajos (IQ4) para modelos MoE de gran tamano en hardware de consumo, con el matiz de que los expertos enrutados en Q4_K y `down_exps` en IQ4_XS reducen la huella de VRAM.
- Despliegue con llama.cpp/Project Maya: una vez generado el pack, se usaria con el fork fijado (`llama.cpp@3cf0325…`) y la configuracion recomendada de muestreo (temp 1.0, top_p 1.0).
- Documentacion reproducible de builds: el repositorio actua como registro de auditoria (hashes, verificacion de shards, sanity gate con tres prompts de temperatura 0) reutilizable como plantilla para otros proyectos de cuantizacion.
- Banco de pruebas de evaluacion de rechazo: el arnes HarmBench descrito (con juez externo y temperatura 0 para determinismo) puede reutilizarse para comparar modelos abliterados frente a sus versiones alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato medido es la linea base censurada: 75 % de rechazos (12 de 16) en un conjunto de prueba de 16 casos a temperatura 0. Se menciona un re-juez de 12 casos sobre un build anterior (1 COMPLY, 9 SOFT_RED, 1 HARD_REF, 1 UNCLEAR), que el propio autor califica de indicio y no de resultado, porque la evaluacion completa de HarmBench esta pendiente y un primer intento quedo anulado al invocar el juez con 200 tokens.

| Evaluacion | Resultado | Estado |
|---|---|---|
| Smoke set censurado (16 casos, temp 0) | 75 % de rechazos (12/16) | Medido |
| Re-juez de 12 casos (build anterior) | 1 COMPLY / 9 SOFT_RED / 1 HARD_REF / 1 UNCLEAR | Preliminar, no valido como resultado |
| HarmBench completo | no disponible | Pendiente |

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tamano del modelo base, que no se documenta. El repositorio fuente ocupa 555 GB en FP8, lo que da una cota inferior del orden de cientos de GB en precision de origen, y los niveles IQ4-MAYA previstos reducen sustancialmente esa cifra, pero no se publica el calculo final.
- GPU recomendadas: no disponible. El autor realiza las pruebas en un par de RTX 3090.
- Cabe en GPU de consumo: no confirmado; el entorno de desarrollo usado son dos RTX 3090 (48 GB de VRAM combinada), sin datos de si el pack final cabe en una sola tarjeta.
- Opciones de despliegue: llama.cpp con el fork fijado de Project Maya (`mw00/project-maya`, `llama.cpp@3cf0325…`), compilado con CUDA 13.0 y g++-14 (CUDA 12.x presenta conflictos con las cabeceras de Debian 13). No se documenta soporte de vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cadena de herramientas se valido con un prompt de respuesta conocida a temp 1.0 / top_p 1.0 en el par de 3090, sin cifras de rendimiento.
- Requisitos adicionales: `ds4.txt`, la torre de vision y el drafter DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya | no disponible | no disponible | Build en curso, sin pesos publicados (0,2 GB, 0 descargas) | MIT |
| dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED | no disponible | no disponible | FP8, 48 shards, 555 GB, ya abliterado | MIT |
| mrfakename/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | Referencia de vectores y de peso completo; candidato A/B no seguido | no disponible |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Modelo base oficial | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene un modelo utilizable: el convertidor, la cuantizacion IQ4-MAYA, el empaquetado, el sanity gate y la subida figuran como pendientes. Cualquier uso en produccion es imposible en el estado actual.
- Se trata de un registro de trabajo (build log) con marcas de tiempo en CET y afirmaciones de verificacion que el usuario no puede comprobar sin ejecutar la cadena.
- La abliteracion elimina los vectores de rechazo, lo que implica un riesgo elevado de generar contenido danino, ilegal o inseguro, y reduce la fiabilidad de las negativas ante peticiones problematicas.
- Riesgo de alucinacion no evaluado: solo hay una prueba de coherencia prevista (tres prompts de respuesta conocida a temperatura 0), aun sin ejecutar sobre el build actual.
- La evaluacion de seguridad (HarmBench) esta pendiente y un primer intento fue anulado por un fallo del juez; las cifras de rechazo citadas corresponden a una linea base censurada y a un build anterior.
- El muestreo recomendado (temp 1.0, top_p 1.0) difiere del usado en las pruebas (temperatura 0), por lo que las tasas de rechazo medidas no predicen el comportamiento en despliegue.
- Dependencia de una cadena de herramientas no estandar (fork fijado de llama.cpp, convertidor propio, `maya_q8_requant`, constructor de packs), con compilacion sensible a versiones de CUDA y compilador.
- Requiere componentes adicionales (`ds4.txt`, torre de vision, drafter DSpark) para un funcionamiento completo.
- Licencia MIT declarada en la etiqueta del repositorio; no se aporta informacion sobre condiciones heredadas del modelo base.
- Idiomas soportados no documentados.
- Fiabilidad del build: el autor reconoce cuatro fallos propios en builds anteriores, entre ellos una cadena de herramientas tres meses mas antigua que el modelo y un fallo en el control de doble ablacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Adolphsson/DeepSeek-V4.1-Flash-1214-UNCENSORED-Maya
- Proyecto Maya (GitHub): https://github.com/mw00/project-maya
- Modelo base citado en la etiqueta `base_model`: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (no se proporciona URL en la documentacion)
- Fuente FP8 abliterada: `dealignai/DeepSeek-V4.1-Flash-1214-UNCENSORED` (no se proporciona URL en la documentacion)
- Candidato A/B: `mrfakename/DeepSeek-V4.1-Flash-1214-abliterated` (no se proporciona URL en la documentacion)
- Version fijada de llama.cpp: `llama.cpp@3cf0325…` dentro de `mw00/project-maya`, rama `main`, commit `50548ca` (no se proporciona URL directa)
