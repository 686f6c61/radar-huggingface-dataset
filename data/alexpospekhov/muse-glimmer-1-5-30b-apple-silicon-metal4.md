# alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4

## Resumen

Muse Glimmer 1.5 30B Apple Silicon Metal 4 es un empaquetado de pesos y shaders Metal precompilados para ejecutar de forma nativa en Swift 6.4 y Metal 4 el modelo denso de 30B parametros Muse Glimmer 1.5 de Meta (`meta-models/Muse-Glimmer-1.5-30B`) sobre Apple Silicon. Lo publica el desarrollador alexpospekhov y no contiene un modelo nuevo: reorganiza sin recuantizar dos artefactos ya cuantizados del proyecto JANGH2 (4,8 GB de matrices MLP en 2 bits y 5,7 GB de atencion y head de salida en Q8) en el orden de lanes SIMD 8x8 de Apple9 para carga directa por `mmap`.

El paquete resuelve un problema de ingenieria concreto: la cuantizacion JANGH2 original no esta dispuesta en el layout que necesitan los shaders Metal 4, de modo que un runtime nativo en Swift debia permutar en cada arranque o pagar conversiones en caliente. Con estos weight banks, un Mac con memoria unificada puede cargar las matrices y empezar a decodificar con `mmap` y decodificacion especulativa (`dflash2`), sin GPU discreta ni framework de Python.

Es relevante porque demuestra inferencia on-device de un transformer denso de 30B en 2 bits con tasas de decodificacion medidas de 78 a 107 IDs/s en un M3 Max de 48 GB, y porque publica medidas reproducibles (SHA256SUMS, benchmarks por prompt, KV cache en SSD) que permiten evaluar el coste real de llevar un modelo de este tamano a portatiles Apple. El modelo base solo soporta ingles y la licencia del empaquetado es source-available, no Apache-2.0 como el upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse Glimmer 1.5 30B); el repo contiene weight banks SIMD empaquetados y shaders Metal 4.1 |
| Parametros totales | 30B (heredados del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones (KV global inicial de 0,81 GiB segun las mediciones publicadas) |
| Tipos de cuantizacion | 2-bit JANGH2 en capas MLP (formato Muse-MMA-v1) y Q8 en atencion y LM head (formato q8-bank); pesos empaquetados sin recuantizar |
| Idiomas soportados | ingles (`en`) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE, LicenseRef-MITNC-1.0) para el empaquetado; atribuciones upstream de Meta y OsaurusAI en Apache-2.0 |
| Formato de pesos | Directorios propios `Muse-MMA-v1/` y `q8-bank/` con `READY.json` y `order.bin`; assets aparte (`assets/`), checksums en `SHA256SUMS`; el runtime necesita ademas `dflash2/model.safetensors` del repo JANGH2 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 30B parametros de Meta (`meta-models/Muse-Glimmer-1.5-30B`), del que este repositorio no modifica arquitectura ni entrenamiento: solo redistribuye sus matrices ya cuantizadas por OsaurusAI en `OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2` (revision `e937ba1ff7043485ab9b244a96e372ce455aa6f3`). El reprocesado consiste en permutar las matrices MLP en 2 bits JANGH2 (4,8 GB, 52 capas) y los bancos de atencion y LM head en Q8 (5,7 GB, 52 bancos mas head) al orden de lanes SIMD 8x8 de Apple9, eliminando la recuantizacion y permitiendo carga directa en memoria.

La innovacion tecnica esta en la capa de ejecucion: shaders Metal 4.1 compilados (`assets/`), decodificacion especulativa con el componente `dflash2`, KV cache persistente en SSD en formato `.m4apc` y un runtime CLI/agente escrito en Swift 6.4 sobre `mmap`. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la documentacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento "oculto" con modo de esfuerzo configurable: las mediciones separan IDs emitidos (incluye razonamiento oculto y marcadores de fin) de tokens visibles.
- Agente de codigo nativo en Swift: el repo incluye un CLI (`muse-cli`) y un agente interactivo con HUD de GPU.
- Tool calling / function calling: la suite de 20 tareas reporta uso de BFCL (BFCL avg de 128,3 tok/s y 16/20 tareas superadas).
- Decodificacion especulativa (`dflash2`) con verificacion por rondas.
- KV cache con persistencia en SSD y reutilizacion parcial: en una prueba de reinicio en frio con 2 turnos se reutilizaron 1.379 de 1.402 posiciones con 88,3 ms de carga posterior (288 MB).
- Generacion de tablas y resumenes de texto estructurado (casos medidos: resumen de bugs, historia de gruas, generacion de tablas).
- No incluye torre de vision: la inferencia es solo texto.

