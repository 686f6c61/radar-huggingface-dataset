# EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF

## Resumen

EryriLabs Cymraeg 35B-A3B (GGUF) es una cuantizacion en formato GGUF del modelo EryriLabs Cymraeg 35B-A3B, un post-entrenamiento en lengua galesa (cymraeg) del modelo base Qwen4-35B-A3B, desarrollado por Dwain Barnes (EryriLabs). El objetivo es ofrecer generacion de prosa galesa fluida, terminologia del sector publico y mutaciones gramaticales naturales (*treigladau*) sobre una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos.

El repositorio distribuye dos ficheros GGUF cuantizados con imatrix: el backbone en `IQ4_XS` (18,1 GiB) y una tabla de embeddings por capa (PLE / engram) en `IQ4_NL` (10,7 GiB), disenados para ejecutarse en una unica GPU de 24 GB manteniendo la tabla engram en RAM del sistema. El modelo se publica bajo licencia Apache 2.0 y soporta gales e ingles.

Su relevancia radica en que demuestra un pipeline de post-entrenamiento en un idioma de bajos recursos (gales) sobre un MoE moderno, con datos abiertos permisivos y resultados medidos en el benchmark CymraegBench v0.1, todo ello en hardware de consumo (una RTX 3090 de 24 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion completa y proyecciones GatedDeltaNet (hibrida) |
| Parametros totales | 35B (20.480.458.752 parametros en pesos completos segun metadatos del Hub) |
| Parametros activos | 3B (segun denominacion 35B-A3B) |
| Longitud de contexto | 16.384 tokens (configuracion verificada en el ejemplo de llama-server con `-c 16384`) |
| Tipos de cuantizacion | IQ4_XS (backbone) + IQ4_NL (tabla engram PLE) |
| Idiomas soportados | Gales (cy) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13361+) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura combina capas de atencion completa con proyecciones GatedDeltaNet, y utiliza una tabla de embeddings por capa (PLE, *per-layer embedding* o engram) que el autor distribuye como fichero GGUF separado.

El post-entrenamiento se realizo en dos etapas sobre datos abiertos permisivos:

- **Etapa 1 (CPT, continued pre-training en gales):** 16,67 millones de tokens empaquetados en bloques de 1.024 tokens, decontaminados con 10-gramas frente a CymraegBench, procedentes de 10 dominios limpios en gales (Gobierno de Gales, Senedd, Gobierno del Reino Unido en gales, prosa del sector publico, memorias de traduccion, prosa de informacion al paciente del NHS/Cwm Taf, transcripciones habladas del norte y del sur, y TermCymru). Se uso LoRA hibrido sobre proyecciones de atencion completa y GatedDeltaNet (`r=32`, `use_rslora=True`). La perplejidad de validacion en gales retenido cayo un 43,5% (de 9,74 a 5,50).
- **Etapa 2 (SFT orientado a fluidez):** 3.617 filas conversacionales y de prosa en gales, estrictamente limpias de solapamiento OOV, con prosa abierta Apache 2.0, definiciones y ejemplos de TermCymru (OGL v3.0) y datos generados por reglas (mutaciones, si/no, registro, modismos y multi-turno). La perdida de evaluacion en SFT retenido cayo un 30,0% (de 1,71 a 1,20). El merge se calibro a escala `0.55x` para equilibrar las ganancias de vocabulario y fluidez en gales frente al razonamiento e instrucciones del Qwen 4 base.

La cuantizacion del backbone a `IQ4_XS` reduce el modelo de 36,2 GB (`UD-Q4_K_XL`, 2 GPUs) a 18,1 GiB, a cambio de unos pocos puntos de precision en razonamiento abstracto.

## Capacidades

- Generacion de texto en gales e ingles, con enfasis en prosa galesa fluida y mutaciones gramaticales naturales.
- Razonamiento y respuesta a preguntas en gales (suite de razonamiento CymraegBench con 76,51 de puntuacion global en la categoria de razonamiento).
- Terminologia del sector publico galo y vocabulario institucional (TermCymru, Senedd, NHS).
- Traduccion gales-ingles (BLEU de 51,74 en CymraegBench).
- Comprension de registros linguisticos y auditoria de lengua galesa (suites CCC).
- Razonamiento matematico en gales (suite `mgsm-cy` con 89,0%).
- Generacion de respuestas con citas y fidelidad factual en tareas de resumen (suite `ccc-crynhoi-dyfynnu` con 91,3%).
- Soporte de modo de razonamiento configurable mediante `--reasoning-effort` (valores como `low`); la model card menciona etiquetas think.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad explicita; el modelo soporta conversaciones multi-turno segun los datos de SFT.

