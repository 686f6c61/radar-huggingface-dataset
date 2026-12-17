# Blaze-Workshop/KineT-rex

## Resumen

KineT-rex es un runtime de inferencia local para Windows desarrollado por Blaze-Workshop, distribuido como instalador (ediciones CUDA y CPU-only) y publicado en Hugging Face como repositorio de artefactos y pesos GGUF. Su propuesta no es un modelo de lenguaje propio, sino una capa de ejecucion out-of-core que permite cargar y ejecutar modelos Mixture-of-Experts (MoE) de entre 26.000 y 280.000 millones de parametros totales en equipos Windows modestos, con un minimo de 4 GB de VRAM en GPU NVIDIA o incluso solo CPU, siempre que se disponga de 16 GB de RAM en configuracion dual-channel.

El repositorio ocupa 6,8 GB e incluye pesos en formato GGUF junto con el instalador de la aplicacion. El runtime se apoya en un fork personalizado de llama.cpp (licencia MIT) y anade un motor propietario nativo de ejecucion out-of-core con un formato de paginacion propio denominado `.ktpack`. La capa publica (CLI en Python, interfaz de terminal ConPTY, tests, documentacion y scripts de empaquetado) es auditable en GitHub, mientras que el nucleo de alto rendimiento se distribuye compilado dentro de los ejecutables.

El modelo es relevante porque ataca un cuello de botella concreto: ejecutar MoE grandes con cuantizaciones agresivas (IQ2_XXS, IQ3_XXS, Q2_K_XL, NVFP4) en hardware de consumo, manteniendo velocidades de decodificacion utilizables mediante paginacion desde SSD y gestion de un pool de memoria limitado. La version 1.0.0 (actualizacion del 13 de diciembre) anade snapshots de turno para `/rewind`, precalentamiento de `/compact`, guardas de RAM previas al envio y un aviso de bloqueo a los 15 segundos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia sobre llama.cpp (fork MIT) con motor propietario out-of-core; los modelos soportados son Mixture-of-Experts (MoE) |
| Parametros totales | No disponible (el repositorio no define un modelo unico; soporta modelos de 26B a 280B totales) |
| Parametros activos | No disponible (los modelos referenciados varian entre 2,5B y 16B activos) |
| Longitud de contexto | No disponible de forma generica; se reportan pruebas a 4k y 16k tokens |
| Tipos de cuantizacion | NVFP4, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_XXS, Q2_K_XL (segun modelo) |
| Idiomas soportados | No disponible |
| Licencia | Other (open-core: capa publica en GitHub, nucleo propietario en los instaladores; llama.cpp subyacente MIT) |
| Formato de pesos | GGUF y `.ktpack` (formato de paginacion propietario) |

## Arquitectura y entrenamiento

KineT-rex no es un modelo entrenado por Blaze-Workshop, sino un runtime de ejecucion. Su arquitectura se divide en dos capas: una capa publica open-core escrita en Python que incluye la CLI (`kinetrex`), la interfaz de terminal basada en ConPTY, la orquestacion de auto-ajuste de hardware (`kinetrex doctor`, `kinetrex fit`), las suites de test, la documentacion y los scripts de empaquetado; y un nucleo cerrado de alto rendimiento compilado dentro de los instaladores `.exe`, que implementa la ejecucion out-of-core nativa de Windows y el formato de paginacion `.ktpack`. El motor se construye sobre un fork personalizado de llama.cpp (MIT, Copyright The ggml authors, con `THIRD_PARTY_NOTICES.md` incluido).

El mecanismo clave es la paginacion de pesos desde SSD hacia un pool de memoria acotado, lo que permite que modelos MoE con decenas o cientos de miles de millones de parametros totales, pero con pocos parametros activos por token, se ejecuten en equipos con 4 GB de VRAM y 16 GB de RAM. La documentacion insiste en que la RAM dual-channel (`2x8 GB` emparejadas) es requisito para alcanzar las velocidades de decodificacion anunciadas, ya que el ancho de banda de memoria es el factor limitante. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO, porque el proyecto no entrena modelos propios.

## Capacidades