## Casos de uso

- Agente de codigo local en Mac: el runtime nativo y el CLI permiten lanzar tareas de edicion y resumen de codigo sin conexion ni GPU discreta, con el modelo en 2 bits ocupando unos 11,32 GB de matrices principales.
- Asistente conversacional on-device para portatiles Apple: con 32.768 posiciones de contexto y KV en SSD reutilizable (1.379/1.402 posiciones reaprovechadas), se pueden mantener sesiones largas entre reinicios de la aplicacion.
- Automatizacion de tareas con herramientas (function calling): la suite de 20 tareas con BFCL indica que el modelo puede encadenar llamadas a funciones dentro de un agente de escritorio.
- Generacion de tablas y reportes a partir de datos: la captura de referencia promedia 109,66 tokens/s en un turno de generacion de tablas, lo que lo hace util para herramientas ofimaticas locales.
- Resumenes y extraccion estructurada de logs o issues: el prompt de resumen de bugs alcanza 106,75 IDs/s, adecuado para procesar lotes de incidencias en local.
- Prototipado de investigacion en inferencia 2-bit en Apple Silicon: los weight banks permiten medir el efecto de layout SIMD y decodificacion especulativa sin implementar la cuantizacion desde cero.
- Despliegue embebido en aplicaciones macOS nativas: al ser وزن banks con `mmap` y shaders precompilados, se integran en una app Swift sin servidor de inferencia externo.

## Benchmarks y rendimiento

Mediciones publicadas en el repositorio, todas en un MacBook Pro M3 Max de 48 GB con macOS 27.3 y Swift 6.4, decodificacion codiciosa, esfuerzo bajo y contexto nuevo:

| Prueba | Tasa de decodificacion | Metrica visible o de tarea | Notas |
|---|---|---|---|
| EN14 sostenido (14 x 18, 21 min) | 78,16 IDs/s tras el primer token | 11,81 tokens visibles/s | 252/252 exactos |
| Prompt mas rapido (resumen de bugs) | 106,75 IDs/s | 15,63 tokens visibles/s | 16 de 18 ejecuciones por encima de 100 |
| Prompt mas lento (historia de gruas) | 45,65 IDs/s | 15,94 tokens visibles/s | 2,97 IDs/ronda |
| Reinicio en frio con KV en SSD (2 turnos) | 101,53 / 97,33 tokens/s | 88,3 ms tras carga (288 MB) | 1.379/1.402 reutilizados |
| Suite de agentes de 20 tareas | 82,8 tokens/s de mediana | 16/20 superadas | BFCL: media de 128,3 tok/s |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks estandar en la informacion disponible. El autor advierte explicitamente de que sus cifras no son comparables con el benchmark de Meta de 55,6 tokens/s en un M5 Max, que uso entrada de 128 tokens, batch 1, verificacion fija de 8 posiciones y pesos y trazas distintos.

## Requisitos de hardware

