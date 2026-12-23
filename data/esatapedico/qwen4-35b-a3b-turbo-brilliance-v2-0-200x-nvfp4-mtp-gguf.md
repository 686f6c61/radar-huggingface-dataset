# esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF

## Resumen

Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF es una familia de seis ficheros GGUF publicada por el usuario `esatapedico` el 20 de diciembre de 2026, derivada de la cuantizacion de `DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x`, que a su vez parte de `Qwen/Qwen4-35B-A3B`. Se trata de una conversion a NVFP4 pensada para GPUs Blackwell (`sm_120`) que conserva los expertos enrutados en precision NVFP4 nativa mientras ofrece una escalera de precision para el resto de tensores (trunk, embedding, tabla PLE, cabeza MTP y atencion), desde el tier `LOW` de 31,80 GB hasta `HIGHEST` de 66,51 GB.

El modelo base es un mixture-of-experts de 35.000 millones de parametros con 3.000 millones activos, 40 capas, 256 expertos enrutados por capa mas un experto compartido por capa, arquitectura hibrida Gated-DeltaNet + Qwen-Sparse-Attention, contexto nativo de 1.000.000 de tokens, torre de vision nativa y una cabeza de borrador MTP de una capa incrustada en cada fichero. Incorpora ademas una tabla PLE n-gram de 10 millones de entradas y la plantilla de razonamiento Turbo-Brilliance de DavidAU embebida en el GGUF.

