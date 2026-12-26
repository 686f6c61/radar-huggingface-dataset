# Guldfisk5682/Qwen4-35B-A3B-strata-ultimate-compact

## Resumen

Qwen4-35B-A3B Strata Ultimate-Compact es una cuantizacion comunitaria no oficial del modelo Qwen4-35B-A3B (arquitectura MoE con 35B parametros totales y 3B activos), distribuida por el usuario Guldfisk5682 en formato propio del motor Strata. Su objetivo es reducir el consumo de VRAM del tronco denso residente a 2,71 GB para que el modelo completo pueda ejecutarse en GPUs de 6-8 GB de VRAM, manteniendo los 256 expertos enrutados sin poda (10.240 expertos en total).

El pack rebalancea el presupuesto de memoria respecto al pack oficial Compact (12 GB): rebaja el tronco denso de Q8_0 a Q5_K/Q4_K (875 MB menos de VRAM residente) y elimina los expertos en 1,58 bits (S1.5) sustituyendolos por cuantizacion GPTQ con suelo S2_E8P y proteccion S3_K/S4_K en capas sensibles. Segun el autor, iguala al Compact oficial en la suite de calidad de Strata (454 preguntas: 401/454 = 88,3 %, McNemar p = 1,0000).

Es relevante porque permite ejecutar un MoE de 35B con contexto declarado de hasta 160K en hardware de consumo modesto (por ejemplo, RTX 4050/3060 Laptop con 16 GB de RAM), a cambio de depender del motor Strata y de ficheros auxiliares externos (tabla PLE, MTP y Vision) alojados en otro repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B), 40 capas segun la model card; incluye componentes GDN, QSA, PLE y MTP segun el texto del autor |
| Parametros totales | 35B declarados en el nombre del modelo base; los metadatos del Hub registran 2.833.216.640 parametros en los pesos del repositorio (tronco denso cuantizado) |
| Parametros activos | 3B (A3B del modelo base) |
| Longitud de contexto | Hasta 163.840 tokens (160K) con `--max-context 163840` y `--kv k8v4` en 6 GB de VRAM, segun el autor |
| Tipos de cuantizacion | Tronco denso: Q5_K (lm_head y capas L0, L1, L38, L39) y Q4_K (L2..L37). Expertos enrutados: GPTQ con suelo S2_E8P y S3_K/S4_K en capas sensibles; media 2,31 bpw. KV cache k8v4. PLE en Q4 |
| Idiomas soportados | No disponible (perfil de enrutado bilingue EN/ZH mencionado por el autor) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF denso (DenseQ4K, 2,71 GB) + `.strata` de expertos (12,39 GB); ficheros opcionales `.strata` de MTP y Vision; tabla PLE en GGUF externo |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, un transformer de tipo mixture-of-experts con 256 expertos enrutados y 3B parametros activos. La model card menciona que el tronco denso incluye `lm_head`, 120 expertos compartidos, 150 matrices GDN y 160 proyecciones QSA, y que existe una tabla de lookup PLE (que no consume VRAM si se lee con `--ple-io direct`) y una capa MTP para decodificacion especulativa con K=3.

No se detalla el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). El proceso de cuantizacion descrito por el autor consiste en GPTQ ponderado por Hessiana sobre 40 capas con datos bilingues EN/ZH, sin poda de expertos (los 10.240 expertos enrutados se conservan), aplicando S3_K/S4_K en capas frontera (L0..L3, L28..L39) y en expertos "calientes"/bilingues, con un perfil de enrutado (`profile_bilingual.bin`, 82 KB) para la cache de expertos. El autor afirma que la decodificacion especulativa MTP y la entrada de imagen Vision son compatibles mediante ficheros auxiliares del repositorio oficial de Strata.

## Capacidades

