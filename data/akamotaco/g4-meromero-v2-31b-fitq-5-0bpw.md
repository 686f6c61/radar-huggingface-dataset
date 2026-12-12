# akamotaco/G4-MeroMero-v2-31B-FITQ-5.0bpw

## Resumen

G4-MeroMero-v2-31B-FITQ-5.0bpw es una cuantizacion del modelo multimodal denso zerofata/G4-MeroMero-v2-31B, un fine-tune de Gemma 4 31B de 60 capas con torre de vision integrada y contexto nativo de 256K tokens. La publica el usuario akamotaco en Hugging Face bajo licencia Apache 2.0, empleando el formato propietario FITQ (Fewest-Instruction Trellis Quantization, version 1.0) a 5.0 bits por peso, con el objetivo de reducir el peso del checkpoint BF16 original (del orden de 62 GB) hasta 21.737 GB en un unico fichero `model.fitq`, lo que permite ejecutarlo en una sola GPU de 24 GB o repartirlo entre dos GPUs de 20-24 GB.

El interes practico del checkpoint reside en que conserva la torre de vision completa (356 tensores, cuantizados a int8) y mantiene compatibilidad nativa con tensor parallelism TP=1, TP=2 y TP=4, algo poco habitual en cuantizaciones de este tamano. La receta de cuantizacion usa asignacion de precision mixta guiada por Hessian (H_in y H_out) sobre las 60 capas, con 48 tensores en `plain8` de alta sensibilidad, incluida la cabeza de salida.