Su relevancia actual es doble: permite ejecutar un MoE de tercera generacion de Qwen en hardware consumer Blackwell con densidad NVFP4 sin necesidad de un drafter externo (la cabeza MTP viaja dentro del fichero y se activa con `--spec-type draft-mtp` en llama.cpp), y ofrece una receta de cuantizacion reproducible con SHA-256 publicado por tier para auditar integridad en despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated-DeltaNet + Qwen-Sparse-Attention, 40 capas, 256 expertos enrutados por capa + experto compartido por capa, con tabla PLE n-gram de 10M entradas y cabeza MTP de 1 capa |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base Qwen4-35B-A3B) |
| Longitud de contexto | 1.000.000 tokens nativos |
| Tipos de cuantizacion | NVFP4 nativo en los 120 tensores de expertos enrutados; trunk/embedding/PLE/MTP/atencion en `IQ4_XS`, `Q5_0`, `Q6_K`, `Q8_0` o `BF16` segun tier; proyecciones del indexador QSA en `BF16`; normas, escalas, sesgos y routers en `F32` |
| Idiomas soportados | Ingles y multilingue (segun tags del repo; el modelo base declara multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (familia de 6 tiers mas sidecar multimodal `mmproj-Qwen4-35B-A3B-NVFP4.gguf`) |

Tamano del repo: 294,9 GB (incluye los seis tiers y el proyector de vision). Descargas: 22.158. Likes: 0.

## Arquitectura y entrenamiento

El modelo base `Qwen4-35B-A3B` emplea una arquitectura hibrida que combina Gated-DeltaNet (atencion lineal de estado recurrente) con Qwen-Sparse-Attention y capas MoE de grano fino: 40 capas, 256 expertos enrutados por capa y un experto compartido por capa, con 35.000 millones de parametros totales y 3.000 millones activos por token. Incluye una tabla PLE n-gram (`per_layer_token_embd.weight`) de 10 millones de entradas que es obligatoria en la carga y una cabeza de decodificacion especulativa MTP (`blk.40.nextn.*`) de una capa. El modelo base tambien dispone de torre de vision nativa, que en este repo se entrega como sidecar independiente (`mmproj-Qwen4-35B-A3B-NVFP4.gguf`, 0,90 GB) y se carga con `--mmproj`.

La innovacion principal de esta publicacion no es de entrenamiento sino de cuantizacion y plantilla: los seis tiers comparten un backbone byte-identico de 120 tensores NVFP4 para los expertos enrutados (16,88 GiB) y difieren solo en la precision del trunk, embedding, tabla PLE, cabeza MTP y atencion. La tabla PLE sigue la precision del trunk y es load-required; segun el autor, a BF16 ocupa 38,15 GiB y a Q2_K unos 10 GiB, lo que explica la ausencia de un tier que quepa en 16 GB. Ademas, cada GGUF incrusta la plantilla de razonamiento Turbo-Brilliance V2.0 de DavidAU, que se activa al inicio del primer mensaje de un chat nuevo (por ejemplo `{REASON:omni}` seguido del prompt, o `{REASON:help}` para ver el menu) y respeta `reasoning_effort` con valores `xhigh`, `high` (por defecto), `low` y `off`, asi como la variable de API `default_effort_override`.

El autor no publica en la model card datos de composicion del dataset, numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base; esa informacion corresponde a Qwen y no se reproduce aqui.

## Capacidades

- Generacion de texto y razonamiento multi-paso mediante el modo de razonamiento Turbo-Brilliance (`{REASON:...}`) con niveles de esfuerzo `xhigh`/`high`/`low`/`off`.
- Capacidad multimodal de vision a traves del sidecar `mmproj-Qwen4-35B-A3B-NVFP4.gguf` cargado con `--mmproj` en llama.cpp.
- Decodificacion especulativa MTP integrada: la cabeza de borrador `blk.40.nextn.*` viaja dentro de cada GGUF y se activa con `--spec-type draft-mtp`, sin necesidad de un drafter separado.
- Contexto de 1.000.000 de tokens nativos, que permite razonamiento sobre documentos extensos y conversaciones muy largas.
- Mixture-of-experts con 3B activos sobre 35B totales, lo que reduce el coste de inferencia por token frente a un modelo denso del mismo tamano.
- Soporte de plantillas de chat personalizadas embebidas en el GGUF, con nombres de modelo y plantillas de razonamiento distintas por edicion.
- Capacidades de codigo, matematicas y tool calling del modelo base `Qwen4-35B-A3B` (heredadas, no documentadas de forma especifica en la model card de esta cuantizacion).
- Idiomas: ingles y multilingue; no se detalla la lista completa de idiomas soportados.

## Casos de uso

- Razonamiento sobre repositorios completos: con 1.000.000 de tokens de contexto nativo se pueden pasar varios ficheros o un monorepo mediano en una sola ventana y pedir analisis o refactorizaciones guiadas, sin recuperacion aumentada.
- Agentes de codigo con bucle largo: el MoE de 3B activos sobre 35B mantenido en NVFP4 permite iterar muchas llamadas por segundo en placas Blackwell consumer, adecuando el coste a pipelines de CI/CD que ejecutan pruebas y parches automaticos.
- Despliegue con decodificacion especulativa en produccion: al llevar la cabeza MTP incrustada, llama.cpp puede acelerar la generacion con `--spec-type draft-mtp` sin desplegar un drafter ni ocupar VRAM adicional fuera del propio fichero GGUF.
- Analisis de imagenes y documentos escaneados: cargando el sidecar `mmproj` con `--mmproj` se puede usar la torre de vision para OCR y descripcion de capturas junto con el modelo de lenguaje, combinando ambos en un solo proceso de llama.cpp.
- Investigacion comparativa de cuantizacion: los seis tiers comparten backbone byte-identico y publican SHA-256 y perplexity medida por el autor, lo que sirve para estudiar la degradacion de precision en MoE NVFP4 con controles reproducibles.
- Evaluacion de hardware Blackwell `sm_120` en entornos academicos o de aficionados: es un caso realista de banco de pruebas para medir el rendimiento de NVFP4 en RTX 50 series con un modelo de 35B, algo dificil de conseguir antes de esta familia.
- Chat de asistencia tecnica multilingue con contexto largo: los 1M de tokens permiten mantener historiales largos y bases de conocimiento extensas en la misma sesion, cambiando el esfuerzo de razonamiento por mensaje con `reasoning_effort` segun la consulta.

## Benchmarks y rendimiento

El autor reporta mediciones de perplexity por tier sobre un conjunto de texto diverso, en modo de finalizacion cruda, con temperatura 0 y semilla 42, y puntuaciones de tarea y velocidad medidas el 21 de diciembre de 2026 con llama.cpp build `055a5ff6d`, 8192 tokens de contexto y una RTX 5070 Ti (16 GB) junto a una RTX 5060 Ti (16 GB). Sin embargo, el texto de la model card disponible se corta antes de poder leer las tablas numericas concretas de perplexity y de tarea por tier.

No se han publicado en la informacion disponible resultados comparables de MMLU, HumanEval, GSM8K u otros benchmarks estandar del modelo base que puedan presentarse en una tabla numerica, por lo que no se inventan cifras. Los datos cuantitativos ciertos que si aporta el repo son los tamanos y hashes de cada fichero:

| Tier | Tamano | lm_head | Trunk + PLE + MTP | Atencion |
|---|---|---|---|---|
| LOW | 31,80 GB | Q5_0 | IQ4_XS | IQ4_XS |
| MEDIUM | 42,89 GB | Q8_0 | Q6_K | Q6_K |
| MID-HIGH | 43,89 GB | Q8_0 | Q8_0 | Q8_0 |
| HIGH | 43,36 GB | BF16 | Q6_K (MTP IQ4_XS) | Q6_K |
| VERY-HIGH | 65,55 GB | BF16 | BF16 | Q8_0 |
| HIGHEST | 66,51 GB | BF16 | BF16 | BF16 |

## Requisitos de hardware

- VRAM para inferencia: el tier mas pequeno (`LOW`) ocupa 31,80 GB de fichero GGUF, por lo que no cabe en una unica GPU consumer de 16 GB ni de 24 GB sin offload parcial; con la tabla PLE cargada como parte del trunk, hay que contar con la totalidad del fichero mas cache KV.
- GPUs recomendadas: RTX 6000 Blackwell (96 GB) o soluciones profesionales Blackwell para un tier completo en una sola placa; RTX 5090 (32 GB) justa para `LOW` mas cache; dos RTX 5070 Ti / 5060 Ti de 16 GB, combinacion usada por el propio autor para medir, solo cubren parcialmente los tiers bajos.
- Hardware objetivo del cuantizador: GPUs Blackwell con `sm_120` (soportando NVFP4 nativo en los expertos enrutados). En arquitecturas anteriores (Ada, Ampere, Hopper sin NVFP4 nativo) la ventaja de densidad NVFP4 no se materializa igual.
- Cabe en consumer GPU: solo la variante multimodal (sidecar de 0,90 GB) entra holgadamente; ningun tier completo cabe en una GPU de 24 GB o inferior sin offload a RAM/CPU.
- Opciones de despliegue: llama.cpp (build `055a5ff6d` probada por el autor) es el soporte documentado; con `--spec-type draft-mtp` para activar MTP y `--mmproj` con el sidecar para vision. No se documentan otras rutas como vLLM, Ollama o TGI para este formato NVFP4.
- Latencia y throughput: el autor reporta haber medido velocidad de tarea y generacion en el entorno descrito, pero las cifras concretas no aparecen completas en el extracto de la model card disponible.
- Almacenamiento: el repo completo ocupa 294,9 GB; para descargar un solo tier se necesita entre 31,80 GB y 66,51 GB libres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion NVFP4/MTP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Esta ficha** (`esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF`) | 35B totales / 3B activos | 1.000.000 | Si, NVFP4 en expertos + MTP incrustada + plantilla Turbo-Brilliance | Apache 2.0 | Hugging Face, 6 tiers, 31,8-66,5 GB |
| `DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x` (modelo base de la conversion) | 35B / 3B activos | 1.000.000 (heredado del Qwen4 base) | No documentado aqui; es el checkpoint refinado de DavidAU | Apache 2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` (modelo original) | 35B / 3B activos | 1.000.000 | No documentado aqui; pesos originales en su formato de fabrica | Apache 2.0 | Hugging Face |
| Familias GGUF cuantizadas de otros modelos MoE de ~30B con 3-4B activos | 30-35B / 3-4B activos | variable (tipicamente 128K-256K) | Rara vez con NVFP4 y MTP integrados para Blackwell | variables | Hugging Face |

No se dispone en la informacion proporcionada de cifras de benchmarks que permitan comparar rendimiento numerico con alternativas concretas; la comparativa se limita a parametros, contexto, licencia y caracteristicas de cuantizacion.

## Limitaciones y advertencias

- Dependencia de Blackwell: los expertos enrutados estan en NVFP4 y la model card apunta `sm_120`; en GPUs sin soporte NVFP4 nativo la ventaja practica es dudosa y podria requerir emulacion, con degradacion de velocidad.
- Tamanos altos para consumo: ningun tier cabe en 16 GB ni 24 GB; el autor lo reconoce explicitamente al senalar que no existe un tier de 16 GB por el coste de la tabla PLE, load-required.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion sobre sesgos del modelo base ni de la edicion Turbo-Brilliance; para uso en produccion hay que asumir los riesgos habituales de un LLM de 3B activos y validar salidas.
- Plantilla de razonamiento propietaria: el modo Turbo-Brilliance exige colocar `{REASON:...}` al inicio del primer mensaje de un chat nuevo y reiniciar chat al cambiar de modo; fuera de esa plantilla el comportamiento puede no corresponderse con el esperado.
- El autor reconoce que las tareas de MID-HIGH se midieron con la plantilla Turbo-Brilliance y en fecha distinta al resto, por lo que no todas las cifras de rendimiento son estrictamente comparables entre tiers.
- Sin benchmark estandar publicado del modelo base en esta informacion: no es recomendable afirmar rendimiento en codigo o matematicas sin validarlo en el propio entorno.
- Licencia Apache 2.0 en todos los tiers: permisiva para uso comercial, pero el usuario debe atribuir correctamente al modelo Qwen4 original y a las ediciones de DavidAU y `esatapedico`.
- Descargas del repo: 22.158 y 0 likes; repositorio recien creado (20 de diciembre de 2026) y actualizado un dia despues, por lo que la comunidad aun no ha auditado los ficheros. Los SHA-256 publicados permiten verificar integridad pero no garantizan calidad funcional.
- El repo pesa 294,9 GB en total; descargar la familia completa no es necesario, pero hay que seleccionar manualmente el tier que se quiera.

## Enlaces

- Hugging Face: https://huggingface.co/esatapedico/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NVFP4-MTP-GGUF
- Modelo base de la edicion DavidAU: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del publicador: https://www.esatapedico.com