- Memoria: 11,32 GB de matrices principales mas 0,81 GiB de KV global inicial a 32.768 posiciones; el proceso requiere ademas margenes de memoria unificada del sistema. Los Mac con menos memoria unificada no se han probado.
- Hardware validado: un unico MacBook Pro M3 Max de 48 GB con macOS 27.3; se requiere Apple Silicon, macOS 26+ y Swift 6.4.
- GPU recomendadas: Apple Silicon con Metal 4.1 (orden de lanes SIMD Apple9). No se documenta soporte para A100, H100 ni RTX 4090, ni se distribuyen shaders para esas plataformas.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con memoria unificada; no hay datos para configuraciones de 24 GB o 32 GB.
- Opciones de despliegue: runtime propio `MuseMetal4` (Swift 6.4) con `muse-cli` y agente interactivo; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,16 IDs/s sostenidos, pico de 106,75 IDs/s y minimo de 45,65 IDs/s; 88,3 ms de carga de KV de 288 MB desde SSD; mediana de 82,8 tokens/s en la suite de agentes.
- Almacenamiento: 11,3 GB del repositorio mas el repo JANGH2 base (incluido `dflash2/model.safetensors`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B Apple Silicon Metal 4 (este repo) | 30B denso en 2-bit/Q8 | 32.768 | 78,16 IDs/s sostenidos en M3 Max de 48 GB | MITNC-1.0 (empaquetado) | Hugging Face, runtime Swift propio |
| OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2 | 30B denso en 2-bit JANGH2 | no disponible en esta ficha | no disponible | Apache-2.0 segun el NOTICE | Hugging Face, misma cuantizacion sin empaquetar para Metal |
| meta-models/Muse-Glimmer-1.5-30B | 30B denso | no disponible en esta ficha | 55,6 tokens/s en M5 Max segun la nota del autor (configuracion no comparable) | no disponible en esta ficha (atribucion Apache-2.0) | Hugging Face |
| Muse Glimmer 1.5 30B JANGH2 con otro runtime compatible | 30B denso en 2-bit | no disponible | no disponible | no disponible | Requiere implementar el layout SIMD y los shaders Metal 4 |

No se dispone de datos de benchmarks comparables con otros modelos de 30B en Apple Silicon en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de revision: requiere `OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2` en la revision `e937ba1ff7043485ab9b244a96e372ce455aa6f3`, incluido `dflash2/model.safetensors`; no funciona con el snapshot `main` actual.
- Solo texto: la torre de vision no esta incluida en el empaquetado.
- Solo ingles: el pipeline `text-generation` declara unicamente el idioma `en`; no hay datos de calidad en castellano.
- Plataforma muy restringida: Apple Silicon con macOS 26+ y Swift 6.4; solo se ha validado en un M3 Max de 48 GB, y Macs con menos memoria unificada quedan sin probar. La memoria fijada (`wired`) a nivel de sistema puede diferir del footprint del proceso.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas; al ser un modelo denso cuantizado a 2 bits, el degradado de calidad frente al 30B original no esta cuantificado en la documentacion.
- Rendimiento heterogeneo: la tasa del prompt mas lento cae a 45,65 IDs/s, menos de la mitad que el prompt mas rapido.
- Licencia no completamente abierta: el empaquetado usa MITNC-1.0 (MIT + NO CLAUDE), que anade una clausula de prohibicion de uso con Claude; conviene revisar `LICENSE` y `NOTICE` antes de uso comercial. Las atribuciones Apache-2.0 de Meta y OsaurusAI se conservan en `NOTICE`.
- Cargas de trabajo no validadas: no hay datos de batch mayor que 1, ni de throughput con prompts largos o temperatura distinta de la decodificacion codiciosa.
- Integracion: `library_name: custom` implica que el repositorio no es consumible por frameworks estandar; exige compilar el proyecto Swift del repositorio de codigo fuente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4
- Codigo fuente y runtime: https://github.com/alexpospekhov/muse-glimmer-apple-silicon
- Blog tecnico: https://huggingface.co/blog/alexpospekhov/muse-glimmer-30b-apple-silicon
- Coleccion: https://huggingface.co/collections/alexpospekhov/muse-glimmer-15-30b-for-apple-silicon-6b2b93f120d78c844d93f5b9
- Modelo base cuantizado: https://huggingface.co/OsaurusAI/Muse-Glimmer-1.5-30B-JANGH2
- Modelo base original (referencia del autor): `meta-models/Muse-Glimmer-1.5-30B`
- DOI asociado: https://doi.org/10.57967/hf/12737
- Miniatura: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4/resolve/main/visuals/00-thumbnail-1200x648.png
- Demo en video: https://huggingface.co/alexpospekhov/Muse-Glimmer-1.5-30B-Apple-Silicon-Metal4/resolve/main/visuals/muse-ghostty.mp4
