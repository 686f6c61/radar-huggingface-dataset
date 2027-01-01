# alexvnesta/Hy4.1-flash-FITQ2-6.0bpw

## Resumen

Hy4.1-flash-FITQ2-6.0bpw es una cuantización casi sin pérdida del modelo multimodal tencent/Hy4.1-flash, publicada por el usuario alexvnesta en Hugging Face el 29 de diciembre de 2026. El modelo base es un transformer MoE de la familia Hunyuan de Tencent con torre de visión SigLIP2, tablas Engram y un borrador especulativo DFly 2.1; el repositorio cuantizado conserva esos componentes en BF16 exacto y comprime el resto con el formato propietario FITQ 2.0 a una media de 6,00 bits por peso.

La relevancia de esta ficha es práctica: el autor ofrece una alternativa de ~231,72 GiB en disco a un checkpoint BF16 mucho mayor, con el objetivo declarado de servir el modelo en dos GPU de 80 GB (por ejemplo, 2× A100 80GB PCIe) con hasta 400K tokens de contexto y una caché KV BF16 de 1,58M tokens. El modelo tiene 124.386.709.737 parámetros en sus pesos completos según metadatos del Hub, y el paquete incluye artefactos de verificación (`fitq verify`), informes de evaluación y un plugin SM80 de vLLM publicado en GitHub.

Advertencia importante: gran parte de las cifras de calidad que aparecen en la model card son métricas del formato de cuantización frente a la referencia BF16 del base, no comparativas oficiales del modelo base. El propio repositorio no documenta idiomas soportados ni resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Hunyuan) con torre de visión SigLIP2, tablas Engram y borrador especulativo DFly 2.1 |
| Parámetros totales | 124.386.709.737 (pesos completos del modelo base, metadatos Hub); parámetros activos: no disponible |
| Longitud de contexto | Hasta 400K tokens en el despliegue recomendado (2× 80 GB, PP=2); el base ha sido probado con 10,5K, 32K y 400K en la model card |
| Tipos de cuantización | FITQ 2.0 con codebook mixto de 6,00 bpw medio: `plain8`, `fq6`, `fq5p5`, `fq5`, `fq4p5`, `fq4`, `fq3p5`, `fq3`, `fq2p5`, `fq2`; cuantización de activaciones dinámica por bloques A8 de 128 |
| Idiomas soportados | No disponible en la información del repositorio; la evaluación reporta dominio multilingüe, sin listar idiomas |
| Licencia | `tencent-hy-license` (campo `license: other` en el Hub); el archivo `LICENSE` del repositorio es el que rige |
| Formato de pesos | Safetensors, 39 shards de ~4 GiB cada uno; incluye `fitq_manifest.json` y `eval_report.json` |
| Tamaño en disco | 231,72 GiB (248,80 GB); peso GPU de texto 111,19 GiB; peso GPU total 113,64 GiB; tablas Engram en host 118,02 GiB en BF16 |
| Compatibilidad de paralelismo | TP=1, TP=2, TP=4 y PP=2 con partición 24,18 capas en 2× 80 GB |
| SHA-256 de pesos | `0c2d1119186a397565fe0f5208552619cad6749fdeadee2b60508329da9a4088` |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy4.1-flash, un transformer MoE con capacidades de visión y lenguaje, que en la model card del cuantizado se describe como un modelo "agentic" y "reasoning" apto para tareas de computer-use y generación de código. La cuantización conserva en BF16 exacto la torre de visión SigLIP2 (0,87 GiB), el borrador especulativo DFly 2.1 (1,59 GiB), las tablas Engram (118,02 GiB, servidas desde RAM de host o NVMe), los embeddings, `lm_head` y 333 tensores autoprotegidos por alta sensibilidad; el resto de pesos de texto se reparte entre los distintos niveles del codebook FITQ 2.0.

