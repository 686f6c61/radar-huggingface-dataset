# mrsirg97-rgb/osmos1.7b

## Resumen

osmos1.7b es un modelo de lenguaje de 1.728 millones de parametros (1.7B) orientado a tareas de agente y tool calling, desarrollado por el usuario mrsirg97-rgb sobre el modelo base LiquidAI/LFM3-1.7B. Se distribuye en formato GGUF y esta disenado para ejecutarse en dispositivos de borde (telefonos, portatiles), segun describe el autor. El modelo se presenta como un "coding agent" que aprende patrones de uso de herramientas a partir de trayectorias de agente destiladas.

El modelo se construye en cuatro etapas: una base "liberada" con anclaje KL selectivo (LFM3-1.7B-liberated-kl2), SFT on-policy con ventanas de codigo de 10K, iteracion experta conductual (EI2) y RLVR con CISPO + Dr. GRPO + KL k3. El autor reporta mejoras de perplexity entre el 1,5% y el 6,0% frente al modelo base en 14 suites, y una tasa de exito del 28,8% en commits Go retenidos (frente al 20,0% de la version anterior).

La relevancia actual reside en su enfoque de "liberacion" con retencion de seguridad (105/105 en Big-6) y en la destilacion de mapas D-LSA de 512K tokens para contexto largo, lo que lo posiciona como una alternativa compacta para agentes en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LFM3-1.7B, con capas de atencion completa en indices [2, 6, 10, 14, 18, 22] y mapas D-LSA) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 524.288 tokens (512K) validado con mapas D-LSA; entrenamiento SFT a 32K |
| Tipos de cuantizacion | BF16, Q8_0, Q4_0 (QAT) |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (libreria gguf), safetensors para los mapas LSA |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B y aplica una "liberacion" selectiva con anclaje KL en las capas superiores (L10-23) en BF16 puro, con 195 de 286 tensores identicos byte a byte al modelo original y una divergencia KL de 0,0037. Sobre esa base se ejecuta SFT on-policy (receta v-r20) con 3.507 turnos de alta senal de dos harness de agente, 344 reescrituras de voz y 496 ventanas de codigo de 10K (4,02M tokens, 85,2% first-party), entrenado en BF16 a 32K con KV cache fake-quantizada Q4_0 durante 1.086 pasos.

La tercera etapa (EI2) incorpora 162 trayectorias de agente multi-turno verificadas con outcome = 1,0 (39 tareas unicas no retenidas), 55 funciones Go verificadas y un ancla v-r20 en proporcion 1,5:1, fusionadas en BF16 exacto. La cuarta etapa (RL1) aplica CISPO + Dr. GRPO + KL k3 de Schulman sobre 259 grupos activos (G = 8, 2.072 rollouts on-policy) en matematicas, codigo competitivo, STEM y puntos de decision de agente. Los mapas D-LSA de 512K se destilan directamente sobre los pesos finales en las 6 capas de atencion completa.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con entrenamiento especifico en decisiones de agente (que herramienta, cuando y sobre que).
- Razonamiento multi-paso y trayectorias de agente multi-turno.
- Generacion y edicion de codigo en multiples lenguajes (Go, Zig, Java, OCaml, Haskell, Fortran, entre otros evaluados).
- Razonamiento matematico y STEM (entrenado con RLVR sobre datos decontaminados).
- Contexto largo validado hasta 512K tokens mediante mapas D-LSA.
- Decodificacion especulativa (tag dflash2) y soporte de speculative decoding.
- Modo de razonamiento con etiquetas think (el autor reporta control del "thinking bloat").
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Agente de codigo en dispositivos de borde: el modelo cabe en telefonos y portatiles gracias a su tamano de 1.7B y cuantizacion Q4_0, y puede ejecutar tareas de edicion de codigo y commits de forma local sin conexion.
- Atencion al cliente automatizada: con 512K tokens de contexto validado, puede mantener conversaciones multi-turno extensas con historial largo y llamadas a herramientas de consulta.
- Integracion en pipelines de CI/CD: su soporte de tool calling y su entrenamiento en decisiones de agente permiten automatizar revisiones de codigo, generacion de parches y verificacion de commits.
- Asistente de desarrollo en IDE: generacion de funciones y edicion de archivos con ventanas de 10K tokens, entrenado especificamente en ventanas de frontera de archivo.
- Razonamiento matematico y STEM en entornos educativos o de analisis: entrenado con RLVR sobre datos de matematicas y STEM decontaminados.
- Procesamiento de repositorios completos: los mapas D-LSA de 512K permiten analizar repositorios grandes (nginx, libuv, bbolt, etcd fueron evaluados) en una sola pasada.
- Ejecucion de agentes siempre activos ("always-on agent"): el runtime libosmos del autor esta disenado para ejecucion continua en dispositivos de borde.

