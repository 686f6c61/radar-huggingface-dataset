# Coldstack/anti-slop-editor-v2-9b

## Resumen

`anti-slop-editor-v2-9b` es un adaptador LoRA de tipo ColdCartridge publicado por Coldstack para el modelo base Qwen/Qwen3.5-9B. Su funcion no es la generacion generalista, sino la reescritura de borradores generados por IA para eliminar los llamados "AI tells" (giros cliche, plantillas, guiones largos, aperturas formulaicas) y convertirlos en prosa clara de registro cotidiano en ingles. Se distribuye como un unico fichero GGUF de 64,5 MB con 304 tensores y rango 16, pensado para cargarse sobre el modelo base alli donde este se ejecute.

El modelo cubre varios registros de escritura (correo laboral, Slack, redes sociales, ensayo) y aplica bloqueos explicitos: cero guiones largos, cero cliches de IA, bloqueo de backticks en codigo en linea y bloqueo de calificadores cientificos. Es relevante para equipos que producen texto asistido por IA a escala y necesitan que la salida no suene a maquina, manteniendo los hechos y las cifras intactos.

La licencia es Apache-2.0 con la etiqueta `commercial_safe: true`, y el autor declara certificacion de evaluacion propia (`coldstack-certified`) y un escaneo de seguridad estatico limpio. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el dato de parametros en safetensors (32.243.712) corresponde al adaptador, no al modelo base de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador); modelo base Qwen3.5-9B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base) |
| Tipos de cuantizacion | GGUF (adaptador); cuantizaciones del base no especificadas |
| Idiomas soportados | en |
| Licencia | Apache-2.0 (`commercial_safe: true`) |
| Formato de pesos | GGUF (`anti-slop-editor-v2-9b.adapter.gguf`, 64.508.320 bytes, 304 tensores, 5 claves de metadatos) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango 16 acoplado al modelo Qwen3.5-9B, empaquetado en formato GGUF para su uso con llama.cpp o con el servidor propietario `cold-serve`. El bundle firmado (`anti-slop-editor-v2-9b.cold.tar.gz`, 59.010.863 bytes) incluye manifiesto y revision, y el base esta fijado por `base_sha256` (`03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`), lo que permite verificar que el adaptador se aplica sobre la revision exacta del modelo base.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor si documenta el uso de un arnes de evaluacion propio (`eval_anti_slop_v2.py`) con conjuntos sellados de pasajes (`heldout_pairs`, 46 pasajes) y semillas fijas (`seed=42`, `seed=1042`), asi como un conjunto de objetivos de entrenamiento (`train_targets.jsonl`) que afecta a la reproducibilidad de una de las compuertas (ver limitaciones). La innovacion principal es la definicion de compuertas deterministas de estilo (9 gates) que el adaptador debe superar: bloqueo de backticks, bloqueo de calificadores cientificos, cero guiones largos, cero cliches, ausencia de preambulo y control de ritmo de frase.

## Capacidades

- Reescritura y edicion de texto en ingles para eliminar cliches y plantillas de IA.
- Escritura directa en registro humano en correo laboral, Slack, redes sociales y ensayo.
- Bloqueo de guiones largos (em dash) y de guiones medios espaciados.
- Bloqueo de backticks en codigo en linea (inline-code backtick lock).
- Bloqueo de calificadores cientificos (scientific qualifier lock).
- Conservacion exacta de cifras y hechos sin invencion (fact lock).
- Eliminacion de preambulos y aperturas formulaicas.
- Control de ritmo de frase mediante coeficiente de variacion (CV).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidad multilingue limitada al ingles (`en`).

## Casos de uso

- Edicion de correos laborales generados por IA: el adaptador reescribe el borrador en registro directo y elimina aperturas formulaicas, manteniendo las cifras y fechas exactas gracias al fact lock.
- Limpieza de mensajes de Slack y comunicacion interna: con el 95,6% de salidas dentro de la banda de longitud objetivo en el registro Slack, encaja en canales donde la brevedad es critica.
- Publicacion en redes sociales: el registro social mantiene el 91,4% de salidas en banda y reduce el tono promocional generico.
- Redaccion de ensayos y textos largos: util para eliminar cliches y antithesis retoricas, aunque requiere revision de longitud (ver limitaciones).
- Pipeline de post-procesado en CMS o herramientas de escritura: al ser un GGUF de 64,5 MB, se puede encadenar sobre la salida de otro modelo antes de publicar.
- Normalizacion de estilo en documentacion tecnica: el bloqueo de backticks y de calificadores cientificos evita que la reescritura rompa fragmentos de codigo o matices tecnicos.
- Control de calidad editorial automatizado: las compuertas de estilo se pueden usar como criterio de aceptacion en CI para textos generados.

## Benchmarks y rendimiento

Resultados del arnes `slop-index` (commit `6cc469b881efe5a3ed0c4b4becc6f420dfa7b237`, 112 escenarios x 5 muestras = 560 generaciones, `seed=1042`). Menos puntuacion significa menos "slop":