- Ejecucion local de modelos MoE de 26B a 280B parametros totales en Windows con GPU de 4 GB o solo CPU.
- Interfaz de chat interactiva en terminal con comandos de gestion: `/model`, `/kv`, `/ram clean`, `/rewind`, `/compact`, `/fork` y `/help`.
- Presupuesto de razonamiento configurable mediante atajo `Alt+T` (thinking budget).
- Busqueda web integrada mediante `Alt+W`.
- Entrada de imagenes con enfoque OCR-first mediante `Alt+V`.
- Snapshots de turno en `/rewind` con anillo en `/slots/0` sobre SSD, sin consumir RAM adicional del pool.
- Precalentamiento en segundo plano de `/compact` con sincronizacion en vivo del medidor de contexto.
- Guarda de RAM previa al envio de prompts y alerta de bloqueo si no llegan tokens en 15 segundos.
- Gestion de cinco modelos curados con alias: Flint 1.1, Qwen4-35B-A3B, Inkling-2-Mini, Qwen3.8-Flash-Next y DeepSeek-V4.1-Coder.
- Deteccion y ajuste automatico de hardware (`kinetrex doctor`, `kinetrex fit`).
- Verificacion de integridad de instaladores mediante SHA-256 y enlaces a informes de VirusTotal.

## Casos de uso

- Ejecucion de modelos MoE grandes en portatiles Windows de gama media: con una GTX 1650 de 4 GB y 16 GB de RAM dual-channel, el runtime carga pesos paginados desde SSD y mantiene velocidades de 24-27 t/s en modelos de 35B-40B con cuantizaciones NVFP4 o IQ4_XS, algo inviable con carga completa en VRAM.
- Desarrollo y pruebas en entornos sin GPU: la edicion CPU-only (34,24 MiB de instalador) permite ejecutar los mismos modelos en cualquier x86_64 con AVX2 o AVX-512, con velocidades de 7-13 t/s segun modelo y cuantizacion, util para validar prompts y flujos antes de pasar a hardware con GPU.
- Asistentes de codigo locales con contexto largo: DeepSeek-V4.1-Coder (280B/16B activos, IQ2_XXS) se ejecuta a 3,0 t/s en 4k y 2,9 t/s en 16k sobre Tier 3 CUDA Beta, adecuado para tareas de generacion de codigo por lotes o revisiones asincronas donde la latencia no es critica.
- Flujos de trabajo con razonamiento controlado: el atajo `Alt+T` ajusta el presupuesto de razonamiento, permitiendo limitar el coste computacional en tareas simples y ampliarlo en problemas complejos sin cambiar de modelo.
- Analisis de documentos con OCR: `Alt+V` activa entrada de imagenes con enfoque OCR-first, util para extraer texto de capturas o escaneos antes de pasarlo al modelo en un mismo flujo de chat.
- Recuperacion de estado en sesiones largas: `/rewind` con snapshots en SSD y `/compact` con precalentamiento permiten deshacer turnos y compactar contexto sin agotar el pool de RAM, relevante en conversaciones multi-turno extensas sobre hardware limitado.
- Integracion en pipelines de desarrollo en Windows: la CLI `kinetrex` con subcomandos (`pull`, `chat`, `doctor`, `fit`) y alias de modelos facilita scripting y automatizacion de pruebas de modelos cuantizados en maquinas de desarrollo.

## Benchmarks y rendimiento

Datos publicados en la model card sobre hardware de referencia (AMD Ryzen 5 5600H, 16 GB DDR4 dual-channel, NVIDIA GTX 1650 4 GB VRAM, SSD NVMe PCIe, Windows 11):

| Modelo | Parametros y cuantizacion | ConPTY 4k / 16k | Bench / CPU Tier 1 | Retencion de calidad |
|---|---|---|---|---|
| Flint 1.1 | 39,8B / 2,5B (NVFP4) | 26,6 t/s / 26,8 t/s | 25,15 t/s bench · 13,38 t/s CPU | 98,7% (suites de codigo) |
| Qwen4-35B-A3B | 35B / 3B (IQ4_XS) | 24,7 t/s / 24,6 t/s | 22,61 / 22,54 t/s cold bench | 8,2430 WikiText-2 PPL |
| Inkling-2-Mini | 26,4B / 5,4B (Q2_K_XL) | 14,2 t/s / 13,8 t/s | 8,86 t/s CPU | 98,0% |
| Inkling-2-Mini | 26,4B / 5,4B (IQ3_S) | 12,9 t/s / 13,0 t/s | 12,22 t/s bench · 7,60 t/s CPU | 99,2% |
| Qwen3.8-Flash-Next | 125B / 6B (IQ3_XXS) | 9,6 t/s / 9,4 t/s | 9,71 t/s (`--fast`) | 99,4% |
| DeepSeek-V4.1-Coder | 280B / 16B (IQ2_XXS) | 3,0 t/s / 2,9 t/s | Tier 3 (Beta) CUDA | 280B async coding |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tier 1 (CPU-only): cualquier PC x86_64 moderno con AVX2 o AVX-512 y 16 GB de RAM dual-channel. Instalador de 34,24 MiB. Velocidades de 7,60 a 13,38 t/s segun modelo.
- Tier 2 (CUDA): NVIDIA GTX 1650 (4 GB VRAM) o superior mas 16 GB de RAM dual-channel. Instalador de 559,30 MiB. Velocidades de 12,9 a 26,8 t/s en los modelos probados.
- Tier 3 (Beta CUDA): necesario para DeepSeek-V4.1-Coder (280B), con 3,0 t/s a 4k.
- VRAM estimada: 4 GB es el minimo anunciado; el runtime pagina pesos desde SSD, por lo que la VRAM no escala con el tamano total del modelo.
- Requisito critico: RAM dual-channel (`2x8 GB` emparejadas); la RAM single-channel reduce el ancho de banda y las velocidades de token/s.
- Almacenamiento: SSD NVMe PCIe recomendado, dado que el mecanismo out-of-core lee pesos desde disco.
- Opciones de despliegue: instaladores Windows oficiales (CUDA y CPU-only) con CLI `kinetrex`; el proyecto se basa en un fork de llama.cpp, pero no se documentan integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: los valores de la tabla de benchmarks son la unica referencia publicada; no hay datos de latencia de primer token.

