# nbKPS/Muse-Glimmer-1.5-30B-GGUF

## Resumen
Muse-Glimmer-1.5-30B-GGUF es un repositorio de cuantizaciones GGUF en formato propio FITQ2 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nbKPS. No es un modelo original, sino una distribucion de pesos cuantizados (sin fine-tuning, ablation ni fusion de adaptadores) pensada para ejecutar un modelo de 30.000 millones de parametros en GPUs de consumo de 8 a 12 GB. Todas las variantes derivan de la revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del modelo original.

La propuesta de valor del repositorio es la reduccion agresiva del peso en disco y en VRAM: desde 13,01 GiB en la variante de 4,01 bits por parametro (casi BF16 en terminos de fidelidad) hasta 6,98 GiB en la variante de 2,15 bits por parametro, que con offload de embeddings cabe en una GPU de 8 GB. Incluye tambien variantes optimizadas para GPU de 10-12 GB y para decodificacion especulativa con borradores DFlash-2.

Es relevante ahora porque el modelo base tiene un contexto declarado de 131.072 tokens y estas cuantizaciones permiten servirlo localmente con el motor Annul (C++20) en NVIDIA, AMD, Intel y Apple Silicon, algo inusual para un modelo de 30B. La licencia Apache 2.0 del repositorio facilita el uso comercial, aunque las cuantizaciones dependen estrechamente de un motor de inferencia muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer decodificador; no se documenta en la model card) |
| Parametros totales | 8.632.157.696 segun metadatos del Hub de pesos completos; el nombre del modelo indica 30B y la model card lo describe como 30B (discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor de `--ctx` usado en los ejemplos de despliegue) |
| Tipos de cuantizacion | FITQ2 v2 en 4,01 bpw (13,01 GiB), 3,07 bpw (9,95 GiB), 2,74 bpw (8,90 GiB) y 2,15 bpw (6,98 GiB); proyecciones K/V y salidas de atencion fijadas en Q8_0; embeddings y head en Q4_0 en la variante de 2,15 bpw; KV cache TurboQuant de 4 bits (tq4/tq8) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere el motor Annul, commit `48de491` o posterior) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Se trata de un modelo de generacion de texto conversacional con pipeline `text-generation`, sin adaptadores ni modificaciones en los pesos: todas las variantes son cuantizaciones directas de los pesos stock, lo que preserva identidad, comportamiento de seguridad y plantilla de chat originales.

El trabajo tecnico del repositorio reside en el metodo de cuantizacion: asignacion mixta de bits guiada por Hessiano, con proyecciones de salida de atencion fijadas en Q8_0 (52 capas) y 104 proyecciones K/V tambien en Q8_0. Las variantes de menor bitrate usan tiles de trellis de 1,5 bits para los pesos principales. Los kernels nativos de Annul (zero-LDS) estan escritos en Rust/C++20 y soportan decodificacion especulativa lossless con borradores DFlash-2 de 836 MiB (2,63 bpw) y KV cache elastica TurboQuant. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en ingles con plantilla de chat preservada del modelo base.
- Razonamiento de largo alcance gracias a una ventana de contexto de 131.072 tokens (configurada en los ejemplos de despliegue).
- Rendimiento declarado en tareas de ciencia, ingenieria de software y flujos agenticos: en la variante de 2,15 bpw se reporta un 100% en Science, SWE y Agentic sobre una suite interna de 904 preguntas (889/904 estricto, 890/904 normalizado por formato).
- Decodificacion especulativa lossless mediante overlays DFlash-2, que acelera la generacion con un borrador de 2,63 bpw.
- KV cache cuantizada (TurboQuant de 4 bits) con modo elastico, que reserva 0 MiB en reposo.
- Servidor HTTP compatible con endpoints (`--serve`, alias de modelo) segun los ejemplos de la model card.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso
- Asistente conversacional local en estacion de trabajo: con la variante de 3,07 bpw (9,95 GiB) o 2,74 bpw (8,90 GiB) puede servirse un modelo de 30B en una RTX 3080 de 12 GB o una RTX 4070, manteniendo contexto de hasta 131.072 tokens para conversaciones multi-turno largas.
- Procesamiento de documentos extensos: la ventana de 131.072 tokens permite analizar contratos, informes o bases de codigo completas en una sola pasada, siempre que la KV cache elastica se configure con cuantizacion de 4 bits para no agotar la VRAM.
- Desarrollo asistido sobre GPU de gama media: la variante de 2,15 bpw (6,98 GiB) con `--embed-offload host` deja 7,22 GiB de pesos en una GPU de 8 GB (RTX 3070), lo que habilita generacion de codigo y tareas SWE en hardware de consumo.
- Despliegue en Apple Silicon, AMD o Intel: el motor Annul declara soporte nativo para NVIDIA, AMD, Intel y Apple Silicon, lo que permite servir el modelo fuera del ecosistema CUDA con los mismos ficheros GGUF.
- Inferencia acelerada con decodificacion especulativa: emparejar la variante de 2,74 bpw con el borrador DFlash-2 de 836 MiB ocupa unos 9,72 GiB en una tarjeta de 12 GB, reduciendo la latencia en generacion autoregresiva sin perdida de calidad respecto al modelo objetivo.
- Evaluacion de politicas de seguridad y alineacion: al ser pesos stock sin ablation, el repositorio sirve para reproducir el comportamiento de seguridad del modelo original en entornos de investigacion con recursos limitados.
- Flujos agenticos en local: el rendimiento reportado del 100% en Agentic sobre la suite interna de 904 preguntas sugiere su uso en automatizacion de tareas multi-paso, aunque la ausencia de documentacion sobre tool calling obliga a validar esa integracion por separado.