La relevancia actual es doble: por un lado, demuestra que es viable servir un modelo multimodal de 31B con contexto de 256K en hardware de consumo o en configuraciones multi-GPU modestas; por otro, introduce un formato de cuantizacion nuevo (FITQ) con verificacion criptografica y evaluacion held-out publicada, lo que facilita auditar la perdida de calidad frente al BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (Gemma 4), 60 capas, atencion hibrida: 50 capas sliding window + 10 capas globales con `k_eq_v`; torre de vision integrada |
| Parametros totales | 31B (modelo base); no se detalla el desglose texto/vision |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens nativos |
| Tipos de cuantizacion | FITQ 1.0 a 5.0 bpw; mezcla de `packed` (t3, t3p5, t4, t5, t6), `plain8`, `int8row`, `exact` y `signs`; torre de vision en int8 (`int8row` + normas/embeddings exactos) |
| Idiomas soportados | no disponible en la informacion proporcionada (el corpus de calibracion incluye dominio `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | FITQ (`model.fitq`, contenedor de fichero unico); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un fine-tune de Gemma 4 31B, un transformer denso de 60 capas con atencion hibrida: 50 capas de atencion con ventana deslizante y 10 capas de atencion global, usando la variante `k_eq_v` (claves y valores compartidos) en las capas globales. Incorpora una torre de vision que procesa imagen y texto conjuntamente (pipeline `image-text-to-text`), con contexto nativo de 256K tokens. No se dispone de informacion sobre el dataset de entrenamiento del fine-tune, el numero de tokens vistos, ni si hubo fases de RLHF o DPO; la model card del checkpoint cuantizado no los detalla.

La innovacion tecnica del checkpoint es el proceso de cuantizacion FITQ: se parte del BF16 original y se aplica una receta `--quality max --effort 2x` con calibracion sobre un corpus de 6 dominios (chat, code, math, multilingual, structured, tools) de 256 filas x 2.048 tokens (524.288 tokens en total). La asignacion de precision es de dos lados (H_in + H_out) guiada por Hessian, con rotacion Hadamard limitada en las proyecciones sharded por columna para que TP=2 y TP=4 no corten bloques de rotacion. El resultado son 1.430 tensores verificados: 363 `packed`, 48 `plain8`, 192 `int8row`, 586 `exact` y 241 `signs`, con 5.147.872 escalas FP16 finitas y cero re-ejecuciones por truncamiento del encoder. La verificacion `fitq verify` cubre SHA-256 del contenedor y de los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Razonamiento y matematicas: el dominio `math` es el que mejor conserva calidad tras la cuantizacion (Top-1 del 97,98% en A8 y 98,19% en A16).
- Generacion de codigo: Top-1 del 94,74% (A8) y 95,18% (A16) frente al BF16 original.
- Uso de herramientas (tool calling / function calling): dominio `tools` con Top-1 del 96,47% (A8) y 96,69% (A16).
- Salida estructurada (JSON, formatos tabulares): dominio `structured` con Top-1 del 89,69% (A8) y 91,71% (A16).
- Multimodalidad imagen-texto: torre de vision completa incluida en el checkpoint, con proyecciones en int8 y normas/embeddings exactos.
- Capacidades multilingues: el corpus de calibracion incluye un dominio `multilingual` especifico, aunque no se enumeran los idiomas soportados.
- Compatibilidad con tensor parallelism (TP=1, TP=2, TP=4) para despliegue multi-GPU.
- No se menciona modo thinking, soporte de audio ni decodificacion especulativa en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno largas apoyandose en los 256K tokens de contexto nativo, lo que permite incluir historiales completos e incluso documentacion de producto sin truncar. La ventana deslizante en 50 de las 60 capas reduce el coste de atencion en contextos extensos.
- Generacion de codigo en produccion: con Top-1 del 94,74% frente al BF16 en el dominio `code`, es adecuado para autocompletado, refactorizacion y generacion de tests dentro de pipelines de CI/CD, siempre que se valide la salida con tests automatizados.
- Asistente de analisis de documentos con imagen: la torre de vision integrada permite procesar capturas, diagramas o formularios escaneados junto con texto, por ejemplo para extraer datos de facturas o resumir presentaciones.
- Razonamiento matematico y tutoria: el dominio `math` es el que menos degradacion sufre (ΔPPL de +0,63% en A8), lo que lo hace apto para resolver problemas paso a paso y explicar procedimientos.
- Agentes con tool calling: el dominio `tools` conserva un Top-1 del 96,47%, lo que permite integrarlo en flujos de agente que invocan APIs, consultan bases de datos o encadenan varias llamadas.
- Extraccion de datos estructurados: con Top-1 del 89,69% en `structured`, sirve para convertir texto libre en JSON validado, rellenar esquemas o normalizar registros; conviene validar la salida con un parser estricto porque el ΔPPL en este dominio es el mas alto (+17,31% en A8).
- Despliegue en estaciones de trabajo con una sola GPU: al ocupar 19,684 GiB de pesos de texto, cabe en una RTX 4090 o en sistemas de memoria unificada de 24 GB o mas, lo que facilita prototipado local sin infraestructura de datacenter.
- Servicio multi-GPU con TP=2 o TP=4: el checkpoint esta construido con `--tp-safe 4`, de modo que se puede repartir en 2x20 GB o 2x24 GB (unos 9,84 GiB de pesos de texto por GPU) manteniendo el contexto completo de 256K.

## Benchmarks y rendimiento

La model card publica una evaluacion held-out de `fitq eval` frente al BF16 original, sobre 48 documentos y 30.058 tokens puntuados (15.074 con p>=0,90), con acumulacion en FP32. No son benchmarks estandar (MMLU, HumanEval, GSM8K), sino metricas de divergencia respecto al modelo original.

| Modo | Forward KL (media) | KL macro | KL mediana | Rev KL (media) | Top-1 match | Top-5 match | HC flips (p>=0,90) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FITQ 5.0 bpw, A8 | 0,2685 | 0,2144 | 0,0680 | 0,2709 | 87,40% | 97,19% | 1,11% (168) | +7,27% |
| FITQ 5.0 bpw, A16 | 0,2198 | 0,1858 | 0,0569 | 0,2143 | 88,70% | 97,83% | 0,97% (146) | +7,92% |

Desglose por dominio (A8, FP32):

| Dominio | Documentos | Tokens puntuados | KL media | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,4470 | 80,04% | 2,29% (75) | +11,06% |
| code | 8 | 5.513 | 0,0591 | 94,74% | 0,30% (11) | +2,56% |
| math | 8 | 3.374 | 0,0327 | 97,98% | 0,12% (3) | +0,63% |
| multilingual | 8 | 6.093 | 0,4435 | 80,91% | 2,85% (55) | +5,82% |
| structured | 8 | 3.910 | 0,1987 | 89,69% | 0,97% (19) | +17,31% |
| tools | 8 | 2.237 | 0,0723 | 96,47% | 0,31% (5) | +1,89% |

Desglose por dominio (A16, FP32):

| Dominio | Documentos | Tokens puntuados | KL media | Top-1 | HC flips | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| chat | 8 | 8.931 | 0,3899 | 81,45% | 1,98% (65) | +11,93% |
| code | 8 | 5.513 | 0,0505 | 95,18% | 0,27% (10) | +3,05% |
| math | 8 | 3.374 | 0,0232 | 98,19% | 0,12% (3) | +0,58% |
| multilingual | 8 | 6.093 | 0,3640 | 83,34% | 2,70% (52) | +11,54% |
| structured | 8 | 3.910 | 0,1032 | 91,71% | 0,56% (11) | +11,25% |
| tools | 8 | 2.237 | 0,0652 | 96,69% | 0,31% (5) | +0,76% |

La model card menciona ademas un benchmark de runtime en AMD Strix Halo (`gfx1151`) bajo Windows, pero el texto proporcionado esta truncado y no incluye cifras de latencia ni throughput utilizables.

## Requisitos de hardware

- VRAM de inferencia: 19,684 GiB de pesos de texto (20,24 GiB en disco para el contenedor completo de 21,737 GB); el contexto de 256K requiere ademas cache KV, cuyo tamano no se detalla.
- Una sola GPU: cabe en cualquier GPU con 24 GB o mas (RTX 4090, RTX 3090, A10G 24 GB, L4 24 GB, RTX PRO 6000 Blackwell 96 GB) o en sistemas de memoria unificada de 24 GB o mas.
- Multi-GPU: con TP=2 se reparte en 2x20 GB o 2x24 GB (unos 9,84 GiB de pesos de texto por GPU); TP=4 tambien esta soportado de forma nativa.
- GPU de datacenter: A100 40/80 GB, H100 80 GB y RTX PRO 6000 Blackwell 96 GB (esta ultima usada para la conversion) pueden ejecutar el modelo con holgura de contexto.
- Opciones de despliegue: el checkpoint usa la libreria `fitq`; no se distribu yen pesos en safetensors ni GGUF, por lo que no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI salvo que exista un conversor o loader especifico de FITQ. La model card solo documenta los comandos `fitq quantize`, `fitq verify` y `fitq eval`.
- Latencia y throughput: la model card incluye un benchmark en AMD Strix Halo (`gfx1151`) bajo Windows, pero los datos estan truncados en la informacion disponible; no se pueden citar cifras.

## Comparativa con modelos similares

No se dispone de datos de rendimiento estandar de este checkpoint ni del modelo base, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| G4-MeroMero-v2-31B-FITQ-5.0bpw (este) | 31B denso | 256K | imagen-texto | Apache 2.0 | FITQ `model.fitq`, 21,7 GB |
| zerofata/G4-MeroMero-v2-31B (base) | 31B denso | 256K | imagen-texto | no disponible en la informacion | BF16, safetensors presumiblemente |
| Gemma 3 27B (referencia de familia) | 27B denso | 128K | texto (variantes multimodales en otras tallas) | Gemma Terms | safetensors, GGUF, multiples runtimes |
| Qwen2.5-VL 32B (referencia de categoria) | 32B denso | 128K | imagen-texto | Apache 2.0 | safetensors, GGUF, vLLM |

La comparativa con Gemma 3 27B y Qwen2.5-VL 32B es orientativa por tamano y categoria; no se han publicado resultados de benchmarks comparables en la informacion disponible, por lo que no se puede afirmar superioridad o inferioridad en calidad.

## Limitaciones y advertencias

- La cuantizacion a 5.0 bpw introduce degradacion medible: Delta PPL global de +7,27% (A8) y +7,92% (A16), con un 11,1% y 9,7% de flips en tokens de alta confianza respectivamente.
- El dominio `structured` es el mas afectado en perplejidad (+17,31% en A8), aunque su Top-1 se mantiene en el 89,69%; conviene validar la salida con parsers estrictos.
- Los dominios `chat` y `multilingual` muestran el mayor KL (0,4470 y 0,4435 en A8) y el Top-1 mas bajo (80,04% y 80,91%), lo que sugiere mayor desviacion en conversacion abierta y en idiomas distintos del ingles.
- No se enumeran los idiomas soportados; el modelo base es un fine-tune de Gemma 4 y su cobertura linguistica real no esta documentada en esta ficha.
- No hay informacion sobre sesgos del fine-tune ni sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos especificos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, persiste y puede amplificarse por la cuantizacion en dominios de baja confianza.
- La licencia del checkpoint es Apache 2.0, pero el modelo base es un fine-tune de Gemma 4; conviene verificar que los terminos de la familia Gemma no impongan restricciones adicionales al uso comercial del modelo derivado.
- El formato FITQ es propietario y depende de la libreria `fitq`; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- El checkpoint tiene muy poca traccion (16 descargas, 0 likes en el momento de la consulta) y fue creado en diciembre de 2026; no hay historial de mantenimiento ni comunidad que lo respalde.
- El benchmark de runtime en AMD Strix Halo esta truncado en la informacion disponible; no se pueden confirmar cifras de latencia ni de throughput en produccion.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/akamotaco/G4-MeroMero-v2-31B-FITQ-5.0bpw
- Modelo base: https://huggingface.co/zerofata/G4-MeroMero-v2-31B
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de la libreria `fitq` ni demos adicionales.
