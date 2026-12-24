# luisagreda-aidev/alana

## Resumen

ALANA (v0.1–v1.0) es una arquitectura cognitiva "sin pesos" (weightless) desarrollada por Luis Eduardo Agreda Gonzalez, investigador independiente afincado en Caracas (Venezuela). No es un transformer convencional con parametros entrenados por descenso de gradiente, sino un conjunto de circuitos discretos, tablas y hashing perfecto minimo que ejecutan modelos de lenguaje, razonamiento sobre estado del mundo mutable, sintesis de micro-programas y verificacion de alucinaciones con un coste declarado de 0 operaciones en coma flotante (0 FLOPs) y complejidad O(1) por turno.

El proyecto se distribuye como un repositorio Rust/WebAssembly que incluye un binario WASM de 242,3 KB ejecutable en navegador, un bundle congelado en espanol (`alana_es_demo.alana`, 38,02 MB), un shard enciclopedico en espanol (`kb.alana11`, 1,24 MB) y 93 teoremas Lean 4.36.0 certificados sin Mathlib ni axiomas `sorry`. Su relevancia actual radica en que propone una via alternativa a la inferencia neuronal para tareas de lenguaje y verificacion en entornos con recursos minimos, y en que publica artefactos criptograficamente bloqueados (manifiestos SHA-256) junto con las pruebas formales.