- Generacion de texto conversacional en modo `text-generation`.
- Razonamiento con modo thinking activado (presupuesto de pensamiento `answer_room` de 12.288 tokens en la evaluacion).
- Generacion de codigo (evaluado con HumanEval, 164 preguntas).
- Matematicas (evaluado con GSM8K, 150 preguntas).
- Conocimiento general de nivel profesional (evaluado con MMLU-Pro, 140 preguntas).
- Decodificacion especulativa con MTP K=3 mediante fichero `.strata` opcional.
- Entrada multimodal de imagen mediante fichero Vision `.strata` opcional.
- Perfil de enrutado de expertos bilingue EN/ZH; el conjunto exacto de idiomas soportados no esta documentado.
- Contexto largo de hasta 160K con crecimiento elastico de KV.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Ejecucion local en portatiles con GPU de 6 GB: el objetivo declarado es un RTX 4050/3060 Laptop con 16 GB de RAM, usando el tronco denso de 2,71 GB y cache caliente de expertos en VRAM junto a KV elastico.
- Asistente conversacional con contexto largo: con `--kv k8v4` y `--kv-grow` se alcanzan hasta 160K tokens, adecuado para resumir documentos extensos o mantener hilos de conversacion largos en local.
- Generacion de codigo asistida en local: la evaluacion incluye HumanEval (164 preguntas), por lo que el modelo esta orientado a completar y razonar sobre fragmentos de codigo sin salir del equipo del desarrollador.
- Resolucion de problemas matematicos paso a paso: con thinking activado y presupuesto de razonamiento de 12.288 tokens, util para tutoría o verificacion de derivaciones en local.
- Investigacion sobre cuantizacion de MoE: el pack documenta una estrategia concreta (GPTQ por capas, suelo S2_E8P, perfil de enrutado) y resultados frente a packs oficiales, sirviendo como referencia reproducible con el motor Strata.
- Analisis de imagenes en local: si se descarga el fichero Vision (0,89 GB) del repositorio oficial de Strata, el modelo acepta entrada de imagen para tareas de descripcion o preguntas sobre capturas.
- Servidor de inferencia en un unico nodo modesto: el lanzamiento `strata --serve` permite exponer el modelo como endpoint compatible para prototipos internos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite de calidad de Strata (454 preguntas: HumanEval 164 + GSM8K 150 + MMLU-Pro 140), decodificacion greedy (T=0), thinking activado y presupuesto de 12.288 tokens:

| Pack | Dense VRAM | GPU recomendada | HumanEval (164) | GSM8K (150) | MMLU-Pro (140) | ALL (454) | Avg tokens / respuesta |
|---|---|---|---|---|---|---|---|
| Ultimate-Compact (este repo) | 2,71 GB | 6-8 GB VRAM | no disponible | no disponible | no disponible | 401/454 (88,3 %) | no disponible |
| Compact oficial | 3,59 GB | 12 GB VRAM | no disponible | no disponible | no disponible | igualada (McNemar p = 1,0000) | no disponible |
| Balanced / Ultra / UD-Q4_K_XL | no disponible | 24 GB / 32 GB / no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card proporcionada se corta en la tabla; solo se ha transcrito el total ALL del pack Ultimate-Compact (401/454 = 88,3 %) y la equivalencia estadistica con Compact (p = 1,0000). No hay datos publicados de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM: 2,71 GB para el tronco denso residente; el autor indica que con `--vram-reserve-mib 300`, `--kv k8v4` y `--prefill 1024` cabe en 6 GB incluyendo cache caliente de expertos (1000-1200 slots) y KV elastico. El pack oficial Compact requiere 12 GB.
- RAM: el ejemplo del autor usa 16 GB de RAM para ejecutar expertos en cache elastica; la tabla PLE (11,52 GB) se lee desde disco con `--ple-io direct`.
- GPU objetivo: 6-8 GB VRAM (RTX 4050/3060 Laptop citados). No requiere A100/H100; en RTX 4090 o superiores sobraria VRAM, pero no se documenta comportamiento concreto.
- Almacenamiento: repo de 15,1 GB; ficheros necesarios: 12,39 GB (expertos) + 2,71 GB (tronco) + 11,52 GB (PLE) = unos 26,6 GB, mas 0,38 GB de MTP y 0,89 GB de Vision opcionales.
- Despliegue: exclusivamente motor Strata (v0.2.40 / engine 0.1.92 probados, requiere 0.2.26 o superior), con `strata --serve`. No hay compatibilidad declarada con vLLM, llama.cpp, Ollama ni TGI.
- Ajustes criticos: no combinar `--kv-grow` con `--prefill 4096` en 6 GB (un buffer de prefill de 4096 tokens consume ~1040 slots de expertos y puede impedir el crecimiento elastico de KV). La generacion del pack nativo (`tools/iq_pack.py`) tarda unos 15 segundos.