| Metrica (560 generaciones) | qwen3.5-9b-stock (#5/91) | anti-slop-editor-v1-9b (#7/91) | anti-slop-editor-v2-9b (#1/91) |
|---|---:|---:|---:|
| Overall Slop Score | 17,47 | 18,25 | **8,08** |
| Email | 19,39 | 21,04 | **11,97** |
| Essay | 13,44 | 15,33 | **6,25** |
| Slack | 16,82 | 16,47 | **5,63** |
| Social | 20,22 | 20,17 | **8,47** |
| AI Tells | 21,86 | 20,23 | **3,58** |
| Templating | 31,48 | 35,84 | **15,42** (#2/91) |
| Conciseness | 4,60 | 1,56 | **0,59** (#3/91) |
| Rhythm | 14,53 | 21,44 | 33,86 |

Resultados sobre el conjunto sellado de 46 pasajes (`seed=42`, `eval_anti_slop_v2.py`):

| Metrica (46 pasajes) | Qwen3.5-9B stock | anti-slop-editor-v2-9b |
|---|---:|---:|
| v1 6-gate all-pass | 8/46 (17,4%) | **43/46 (93,5%)** |
| v2 9-gate all-pass (con `--train-corpus`) | n/a | **38/46 (82,6%)** |
| v2 9-gate all-pass (sin `--train-corpus`) | n/a | **39/46 (84,8%)** |
| Gate 7: inline-code backtick lock | n/a | **100,0% (2/2)** |
| Gate 8: scientific qualifier lock | n/a | **100,0%** |
| Zero em-dashes (`em_per_1k`) | 82,6% (1,48/1k) | **100,0% (0,00/1k)** |
| Zero cliches de IA | 23,9% | **100,0%** |
| Reescritura concisa (`avg_len_ratio`) | 80,4% (0,780) | **100,0% (0,570)** |
| Fact lock (cifras exactas / cero inventadas) | 100,0% / 100,0% | **100,0% / 100,0%** |
| Zero antithesis crutches | 80,4% | **95,7%** |
| Sin preambulo / sin en-dashes espaciados / sin aperturas formulaicas | 100,0% / n/a / n/a | **100,0% / 100,0% / 100,0%** |
| Gate 9: ritmo de frase (`avg_rhythm_cv`) | n/a | **89,1% (CV 0,391)** |

## Requisitos de hardware

- El adaptador ocupa 64,5 MB en GGUF; el consumo real de VRAM lo determina el modelo base Qwen3.5-9B.
- Para el base de 9B en precision completa se requiere aproximadamente 18 GB de VRAM; en cuantizaciones de 8 bits baja a unos 9-10 GB y en 4 bits a unos 5-6 GB (estimaciones estandar para 9B, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues concurrentes; RTX 4090 (24 GB) permite el base en 8 o 16 bits; RTX 3090/4080 (16-24 GB) viable en cuantizaciones de 8 bits; GPUs de 8 GB solo con cuantizacion de 4 bits.
- Despliegue: llama.cpp y `cold-serve` segun el autor; vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anti-slop-editor-v2-9b | 32,2 M (adaptador) + base 9B | no disponible | Correccion de estilo anti-slop | Apache-2.0 | GGUF en Hugging Face |
| anti-slop-editor-v1-9b | adaptador sobre base 9B | no disponible | Correccion de estilo anti-slop | no disponible | Referenciado en la model card |
| Qwen3.5-9B stock | 9B | no disponible | Modelo generalista | no disponible | Modelo base |

No se dispone de datos de otros editores anti-slop comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no apto para castellano ni otros idiomas.
- En ensayos, la longitud media es de 200,1 palabras frente a la banda objetivo de 310-509; solo el 7,4% (10/135) cae dentro de banda y 125 quedan por debajo. Es el punto debil declarado por el propio autor.
- La compuerta de ritmo (Rhythm) empeora respecto al base (33,86 frente a 14,53) y frente a v1 (21,44); el autor no lo oculta pero conviene revisarlo en produccion.
- Reproducibilidad: con `--train-corpus` el resultado v2 9-gate baja a 38/46 (82,6%) porque un pasaje comparte una frase de leyenda de 8 palabras con el corpus de entrenamiento; sin esa bandera sube a 39/46 (84,8%).
- Riesgo de alucinacion: el fact lock declara 100% de conservacion de cifras en las pruebas, pero no hay garantia fuera del conjunto evaluado; conviene verificar datos criticos.
- Sesgos: no se documentan analisis de sesgo demografico ni de dominio.
- La certificacion `coldstack-certified` y el escaneo `STATUS: CLEAN` son emisiones del propio autor; no son auditorias independientes.
- El repositorio registra 0 descargas y 0 likes, sin ecosistema de validacion externo.
- El uso comercial esta permitido por Apache-2.0, pero el adaptador depende de la licencia y condiciones del modelo base Qwen3.5-9B, que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Coldstack/anti-slop-editor-v2-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Release v1.3.5: https://github.com/coldstack-dev/cold-cartridges/releases/tag/v1.3.5
- Homepage: https://coldstack.dev
- Arnes de evaluacion slop-index: https://github.com/hgaddipati1118/slop-index