El autor describe dos modos de operacion: "Path A", puramente discreto y con 0 FLOPs, y "Path B", un sistema hibrido que combina ALANA con un modelo neuronal externo (Qwen2.5-0.5B en los experimentos) como verificador. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano total del repo de Hugging Face es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Circuitos discretos sin pesos (weightless neural networks) con hashing perfecto minimo, leave-one-block-out (LOBO) y seguimiento de estado del mundo; implementacion en Rust y WebAssembly |
| Parametros totales | No aplica / no disponible (modelo sin pesos; artefacto binario de 38,02 MB y WASM de 242,3 KB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (ejecucion en enteros, 0 FLOPs) |
| Idiomas soportados | es, en, de, ru, ja |
| Licencia | MIT |
| Formato de pesos | Artefactos propios `.alana` y `.alana11`, binario `.wasm` (wasm32-unknown-unknown); no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

ALANA no es un transformer, ni un MoE, ni un SSM: segun la model card es una arquitectura "weightless" de circuitos discretos que ejecuta inferencia en aritmetica entera pura, con generacion por muestreo ancestral entero y evaluacion BPB (bits por byte) en directo desde el binario WebAssembly. Los componentes citados incluyen un esquema de hashing perfecto minimo con 4 bytes por entrada y 100 % de ocupacion, un mecanismo de compresion basado en MPH-4B+IG, y una particionado tipo leave-one-block-out que el autor reporta como transicion de fase nítida (-1,63 BPB con B=2). La model card menciona tambien sintesis autonoma de micro-programas de 6 operaciones y simulacion en dos pasos, con descubrimiento autonomo de 34 verbos sin etiquetas de operacion.

No se detalla el numero de tokens de entrenamiento ni la composicion exacta del corpus en la informacion disponible; la unica referencia cuantitativa al respecto es el artefacto `kb.alana11`, descrito como un shard enciclopedico en espanol con 212 documentos reales de Wikipedia y guias (1,84 MB de RAM, carga en frio de 9,8 ms, `MAX_POSTINGS=64`). No se indica uso de RLHF, DPO ni tecnicas de ajuste por preferencias. La innovacion diferencial declarada es la verificacion formal de propiedades del sistema mediante 93 teoremas Lean 4.36.0 sin Mathlib ni `sorryAx`, respaldados por 10 manifiestos SHA-256 ("locks") que cubren 139 ficheros. El autor reporta tambien una puerta epistemica de marco de OOV con etiquetas de conocimiento ausente (no se usan etiquetas de razonamiento tipo think en la descripcion).

## Capacidades

- Generacion de texto y modelado de lenguaje a nivel de byte en espanol e ingles, con evaluacion BPB reportada.
- Razonamiento sobre estado del mundo mutable ("world-state tracking") y simulacion de escenarios tipo "what-if" y contrafactuales en dos pasos.
- Sintesis autonoma de micro-programas de hasta 6 operaciones sin etiquetas de operacion.
- Planificacion de discurso enciclopedico y respuesta extractiva sobre el shard de conocimiento en espanol.
- Mitigacion de alucinaciones mediante puerta epistemica OOV: rechazo o pregunta de aclaracion cuando la informacion no esta en el estado o la base.
- Verificacion de salidas de un modelo neuronal externo en el modo hibrido ("Path B"), con auditoria de corrupciones neuronales.
- Soporte multilingue declarado en cinco idiomas (es, en, de, ru, ja) a nivel de metadatos; la cobertura detallada por idioma no esta disponible.
- Ejecucion en navegador via WebAssembly (242,3 KB) y portabilidad a Rust sin dependencias.
- Propiedades certificadas formalmente en Lean 4 (93 teoremas), incluyendo la "copy-gate" del planificador Path A.
- No se mencionan capacidades de vision, audio, tool calling estructurado, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistencia en el navegador sin backend: el binario WASM de 242,3 KB permite desplegar un modelo de lenguaje y un planificador enciclopedico completamente en cliente con 0 FLOPs, adecuado para entornos con CPU limitada o sin acceso a GPU.
- Mitigacion de alucinaciones en pipelines LLM: la puerta epistemica OOV puede actuar como filtro previo o posterior a un modelo neuronal, detectando cuando una consulta exige informacion ausente en lugar de fabricar una respuesta; el autor reporta 0/1.200 alucinaciones en modo 0-turno.
- Verificacion de salidas neuronales en modo hibrido (Path B): uso como orquestador que audita las respuestas de modelos pequenos como Qwen2.5-0.5B, capturando corrupciones neuronales (57/398 reportadas) sin fugas.
- Simulacion de escenarios contrafactuales en dominios acotados: la capacidad de what-if en dos pasos y el tracking de estado del mundo encajan en herramientas de analisis de politicas o configuraciones con reglas discretas, donde se requiere determinismo y coste O(1) por turno.
- Planificacion de respuestas enciclopedicas en espanol: el shard `kb.alana11` (212 documentos, carga en 9,8 ms) sirve para sistemas de FAQ o guias internas con respuesta extractiva y abstención ante preguntas fuera de dominio.
- Compresion entera de lenguaje: los resultados de MPH-4B+IG (14,28 MB en espanol, 5,83x; 146,63 MB en text8, 5,82x) permiten almacenar corpus o diccionarios en dispositivos embebidos con huella de RAM caliente de ~19 MB.
- Auditoria reproducible y verificacion formal: los 10 manifiestos SHA-256 y los 93 teoremas Lean 4 permiten integrar ALANA en entornos de cumplimiento donde se exige trazabilidad criptografica del artefacto y pruebas mecanizadas de propiedades criticas.
- Prototipado de lenguajes o asistentes de dominio con reglas verificadas: la sintesis autonoma de micro-programas (89,0 % en FreeText, 100 % con oraculo) puede usarse para generar transformaciones de texto o comandos estructurados a partir de ejemplos.

## Benchmarks y rendimiento

Los resultados proceden exclusivamente de la model card del autor. No se han verificado de forma independiente en la informacion disponible.

| Benchmark / capacidad | ALANA | Control mas fuerte | Margen reportado |
|---|---|---|---|
| Modelado de lenguaje 100 MB (v0.6.1, 0 FLOPs) | 1,5563 BPB en `text8`; 1,1583 BPB en stdlib de Python | Supera a KN-6 (8/8) y a PAQ online `f64` (7/8) | Transicion LOBO de -1,63 BPB con B=2 |
| Compresion entera pura (v0.9b, MPH-4B+IG) | 14,28 MB en espanol (5,83x); 146,63 MB en `text8` (5,82x) | Menor que SubwordGPT 4.39M (16,8 MiB) | 4,56 B/entrada, 100 % ocupacion, ~19 MB RAM caliente, delta BPB nulo |
| Puerta epistemica OOV (v0.9a, 0 FLOPs) | 598/600 (99,67 %) en Test-600; 200/200 (100 %) en estres OOV | 0/1.200 (0,00 %) alucinaciones en modo 0-turno | Solo 7 preguntas aclaratorias en 1.200 historias |
| Sintesis de 6 micro-operaciones y simulacion en 2 pasos (v0.10, 0 FLOPs) | 356/400 (89,0 % FreeText; 100 % oraculo); 200/200 (100 %) what-if/contrafactual | ALANA 0.8 con operaciones fijas (30,0 %, +59,0 pp) | 34/34 verbos descubiertos sin etiquetas; coste O(1) |
| Planificador enciclopedico Path A (v0.11, 0 FLOPs) | 60/60 explicaciones (0,46 ms); 29/30 (96,7 %) abstención en trucos | Qwen2.5-0.5B fabrico 80 % de trucos absurdos (6.796 ms) | 173.372x mas rapido, 0 fabricaciones, copy-gate probada en Lean 4 |
| Sistema hibrido Path B (v1.0, ALANA + Qwen) | 48/48 en Astra-48; 114/120 (95,0 %) en Test-120; 38/40 (95,0 %) en 0.10 | Qwen2.5-0.5B solo (52,1 % / 29,2 % / 22,5 %, 0/30 `<NONE>`) | 482,5x compresion de contexto, 59,7x mas rapido, 57/398 corrupciones detectadas, 0 fugas |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM: no aplica. La arquitectura se ejecuta con aritmetica entera y no requiere GPU; el WASM de 242,3 KB funciona en navegador.
- RAM estimada: ~19 MB de RAM caliente para el modo de compresion MPH-4B+IG (autor); 1,84 MB de RAM para el shard `kb.alana11`, con carga en frio de 9,8 ms.
- GPU recomendadas: ninguna. Los experimentos reportados se ejecutaron en "single laptop CPU, zero GPUs".
- Compatibilidad con GPU de consumo: irrelevante, ya que no usa aceleracion GPU.
- Opciones de despliegue: binario `wasm32-unknown-unknown` en navegador, biblioteca Rust sin dependencias, artefactos `.alana` y `.alana11` cargados por la implementacion de referencia. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 0,46 ms por explicacion en el planificador Path A (frente a 6.796 ms de Qwen2.5-0.5B segun el autor); 173.372x de mejora reportada en esa tarea; 59,7x de mejora y 482,5x de compresion de contexto en Path B. No se reportan tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ALANA (este modelo) | Sin pesos (0 FLOPs) | No disponible | 1,5563 BPB en `text8`; 99,67 % en Test-600; 95,0 % en Test-120 hibrido | MIT | Hugging Face, GitHub, demo WASM |
| Qwen2.5-0.5B | 0,5B | No disponible en la informacion | 52,1 % / 29,2 % / 22,5 % en los controles del autor; 80 % de trucos fabricados en Path A | Apache 2.0 (segun conocimiento publico; no verificado aqui) | Disponible publicamente |
| KN-6 (Kneser-Ney de orden 6) | No aplica (modelo n-grama) | No aplica | Superado por ALANA en 8/8 comparaciones segun el autor | No disponible | Implementacion de referencia |
| SubwordGPT 4.39M | 4,39M | No disponible | Tamano de checkpoints usado como referencia de compresion (16,8 MiB) | No disponible | No disponible |

La model card solo proporciona comparaciones directas con Qwen2.5-0.5B, KN-6, PAQ online y SubwordGPT 4.39M; no se dispone de comparativa independiente con otros modelos.

## Limitaciones y advertencias

- No existen resultados independientes ni revision por pares de los benchmarks reportados: todos los datos proceden de la model card y de preprints del mismo autor.
- El repositorio de Hugging Face tiene 0 descargas y 0 likes y el tamano reportado es de 0,0 GB, lo que sugiere que los artefactos grandes se distribuyen por otras vias (GitHub, web) y conviene verificar las sumas SHA-256 antes de usarlos.
- La ausencia de pesos entrenados por gradiente implica que el modelo no se comporta como un LLM generativo generalista: las tareas de modelado de lenguaje se limitan a los dominios cubiertos por los circuitos y shards incluidos, principalmente espanol e ingles en los experimentos.
- El soporte multilingue declarado (es, en, de, ru, ja) aparece en los metadatos, pero los benchmarks publicados solo cubren espanol, ingles y codigo Python; la cobertura real de aleman, ruso y japones es no disponible.
- La longitud de contexto no esta especificada; tampoco el comportamiento ante entradas largas o fuera de dominio (solo se reporta una tasa de abstencion del 96,7 % en 30 casos de trucos, muestra pequena).
- Los resultados de Path B dependen de un modelo neuronal externo (Qwen2.5-0.5B en los experimentos); el rendimiento en produccion cambiara con el modelo orquestado y no esta caracterizado.
- El uso comercial esta permitido bajo licencia MIT, pero la verificacion formal (Lean 4) y los manifiestos SHA-256 requieren reproducir el entorno de construcción declarado para tener validez; no se garantiza compatibilidad con versiones futuras de Rust o Lean.
- No se describe ningun proceso de filtrado de seguridad ni de mitigacion de sesgos sociales; no hay datos sobre sesgos conocidos.
- La terminologia "zero-FLOPs" y "weightless neural networks" puede inducir a confusion: no es un modelo neuronal en el sentido habitual y las APIs de Hugging Face (`pipeline` no disponible) no lo soportan directamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luisagreda-aidev/alana
- Codigo fuente y teoremas Lean 4: https://github.com/luisagreda-aidev/alana
- Demo en navegador (WASM, 242 KB): https://luisagreda-aidev.github.io/alana/
- ORCID del autor: https://orcid.org/0009-0005-0761-9337
- Preprint en ingles (PDF, 19 pp.): `alana_paper_en.pdf` (incluido en el repositorio)
- Preprint en espanol (PDF, 16 pp.): `alana_paper_es.pdf` (incluido en el repositorio)
- DOI de Zenodo: no disponible (la model card incluye un marcador sin resolver, `ZENODO_DOI_LINE`)