El proceso de cuantización, realizado con `Morrowmake/fitq` v2.0.3, usa sensibilidad de Hessian bilateral de gradiente de salida (`H_out`) con `FITQ_DAMP=0.05`. La verificación de integridad reporta 65.074 de 65.074 hashes de payload verificados, 99.223.552 escalas finitas y compatibilidad con TP=1, 2 y 4. Nota relevante: el repositorio describe un plugin propio de vLLM 0.36.0 para SM80 (`alexvnesta/hy41-fitq2-sm80`), que incluye kernels tiled de MoE `plain8` para SM80, un planificador MoE `FITQ2_HEAVY_FIRST=1`, un IndexPool Triton fusionado y `PickGroupsFused`, particiones de atención SWA=6 / DSA=7, `DFly 2.1 k=7` y guiado de pesos (weightless steering) rank-k seguro para grafos CUDA. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento de varios pasos; el modo `effort=high` aparece en las evaluaciones del autor.
- Generación de código y artefactos web: shaders WebGL, aplicaciones web y escenas Three.js aparecen en las evaluaciones benchmark del repositorio.
- Razonamiento visual y computer-use: evaluación ScreenSpot-v2 con 102 capturas del modelo base sobre el cuantizado.
- Llamada a herramientas (tool calling / function calling) con JSON; la model card reporta 100,0% de JSON válido y 96,67% de herramienta más argumentos correctos en sus pruebas.
- Multimodal image-text-to-text mediante la torre SigLIP2 conservada en BF16.
- Evocación de contexto (*long-context recall*): 3/3 aciertos verbatim en una prueba multi-needle de 32K tokens.
- Descodificación especulativa nativa con el borrador DFly 2.1, preservado en BF16.
- Capacidad de "steering" por request con pesos rank-k sin pesos extra, según el plugin de despliegue del autor.
- Idiomas soportados: no disponible; la evaluación cubre dominio multilingüe pero sin detallar la lista.

## Casos de uso

- Generación y edición de código en producción: el modelo puede integrarse en pipelines de CI/CD o asistentes de IDE que necesiten tool calling con JSON válido; la model card verifica 100,0% de JSON válido y 96,67% de herramienta más argumentos correctos, y reporta un Top-5 del 100,00% en el dominio de código.
- Atención al cliente automatizada multimodal: el despliegue recomendado soporta hasta 400K tokens de contexto con caché KV BF16 de 1,58M tokens, lo que permite conversaciones multi-turno con historial extenso y capturas de pantalla como entrada.
- Agentes de automatización de interfaz (computer-use): la evaluación ScreenSpot-v2 del modelo cuantizado presenta 90,20% (92/102) frente al 87,25% del API FP8, lo que lo hace adecuado para pipelines de clics, rellenado de formularios y control de navegador.
- Asistentes técnicos sobre documentos largos: con recall verbatim 3/3 en 32K tokens y contexto efectivo sostenido en 10,5K+ en pruebas de evaluación, puede usarse para consulta sobre manuales, normativa y documentación técnica.
- Generación de prototipos web y shaders: las evaluaciones del autor miden tareas Three.js, WebGL y aplicaciones web; el modelo puede servir para generar prototipos, aunque la puntuación en shaders (82,5) es inferior a la del API FP8 (91,2).
- Análisis de imágenes en flujos de calidad y revisión: la torre SigLIP2 en BF16 permite tareas de inspección visual y descripción; la model card lo respalda en el dominio de visión multimodal.
- Servicio autoalojado en investigación con 2× A100 80GB: el paquete con plugin vLLM SM80 permite servir el modelo con PP=2 y TP=2/4 en hardware común de un clúster interno, evitando costes de API y manteniendo pesos controlados.
- Evaluación de cuantizaciones y terrorismo de rendimiento: el repositorio incluye `eval_report.json` y `fitq_manifest.json`, útil para reproducir estudios de cuantización frente a BF16 en una comunidad de investigación.

## Benchmarks y rendimiento

La model card publica métricas del cuantizado frente a la referencia BF16 del modelo base, no resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Estos son los datos disponibles:

| Métrica | Resultado |
|---|---|
| Perplexity vs BF16 (referencia 3,0275) | 3,0130 (-0,48%) frente a 4,08 bpw (+0,36%) |
| Divergencia KL media (cuerpo de razonamiento) | 0,00284 vs 0,00471 a 4,08 bpw (1,66×) |
| KL por dominio (4,08 bpw / 6,00 bpw) | Code 0,00342 / 0,00189; Structured 0,00321 / 0,00195; STEM 0,00413 / 0,00267; Agentic 0,00657 / 0,00395; Multilingual 0,00807 / 0,00399; Long Context 10,5K 0,00707 / 0,00415; Chat 0,01163 / 0,00607 |
| Top-5 token match (6.00 bpw) | 100,00% en 6 de 7 dominios; 99,98% en longitud 10,5K |
| Flips de alta confianza (p ≥ 0,9) | 0 / 50.670 |
| ScreenSpot-v2 (n=102) | 90,20% (92/102) vs 87,25% del API FP8 |
| Orbital slingshot (3D physics) | 96,3 (61,3K tokens) vs FP8 96,0 (57,9K) y DeepSeek 1214 73,0 (245,6K) |
| Browser OS (web app) | 96,0 (44,6K tokens) vs FP8 100,0 (48,7K) y DeepSeek 1214 96,0 (255,4K) |
| N64 Portals (WebGL shader) | 82,5 (95,2K tokens) vs FP8 91,2 (55,8K) y DeepSeek 1214 80,3 (322,1K) |
| Courtyard (3D PBR) | 100,0 (6/6 checks, 79,8K tokens); media 99,3 en N=4 |
| Recall 32K multi-needle | 3/3 aciertos verbatim |
| Tool calling JSON | 100,0% JSON válido / 96,67% herramienta+args |