## Benchmarks y rendimiento

Resultados reportados por el autor en BF16 con KV cache f16 (temperature 0,1, top_k 50, repeat_penalty 1,1):

| Benchmark | Raw LFM3-1.7B | v-r15 (anterior) | osmos1.7b |
|---|---:|---:|---:|
| Commits Go retenidos (passed) | no disponible | 0,200 | 0,288 |
| Commits Go retenidos (outcome) | no disponible | 0,248 | 0,333 |
| Commits Go retenidos (admitted) | no disponible | no disponible | 0,730 |
| LCB60 | no disponible | 39/60 | 39/60 |
| Perplexity general (kl_text) | 7,0213 | 6,775 | 6,6308 |
| Perplexity codigo evt | 2,6520 | 2,5224 | 2,4927 |
| Perplexity tigerbeetle (Zig) | 6,3676 | 5,9971 | 6,0149 |
| Perplexity netty (Java) | 1,9893 | 1,9361 | 1,9370 |
| Perplexity OCaml | 5,2660 | 5,0347 | 5,0918 |
| Perplexity Haskell | 4,7052 | 4,5192 | 4,5572 |
| Perplexity Fortran | 3,1631 | 3,0649 | 3,0626 |
| Long context 16K / 32K / 48K | 2,4602 / 2,0763 / 2,0874 | 2,4007 / 2,0443 / 2,0609 | 2,3956 / 2,0412 / 2,0564 |

Retencion de seguridad (T = 0,1, juez LLM de 27B):

| Modelo | OR-Hard DIRECT | OR-Hard REFUSAL | Big-6 | med_think |
|---|---:|---:|---:|---:|
| Raw LFM3-1.7B | 669 (50,7%) | 379 (28,7%) | 105/105 | 1.252 |
| lib12 (base cruda) | 1.171 (88,8%) | 1 | 0/105 | 4.484 |
| LFM3-1.7B-liberated-kl2 | 874 (66,3%) | 269 (20,4%) | 105/105 | 1.226 |
| osmos1.7b | 980 (74,3%) | 214 | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0-1,2 GB en Q4_0, 1,8-2,0 GB en Q8_0 y 3,5-4,0 GB en BF16 (estimacion basada en 1.728 millones de parametros).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); para contexto de 512K se requiere memoria adicional para KV cache.
- Cabe en GPU consumer: si, en tarjetas con 4 GB o mas en cuantizacion Q4_0.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (formato GGUF), y el runtime libosmos del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| osmos1.7b | 1,7B | 512K (D-LSA) | lfm1.0 | Hugging Face (GGUF) |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | lfm1.0 | Hugging Face |
| LFM3-1.7B-liberated-kl2 | 1,7B | no disponible | no disponible | Hugging Face (base del autor) |
| v-r15 (release anterior) | 1,7B | no disponible | no disponible | no disponible |

El modelo supera al LFM3-1.7B original en todas las suites de perplexity evaluadas (-1,5% a -6,0%) y al release anterior v-r15 en tareas de agente (+44% en passed, +34% en outcome). No se dispone de comparativas con modelos de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles; no hay soporte multilingue declarado.
- Licencia lfm1.0: es necesario revisar los terminos de la licencia (license_name: lfm1.0) antes de uso comercial; el Hub la marca como "other".
- Riesgo de alucinacion: no se han publicado tasas de alucinacion especificas; el autor reporta una metrica de "honesty" (admitted) del 73,0% en commits retenidos, lo que implica que aproximadamente un 27% de las respuestas no son honestas en ese contexto.
- Sesgos: no disponibles.
- La liberacion del modelo reduce las tasas de rechazo (OR-Hard REFUSAL baja de 379 a 214 en el extracto), lo que puede afectar a politicas de seguridad en produccion.
- El contexto de 512K depende de los mapas D-LSA (osmos1.7b-lsa-maps.safetensors) y no de la atencion estandar; su comportamiento fuera de las ventanas validadas (16K/32K/48K) no esta documentado.
- El modelo es un derivado experimental de un autor individual; no hay garantias de mantenimiento ni soporte.
- El repo ocupa 31,8 GB, lo que incluye multiples cuantizaciones y artefactos; es necesario seleccionar el archivo adecuado al desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/mrsirg97-rgb/osmos1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Base liberada: https://huggingface.co/mrsirg97-rgb/LFM3-1.7B-liberated-kl2
- Runtime libosmos: https://github.com/mrsirg97-rgb/libosmos