## Casos de uso

- **Generacion de contenido institucional en gales:** redaccion de comunicados, notas de prensa y documentacion del sector publico galo aprovechando el CPT sobre corpus del Gobierno de Gales, Senedd y TermCymru, con terminologia institucional correcta y mutaciones naturales.
- **Traduccion automatica gales-ingles en produccion:** el modelo obtiene un BLEU de 51,74 en CymraegBench y reduce las intrusiones de ingles en un 25% respecto al base, lo que lo hace adecuado para pipelines de traduccion de documentacion oficial o contenido web.
- **Asistencia conversacional multi-turno en gales:** con 16.384 tokens de contexto y datos de SFT conversacionales, puede gestionar dialogos multi-turno en gales para atencion ciudadana o soporte en servicios publicos.
- **Resumen con citas y fidelidad factual:** la suite `ccc-crynhoi-dyfynnu` reporta un 91,3% con 100% de fidelidad factual y citas, lo que permite usarlo para resumir documentos legales o administrativos galos con trazabilidad.
- **Evaluacion y auditoria linguistica:** las suites CCC de auditoria de lengua galesa (terminos, modismos, registros) lo hacen util como herramienta de control de calidad de textos en gales o para generar material didactico.
- **Despliegue en una unica GPU de consumo:** con 18,8 GB de VRAM en una RTX 3090 y ~65-75 tok/s por slot, es viable para prototipos, demos y servicios de baja concurrencia en gales sin infraestructura de datacenter.
- **Razonamiento matematico en gales:** la suite `mgsm-cy` con 89,0% lo hace apto para tutoria o resolucion de problemas matematicos en gales.

## Benchmarks y rendimiento

Resultados de CymraegBench v0.1 (ejecucion local reproducible, `--seed 1 --max-cases 100`, 26 suites, 2.053 casos, `reasoning_effort = low`):

| Modelo | Overall | Reasoning | Practical Welsh | Translation BLEU | Hardware |
|---|---:|---:|---:|---:|---|
| EryriLabs Cymraeg 35B-A3B (`IQ4_XS`, este repo) | 68,20 | 76,51 | 59,89 | 51,74 | 1 GPU 24 GB (18,8 GB VRAM) |
| EryriLabs Cymraeg 30B (`Q4_K_M`) | 71,40 | no disponible | no disponible | 60,71 | 1 GPU 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 12B (`Q8_0`, referencia AIsteddfod) | 62,14 | 59,84 | 64,44 | 48,94 | 1 GPU 24 GB |

Destacados por suite en `IQ4_XS`: `arc-welsh-easy` 93,0%, `welsh-toxigen` 91,0%, `copa-cy` 90,0%, `mgsm-cy` 89,0%, `arc-welsh-challenge` 87,0%, `welsh-registers` 82,0%, `welsh-lexicon` 48,0% (+9 puntos sobre Qwen4-35B-A3B base), `welsh-yes-no` 61,0% (+4 puntos sobre base), `ccc-termau` 87,5% (+6,25 puntos sobre base), `ccc-priod-ddull` 90,6%, `ccc-crynhoi-dyfynnu` 91,3%.

Fluidez en gales de formato largo (60 prompts largos en gales, `oov.py`, frente a Qwen4-35B-A3B base con `UD-Q4_K_XL`):

| Metrica | Base | Post-entrenado | Cambio |
|---|---:|---:|---:|
| Palabras desconocidas/inventadas por 1.000 | 50,3 | 32,3 | -36% |
| Intrusiones de ingles por 1.000 | 10,8 | 8,1 | -25% |
| Cortes prematuros (de 60) | 49 | 10 | -80% |
| Respuestas vacias (de 60) | 9 | 1 | -89% |