## Requisitos de hardware

- VRAM estimada para inferencia: 111,19 GiB en GPU para los pesos de texto y 113,64 GiB totales (incluyendo torre de visión 0,87 GiB y borrador DFly 2.1 1,59 GiB). Las tablas Engram (118,02 GiB en BF16) se sirven desde RAM de host o NVMe, no desde VRAM.
- GPU recomendadas: 2× NVIDIA A100 80GB PCIe con PP=2 y partición de capas 24,18, o configuraciones TP=2 / TP=4. El despliegue de referencia fue construido y servido en esa plataforma con el plugin SM80 del autor.
- Cabe en GPU consumer: no disponible para un modelo de este tamaño; el repositorio asume dos GPU de 80 GB.
- Opciones de despliegue: vLLM 0.36.0 con el plugin `alexvnesta/hy41-fitq2-sm80`; llama.cpp, Ollama, TGI u otros no aparecen documentados en la información disponible.
- Latencia y rendimiento: el arranque en frío se cita en 180 s con la partición 22,20 (`VLLM_PP_LAYER_PARTITION=22,20`) y 842.216 tokens de caché KV BF16 (2,06× a 400K de contexto). No hay throughput medido en tokens/s en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4.1-flash-FITQ2-6.0bpw (este) | 124,39B totales (activos no disponibles) | Hasta 400K en 2× 80 GB | tencent-hy-license (other) | Hugging Face, 37 descargas y 3 likes en la información disponible | Cuantizado a 6,00 bpw, 231,72 GiB en disco |
| tencent/Hy4.1-flash (base BF16) | 124,39B | No disponible en la ficha | tencent-hy-license | Hugging Face | Referencia BF16 usada en las métricas (perplexity 3,0275) |
| Hy4.1-Flash FP8 (API) | No disponible | No disponible | Servicio vía OpenRouter | API | Referencia en benchmarks del autor: ScreenSpot-v2 87,25%, shader 91,2, web app 100,0 |
| DeepSeek-V4.1-Flash 1214 | No disponible | No disponible | No disponible | API | Usado como comparativa en benchmarks del autor: 73,0 en física 3D, 96,0 en web app, 80,3 en shader |

Los valores de cuantización a 4,08 bpw aparecen en la model card únicamente como referencia interna de KL, sin modelo o repositorio identificado. No hay comparativas oficiales con otros modelos de la misma familia o tamaño en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no evaluado en la información disponible; los "flips de alta confianza" 0/50.670 y el Top-5 del 100% miden fidelidad del cuantizado frente a BF16, no corrección factual.
- Limitaciones de contexto e idioma: no se listan idiomas soportados; las pruebas de longitud son 10,5K, 32K y 400K en el despliegue recomendado, y no cubren todos los dominios.
- Restricción de licencia: la licencia es `tencent-hy-license` con campo `other` en el Hub. Es obligatorio leer el `LICENSE` del repositorio base antes de cualquier uso comercial; no se puede asumir uso libre ni permisivo.
- Dependencia del plugin: el rendimiento declarado (kernels SM80, planificador MoE, IndexPool Triton, guiado de pesos) depende del plugin `alexvnesta/hy41-fitq2-sm80` sobre vLLM 0.36.0; otros motores de servicio no aparecen soportados en la información disponible.
- Tamaño y recursos: 248,80 GB en disco más 118,02 GiB de tablas Engram en host implican requisitos de RAM/NVMe no triviales; en un equipo de una sola GPU no cabe.
- Pruebas de calidad limitadas: las cifras de KL, Top-5 y perplexity provienen de 84 documentos y 88.450 tokens puntuados; son indicativas del cuantizado frente a BF16, no un benchmark de capacidades.
- Incompatibilidad con formatos comunes: no se declara exportación a GGUF ni soporte de llama.cpp/Ollama, lo que limita su uso en despliegues de escritorio.
- Idioma de la ficha y del repositorio: la información está en inglés y en castellano solo existe la ficha; los idiomas reales soportados por el modelo base no están verificados aquí.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/alexvnesta/Hy4.1-flash-FITQ2-6.0bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Herramienta de cuantización FITQ: https://github.com/Morrowmake/fitq
- Plugin SM80 / vLLM del autor: https://github.com/alexvnesta/hy41-fitq2-sm80
- Licencia: `LICENSE` incluido en el repositorio de Hugging Face
- Artefactos de verificación: `fitq_manifest.json` y `eval_report.json` en el repositorio de Hugging Face