## Comparativa con modelos similares

| Modelo / pack | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Strata Ultimate-Compact (este repo) | 35B MoE (3B activos), 2,31 bpw expertos | 160K en 6 GB | 401/454 en suite Strata (88,3 %) | Apache-2.0 | Hugging Face, comunidad, 0 descargas, 0 likes |
| Qwen4-35B-A3B Strata Compact (oficial) | 35B MoE (3B activos) | no disponible | igual que Ultimate-Compact (p = 1,0000) | no disponible en la informacion | `strata-engine/Qwen4-35B-A3B-Strata`, 12 GB VRAM |
| Qwen4-35B-A3B Strata Balanced / Ultra (oficial) | 35B MoE (3B activos) | no disponible | no disponible (superior segun el autor) | no disponible en la informacion | mismo repo oficial, 24 GB / 32 GB |
| Qwen4-35B-A3B UD-Q4_K_XL | 35B MoE (3B activos) | no disponible | datos en `docs/bench-results/...ud-q4-k-xl`, no disponibles en esta ficha | no disponible | Strata docs |

No se dispone de datos de comparacion con modelos fuera del ecosistema Strata (por ejemplo, otros MoE de ~35B cuantizados en GGUF para llama.cpp) en la informacion buscada; la busqueda web solo devolvio contenido no relacionado sobre agregadores NFT.

## Limitaciones y advertencias

- Build no oficial: no proviene de Alibaba Qwen ni de los mantenedores de Strata; no hay garantia de mantenimiento ni de equivalencia con los packs oficiales.
- Dependencia fuerte del motor Strata: los ficheros `.strata` no sirven en vLLM, llama.cpp, Ollama ni TGI, y el repositorio no incluye la tabla PLE obligatoria (`Qwen4-35B-A3B-PLE-Q4.gguf`, 11,52 GB), que hay que descargar del repo oficial.
- Riesgo de alucinacion: inherente a un modelo de lenguaje de 35B MoE con cuantizacion agresiva (2,31 bpw medio en expertos); el 88,3 % en la suite no equivale a fiabilidad en dominios externos a HumanEval, GSM8K y MMLU-Pro.
- Idiomas: no estan documentados; el perfil de enrutado esta optimizado para EN/ZH y puede degradar el rendimiento en otros idiomas, incluido el castellano.
- Hardware: los ajustes publicados estan pensados para 6 GB de VRAM; configuraciones con `--prefill 4096` o sin `--expert-profile` pueden romper el crecimiento elastico de KV. La cache de expertos fuera de VRAM se apoya en la RAM del sistema.
- Licencia: se declara Apache-2.0 en el repo y en los metadatos; debe verificarse la licencia real del modelo base Qwen4-35B-A3B antes de uso comercial, ya que no consta en la informacion facilitada.
- Repositorio nuevo (creado y actualizado el 2026-12-26) con 0 descargas y 0 likes: no hay validacion independiente de los resultados declarados por el autor.
- El modelo base es Qwen4-35B-A3B, pero los metadatos del Hub muestran solo 2,83B parametros en los pesos del repo (tronco denso); no derivar de ello el tamano completo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Guldfisk5682/Qwen4-35B-A3B-strata-ultimate-compact
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio oficial de packs Strata (PLE, MTP, Vision): https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Motor Strata (codigo): https://github.com/Niko1221/Strata
- Descargas de Strata: https://github.com/Niko1221/Strata/releases/latest
- Resultados de benchmark de referencia: https://github.com/Niko1221/Strata/tree/main/docs/bench-results/2026-12-06-community-rtx-4070-qwen4-35b-a3b-ud-q4-k-xl