## Benchmarks y rendimiento

La model card proporciona metricas internas de fidelidad de la cuantizacion (divergencia KL, coincidencia Top-1, delta de perplejidad) y resultados de una suite propia de 904 preguntas, no benchmarks publicos estandar como MMLU o HumanEval.

| Variante | Tamano | KLD medio | Top-1 | Delta PPL | Suite interna (904 preguntas) |
|---|---|---|---|---|---|
| FITQ2 v2 4,01 bpw | 13,01 GiB | 0,01837 | 95,09% | +0,91% | no disponible |
| FITQ2 v2 3,07 bpw | 9,95 GiB | 0,05695 | 90,89% | +2,42% | no disponible |
| FITQ2 v2 2,74 bpw | 8,90 GiB | 0,12307 | 90,15% | no disponible | no disponible |
| FITQ2 v2 2,15 bpw | 6,98 GiB | 0,19739 | 86,32% | +0,57% | 889/904 estricto; 890/904 normalizado; 100% en Science, SWE y Agentic |
| EXL3 2,98 bpw (comparacion) | no disponible | 0,0773 | no disponible | no disponible | no disponible |

Otros datos declarados: la variante de 4,01 bpw reduce la KLD un 48,6% frente a FITQ2 3,03 bpw y presenta una deriva de logits de 0,0165; la de 3,07 bpw reduce la KLD un 26,3% frente a EXL3 2,98 bpw. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: entre 6,98 GiB (2,15 bpw) y 13,01 GiB (4,01 bpw) de pesos; con `--embed-offload host` la variante de 2,15 bpw deja 7,22 GiB en GPU al mover `token_embd` (1.362,69 MiB) a RAM del host.
- GPU recomendadas: RTX 3070 o cualquier GPU de 8 GB para la variante de 2,15 bpw; RTX 3080 de 10 GB para la de 2,74 bpw; RTX 3080 de 12 GB o RTX 4070 para la de 3,07 bpw con KV de 4 bits; 16 GB o mas para la de 4,01 bpw.
- Cabe en GPU de consumo: si, desde una GPU de 8 GB con las condiciones de offload indicadas.
- Opciones de despliegue: motor Annul (`annul_muse_serve`) con cubins CUDA para `sm_86` (Ampere), `sm_89` y `sm_120`; soporte declarado tambien en AMD, Intel y Apple Silicon. No se documenta compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificacion especulativa con DFlash-2 se ofrece como mecanismo de aceleracion, pero sin cifras publicadas.
- Requisitos de software: Annul commit `48de491` o posterior; KV cache con `--kv-quant tq4 --kv-blendq swa-f16,full-k=tq8 --elastic-kv --graphs`; en la variante de 2,15 bpw se desaconseja la decodificacion greedy y se recomienda muestreo stock (`temperature=1.0`, `top_p=0.95`, `top_k=64`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Motor |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GGUF (este) | 30B segun nombre (8,63B en metadatos) | 131.072 | FITQ2 v2, 6,98-13,01 GiB | Apache 2.0 | Annul |
| Muse-Glimmer-1.5-30B-EXL3-GGUF | 30B (modelo base) | no disponible | EXL3 2,98 / 2,78 bpw | Apache 2.0 | Annul |
| Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF | 30B (modelo base) | no disponible | FITQ2 con sidecar Gated Loop | Apache 2.0 | Annul |
| Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF | borrador especulativo | no disponible | FITQ2 3,12 / 2,63 bpw (836 MiB) | Apache 2.0 | Annul |

Los tres repositorios hermanos pertenecen a la misma familia y comparten modelo base, licencia y motor. La diferencia entre este repositorio y la variante EXL3 es el metodo de cuantizacion: a bitrates cercanos (3,07 frente a 2,98 bpw), FITQ2 reporta una KLD un 26,3% menor. No se dispone de comparativas frente a cuantizaciones GGUF estandar de otros emisores ni frente a modelos de igual tamano ajenos a esta familia.

## Limitaciones y advertencias
- Solo soporta ingles; no hay evidencia de rendimiento multilingue.
- Riesgo de alucinacion no cuantificado fuera de la suite interna de 904 preguntas; los benchmarks publicos estandar no estan disponibles.
- En la variante de 2,15 bpw, la decodificacion greedy (`temperature=0.0`) puede provocar bucles de repeticion en prompts cortos; es obligatorio usar los parametros de muestreo stock.
- Dependencia fuerte del motor Annul: no se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI, lo que limita la portabilidad frente a GGUF convencionales.
- Discrepancia de parametros sin resolver: el nombre indica 30B pero los metadatos del Hub reportan 8.632.157.696 parametros de pesos completos.
- La fidelidad cae de forma marcada en las variantes de menor bitrate: la KLD pasa de 0,01837 (4,01 bpw) a 0,19739 (2,15 bpw), con coincidencia Top-1 del 86,32% en el caso extremo.
- La licencia Apache 2.0 del repositorio cubre la cuantizacion; conviene verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` antes de uso comercial.
- No se documentan capturas de memoria para contextos cercanos a 131.072 tokens con KV de 16 bits; el despliegue practico depende de la KV cuantizada y el modo elastico.
- El repositorio tiene 0 likes y 1.542 descargas a fecha de la consulta; el ecosistema de pruebas de terceros es todavia muy reducido.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio hermano EXL3: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-EXL3-GGUF
- Repositorio hermano Loomed FITQ2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF
- Repositorio hermano DFlash-2: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-DFlash2-FITQ2-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Herramientas de cuantizacion kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Articulos referenciados en los tags del repositorio: https://arxiv.org/abs/2406.11235 y https://arxiv.org/abs/2307.13304
