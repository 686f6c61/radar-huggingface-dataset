# IMLIULIAN/qwen3.5-4b-memory-v2

## Resumen
`Qwen3.5-4B-Memory-V2` es un modelo derivado de `Qwen/Qwen3.5-4B` desarrollado por el usuario IMLIULIAN, afinado mediante PEFT LoRA (r=16, alpha=32) para dos tareas concretas de memoria en pipelines de IA local: extraccion estructurada de hechos y admision/revision de hechos antes de su escritura.

El modelo resuelve un problema acotado pero relevante: la salida debe cumplir un esquema JSON estricto y mantener trazabilidad con los segmentos de evidencia originales, algo que un modelo base generico no garantiza de forma fiable. Segun los datos de la model card, pasa de un 45% de validez de esquema en el modelo base a un 100% en las variantes cuantizadas Q4_K_M y Q8_0 de esta version.

Es relevante ahora porque forma parte de un ecosistema completo (el motor de memoria ZeroMem, con servidor MCP y trabajo en SQLite local) que evita costes de API en la fase de escritura y permite usar el modelo en entornos de escritorio sin dependencias externas. La version recomendada actualmente por el autor es `IMLIULIAN/zeromem-core-4b`, compatible al 100% con el protocolo JSON dual de la V2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B con adaptador LoRA PEFT; arquitectura interna del base no disponible) |
| Parametros totales | 4B (segun denominacion del modelo base Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (recomendada) y Q4_K_M (compacta) en GGUF |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 81 MB), GGUF (Q8_0 4,48 GB; Q4_K_M 2,71 GB) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-4B` y se afino mediante PEFT LoRA con rango 16 y alpha 32. El adaptador resultante pesa 81 MB en safetensors. La consecuencia practica de este enfoque es que el peso gravitatorio reside en el modelo base, mientras que el adaptador incorpora el comportamiento especializado de extraccion y verificacion de hechos.

Las innovaciones tecnicas descritas en la model card son de formato y protocolo, no de arquitectura de red: cumplimiento estricto de esquema JSON sin restricciones de decodificacion, identificadores de evidencia por segmento (`s0, s1, ...`), separacion entre fecha de registro y fecha efectiva del evento, y veredictos por hueco (`pass` / `revise` / `drop` / `hold`) con sustituciones fieles cuando existe un error definido. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades
- Extraccion estructurada de hechos: genera hechos atomicos y anclados a la evidencia, con salida JSON conforme a un esquema estricto.
- Trazabilidad por segmento: asocia cada hecho extraido a identificadores de evidencia (`s0`, `s1`, ...) del documento fuente.
- Separacion temporal: distingue fecha de registro y fecha efectiva del evento.
- Admision previa a escritura: audita hechos candidatos contra los segmentos originales y emite veredictos por hueco (`pass`, `revise`, `drop`, `hold`).
- Reescritura correctiva: propone sustituciones concisas y fieles a la evidencia cuando detecta un error definido.
- Salida estructurada JSON sin restricciones de decodificacion (unconstrained JSON).
- Generacion de texto conversacional (pipeline declarado: text-generation).
- Multilingue limitado a chino e ingles.
- Compatibilidad con Ollama y con endpoints compatibles (tag `endpoints_compatible`).
- Integracion con MCP via el servidor de ZeroMem (herramientas de memoria para agentes).
- No se declara soporte de vision, audio, tool calling generico ni modo de razonamiento extendido. La model card no menciona etiquetas think.

## Casos de uso
- Memoria persistente para asistentes locales: el modelo extrae hechos de conversaciones y documentos y los valida antes de almacenarlos en SQLite con FTS5, lo que permite recordar informacion entre sesiones sin depender de una API en la nube. Es adecuado por su cumplimiento del esquema JSON y su redaccion de secretos a `[REDACTED]` en el flujo de escritura.
- Agentes de codigo con MCP: mediante el servidor MCP de cuatro herramientas de ZeroMem, el modelo actua como capa de memoria para Claude Desktop, Claude Code, Cursor, Windsurf, Codex CLI, Antigravity y DeepSeek Harness, de modo que el agente consulta hechos ya verificados en lugar de reprocesar documentos completos.
- Auditoria documental con trazabilidad: en revisiones de ingenieria o cumplimiento, cada hecho extraido queda ligado a segmentos de evidencia concretos; el benchmark controlado reporta trazabilidad de evidencia de 12/12 frente a 0/12 en los grupos de contexto completo y API desnuda.
- Reduccion de contexto en consultas sobre corpus extensos: con el protocolo de recuerdo unico, la model card reporta 1.821 tokens de entrada por pregunta frente a 31.720 en contexto completo (-94,3%) y una precision objetiva de 11/12 frente a 12/12.
- Mesa de trabajo de escritorio sin dependencias externas: junto con el workbench en tkinter de ZeroMem, el modelo permite indexar y consultar notas locales en un solo archivo SQLite, con seleccion automatica de Q8_0 o Q4_K_M segun el hardware.
- Filtrado previo a la escritura en bases de conocimiento: el paso de admision intercepta hechos erroneos antes de que contaminen el almacen; la model card destaca mejoras en la intercepcion previa a la escritura en la version sucesora.
- Normalizacion de fechas y eventos en registros bilingues chino/ingles: la separacion entre fecha de registro y fecha efectiva resulta util en extraccion de actas, correos o notas tecnicas con fechas mixtas.

## Benchmarks y rendimiento

Suite de validacion congelada de 50 casos y JSON sin restricciones:

| Metrica | Qwen3.5-9B (base) | Qwen3.5-4B (base Q4_K_M) | V2 (Q4_K_M) | V2 (Q8_0) |
|---|---|---|---|---|
| Validez del esquema de extraccion | 45,0% | 45,0% | 100,0% | 100,0% |
| Fugas de fecha de registro en extraccion | 7 | 5 | 0 | 0 |

Benchmark controlado extremo a extremo (ZeroMem + API de DeepSeek, 71 documentos sinteticos de ingenieria, 51.947 caracteres, 385 hechos extraidos y 12 preguntas objetivas):

| Metrica | Grupo A: API desnuda | Grupo B: contexto completo | Plan 1: recuerdo unico | Plan 2: agente MCP |
|---|---|---|---|---|
| Precision objetiva | 2/12 (16,7%) | 12/12 (100,0%) | 11/12 (91,7%) | 12/12 (100,0%) |
| Tokens de entrada medios por pregunta | 1.629 | 31.720 | 1.821 (-94,3%) | 4.296 (-86,5%) |
| Coste en frio de 12 preguntas | 0,053 CNY | 0,770 CNY | 0,054 CNY (-93,0%) | 0,120 CNY (-84,4%) |
| Coste con cache de 12 preguntas | 0,026 CNY | 0,149 CNY | 0,033 CNY (-78,0%) | 0,078 CNY (-47,7%) |
| Latencia media por pregunta | 9,27 s | 7,20 s | 6,46 s | 9,84 s (2,17 llamadas a herramienta) |
| Exposicion de secretos en texto plano a la nube | 0 | 24x | 0x | 0x |
| Trazabilidad de evidencia vinculada | 0/12 | 0/12 | 12/12 | 12/12 |

La propio model card advierte que el segundo ensayo es pequeno y controlado, con notas sinteticas, y que no constituye una clasificacion universal. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,5 GB con Q8_0 y unos 2,7 GB con Q4_K_M, segun los tamanos de artefacto declarados (sin contar el margen de cache KV ni el contexto).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por volumetria de pesos, cualquier GPU con 8 GB o mas puede alojar la variante Q4_K_M con margen para contexto.
- Cabida en GPU de consumo: si, la variante Q4_K_M de 2,71 GB es apta para tarjetas de gama media y alta con 6-8 GB o mas; la Q8_0 de 4,48 GB encaja en tarjetas con 8 GB o mas. No se ofrecen modelos concretos de tarjeta en la informacion disponible.
- Opciones de despliegue: Ollama (soporte explicito, con seleccion automatica de Q8_0 frente a Q4_K_M y de `num_ctx` seguro por parte de ZeroMem), GGUF compatible con llama.cpp, endpoints compatibles, PEFT sobre el modelo base para carga en framework PyTorch, y servidor MCP en stdio mediante ZeroMem.
- Latencia y throughput estimados: la model card solo reporta latencias de extremo a extremo del pipeline completo (6,46 s a 9,84 s por pregunta segun configuracion), que incluyen la llamada a la API de DeepSeek y no aislables al modelo de 4B. No se da throughput del modelo en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Memory-V2 (este) | 4B (LoRA r=16, alpha=32) | no disponible | Validez de esquema 100,0% (Q4_K_M y Q8_0); fugas de fecha 0 | Apache 2.0 | Hugging Face (GGUF Q8_0, Q4_K_M, adaptador LoRA) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Validez de esquema 45,0%; 5 fugas de fecha (Q4_K_M) | Apache 2.0 | Hugging Face; modelo base de esta derivacion |
| Qwen3.5-9B (base) | 9B | no disponible | Validez de esquema 45,0%; 7 fugas de fecha en la misma suite | no disponible en la informacion | no disponible en la informacion |
| IMLIULIAN/zeromem-core-4b | 4B (sucesor declarado) | no disponible | 100,0% de extraccion en chino intra-idioma frente a 22,3% de la V2; -75,8% de caracteres de hecho indexados | no disponible en la informacion | Hugging Face, ModelScope, GitHub |

La comparativa es parcial: no hay datos de modelos ajenos a la familia Qwen en la informacion disponible. La observacion mas importante es que el autor desaconseja instalar la V2 para nuevos despliegues y remite a `zeromem-core-4b`, que corrige la baja precision en extraccion en chino del mismo idioma (22,3% a 100,0%) y reduce un 75,8% los caracteres de hecho indexados.

## Limitaciones y advertencias
- Modelo legado: la propia model card recomienda el sucesor `IMLIULIAN/zeromem-core-4b` como sustituto directo. La reposicion mantiene los pesos y sumas SHA-256 intactos para no romper instalaciones ya fijadas.
- Rendimiento en chino intralengua: la model card cifra en un 22,3% la extraccion correcta en chino del mismo idioma en la V2, cifra muy baja para un modelo que declara soporte zh; el sucesor la eleva al 100,0%.
- Cobertura idiomatica restringida: solo chino e ingles; no hay soporte declarado para espanol ni otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el troceado de documentos largos a partir de datos oficiales.
- Riesgo de alucinacion: aunque el modelo emite veredictos y sustituciones fieles a la evidencia en las pruebas, el esquema JSON valido no garantiza que el contenido de un hecho sea correcto; conviene mantener la trazabilidad a segmento y la revision humana en dominios sensibles.
- Evaluacion sesgada al autor: los benchmarks publicados son suites propias del autor (50 casos y 71 documentos sinteticos), no evaluaciones independientes.
- No hay benchmarks generalistas: sin MMLU, HumanEval ni GSM8K, no se puede caracterizar el rendimiento fuera de la tarea de memoria.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las condiciones del modelo base `Qwen/Qwen3.5-4B` y del modelo sucesor, cuya licencia no consta en la informacion disponible.
- Dependencias de pipeline: los resultados de extremo a extremo dependen de ZeroMem, SQLite con FTS5 y de la API de DeepSeek; cambiar el modelo lector invalida esas cifras.
- Seguridad: la redaccion de credenciales a `[REDACTED]` se aplica en el flujo de escritura; no hay garantia equivalente en la fase de lectura ni en salidas de terceros.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/IMLIULIAN/qwen3.5-4b-memory-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sucesor recomendado: https://huggingface.co/IMLIULIAN/zeromem-core-4b
- Sucesor en ModelScope: https://modelscope.cn/models/IMLIULIAN/zeromem-core-4b
- Documentacion GitHub del sucesor: https://github.com/IMLIULIAN/zeromem-core-4b
- Motor de memoria ZeroMem (repositorio): https://github.com/IMLIULIAN/zeromem
- ZeroMem, README en chino simplificado: https://github.com/IMLIULIAN/zeromem/blob/main/README.md
- ZeroMem, README en ingles: https://github.com/IMLIULIAN/zeromem/blob/main/README_EN.md
- Instalador PowerShell: https://raw.githubusercontent.com/IMLIULIAN/zeromem/main/install.ps1
- Instalador shell: https://raw.githubusercontent.com/IMLIULIAN/zeromem/main/install.sh
- Referencia arXiv citada en las etiquetas del modelo: arxiv:2607.29377 (no verificada en la informacion disponible)