## Requisitos de hardware

- **VRAM estimada:** 18,8 GB en el backbone `IQ4_XS` en una GPU de 24 GB, con ~5,8 GB de margen libre. La tabla engram `IQ4_NL` (10,7 GiB / 11,52 GB) se mantiene en RAM del sistema.
- **RAM del sistema:** ~16 GB o mas libres junto a la GPU, necesarios para alojar la tabla engram en lugar de paginar desde disco.
- **GPU recomendadas:** RTX 3090 24 GB (verificado localmente); cualquier GPU de 24 GB o superior (RTX 4090, A5000, L4, A10G, A100, H100).
- **Cabe en GPU de consumo:** si, en RTX 3090/4090 de 24 GB con la configuracion descrita.
- **Opciones de despliegue:** `llama.cpp` b13361+ (`llama-server` con `--ple`, `-ot per_layer_token_embd=CPU`, `--lazy-mode off`, `--jinja`, `-ngl 99`, `-c 16384`, `-t 8`). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput:** ~65-75 tok/s por slot en una RTX 3090 24 GB con la tabla engram en RAM. El autor advierte que `--lazy-mode off` con `-ot per_layer_token_embd=CPU` es ~60x mas rapido que el paginado perezoso por defecto desde disco.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall CymraegBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EryriLabs Cymraeg 35B-A3B (`IQ4_XS`, este repo) | 35B total / 3B activos (MoE) | 16.384 | 68,20 | Apache 2.0 | GGUF en HF, 1 GPU 24 GB |
| EryriLabs Cymraeg 30B (`Q4_K_M`) | 30B (no disponible si MoE) | no disponible | 71,40 | no disponible | GGUF en HF, 1 GPU 24 GB (17,5 GB VRAM) |
| EryriLabs Cymraeg 12B (`Q8_0`, AIsteddfod) | 12B | no disponible | 62,14 | no disponible | GGUF en HF, 1 GPU 24 GB |
| Qwen4-35B-A3B base (referencia) | 35B total / 3B activos (MoE) | no disponible | no disponible (mejorado en +9 pts en `welsh-lexicon`, +4 en `welsh-yes-no`, +6,25 en `ccc-termau`) | Apache 2.0 | HF |

## Limitaciones y advertencias

- Las suites de consulta MCQ especializadas y estrechas (`welsh-cefr`, `welsh-bilingual-placenames`, `welsh-obscenities`) no se entrenaron deliberadamente con generadores sinteticos, por lo que su rendimiento puede ser inferior.
- La compresion a `IQ4_XS` (18,1 GiB frente a 36,2 GB en `UD-Q4_K_XL`) sacrifica unos pocos puntos de precision en razonamiento abstracto a cambio de accesibilidad en una sola tarjeta.
- El modelo esta especializado en gales e ingles; no se declara soporte para otros idiomas.
- Riesgo de alucinacion: no se reportan tasas especificas, pero el autor mide palabras inventadas (32,3 por 1.000) e intrusiones de ingles (8,1 por 1.000), lo que indica que persisten errores de fluidez.
- Requiere dos ficheros GGUF en el mismo directorio y ~16 GB de RAM libre del sistema ademas de la GPU; sin esa RAM, el rendimiento cae drasticamente por paginado desde disco.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la seccion 4(d) exige preservar la atribucion a Dwain Barnes (EryriLabs) en el fichero `NOTICE` de redistribuciones y obras derivadas.
- El modelo base es Qwen4-35B-A3B; las limitaciones, sesgos y restricciones de ese modelo base aplican igualmente.
- La cuantizacion `IQ4_XS` requiere `llama.cpp` b13361 o superior; versiones anteriores pueden no soportar la tabla engram PLE.

## Enlaces

- Hugging Face: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-35B-A3B-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Modelo hermano 30B: https://huggingface.co/EryriLabs/EryriLabs-cymraeg-30B-GGUF
- Benchmark CymraegBench: https://huggingface.co/BangorAI/cymraeg-bench (referenciado en la model card)
- Repositorio de evaluacion local: `eval/cymraegbench-v0.1/` dentro del repositorio del modelo
- Perfil del autor: https://huggingface.co/EryriLabs