## Comparativa con modelos similares

KineT-rex es un runtime, no un modelo, por lo que la comparacion se establece con otras soluciones de ejecucion local de MoE en hardware limitado. No se dispone de datos comparativos publicados frente a alternativas como llama.cpp estandar, Ollama o LM Studio en el mismo hardware de referencia.

| Solucion | Enfoque | Soporte MoE grandes en 4 GB VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|
| KineT-rex | Runtime out-of-core propietario sobre fork de llama.cpp, Windows | Si, con paginacion `.ktpack` desde SSD (hasta 280B) | Other (open-core) | Instaladores Windows, repo en HF |
| llama.cpp | Motor de inferencia GGUF | Parcial, sin paginacion out-of-core nativa documentada | MIT | Multiplataforma, codigo abierto |
| Ollama | Gestor de modelos sobre llama.cpp | Limitado por VRAM/RAM disponibles | MIT | Multiplataforma |

## Limitaciones y advertencias

- El nucleo de ejecucion de alto rendimiento es propietario y se distribuye solo compilado dentro de los instaladores `.exe`; no es auditable ni modificable, a diferencia de la capa CLI publica.
- La licencia "other" restringe el uso del nucleo propietario a uso personal local y evaluacion, sin telemetria; el uso comercial requiere verificar los terminos exactos, que no se detallan en la informacion disponible.
- Solo soporta Windows; no hay versiones para Linux o macOS documentadas.
- El rendimiento depende criticamente de RAM dual-channel y SSD NVMe; en configuraciones single-channel o discos mecanicos las velocidades anunciadas no se cumplen.
- Las cuantizaciones muy agresivas (IQ2_XXS para 280B, Q2_K_XL para 26B) implican perdida de calidad frente a los pesos originales; la model card reporta retenciones del 98,0% al 99,4% solo para algunos modelos y suites.
- DeepSeek-V4.1-Coder esta en estado Beta (Tier 3) y a 3,0 t/s, lo que limita su uso interactivo.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion de los modelos subyacentes en la documentacion del runtime.
- Los modelos referenciados pertenecen a terceros (Blaze-Workshop, ISTA-DASLab) y sus licencias y condiciones son independientes de las de KineT-rex.
- El repositorio de Hugging Face tiene 0 descargas y 4 likes en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Blaze-Workshop/KineT-rex
- Web oficial y benchmarks interactivos: https://kinet-rex.pages.dev/
- Codigo open-core (CLI, ConPTY UI, tests, docs, packaging): https://github.com/Blaze-Workshop/KineT-rex
- Issues, benchmarks y peticiones de funcionalidades: https://github.com/Blaze-Workshop/KineT-rex-Docs/issues
- Modelo Flint 1.1 NVFP4 GGUF: https://huggingface.co/Blaze-Workshop/Flint-v1.1-NVFP4-GGUF
- Modelo Qwen4-35B-A3B GGUF: https://huggingface.co/Blaze-Workshop/Qwen4-35B-A3B-GGUF
- Modelo Inkling-2-Mini GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Modelo Qwen3.8-Flash-Next GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-GGUF
- Informe VirusTotal instalador CUDA: https://www.virustotal.com/gui/file/61a8e0b1bccebdaa1963b5c389e471582af35ecbb97fb908330069b9217ff772
- Informe VirusTotal instalador CPU-only: https://www.virustotal.com/gui/file/f9005b5343caef972e95f3c0984494d60c1496ae727196157ef48dd3d9ff12ce
